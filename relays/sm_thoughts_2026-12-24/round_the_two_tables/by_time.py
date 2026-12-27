"""ROUND_THE_TWO_TABLES.md: the same sums, sorted by the whole time T that the way round takes. Every piece is then a function R(T), and what goes round is the sum of R(T) dT / T.
The integrals over the parts of T are done exactly: E1(A, C) = int e^(-xA-(1-x)C), three lines = divided differences"""
import sys, time, pickle
import numpy as np
import where_the_sign_is_heard as W, one_alone as O, fields as F, going_round as R
from going_round import SEG, TS, TW, VEC, DST, EVEN, ODD, with_L, with_R, flat
def E1(A, C):
    d = np.abs(A - C); return np.exp(-np.minimum(A, C)) * np.where(d < 1e-8, 1 - d / 2, -np.expm1(-d) / np.where(d < 1e-8, 1, d))
def EX(A, C):
    """int_0^1 x exp(-(x A + (1 - x) C)) dx"""
    d = A - C; s = np.abs(d) < 1e-3; e = np.where(s, 1, d); big = np.where(np.abs(d) > 1, np.exp(-C) - np.exp(-A), np.exp(-C) * -np.expm1(-np.clip(d, -1, 1))) / e ** 2 - np.exp(-A) / e; return np.where(s, np.exp(-C) * (.5 - d / 3 + d * d / 8 - d ** 3 / 30), big)
class Three:
    """sum over i, j, k of  B*_jk M_ji A_ik  x  (integral over the triangle of exp(-T (x1 a_i + x2 b_j + x3 c_k)))"""
    def __init__(self, M, a, b):
        d = b[:, None] - a[None, :]; self.near = np.argwhere(np.abs(d) < 1e-7); self.C = M / np.where(np.abs(d) < 1e-7, np.inf, d); self.M, self.a, self.b = M, a, b
    def __call__(self, B, A, c, T):
        ea, eb = E1(T * self.a[:, None], T * c[None]), E1(T * self.b[:, None], T * c[None]); s = ((B.conj() * (self.C @ (ea * A))).sum() - ((B.conj() * eb) * (self.C @ A)).sum()) / T
        for j, i in self.near: s += (B[j].conj() * self.M[j, i] * A[i] * EX(T * self.a[i], T * c)).sum()
        return s
