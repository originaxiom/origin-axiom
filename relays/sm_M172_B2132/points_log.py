"""M172: is a logarithm from the two points hidden in what moves R?  Fits from T = 0.105 on with a free constant, for two ends of the list of waves.  python3 points_log.py light_block.json LONE.pkl OTHER.pkl LONE_66.pkl OTHER_66.pkl"""
import sys, json, pickle
import numpy as np
fz, *fs = sys.argv[1:6]; sys.argv = ["x"]
import corner as C, final as Fi
run, chi = "LFLFLFFF", "01"; _, l0, l1, _ = C.CASES[run, chi]; Zb = json.load(open(fz))["%s %s" % (run, chi)]; real = lambda v: (lambda u: u.real / np.linalg.norm(u.real))(v / (lambda t: t / abs(t))(v[np.abs(v).argmax()])); a_, b_ = (np.array([real(np.array([complex(*x) for x in Zb[k]]).reshape(2, 2)[:, i]) for i in (0, 1)]) for k in ("VA", "VB")); out = {}
for top in ("7.4", "6.9"):
    z = Fi.load("T_%s/time_%s_48_%s_d.pkl" % (run, chi, top), "T_%s/time_%s_48_%s_e.pkl" % (run, chi, top)); td, md, hd = Fi.split(z, "d"); C0 = a_ @ td[1:, 1:].T.imag @ b_.T; one = lambda q, i: np.einsum("a,tab,b->t", a_[i], q[:, 1:, 1:].transpose(0, 2, 1).imag, b_[i]) / C0[i, i]; out["X", top] = (np.array(z["Ts"]), one(md, 0) - one(md, 1), one(hd, 0) - one(hd, 1))
def letter(lone, other, terms):
    q = [pickle.load(open(f, "rb")) for f in (other, lone)]; no = yes = 0
    for nm, m, p in terms:
        for k, c in (("Z", .5), ("L", 1.), ("V", 1.)): x, y = (np.real(q[0]["X"][nm, ch][k]) - np.real(q[1]["X"][nm, ch][k]) for ch in "+-"); no = no - c * (m + p) * (x + y) / 2; yes = yes - c * (p - m) * (x - y) / 2
    return q[0]["T"], no, yes
for nm, terms in (("U", [("A", 1, 2)]), ("N'", [("B", 0, 1)])): out[nm, "7.4"] = letter(fs[0], fs[1], terms); out[nm, "6.6"] = letter(fs[2], fs[3], terms)
for (nm, top), (T, no, yes) in out.items():
    s = (T >= .104) & (T <= .53); e = lambda l, n: T[s, None] ** (np.arange(n) - 1.5) * np.exp(-l * l / 4 / T[s])[:, None]; res = []
    for n in (2, 3): c, r, _, _ = np.linalg.lstsq(np.hstack([e(l0, n), np.ones((s.sum(), 1))]), no[s], rcond=None); c1 = np.linalg.lstsq(e(l1, n), yes[s], rcond=None)[0]; res.append((c[-1], np.abs(np.hstack([e(l0, n), np.ones((s.sum(), 1))]) @ c - no[s]).max()))
    print("%-3s waves to %s: at T = %s: %s | constant that is left at short times, with 2 and 3 terms: %s" % (nm, top, " ".join("%.3f" % x for x in T[T < .3]), " ".join("%+.2f" % x for x in (no + yes)[T < .3]), "; ".join("%+.2f (fits to %.2f)" % x for x in res)))
