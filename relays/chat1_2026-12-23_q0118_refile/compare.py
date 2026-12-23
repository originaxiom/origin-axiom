"""E1 and E2 of the refile's card, not decisive: this script against the older code (the copy of main's in ../chat1_2026-11-28_p589c), its own
finer quadrature, and B1729's committed medians.   python3 compare.py <B1729's frame_r2r1.json, from main's frontier/B1729_*>
Second version: the three points on Re tau = 0 and row 315 added after the cold reading; the first run is in first_run/."""
import sys, os, json, math, contextlib, io, random
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); OLD = os.path.join(HERE, "..", "chat1_2026-11-28_p589c"); sys.path[:0] = [HERE, OLD]
import numpy as np, rows_every_line as R
import p589c_exact_rows as O
with contextlib.redirect_stdout(io.StringIO()): EE, _ = O.load("x")
rng = random.Random(118); allw = {}
print("against the older code: largest difference of the logarithms of m2/m3 and m1/m3 (values above 1e-9), 8 lines per point, down and lepton")
for t in (complex(.35, 2.75), complex(-.45, 3.05), complex(.5, 2.4)):
    G, Lc, _ = O.at_tau(EE, t); P = R.Point(t, small=True); S = R.higgs(P.G["cst"]); rd = {"S": S, "St": R.tilde(S)}; ro = EE.higgs(t)
    h0 = np.array([S[0, 0]/1j, S[0, 1]]); w = {"small": 0., "exact": 0.}
    for a, b in rng.sample([l for N in (10, 13, 18, 21, 24, 29, 30) for l in R.lines_of(N)], 8):
        for sec in ("down", "lep"):
            o = O.sector_spectra(EE, t, G, Lc, float(a)*t+float(b), sec, ro)
            for kind in w:
                for (h, n), v in P.ratios(sec, a, b, rd, kind).items():
                    for x, y in zip(v, o[h, kind, n]):
                        if min(x, y) > 1e-9: w[kind] = max(w[kind], abs(math.log(x/y)))
    print("  %s: L_max %.1e, L_2 %.1e, c %.1e off the older values; spectra: exact %.1e, small-cut %.1e (the older code reads its L from a table, by interpolation)" % (t, abs(P.G["L_max"]-G["L_max"]), abs(P.G["L_2"]-G["L_2"]), abs(P.G["c"]-EE.C.solve_accessory(t, EE.C.track(t))[0]), w["exact"], w["small"]), flush=True)
print("on Re tau = 0, where the older solver does not find c: the older code's geometry and spectra at this script's c (its own c* of 2026-11-25: 0.401417, 0.665051, 0.692854)")
for t, N in ((1.6j, 6), (3.1j, 12), (3.5j, 9)):
    P = R.Point(t); G = EE.geometry(t, P.G["c"]); S = R.higgs(P.G["cst"]); rd = {"S": S, "St": R.tilde(S)}; ro = EE.higgs(t); w = 0.; z = [0., 0.]; Lc = {"L_max": 1., "L_2": 1.}
    if N == 6: ls = [(R.Fr(j, 6), R.Fr(k, 6)) for j in range(6) for k in range(6) if ((-3*R.Fr(j, 6)) % 1, (3*R.Fr(k, 6)) % 1) in R.TIE]
    else: ls = rng.sample(R.lines_of(N), 8)
    for a, b in ls:
        if N == 6: S = R.C[R.TIE[(-3*a) % 1, (3*b) % 1]]; rd = {"S": S}; ro = {"S": S}
        for sec in (("up", "down", "lep") if N == 6 else ("lep",)):
            o = O.sector_spectra(EE, t, G, Lc, float(a)*t+float(b), sec, ro)
            for (h, n), v in P.ratios(sec, a, b, rd).items():
                q = o[h, "exact", n]; w = max([w]+[abs(math.log(x/y)) for x, y in zip(v, q) if min(x, y) > 1e-9]); z = [max(z[0], v[1]), max(z[1], q[1])]
    print("  %s, c = %.6f: L_max %.1e, L_2 %.1e off; %d %s: logarithms %.1e; largest m1/m3 here %.1e, older code %.1e" % (t, P.G["c"].real, abs(P.G["L_max"]-G["L_max"]), abs(P.G["L_2"]-G["L_2"]), len(ls), "tied points of row 315, three sectors" if N == 6 else "lines of order %d, lepton" % N, w, *z), flush=True)
print("finer quadrature (64 x 60 nodes against 40 x 36), 6 lines per point")
for t in (complex(.35, 2.75), 3.1j):
    ls = rng.sample([l for N in (13, 24, 30) for l in R.lines_of(N)], 6); v = []
    for R.NTH, R.NR in ((40, 36), (64, 60)): P = R.Point(t); S = R.higgs(P.G["cst"]); v.append([x for a, b in ls for s in R.SEC for k in P.ratios(s, a, b, {"S": S}).values() for x in k])
    print("  %s: largest difference of the logarithms (values above 1e-9) %.1e" % (t, max(abs(math.log(x/y)) for x, y in zip(*v) if min(x, y) > 1e-9)))
R.NTH, R.NR = 40, 36
d = json.load(open(sys.argv[1]))["by_order"]; m = json.load(open(os.path.join(HERE, "rows_every_line.json")))
print("B1729's committed small-cut quantiles against these, all 20 orders: largest difference in log R2 %.1e, in log R1 %.1e; the counts agree: %s" % (max(abs(x-y) for N in m for x, y in zip(d[N]["logR2_q"], m[N]["R2_small"])), max(abs(x-y) for N in m for x, y in zip(d[N]["logR1_q"], m[N]["R1_small"])), all(d[N]["n"] == m[N]["n"] for N in m)))
