"""Self-test for gml_complexity.py (no sources needed): python tools/test_gml_complexity.py"""
from gml_complexity import functions, check

SRC = '''
function a(arg0)
{
    // if while for: comments do not count
    var s = "if (x) and y ? z";
    if (arg0 > 1 && arg0 < 5) { return 1; }
    switch (arg0) { case 1: case 2: break; }
    return arg0 ? 1 : 0;
}

function b()
{
    with (obj) { repeat (3) {} }
}
'''
cc = {name: 1 + sum(1 for _ in __import__("gml_complexity").DECISION.finditer(body)) for name, body in functions(SRC)}
assert cc == {"a": 6, "b": 3}, cc                       # a: 1 + if + && + 2 case + ?, b: 1 + with + repeat

assert check({"f": 31}, {}) == ["f: complexity 31 (limit 30)"]
assert check({"f": 40}, {"f": 40}) == []                # at its recorded value: fine
assert check({"f": 41}, {"f": 40})                      # grew: fail
assert check({"f": 30}, {}) == []
print("gml_complexity: all checks passed")
