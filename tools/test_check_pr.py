"""Self-test for check_pr.py (no git needed): python tools/test_check_pr.py"""
from check_pr import check_paths, check_patch_bytes, check_words, word_hash

H = {word_hash("Zorblax"), word_hash("co-signed-by")}   # made-up forbidden words

assert check_paths([("A", "docs/x.md"), ("M", "tools/scenarios/a.json")], False) == []
assert check_paths([("A", "GNX/gml/gml_GlobalScript_s_initials.gml")], True)          # vanilla code, even maintainer
assert check_paths([("A", "harness_game/fixtures/nest.json")], False)
assert check_paths([("A", "saves/save_file_2.json")], False)
assert check_paths([("A", "data.win")], True)
assert check_paths([("D", "data.win")], False) == []                                    # deleting is fine
assert check_paths([("M", "GNX/gnx.patch")], False) and not check_paths([("M", "GNX/gnx.patch")], True)
assert check_paths([("M", "tools/x/dist/tool.exe")], False) and not check_paths([("M", "tools/x/dist/tool.exe")], True)
assert check_paths([("A", "notes/ZORBLAX.md")], False, H)                                 # path piece, any case
assert check_paths([("A", ".zorblax/settings.json")], False, H)
assert check_paths([("A", "notes/zorblaxes.md")], False, H) == []                        # whole pieces only

assert check_patch_bytes("p", b"--- a\n+++ b\n") == []
assert check_patch_bytes("p", "--- a\n".encode("utf-16"))
assert check_patch_bytes("p", b"--- a\r\n+++ b\r\n")
assert check_patch_bytes("p", b"\xff\xfe\x00")

assert check_words("made with Zorblax.", H, "x")
assert check_words("Co-Signed-By: someone", H, "x")                                      # whole token with dashes
assert check_words("hello world", H, "x") == []
assert check_words("Zorblax", set(), "x") == []                                         # no hashes: no check
print("check_pr: all checks passed")
