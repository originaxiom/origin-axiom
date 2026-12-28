"""THE_THIRD.md: the term with two differences and the label alike (sm3, M93), K(letter) times the curving's number of the one side less that of the other, 3/2 with 3/2; the force goes once round the history with it.  What comes to the block of the bendings, in d and in e, sorted by the whole time T.  The sums, weights and waves of round_the_two_tables/by_time.py; only the law's piece is another: TW(3/2, 3/2; s, s') times (c_s - c_s'), c_2 = - 3, c_1 = 1, the side of the five-bar's opposite first.
python3 the_third.py RUN chi nq nr top T,T,... out.pkl [law]
With "law" as the last word the factor is 1: that is the law's own number y(3/2, 3/2), and has to give what by_time.py gives."""
import sys, time, pickle
import numpy as np
import where_the_sign_is_heard as W, fields as F, going_round as R
from going_round import SEG, TS, TW, VEC, DST, EVEN, ODD, with_L, with_R, flat
from by_time import E1, Three
c_ = {1: 1., 2: -3.}; J = 1.5; S = list(SEG[J]); fac = (lambda a, b: 1.) if sys.argv[8:] == ["law"] else (lambda a, b: c_[a] - c_[b]); up = {(a, b): TW[J, J, a, b] * fac(a, b) for a in S for b in S}       # row: the five-bar's opposite (phi), column: the ten (psi)
dn = {(b, a): TW[J, J, b, a] * fac(a, b) for a in S for b in S}                                                      # the same term read from psi's side
def app(tw, field, h):
    res = {}
    for s2, g in field.items():
        for s in S: res[s] = res.get(s, 0) + np.einsum("aib,pi,pb->pa", tw[s, s2], h, g, optimize=True)
    return res
def many(tw, field, h_):
    res = {}
    for s2, g in field.items():
        for s in S: res[s] = res.get(s, 0) + np.einsum("aib,pji,pb->paj", tw[s, s2], h_, g, optimize=True)
    return res
run, chi, nq, nr, top = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); Ts = np.array([float(x) for x in sys.argv[6].split(",")]); t0 = time.time(); D = W.history(run); X, w, _ = F.nodes(D, nq, nr); P = R.Class(D, run, "00", X, w, 31, top, nq, nr); M = R.Class(D, run, chi, X, w, 31, top, nq, nr); cls = {"+": P, "-": M}; vol = D["vol"]; rt = vol ** .5; step, step2 = M.step, M.step2; H = np.einsum("pa,ma->pm", step, VEC); dH = np.einsum("pa,ami->pmi", step, DST[1]) + np.einsum("pa,ami->pmi", step2, DST[2]); full = {}
print("%s %s places %d (%.0f s)" % (run, chi, len(w), time.time() - t0), flush=True)
for c1, c2 in (("+", "-"), ("-", "+")):
    A, B = cls[c1].matter[J], cls[c2].matter[J]; ee = np.zeros((len(A["m"]), len(B["m"])), complex); oo = np.zeros((A["U"].shape[0], B["U"].shape[0]), complex)
    for s1 in S:
        for s2 in S:
            if fac(s1, s2) == 0: continue
            T4 = np.einsum("aib,pi->pab", up[s1, s2], H).astype(np.complex64)
            for X1, X2, I1, I2, Z in ((A["L"][s1], B["L"][s2], A["Li"][s1], B["Li"][s2], ee), (A["O"][s1], B["O"][s2], A["Oi"][s1], B["Oi"][s2], oo)):
                if X1.shape[1] and X2.shape[1]: Z[np.ix_(I1, I2)] += flat(X1 * w[:, None, None].astype(np.float32)) @ flat(np.matmul(X2, T4.transpose(0, 2, 1))).T
    full[c1, c2] = (ee, A["U"].conj().T @ oo @ B["U"])
def answer(Ext, amp):
    m = Ext["m"]; c = np.where(m > 0, amp / np.where(m > 0, m, 1), 0); o = Ext["U"] @ c; return {s: np.tensordot(Ext["O"][s].transpose(0, 2, 1), o[Ext["Oi"][s]], 1) for s in Ext["O"]}