def sums(P, M, w, vol, step, step2, Ts, kinds=("d", "e")):
    rt = vol ** .5; H = np.einsum("pa,ma->pm", step, VEC); dH = np.einsum("pa,ami->pmi", step, DST[1]) + np.einsum("pa,ami->pmi", step2, DST[2]); cls = {"+": P, "-": M}; full = {}; out = {}
    def yuk(j1, j2, field, h):
        res = {}
        for s2, g in field.items():
            for s in SEG[j1]: res[s] = res.get(s, 0) + np.einsum("aib,pi,pb->pa", TW[j1, j2, s, s2], h, g, optimize=True)
        return res
    for c1, c2 in (("+", "-"), ("-", "+")):
        for j1 in (.5, 1.5):
            for j2 in (.5, 1.5):
                A, B = cls[c1].matter[j1], cls[c2].matter[j2]; ee = np.zeros((len(A["m"]), len(B["m"])), complex); oo = np.zeros((A["U"].shape[0], B["U"].shape[0]), complex)
                for s1 in SEG[j1]:
                    for s2 in SEG[j2]:
                        T4 = np.einsum("aib,pi->pab", TW[j1, j2, s1, s2], H).astype(np.complex64)
                        for X1, X2, I1, I2, Z in ((A["L"][s1], B["L"][s2], A["Li"][s1], B["Li"][s2], ee), (A["O"][s1], B["O"][s2], A["Oi"][s1], B["Oi"][s2], oo)):
                            if X1.shape[1] and X2.shape[1]: Z[np.ix_(I1, I2)] += flat(X1 * w[:, None, None].astype(np.float32)) @ flat(np.matmul(X2, T4.transpose(0, 2, 1))).T
                full[c1, c2, j1, j2] = (ee, A["U"].conj().T @ oo @ B["U"])
    for kind in kinds:
        cphi, cpsi = ("+", "-") if kind == "d" else ("-", "+"); Lb, La = cls[cphi].light(), cls[cpsi].light(); tree = np.array([[(w[:, None] * b[2].conj() * yuk(b[0], a[0], {a[1]: a[2]}, H)[b[1]]).sum() for a in La] for b in Lb])
        names = ("ka4", "kas", "kb4", "kbs", "mm4", "mms", "hs", "hp", "mixs4", "mixss", "mixp4", "mixps"); piece = {(e_, k_): np.zeros((len(Ts), 3, 3), complex) for e_ in ("even", "odd") for k_ in names}
        for ev in ("even", "odd"):
            bos = P if ev == "even" else M; iphi, ipsi = (cls[cphi], cls[cpsi]) if ev == "even" else (cls[cpsi], cls[cphi]); hh = M if ev == "even" else P; nphi, npsi = (cphi, cpsi) if ev == "even" else (cpsi, cphi); Mf, f = bos.f; Ma, a_ = bos.a; mu, h_ = hh.h
            Ojk = rt * np.tensordot(h_.transpose(1, 0, 2), np.einsum("pmi,pkm->pki", dH, a_, optimize=True) * w[:, None, None], ((1, 2), (0, 2))); FL, SR = {}, {}
            for side, L_, I_ in (("a", La, ipsi), ("b", Lb, iphi)):
                for x, (j, s, g) in enumerate(L_): FL[side, x] = rt * with_L(I_.matter[j], {s: np.einsum("pa,pk->pak", g, f)}, w); SR[side, x] = rt * with_R(I_.matter[j], {s1: np.einsum("amb,pkm,pb->pak", TS[j, s1, s], a_, g, optimize=True) for s1 in SEG[j]}, w)
            def answer(Ext, amp):
                m = Ext["m"]; c = np.where(m > 0, amp / np.where(m > 0, m, 1), 0); o = Ext["U"] @ c; return {s: np.tensordot(Ext["O"][s].transpose(0, 2, 1), o[Ext["Oi"][s]], 1) if Ext["O"][s].shape[1] else np.zeros((len(w), 2 * s + 1), complex) for s in Ext["O"]}
            def seen(e, j, I_): X = {s: np.einsum("pa,pk->pak", v, f) for s, v in e.items()}; Y = {s: sum(np.einsum("amb,pkm,pb->pak", TS[j, s, s2], a_, v, optimize=True) for s2, v in e.items()) for s in SEG[j]}; return rt * with_R(I_.matter[j], X, w), rt * with_L(I_.matter[j], Y, w)
            Wa = {ib: {ja: with_L(cls[cpsi].matter[ja], yuk(ja, jb, {sb: gb}, H), w) for ja in (.5, 1.5)} for ib, (jb, sb, gb) in enumerate(Lb)}; Wb = {ia: {jb: with_L(cls[cphi].matter[jb], yuk(jb, ja, {sa: ga}, H), w) for jb in (.5, 1.5)} for ia, (ja, sa, ga) in enumerate(La)}      # W is its own opposite: <L_i | W | L_b> = <L_b | W | L_i>*
            sE = {(ib, ja): seen(answer(cls[cpsi].matter[ja], Wa[ib][ja]), ja, ipsi) for ib in range(3) for ja in (.5, 1.5)}; sP = {(ia, jb): seen(answer(cls[cphi].matter[jb], Wb[ia][jb]), jb, iphi) for ia in range(3) for jb in (.5, 1.5)}
            G1 = {(ib, ja): with_L(ipsi.matter[ja], {s: np.einsum("aib,pji,pb->paj", TW[ja, jb, s, sb], h_, gb, optimize=True) for s in SEG[ja]}, w) for ib, (jb, sb, gb) in enumerate(Lb) for ja in (.5, 1.5)}; G2 = {(ia, jb): with_L(iphi.matter[jb], {s: np.einsum("aib,pji,pb->paj", TW[jb, ja, s, sa], h_, ga, optimize=True) for s in SEG[jb]}, w) for ia, (ja, sa, ga) in enumerate(La) for jb in (.5, 1.5)}
            tri = {(jb, ja): tuple(Three(full[nphi, npsi, jb, ja][q], ipsi.matter[ja]["m"] ** 2, iphi.matter[jb]["m"] ** 2) for q in (0, 1)) for jb in (.5, 1.5) for ja in (.5, 1.5)}
            for ib, (jb, sb, gb) in enumerate(Lb):
                for ia, (ja, sa, ga) in enumerate(La):
                    mp, ms = iphi.matter[jb]["m"], ipsi.matter[ja]["m"]; ee, oo = tri[jb, ja]; Fa, Sa, Fb, Sb = FL["a", ia], SR["a", ia], FL["b", ib], SR["b", ib]; (eR, eL), (pR, pL) = sE[ib, ja], sP[ia, jb]; h1, h2 = Three(G1[ib, ja].conj().T, ms ** 2, mu ** 2), Three(G2[ia, jb].conj().T, mp ** 2, mu ** 2)
                    for it, T in enumerate(Ts):
                        q = lambda k_, v_: piece[ev, k_].__setitem__((it, ib, ia), v_); Es4, Ess, Ep4, Eps = E1(T * ms[:, None] ** 2, T * Mf ** 2), E1(T * ms[:, None] ** 2, T * Ma ** 2), E1(T * mp[:, None] ** 2, T * Mf ** 2), E1(T * mp[:, None] ** 2, T * Ma ** 2)
                        q("mm4", 4 * (2 * ee(Fb, Fa, Mf ** 2, T) + T * oo(mp[:, None] * Fb, ms[:, None] * Fa, Mf ** 2, T))); q("mms", 2 * oo(Sb, Sa, Ma ** 2, T) + T * ee(mp[:, None] * Sb, ms[:, None] * Sa, Ma ** 2, T))
                        q("mixs4", -4 * (eR.conj() * Es4 * ms[:, None] * Fa).sum()); q("mixss", (eL.conj() * Ess * ms[:, None] * Sa).sum()); q("mixp4", -4 * np.conj((pR.conj() * Ep4 * mp[:, None] * Fb).sum())); q("mixps", np.conj((pL.conj() * Eps * mp[:, None] * Sb).sum()))
                        # from a leg to what gives mass: sum_ijk Yb_ij m_i S_ik O_jk ; the triangle joins i (matter), j (letter), k (force)
                        q("hs", -2j * T * h1(Ojk.conj(), ms[:, None] * Sa, Ma ** 2, T)); q("hp", -2j * T * np.conj(h2(Ojk, mp[:, None] * Sb, Ma ** 2, T)))
            for sd, L_, I_ in (("b", Lb, iphi), ("a", La, ipsi)):
                for x, (j, s, _) in enumerate(L_):
                    for y, (j2, s2, _) in enumerate(L_):
                        if j != j2: continue
                        m = I_.matter[j]["m"][:, None] ** 2
                        for it, T in enumerate(Ts): piece[ev, "k%s4" % sd][it, x, y] = 2 * (FL[sd, x].conj() * EX(T * Mf ** 2, T * m) * FL[sd, y]).sum(); piece[ev, "k%ss" % sd][it, x, y] = (SR[sd, x].conj() * EX(T * Ma ** 2, T * m) * SR[sd, y]).sum()
        out[kind] = (tree, piece)
    return out
def total(kind, tree, piece, light=True):
    """what the table gets at each time, over a strength over 4 pi. light: with the one wave of the force that weighs nothing"""
    tot = 0
    for ev, col in (("even", EVEN[kind]), ("odd", ODD[kind])):
        q = lambda k: piece[ev, k]; K5, K10 = col["C5"] * (q("kb4") + q("kbs")), col["C10"] * (q("ka4") + q("kas")); one = np.eye(3)[None] if light and ev == "even" else 0
        tot = tot + col["mm"] * (q("mm4") + q("mms") + (4 * tree if light and ev == "even" else 0)) + col["h10"] * q("hs") + col["h5"] * q("hp") + col["C10"] * (q("mixs4") + q("mixss")) + col["C5"] * (q("mixp4") + q("mixps")) - .5 * ((K5 + col["C5"] * one) @ tree + tree @ (K10 + col["C10"] * one))
    return tot
