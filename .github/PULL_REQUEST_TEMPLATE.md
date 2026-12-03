## What it does

<!-- What a modder or player gets. Link the Discord post or issue where it was discussed. -->

## Sources

- Sources zip I started from: `GNX_<version>_sources.zip`
- GML patch: `contrib/<feature>.patch` (UTF-8, made with `git diff --no-index --output=...`)

## Tests

- [ ] `py tools/gnx_test.py` passes (boot)
- [ ] `py tools/gnx_test.py --all --quick`: no FAIL. PASS / SKIP counts: `__ / __`
- [ ] New scenario(s) for this change: `tools/scenarios/<name>.json`
- [ ] I broke my code on purpose once and the new scenario failed
- [ ] Tool self-tests pass if I changed anything under `tools/`
- [ ] `python tools/gml_complexity.py --check` passes

## Docs

- [ ] `docs/GNX_MODDING.md` for new keys
- [ ] `CHANGELOG.md` line under `## Unreleased`
- [ ] `GNX/example_mod/` and `tools/schemas/` for new mod keys

## Checklist

- [ ] No decompiled game code, game data, saves or binaries in this PR
- [ ] No edits to `GNX/diffs/` or `GNX/gnx.patch`
- [ ] I agree my contribution is released under the project's license (see README)