out = {}
for kind in "de":
    cphi, cpsi = ("+", "-") if kind == "d" else ("-", "+"); Lb, La = ([(J, 2, cls[c].bend[:, i]) for i in (0, 1)] for c in (cphi, cpsi)); names = ("mm4", "mms", "hs", "hp", "mixs4", "mixss", "mixp4", "mixps"); piece = {(ev, k): np.zeros((len(Ts), 2, 2), complex) for ev in ("even", "odd") for k in names}; tree = np.array([[(w[:, None] * b[2].conj() * app(up, {a[1]: a[2]}, H)[b[1]]).sum() for a in La] for b in Lb])
    for ev in ("even", "odd"):
        bos = P if ev == "even" else M; iphi, ipsi = (cls[cphi], cls[cpsi]) if ev == "even" else (cls[cpsi], cls[cphi]); hh = M if ev == "even" else P; nphi, npsi = (cphi, cpsi) if ev == "even" else (cpsi, cphi); Mf, f = bos.f; Ma, a_ = bos.a; mu, h_ = hh.h; Ojk = rt * np.tensordot(h_.transpose(1, 0, 2), np.einsum("pmi,pkm->pki", dH, a_, optimize=True) * w[:, None, None], ((1, 2), (0, 2))); FL, SR = {}, {}
        for side, L_, I_ in (("a", La, ipsi), ("b", Lb, iphi)):
            for x, (j, s, g) in enumerate(L_): FL[side, x] = rt * with_L(I_.matter[J], {s: np.einsum("pa,pk->pak", g, f)}, w); SR[side, x] = rt * with_R(I_.matter[J], {s1: np.einsum("amb,pkm,pb->pak", TS[J, s1, s], a_, g, optimize=True) for s1 in S}, w)
        def seen(e, I_): X_ = {s: np.einsum("pa,pk->pak", v, f) for s, v in e.items()}; Y = {s: sum(np.einsum("amb,pkm,pb->pak", TS[J, s, s2], a_, v, optimize=True) for s2, v in e.items()) for s in S}; return rt * with_R(I_.matter[J], X_, w), rt * with_L(I_.matter[J], Y, w)
        sE = [seen(answer(cls[cpsi].matter[J], with_L(cls[cpsi].matter[J], app(dn, {b[1]: b[2]}, H), w)), ipsi) for b in Lb]; sP = [seen(answer(cls[cphi].matter[J], with_L(cls[cphi].matter[J], app(up, {a[1]: a[2]}, H), w)), iphi) for a in La]
        G1 = [with_L(ipsi.matter[J], many(dn, {b[1]: b[2]}, h_), w) for b in Lb]; G2 = [with_L(iphi.matter[J], many(up, {a[1]: a[2]}, h_), w) for a in La]; ms, mp = ipsi.matter[J]["m"], iphi.matter[J]["m"]; ee, oo = (Three(q, ms ** 2, mp ** 2) for q in full[nphi, npsi])
        for ib in (0, 1):
            for ia in (0, 1):
                Fa, Sa, Fb, Sb = FL["a", ia], SR["a", ia], FL["b", ib], SR["b", ib]; (eR, eL), (pR, pL) = sE[ib], sP[ia]; h1, h2 = Three(G1[ib].conj().T, ms ** 2, mu ** 2), Three(G2[ia].conj().T, mp ** 2, mu ** 2)
                for it, T in enumerate(Ts):
                    q = lambda k_, v_: piece[ev, k_].__setitem__((it, ib, ia), v_); Es4, Ess, Ep4, Eps = (E1(T * m[:, None] ** 2, T * M_ ** 2) for m, M_ in ((ms, Mf), (ms, Ma), (mp, Mf), (mp, Ma)))
                    q("mm4", 4 * (2 * ee(Fb, Fa, Mf ** 2, T) + T * oo(mp[:, None] * Fb, ms[:, None] * Fa, Mf ** 2, T))); q("mms", 2 * oo(Sb, Sa, Ma ** 2, T) + T * ee(mp[:, None] * Sb, ms[:, None] * Sa, Ma ** 2, T)); q("mixs4", -4 * (eR.conj() * Es4 * ms[:, None] * Fa).sum()); q("mixss", (eL.conj() * Ess * ms[:, None] * Sa).sum()); q("mixp4", -4 * np.conj((pR.conj() * Ep4 * mp[:, None] * Fb).sum())); q("mixps", np.conj((pL.conj() * Eps * mp[:, None] * Sb).sum()))
                    q("hs", -2j * T * h1(Ojk.conj(), ms[:, None] * Sa, Ma ** 2, T)); q("hp", -2j * T * np.conj(h2(Ojk, mp[:, None] * Sb, Ma ** 2, T)))
    out[kind] = (tree, piece); print("%s done (%.0f s); at one place between the light ones %.0e" % (kind, time.time() - t0, np.abs(tree).max()), flush=True)
pickle.dump(dict(run=run, chi=chi, T=Ts, out=out), open(sys.argv[7], "wb"))
