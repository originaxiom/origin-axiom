"""P-1008: is every evenly curved closed run clean, for every phase that it keeps?   python3 one_number.py part of      (four parts: a minute; --control: a phase that is not kept)
For each phase c the one number N(c) = sum over the places where a stands in f(a) and b in f(b) of c(what stands before) * trace of T R(what stands before);
a pair beside the three needs N(c) = 0 (and at no phase and at a sign that is enough).  Beside it the count by the rank, which knows nothing of N, and the tests of what is said of N."""
import json, sys
import numpy as np, mpmath as mp
import os
for f in ("sm_M191_B2144", "sm_M196_P1007"): sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f))
import sixty_digits as D
def places(R):
    """the t places: (what stands before, as numbers of a and b; the trace of T R(what stands before))"""
    w = {"a": "a", "b": "b"}
    for m in R.run: w = {"a": w["a"], "b": w["b"] + w["a"]} if m == "L" else {"a": w["b"] + w["a"], "b": w["a"]}
    out = []
    for g, image in w.items():
        n, P = [0, 0], D.eye(4)
        for c in image:
            if c == g: out.append((n[0], n[1], sum(R.T[i].dot(P[:, i]) for i in range(4))))
            P = P.dot(R.act[0 if c == "a" else 1]); n[0 if c == "a" else 1] += 1
    return out
def eight(R, x, y):
    """what the run does to the eight numbers, with the phase"""
    th = lambda k: mp.expjpi(mp.mpf(2 * k) / R.t); A, B = R.act[0] * th(x), R.act[1] * th(y); Z = D.obj([[0] * 4] * 4); DA, DB = np.hstack([D.eye(4), Z]), np.hstack([Z, D.eye(4)])
    for m in R.run:
        DC, C = DB + B.dot(DA), B.dot(A); A, B, DA, DB = (A, C, DA, DC) if m == "L" else (C, A, DC, DA)
    return np.vstack([R.T.dot(DA), R.T.dot(DB)])
def one(r, X):
    R = D.Room(r, [complex(*v) for v in X]); P = places(R); t = R.t; ph = R.phases(); assert len(P) == t == len(ph); vals = sorted(float(v) for _, _, v in P); u = [mp.expjpi(mp.mpf(2 * k) / t) for k in range(t)]
    classes = {}                                                                        # two places are of one class just if no phase that is kept tells them apart
    for n1, n2, v in P: classes.setdefault(tuple((n1 * x + n2 * y) % t for x, y in ph), []).append(v)
    N, faults, counts, nought, other = {}, [0.] * 4, {}, 0., 1.
    for x, y in ph:
        S = sum(u[(n1 * x + n2 * y) % t] * v for n1, n2, v in P); E = eight(R, x, y); tr = np.trace(E); tr2 = np.trace(E.dot(E)); scale = 1 + float(S.real) ** 2
        faults = [max(a, float(b)) for a, b in zip(faults, (abs(mp.im(S)), abs(tr - S), abs(tr2 - (S * S + 8)) / scale, 0))]; b, trb, z, o = R.count(x, y); nought, other = max(nought, z), min(other, o); s, _, _, _ = R.count(x, y, (D.eye(1), D.eye(1)), D.eye(1))
        n = float(mp.re(S)); N["%d,%d" % (x, y)] = n; whole = all(2 * k % t == 0 for k in (x, y)); good = (s == (0 if (x, y) == (0, 0) else 1)) and abs(trb - 2) < 1e-5 and (b == 2 or abs(n) < 1e-20) and (not whole or (b == 2) == (abs(n) > 1e-20)); faults[3] = max(faults[3], 0. if good else 1.); counts[b] = counts.get(b, 0) + 1
    return dict(run=r, t=t, N=N, special=[v for v in vals if v < 2 + 1e-9], least=min(v for v in vals if v > 0), classes=len(classes), faults=faults, bendings=counts, nought=nought, other=other, relations=float(max(R.off, R.back)))
if __name__ == "__main__":
    HERE = os.path.dirname(os.path.abspath(__file__)); jobs = sorted(json.load(open(os.path.join(HERE, "shapes65.json"))), key=lambda o: (-o["t"], o["run"]))
    if "--control" in sys.argv:
        o = next(o for o in jobs if o["run"] == [1, 1, 1, 2, 2]); R = D.Room((1, 1, 1, 2, 2), [complex(*v) for v in o["X"]]); u = [mp.expjpi(mp.mpf(2 * k) / R.t) for k in range(R.t)]; n = sum(u[n1 % R.t] * v for n1, n2, v in places(R)); print("control: at a phase that the run does not keep N is %.2f%+.2fi, %s" % (float(mp.re(n)), float(mp.im(n)), "no real number, as it must be" if abs(mp.im(n)) > 1e-3 else "REAL")); sys.exit(1)
    part, of = int(sys.argv[1]), int(sys.argv[2]); d = [dict(one(tuple(o["run"]), o["X"]), way=o["way"]) for o in jobs[part::of]]
    A = [(v, r["run"], r["way"], r["t"], tuple(map(int, k.split(",")))) for r in d for k, v in r["N"].items()]; none = [a for a in A if a[4] == (0, 0)]; sign = [a for a in A if a[4] != (0, 0) and all(2 * c % a[3] == 0 for c in a[4])]; rest = [a for a in A if a[4] != (0, 0) and a not in sign]; zero = [a for a in rest if abs(a[0]) < 1e-20]
    print("part %d of %d: %d rooms, %d phases; bendings: %s" % (part, of, len(d), len(A), {b: sum(r["bendings"].get(b, 0) for r in d) for b in sorted({b for r in d for b in r["bendings"]})}))
    print("  tests: N real to %.0e; the same as the trace of the run on the eight to %.0e; the trace of the square N^2 + 8 to %.0e; just one place with - 2 and none else below 2: %s; the classes all unlike: %s; rooms where the rank gainsays: %d; greatest nought %.0e, least other %.0e" % (*[max(r["faults"][i] for r in d) for i in range(3)], all(len(r["special"]) == 1 and abs(r["special"][0] + 2) < 1e-20 for r in d), all(r["classes"] == r["t"] for r in d), sum(r["faults"][3] > 0 for r in d), max(r["nought"] for r in d), min(r["other"] for r in d)))
    say = lambda a: "%+.4f on %s at %s of %d" % (a[0], ",".join(map(str, a[1])), a[4], a[3]); near = lambda L: "; ".join(say(a) for a in sorted(L, key=lambda a: abs(a[0]))[:3])
    print("  no phase: N at least %.1f, and at least %.1f above 2 t - 4 | signs: %d, above nought %d, below %d, nearest %s" % (min(none)[0], min(a[0] - 2 * a[3] + 4 for a in none), len(sign), sum(a[0] > 0 for a in sign), sum(a[0] < 0 for a in sign), near(sign)))
    print("  other phases: %d, above %d, below %d, just nought %d on %d rooms (%s); nearest that is not nought %s" % (len(rest), sum(a[0] > 1e-20 for a in rest), sum(a[0] < -1e-20 for a in rest), len(zero), len({(tuple(a[1]), a[2]) for a in zero}), ", ".join(sorted({",".join(map(str, a[1])) for a in zero})), near([a for a in rest if a not in zero])))
    sys.exit(1 if any(r["faults"][3] > 0 for r in d) else 0)
