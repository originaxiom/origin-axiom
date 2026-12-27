"""traces of the two records and of their product for any closed history, from the blocks (../once_round/once_round.py; needs SnapPy)   python3 traces.py RUN [RUN ...]   writes traces.json"""
import sys, os, json; here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(here, "..", "once_round"))
import once_round as O, mpmath as mp
f = os.path.join(here, "traces.json"); out = json.load(open(f)) if os.path.exists(f) else {}
for r in sys.argv[1:]:
    ha, hb, hc, mu, st, vol = O.group(r); a, b = hb * hc, ha * hc; tr = lambda M: M[0, 0] + M[1, 1]; A, B = a, b
    for m in r: A, B = (A, B * A) if m == "L" else (B * A, A)
    x = [tr(a), tr(b), tr(a * b)]; y = [tr(A), tr(B)]; sg = [1 if abs(y[i] - mp.conj(x[i])) < abs(y[i] + mp.conj(x[i])) else -1 for i in (0, 1)]; print(r, "volume %.4f" % vol, "the run gives the traces back, conjugate, to", ["%.0e" % float(abs(y[i] - sg[i] * mp.conj(x[i]))) for i in (0, 1)], "signs", sg); out[r] = [[[float(q.real), float(q.imag)] for q in x], sg]
json.dump(out, open(f, "w"), indent=0)
