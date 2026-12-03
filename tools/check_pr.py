"""Guard for pull requests: fail on files and text that must never enter the GNX repository.

Checks the commits between --base and HEAD:
- no decompiled game code, game data, saves, archives or private folders (see FORBIDDEN_PATHS);
- no binaries (*.exe, *.dll): the maintainer rebuilds them from source;
- no edits to GNX/diffs/ or GNX/gnx.patch (made from the full sources by the maintainer) unless --maintainer;
- every contrib/*.patch is UTF-8 with LF line ends (PowerShell `>` writes UTF-16, which no tool can apply);
- no word from the GNX_FORBIDDEN_WORDS environment variable (comma separated, case-insensitive) in added
  lines or commit messages, and no path matching GNX_FORBIDDEN_PATHS (comma separated globs).

Usage: python tools/check_pr.py --base origin/main [--maintainer]
Exit 0 = clean, 1 = problems found (listed), 2 = git error.
"""
import argparse
import fnmatch
import os
import subprocess
import sys

FORBIDDEN_PATHS = [
    "GNX/gml/*", "GNX/gml_138/*", "GNX/gml_base/*", "GNX/gml_shelved/*",
    "harness_game/*", "dev_notes/*", ".graphene/*", "Game/*",
    "*.win", "*.fossil", "*.zip", "*.7z", "*.rar",
    "*save_file_*.json", "*gnx_harness_save*.json",
]
BINARY_EXT = (".exe", ".dll", ".so", ".dylib")
MAINTAINER_ONLY = ["GNX/diffs/*", "GNX/gnx.patch"]


def env_list(name):
    return [w.strip() for w in os.environ.get(name, "").split(",") if w.strip()]


def check_paths(changes, maintainer, extra_globs=()):
    """changes: list of (status, path). Returns a list of problem strings."""
    problems = []
    for status, path in changes:
        p = path.replace("\\", "/")
        if status == "D":
            continue
        for g in FORBIDDEN_PATHS + list(extra_globs):
            if fnmatch.fnmatch(p, g) or fnmatch.fnmatch(p.lower(), g.lower()):
                problems.append(f"{p}: forbidden path ({g})")
                break
        if p.lower().endswith(BINARY_EXT) and not maintainer:
            problems.append(f"{p}: binary file; binaries are rebuilt from source by the maintainer")
        if not maintainer and any(fnmatch.fnmatch(p, g) for g in MAINTAINER_ONLY):
            problems.append(f"{p}: generated from the full sources; send contrib/<feature>.patch instead")
    return problems


def check_patch_bytes(path, data):
    if data.startswith((b"\xff\xfe", b"\xfe\xff")) or b"\x00" in data[:200]:
        return [f"{path}: UTF-16 file; make it with `git diff --no-index --output=...`, not `>`"]
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return [f"{path}: not UTF-8"]
    if b"\r\n" in data:
        return [f"{path}: CRLF line ends; the patch must use LF"]
    return []


def check_words(text, words, where):
    low = text.lower()
    return [f"{where}: contains a forbidden word" for w in words if w.lower() in low][:1]


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr.decode("utf-8", "replace"))
        sys.exit(2)
    return r.stdout


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--maintainer", action="store_true", help="allow GNX/diffs, gnx.patch and binaries")
    a = ap.parse_args()

    rng = f"{a.base}...HEAD"
    changes = []
    for line in git("diff", "--name-status", "--no-renames", rng).decode("utf-8", "replace").splitlines():
        status, _, path = line.partition("\t")
        changes.append((status[:1], path))
    problems = check_paths(changes, a.maintainer, env_list("GNX_FORBIDDEN_PATHS"))

    for status, path in changes:
        if status != "D" and fnmatch.fnmatch(path, "contrib/*.patch"):
            problems += check_patch_bytes(path, git("show", f"HEAD:{path}"))

    words = env_list("GNX_FORBIDDEN_WORDS")
    if words:
        diff = git("diff", "--unified=0", rng).decode("utf-8", "replace")
        added = "\n".join(l for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++"))
        problems += check_words(added, words, "added lines")
        problems += check_words(git("log", "--format=%B", f"{a.base}..HEAD").decode("utf-8", "replace"),
                                words, "commit messages")

    for p in problems:
        print("FAIL", p)
    print(f"{len(changes)} changed file(s), {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
