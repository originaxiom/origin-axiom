"""WHAT_SOMEBODY_NEEDS_FOR_THE_CORNER.md, point 6 in its other reading: the cost of what gives mass is d d* + d* d of a one-form and not - D D - 2.  With the force along the history that is one term more, - f_a F_ab h_b beside 2 A_a D_a f_b h_b.  What it adds to "from a leg to K" in the corners of d and e, by the whole time T; the waves and the sums are those of round_the_two_tables/by_time.py.
python3 other_reading.py RUN chi nq nr top T,T,... out.json"""
import sys, json, time
import numpy as np
import where_the_sign_is_heard as W, fields as F, going_round as R
from going_round import SEG, TS, TW, VEC, DST, EVEN, ODD, with_L, with_R
from by_time import Three
run, chi, nq, nr, top = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); Ts = np.array([float(x) for x in sys.argv[6].split(",")]); t0 = time.time(); D = W.history(run); X, w, _ = F.nodes(D, nq, nr); P = R.Class(D, run, "00", X, w, 31, top, nq, nr); M = R.Class(D, run, chi, X, w, 31, top, nq, nr); rt = D["vol"] ** .5; cls = {"+": P, "-": M}
step = np.einsum("pa,ma->pm", M.step, VEC); dH = np.einsum("pa,ami->pmi", M.step, DST[1]) + np.einsum("pa,ami->pmi", M.step2, DST[2]); vec = lambda a: np.einsum("pia,ma->pim", a, VEC)
def curls(c):
    """the curl of the force's one-forms and of K's: nothing for a gradient, v times the other part for one without divergence.  The sign goes with that of the step's change and is found by the identity below (identity_test.py: 2.000 and 1.000)"""
    v, E, O = c.n[1]; na, nh = c.a[1].shape[1], c.h[1].shape[1]; k = len(v); A, H_ = np.zeros((len(w), na, 3)), np.zeros((len(w), nh, 3)); A[:, na - k:] = v[None, :, None] * vec(E[1]); g = nh - k - (0 if c.plain else 1); H_[:, g:g + k] = v[None, :, None] * vec(O[1]); return A, H_, na - k, g, k
def yuk(j1, j2, field, h):
    res = {}
    for s2, g in field.items():
        for s in SEG[j1]: res[s] = res.get(s, 0) + np.einsum("aib,pi,pb->pa", TW[j1, j2, s, s2], h, g, optimize=True)
    return res
out = dict(run=run, chi=chi, T=Ts.tolist()); tot = {}
for kind in "de":
    cphi, cpsi = ("+", "-") if kind == "d" else ("-", "+"); Lb, La = cls[cphi].light(), cls[cpsi].light(); H = step; tree = np.array([[(w[:, None] * b[2].conj() * yuk(b[0], a[0], {a[1]: a[2]}, H)[b[1]]).sum() for a in La] for b in Lb]); pairs = [(0, 1), (0, 2)] if kind == "d" else [(1, 0), (2, 0)]; pn = np.linalg.norm(tree[1:, 0] if kind == "d" else tree[0, 1:])
    for ev in ("even", "odd"):
        bos = P if ev == "even" else M; hh = M if ev == "even" else P; iphi, ipsi = (cls[cphi], cls[cpsi]) if ev == "even" else (cls[cpsi], cls[cphi]); Ma, a_ = bos.a; mu, h_ = hh.h; B, _, na0, _, ka = curls(bos); _, CH, _, nh0, kh = curls(hh)
        J = lambda Xk: rt * np.tensordot(h_.transpose(1, 0, 2), Xk * w[:, None, None], ((1, 2), (0, 2)))                      # sum over places of h_j . X_k
        old = J(np.einsum("pmi,pkm->pki", dH, a_, optimize=True)); new = J(.5 * np.cross(H[:, None], B))                      # - f_a F_ab h_b / 2 = - B . (f x h) / 2 = h . (f x B) / 2 ... sign by the identity below
        # the identity: for h and A without divergence   - curl h . (A x f) = 2 h . (A . D) f - B . (f x h)
        left = -rt * np.tensordot(CH.transpose(1, 0, 2), np.cross(a_, H[:, None]) * w[:, None, None], ((1, 2), (0, 2)))[nh0:nh0 + kh, na0:]; r = [np.abs(left - (2 * old + s * 2 * new)[nh0:nh0 + kh, na0:]).max() / np.abs(left).max() for s in (1, -1)]; sgn = 1 if r[0] < r[1] else -1; new = sgn * new
        if kind == "d": print("%s: the identity is off by %.1e of the largest with the sign %+d, by %.1e with the other; new vertex over the old one, by size %.2f" % (ev, min(r), sgn, max(r), np.linalg.norm(new) / np.linalg.norm(old)), flush=True)
        for nm, Ojk in (("old", old), ("new", new)):
            res = np.zeros((len(Ts), 2, 2), complex)
            for x, (ib, ia) in enumerate(pairs):
                (jb, sb, gb), (ja, sa, ga) = Lb[ib], La[ia]; Sa = rt * with_R(ipsi.matter[ja], {s1: np.einsum("amb,pkm,pb->pak", TS[ja, s1, sa], a_, ga, optimize=True) for s1 in SEG[ja]}, w); Sb = rt * with_R(iphi.matter[jb], {s1: np.einsum("amb,pkm,pb->pak", TS[jb, s1, sb], a_, gb, optimize=True) for s1 in SEG[jb]}, w)
                G1 = with_L(ipsi.matter[ja], {s: np.einsum("aib,pji,pb->paj", TW[ja, jb, s, sb], h_, gb, optimize=True) for s in SEG[ja]}, w); G2 = with_L(iphi.matter[jb], {s: np.einsum("aib,pji,pb->paj", TW[jb, ja, s, sa], h_, ga, optimize=True) for s in SEG[jb]}, w); ms, mp = ipsi.matter[ja]["m"], iphi.matter[jb]["m"]; h1, h2 = Three(G1.conj().T, ms ** 2, mu ** 2), Three(G2.conj().T, mp ** 2, mu ** 2)
                for it, T in enumerate(Ts): res[it, x] = -2j * T * h1(Ojk.conj(), ms[:, None] * Sa, Ma ** 2, T), -2j * T * np.conj(h2(Ojk, mp[:, None] * Sb, Ma ** 2, T))
            col = EVEN[kind] if ev == "even" else ODD[kind]; tot[kind, nm, ev] = (col["h10"] * res[:, :, 0] + col["h5"] * res[:, :, 1]) / pn; tot[kind, nm, ev, "x"] = res / pn
    print("%s done (%.0f s)" % (kind, time.time() - t0), flush=True)
json.dump(dict(out, sums={"%s %s %s" % k: [[[z.real, z.imag] for z in row] for row in v] for k, v in tot.items() if len(k) == 3}, pieces={"%s %s %s" % k[:3]: [[[[z.real, z.imag] for z in c] for c in row] for row in v] for k, v in tot.items() if len(k) == 4}), open(sys.argv[7], "w"))
