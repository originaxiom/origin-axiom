#!/usr/bin/env python3
"""One mend tried: before the look, put made-up numbers over a range said beforehand in the place of the measured one, and count how often the form says NO.
If it says NO in fewer than two of three, the form is no question. Made-up only.   python3 one_mend.py ROOT"""
import sys, copy, math, re, io, contextlib
src = open(__file__.replace("one_mend", "cheat")).read()
forms = {}
g = {"__name__": "x"}
src = src.replace("def go(name, f, right, a=0.1, b=0.2, raw=None, **kw):", "def go(name, f, right, a=0.1, b=0.2, raw=None, **kw):\n    KEEP[name] = (copy.deepcopy(f) if raw is None else json.loads(raw), right, b, kw)")
g["KEEP"] = forms; g["copy"] = copy
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src, "cheat", "exec"), g)
C = g["T"].C; N = 41
print("range, said beforehand: the measured A anywhere from 0.1/e^5 to 0.1 e^5, evenly in its logarithm;", N, "made-up numbers")
for name, (f, right, b, kw) in forms.items():
    c = {"YES": 0, "NO": 0, "NEITHER": 0}
    for j in range(N):
        a = 0.1*math.exp(-5 + 10*(j + 0.5)/N)
        v = {"values": {"made_up_a": {"value": a, "error": kw.get("ea", 1e-9)}, "made_up_b": {"value": b, "error": 1e-9}, "made_up_x": {"value": 0.01, "error": 0}}}
        try: c[C.verdict(f, v)[0]] += 1
        except C.Neither: c["NEITHER"] += 1
    print(f"{'asked    ' if c['NO'] >= 2*N/3 else 'NOT ASKED'} {c}  {name[:75]}")
