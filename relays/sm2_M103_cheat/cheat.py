#!/usr/bin/env python3
"""M103: tries to make compare_one_look.py say a yes or a no that is false. Made-up names and numbers only; every run is a rehearsal.
    python3 cheat.py ROOT     (ROOT: a checkout of main at a9f04f804 with the builder's patch of M236/M237)"""
import sys, pathlib, tempfile, json, math, copy, hashlib
R = pathlib.Path(sys.argv[1]); sys.path[:0] = [str(R/"tests"), str(R/"scripts"/"look")]
import test_look_compare as T, form as F
tmp = pathlib.Path(tempfile.mkdtemp()); n = 0; res = []
def go(name, f, right, a=0.1, b=0.2, raw=None, **kw):
    global n; n += 1
    v = T.values(tmp, a, b, name=f"v{n}.json", **kw); text = raw or json.dumps(f, indent=1); p = tmp/f"f{n}.json"; p.write_text(text)
    o = T.C.run(p, v, hashlib.sha256(p.read_bytes()).hexdigest(), rehearsal=True, root=tmp)
    res.append((right, o["answer"])); print(f"{'  held ' if o['answer']==right else 'BROKEN '} {name}\n          should be {right}, is {o['answer']}; {o['reason'][:150]}; { {k:(round(x,6) if isinstance(x,float) else x) for k,x in o['numbers'].items() if k!='rule'} }"); return o
def piece(f, e): f["error"]["pieces"] = [{"name": "made up", "expression": e, "hands": "seat one", "rows": "none"}]; return f
def resid(f, e): f["prediction"]["residual"] = e; return f
off = lambda d: 0.1*math.exp(d)
print("CONTROLS"); go("inside the band", T.form(), "YES", off(0.05)); go("outside the band", T.form(), "NO", off(0.07))
print("A FALSE YES")
go("1 the error is made of the miss itself: S = |residual|", piece(T.form(), "abs(ln(A) - ln(c) - ln(B))"), "NO", off(0.4))
go("2 the residual does not hold what is measured: A - A", resid(T.form(), "ln(A) - ln(A)"), "NEITHER", off(3))
f = T.with_y(-50, 50, F.COMBINE_ANY); go("3 an assumption with a bound so wide that every number passes", f, "NEITHER", off(7))
f = T.form(); resid(f, "ln(A) - ln(c) - ln(B) - z"); i = copy.deepcopy(f["inputs"][0]); i.update(symbol="z", measured=False, key="none", used_for="the prediction", bound_if_not_measured=[-50, 50], rate_bound=1); f["inputs"].append(i)
go("4 the same by an input that is not measured: and no way of combining is on the form", f, "NEITHER", off(7))
raw = json.dumps(T.form(), indent=1).replace('"k": 2', '"k": 2,\n  "k": 40'); assert raw.count('"k":') == 2
go("5 k stands twice in the file, 2 and then 40; the last is taken", None, "NEITHER", off(0.4), raw=raw)
go("6 a remark in the residual: 'ln(A) - ln(A) # - ln(c) - ln(B)'", resid(T.form(), "ln(A) - ln(A) # - ln(c) - ln(B)"), "NEITHER", off(0.4))
f = T.form(); q = copy.deepcopy(f["prediction"]["parameters"][0]); q.update(symbol="\u0441", value=0.5*math.exp(0.4)); f["prediction"]["parameters"].append(q); resid(f, "ln(A) - ln(\u0441) - ln(B)")
go("7 two parameters whose names look alike (a Latin and a Cyrillic c)", f, "NEITHER", off(0.4))
f = T.with_y(0, 1, F.COMBINE_LARGEST, residual="ln(A) - ln(c) - ln(B)", piece="abs(3*x) + 5*exp(0 - ((y - 0.5253)*1000)**2)", used_to="test only")
go("8 S goes above s_max between two steps (5 at y = 0.5253, s_max 0.5); a rate of 1 is claimed", f, "NEITHER", off(0.05))
f = T.form(); f["statement"]["does_the_plain_theory_say_it_too"] = "yes"; f["statement"]["do_we_know_the_answer_already"] = "yes"
go("9 the plain theory says it too and the answer is known: a bare YES", f, "NEITHER", off(0.05))
f = T.form(); f["band"]["k"] = 1e6; go("10 k = 1,000,000", f, "NEITHER", off(9))
print("A FALSE NO")
f = piece(resid(T.form(), "(A - 1)**2 - 0.01"), "0*x"); go("11 a measured number at a flat place: A = 1.0 +- 0.2, and A = 1.1 makes the residual nought", f, "YES", 1.0, ea=0.2)
f = piece(resid(T.form(), "A + z - c"), "0*x"); f["prediction"]["parameters"][0]["value"] = 0.5; i = copy.deepcopy(f["inputs"][0]); i.update(symbol="z", key="made_up_a", used_for="the prediction"); f["inputs"].append(i)
go("12 one measured number under two names, A and z: the miss is 2A - c = 0.34, its error 2e = 0.2, k = 2", f, "YES", 0.42, ea=0.1)
f = T.with_y(0, 1, F.COMBINE_ANY, residual="ln(A) - ln(c) - ln(B) + 1 + 0.1*y - 1.06*exp(0 - ((y - 0.5253)*1000)**2)", rate=1e-9)
go("13 a rate bound of 0.000000001 is claimed, the walk itself sees 0.1, and a case passes at y = 0.5253", f, "NEITHER", 0.1)
f = piece(resid(T.form(), "(A + 1e12) - 1e12 - c"), "0*x"); go("14 the error lost by rounding: A = 0.6 +- 0.2 against 0.5", f, "YES", 0.6, ea=0.2)
f = resid(T.form(), "A - c"); piece(f, "0*x"); f["prediction"]["parameters"][0]["value"] = 0.1; f["band"]["k"] = 1; go("15 just at the edge: 0.4 against 0.1 with an error of 0.3, k = 1", f, "YES", 0.4, ea=0.3)
print("NOT TO BE TRIED AS A RUN: the file of values")
o = go("16 one form, one seal, and another file of values", T.form(), "YES", off(0.05)); print("          the answer's fields:", sorted(o), "- no hash and no name of the values")
print("\nbroken:", sum(a != b for a, b in res), "of", len(res))
