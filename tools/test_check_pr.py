"""Self-test for check_pr.py (no git needed): python tools/test_check_pr.py"""
from check_pr import check_paths, check_patch_bytes, check_words

assert check_paths([("A", "docs/x.md"), ("M", "tools/scenarios/a.json")], False) == []
assert check_paths([("A", "GNX/gml/gml_GlobalScript_s_initials.gml")], True)          # vanilla code, even maintainer
assert check_paths([("A", "harness_game/fixtures/nest.json")], False)
assert check_paths([("A", "saves/save_file_2.json")], False)
assert check_paths([("A", "data.win")], True)
assert check_paths([("D", "data.win")], False) == []                                    # deleting is fine
assert check_paths([("M", "GNX/gnx.patch")], False) and not check_paths([("M", "GNX/gnx.patch")], True)
assert check_paths([("M", "tools/x/dist/tool.exe")], False) and not check_paths([("M", "tools/x/dist/tool.exe")], True)
assert check_paths([("A", "notes/SECRET.md")], False, ["*secret*"])                      # extra globs, any case

assert check_patch_bytes("p", b"--- a\n+++ b\n") == []
assert check_patch_bytes("p", "--- a\n".encode("utf-16"))
assert check_patch_bytes("p", b"--- a\r\n+++ b\r\n")
assert check_patch_bytes("p", b"\xff\xfe\x00")

assert check_words("hello World", ["world"], "x") and check_words("hello", ["world"], "x") == []
assert check_words("a b", [], "x") == []
print("check_pr: all checks passed")
