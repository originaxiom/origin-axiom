"""ROUND_THE_TWO_TABLES.md: what a wave of the force does to the d- and the e-table when it goes round, on one history, as sums over all its waves"""
import sys, time
import numpy as np
import where_the_sign_is_heard as W, fields as F, rep
SEG = {j: {s: F.value(j, s) for s in (int(j - .5), int(j + .5))} for j in (.5, 1.5)}                                  # real parts -> 1/2 x label
SIG = {j: np.array([np.kron(F.sig[i], np.eye(int(2 * j + 1))) for i in range(3)]) for j in (.5, 1.5)}
TS = {(j, a, b): np.einsum("xp,mxy,yq->pmq", SEG[j][a].conj(), SIG[j], SEG[j][b]) for j in (.5, 1.5) for a in SEG[j] for b in SEG[j]}      # <part p of spin a| sigma_m |part q of spin b>
LAB = {(j1, j2): F.label_table(j1, j2) for j1 in (.5, 1.5) for j2 in (.5, 1.5)}
TW = {(j1, j2, a, b): np.einsum("xp,ixy,yq->piq", SEG[j1][a].conj(), np.array([np.kron(np.eye(2), LAB[j1, j2][i]) for i in range(3)]), SEG[j2][b]) for j1 in (.5, 1.5) for j2 in (.5, 1.5) for a in SEG[j1] for b in SEG[j2]}
VEC = F.vector(); DST = F.change_of_step()
def ortho(f, w, gap, v):
    """waves whose tones lie close: made square to one another. f: list over groups done on the whole vector"""
    n = f.shape[1]; A = np.eye(n); i = 0
    while i < n:
        j = i + 1
        while j < n and v[j] - v[j - 1] < gap: j += 1
        g = f[:, i:j]; G = np.einsum("pia,pja,p->ij", g, g, w); e, u = np.linalg.eigh(G); A[i:j, i:j] = u @ np.diag(e ** -.5) @ u.T; i = j
    return A
class Class:
    """all waves of the letters that carry the sign, or of those that do not"""
    def __init__(self, D, run, chi, X, w, L, top, nq, nr):
        wv = F.Waves(D, L, X); self.w = w; self.vol = D["vol"]; ld = lambda k: np.load("T_%s/%s_%s.npz" % (run, k, chi)); self.plain = chi == "00"
        tag = "%s_%d%d" % (chi, nq, nr); fl = lambda k: np.load("F_%s/%s_%s.npz" % (run, k, tag))
        # numbers and what comes of them; parity p under the turn; the part with spin s has p (-1)^s
        self.n0 = {}
        for p, k in ((1, "p"), (-1, "m")): z = fl(k); q = z["v"] <= top; self.n0[p] = (z["v"][q], {s: z["f%d" % s][:, q] for s in (0, 1, 2)})
        self.n = {}
        for n in (1, 2): z = fl(str(n)); q = z["v"] <= top; self.n[n] = (z["v"][q], {s: z["E%d" % s][:, q] for s in range(n, 3)}, {s: z["O%d" % s][:, q] for s in range(n, 3)})
        st = ld("stand"); b = np.stack([wv(2, 0., 2, y)[:, 0] for y in st["bend"]], 1); e, u = np.linalg.eigh(np.einsum("pia,pja,p->ij", b, b, w)); self.bend = np.einsum("pia,ij->pja", b, u / e ** .5); self.step = None
        if not self.plain: y = st["step"][0]; q = wv(1, 0., 1, y)[:, 0]; nr = np.sqrt((q * q).sum(1) @ w); self.step = q / nr; self.step2 = wv(1, 0., 2, y)[:, 0] / nr
        # the force: numbers that the turn keeps; steps (as true steps the turn keeps them: their parts change sign with the place); the letter: the others
        v, f = self.n0[1]; self.f = (np.sqrt(v * v + 1), f[0][:, :, 0]); v1, E1, O1 = self.n[1]; vec = lambda a: np.einsum("pia,ma->pim", a, VEC).astype(np.float32); self.a = (np.concatenate([np.sqrt(v * v + 1), v1]), np.concatenate([vec(f[1]), vec(O1[1])], 1)); vm, fm = self.n0[-1]; h, mu = [vec(fm[1]), vec(E1[1])], [np.sqrt(vm * vm + 1), v1]
        if not self.plain: h.append(vec(self.step[:, None])); mu.append(np.zeros(1))
        self.h = (np.concatenate(mu), np.concatenate(h, 1)); self.matter = {j: self._matter(j) for j in (.5, 1.5)}
    def _matter(self, j):
        """states: even part (one hand) with one spin s each; the odd partner as a combination of odd parts"""
        S = SEG[j].keys(); Lf = {s: [] for s in S}; Li = {s: [] for s in S}; Of = {s: [] for s in S}; Oi = {s: [] for s in S}; m = []; U = []; nO = 0
        def add_even(s, f): Lf[s].append(f); Li[s] += list(range(len(m), len(m) + f.shape[1]))
        if self.plain and j == .5: add_even(0, np.full((len(self.w), 1, 1), self.vol ** -.5, np.float32)); m.append(0.)
        if not self.plain and j == .5: add_even(1, self.step[:, None].astype(np.float32)); m.append(0.)
        if j == 1.5: add_even(2, self.bend.astype(np.float32)); m += [0., 0.]
        if j == 1.5 and not self.plain:                                                                                # the closed step itself, on the larger label: one heavy pair of weight root 3
            add_even(1, self.step[:, None].astype(np.float32)); Of[2].append(self.step2[:, None].astype(np.float32)); Oi[2].append(nO); U.append((nO, len(m), F.motion(1, 0., 1.5, 2, 1) / 3 ** .5)); nO += 1; m.append(3 ** .5)
        for p in (1, -1):
            v, f = self.n0[p]; a = [s for s in S if p * (-1) ** s == 1][0]; b = [s for s in S if s != a][0]; add_even(a, f[a]); Of[b].append(f[b]); k = len(v); Oi[b] += list(range(nO, nO + k)); ms = np.sqrt(v * v + (j + .5) ** 2)
            for i in range(k): U.append((nO + i, len(m) + i, F.motion(0, v[i], j, b, a) / ms[i]))
            nO += k; m += list(ms)
        for n in (1, 2):
            v, E, O = self.n[n]; ss = [s for s in S if s >= n]
            if not ss: continue
            k = len(v); ms = np.sqrt(v * v - n * n + (j + .5) ** 2)
            for x, s in enumerate(ss):
                Lf[s].append(E[s]); Li[s] += list(range(len(m) + x * k, len(m) + (x + 1) * k)); Of[s].append(O[s]); Oi[s] += list(range(nO + x * k, nO + (x + 1) * k))
                for y, s2 in enumerate(ss):
                    for i in range(k): U.append((nO + y * k + i, len(m) + x * k + i, F.motion(n, v[i], j, s2, s) / ms[i]))
            nO += len(ss) * k; m += list(ms) * len(ss)
        Um = np.zeros((nO, len(m)), complex)
        for r, c, u in U: Um[r, c] = u
        cat = lambda d: {s: np.concatenate(d[s], 1) if d[s] else np.zeros((len(self.w), 0, 2 * s + 1), np.float32) for s in d}
        return dict(m=np.array(m), L=cat(Lf), Li={s: np.array(Li[s], int) for s in Li}, O=cat(Of), Oi={s: np.array(Oi[s], int) for s in Oi}, U=Um)
    def light(self): return ([(.5, 0, np.full((len(self.w), 1), self.vol ** -.5))] if self.plain else [(.5, 1, self.step)]) + [(1.5, 2, self.bend[:, i]) for i in range(2)]
def flat(a): return a.reshape(len(a), a.shape[1], -1).transpose(1, 0, 2).reshape(a.shape[1], -1)
def with_L(M, field, w):
    """<L_i | field>, field: {s: places x parts x more}"""
    out = None
    for s, g in field.items():
        if s not in M["L"] or not M["L"][s].shape[1]: continue
        x = np.tensordot(M["L"][s].transpose(1, 0, 2), g * w.reshape(-1, *[1] * (g.ndim - 1)), ((1, 2), (0, 1))); out = np.zeros((len(M["m"]),) + g.shape[2:], complex) if out is None else out; out[M["Li"][s]] += x
    return out
def with_R(M, field, w):
    """<R_i | field>"""
    x = np.zeros((M["U"].shape[0],) + next(iter(field.values())).shape[2:], complex)
    for s, g in field.items():
        if s in M["O"] and M["O"][s].shape[1]: x[M["Oi"][s]] += np.tensordot(M["O"][s].transpose(1, 0, 2), g * w.reshape(-1, *[1] * (g.ndim - 1)), ((1, 2), (0, 1)))
    return np.tensordot(M["U"].conj().T, x, 1)
EVEN = {"d": dict(C10=21 / 10, C5=7 / 5, mm=13 / 10, h10=-4 / 5, h5=1 / 10), "e": dict(C10=3 / 5, C5=9 / 10, mm=3 / 10, h10=-3 / 10, h5=3 / 5)}
ODD = {"d": dict(C10=3 / 2, C5=1., mm=1 / 2, h10=-1., h5=1 / 2), "e": dict(C10=3., C5=3 / 2, mm=3 / 2, h10=-3 / 2, h5=0.)}
# in each: what a leg has, less what goes from it to the two others, is nothing
for T_ in (EVEN, ODD):
    for k in "de": x = T_[k]; assert abs(x["C10"] - x["mm"] + x["h10"]) < 1e-12 and abs(x["C5"] - x["mm"] - x["h5"]) < 1e-12
def going_round(P, M, w, vol, step, step2, ts, zs, zw, kinds=("d", "e")):
    """P, M: the waves without and with the sign. Returns for each kind and each cut t the correction, over a strength over 4 pi, to the 3 x 3 table (rows: the leg of the five-bar's opposite, columns: the ten's)"""
    rt = vol ** .5; out = {}; H = np.einsum("pa,ma->pm", step, VEC); dH = np.einsum("pa,ami->pmi", step, DST[1]) + np.einsum("pa,ami->pmi", step2, DST[2])
    rw = w[:, None]
    def yuk(j1, s1, j2, field, h):                                                                                     # W(h) on a part of spin s2 and label j2, seen by label j1: parts of spin s
        res = {}
        for s2, g in field.items():
            for s in SEG[j1]: res[s] = res.get(s, 0) + np.einsum("aib,pi,pb...->pa...", TW[j1, j2, s, s2], h, g)
        return res
    def gam(j, field, a):                                                                                              # sigma . a
        res = {}
        for s2, g in field.items():
            for s in SEG[j]: res[s] = res.get(s, 0) + np.einsum("amb,pm,pb->pa", TS[j, s, s2], a, g)
        return res
    cls = {"+": P, "-": M}; full = {}
    for c1 in "+-":                                                                                                    # all of what gives mass between all waves of the one class and all of the other
        c2 = "-" if c1 == "+" else "+"
        for j1 in (.5, 1.5):
            for j2 in (.5, 1.5):
                A, B = cls[c1].matter[j1], cls[c2].matter[j2]; ee = np.zeros((len(A["m"]), len(B["m"])), complex); oo = np.zeros((A["U"].shape[0], B["U"].shape[0]), complex)
                for s1 in SEG[j1]:
                    for s2 in SEG[j2]:
                        T4 = np.einsum("aib,pi->pab", TW[j1, j2, s1, s2], H).astype(np.complex64)
                        for X1, X2, I1, I2, Z in ((A["L"][s1], B["L"][s2], A["Li"][s1], B["Li"][s2], ee), (A["O"][s1], B["O"][s2], A["Oi"][s1], B["Oi"][s2], oo)):
                            if X1.shape[1] and X2.shape[1]: Y = np.matmul(X2, T4.transpose(0, 2, 1)); Z[np.ix_(I1, I2)] += flat(X1 * w[:, None, None].astype(np.float32)) @ flat(Y).T
                full[c1, c2, j1, j2] = (ee, A["U"].conj().T @ oo @ B["U"])
    for kind in kinds:
        cphi, cpsi = ("+", "-") if kind == "d" else ("-", "+"); Lb, La = cls[cphi].light(), cls[cpsi].light(); tree = np.array([[sum((w[:, None] * b[2].conj() * yuk(b[0], b[1], a[0], {a[1]: a[2]}, H)[b[1]]).sum() for _ in (0,)) for a in La] for b in Lb]); corr = np.zeros((len(ts), 3, 3), complex); kin = np.zeros((2, len(ts), 3, 3)); piece = {(e_, k_): np.zeros((len(ts), 3, 3), complex) for e_ in ("even", "odd") for k_ in ("mm4", "mms", "hs", "hp", "mixs4", "mixss", "mixp4", "mixps", "kb4", "kbs", "ka4", "kas")}
        for ev, col in (("even", EVEN[kind]), ("odd", ODD[kind])):
            bos = P if ev == "even" else M; iphi, ipsi = (cls[cphi], cls[cpsi]) if ev == "even" else (cls[cpsi], cls[cphi]); hh = M if ev == "even" else P; nphi, npsi = (cphi, cpsi) if ev == "even" else (cpsi, cphi); Mf, f = bos.f; Ma, a_ = bos.a; mu, h_ = hh.h; Ojk = rt * np.einsum("pjm,pkm->jk", h_, np.einsum("pmi,pkm,p->pki", dH, a_, w, optimize=True), optimize=True) if False else rt * np.tensordot(h_.transpose(1, 0, 2), np.einsum("pmi,pkm->pki", dH, a_, optimize=True) * w[:, None, None], ((1, 2), (0, 2)))
            FL, SR = {}, {}
            for side, L_, I_ in (("a", La, ipsi), ("b", Lb, iphi)):
                for x, (j, s, g) in enumerate(L_):
                    MM = I_.matter[j]; FL[side, x] = rt * with_L(MM, {s: np.einsum("pa,pk->pak", g, f)}, w)
                    sg = {s1: np.einsum("amb,pkm,pb->pak", TS[j, s1, s], a_, g, optimize=True) for s1 in SEG[j]}; SR[side, x] = rt * with_R(MM, sg, w)
            # the waves that answer: sum over heavy ones of (odd partner)/m times what gives mass
            def answer(Ext, j, amp):                                                                                    # amp: for each state; returns odd field {s: places x parts}
                m = Ext["m"]; c = np.where(m > 0, amp / np.where(m > 0, m, 1), 0); o = Ext["U"] @ c; return {s: np.tensordot(Ext["O"][s].transpose(0, 2, 1), o[Ext["Oi"][s]], 1) if Ext["O"][s].shape[1] else np.zeros((len(w), 2 * s + 1), complex) for s in Ext["O"]}
            for ib, (jb, sb, gb) in enumerate(Lb):
                for ia, (ja, sa, ga) in enumerate(La):
                    Aphi, Apsi = iphi.matter[jb], ipsi.matter[ja]; mp, ms = Aphi["m"], Apsi["m"]; ee, oo = full[nphi, npsi, jb, ja]; Fa, Sa, Fb, Sb = FL["a", ia], SR["a", ia], FL["b", ib], SR["b", ib]
                    ExtPsi, ExtPhi = cls[cpsi].matter[ja], cls[cphi].matter[jb]; Wbr = with_L(ExtPsi, {s: v for s, v in yuk(ja, None, jb, {sb: gb}, H).items()}, w).conj(); Wja = with_L(ExtPhi, yuk(jb, None, ja, {sa: ga}, H), w)
                    eta = answer(ExtPsi, ja, Wbr.conj()); etap = answer(ExtPhi, jb, Wja)
                    # <eta| f |R_i>, <eta| sigma a |L_j>
                    def seen(e, j, I_): X = {s: np.einsum("pa,pk->pak", v, f) for s, v in e.items()}; Y = {s: sum(np.einsum("amb,pkm,pb->pak", TS[j, s, s2], a_, v, optimize=True) for s2, v in e.items()) for s in SEG[j]}; return rt * with_R(I_.matter[j], X, w), rt * with_L(I_.matter[j], Y, w)
                    eR, eL = seen(eta, ja, ipsi); pR, pL = seen(etap, jb, iphi)
                    # from the leg to what gives mass: <L_b| W(h_j) |L_i> for the ten's leg, <L_j'| W(h_j) |L_a> for the other
                    G1 = {s: np.einsum("aib,pji,pb->paj", TW[ja, jb, s, sb], h_, gb, optimize=True) for s in SEG[ja]}; Yb = with_L(Apsi, G1, w).conj(); G2 = {s: np.einsum("aib,pji,pb->paj", TW[jb, ja, s, sa], h_, ga, optimize=True) for s in SEG[jb]}; Ya = with_L(Aphi, G2, w)
                    for it, t in enumerate(ts):
                        tot = 0.
                        for z, zz in zip(zs, zw):
                            g = lambda m: np.exp(-t * (z + m * m)) / (z + m * m); gp, gs, gf, ga_, gh = g(mp), g(ms), g(Mf), g(Ma), g(mu)
                            mm = 4 * np.einsum("ik,k,ik->", Fb.conj(), gf, (gp[:, None] * (z * (ee @ (gs[:, None] * Fa)) + mp[:, None] * (oo @ ((ms * gs)[:, None] * Fa))))) + np.einsum("ik,k,ik->", Sb.conj(), ga_, gp[:, None] * (z * (oo @ (gs[:, None] * Sa)) + mp[:, None] * (ee @ ((ms * gs)[:, None] * Sa))))
                            mixs = -(4 * np.einsum("ik,k,i,ik->", eR.conj(), gf, ms * gs, Fa) - np.einsum("ik,k,i,ik->", eL.conj(), ga_, ms * gs, Sa)); mixp = -np.conj(4 * np.einsum("ik,k,i,ik->", pR.conj(), gf, mp * gp, Fb) - np.einsum("ik,k,i,ik->", pL.conj(), ga_, mp * gp, Sb))
                            hs = -2j * np.einsum("ij,i,ik,jk,j,k->", Yb, ms * gs, Sa, Ojk, gh, ga_, optimize=True); hp = -2j * np.einsum("ik,i,ij,jk,j,k->", Sb.conj(), mp * gp, Ya, Ojk, gh, ga_, optimize=True)
                            m4 = 4 * np.einsum("ik,k,ik->", Fb.conj(), gf, (gp[:, None] * (z * (ee @ (gs[:, None] * Fa)) + mp[:, None] * (oo @ ((ms * gs)[:, None] * Fa)))))
                            for k_, v_ in (("mm4", m4), ("mms", mm - m4), ("hs", hs), ("hp", hp), ("mixs4", -4 * np.einsum("ik,k,i,ik->", eR.conj(), gf, ms * gs, Fa)), ("mixss", np.einsum("ik,k,i,ik->", eL.conj(), ga_, ms * gs, Sa)), ("mixp4", -4 * np.conj(np.einsum("ik,k,i,ik->", pR.conj(), gf, mp * gp, Fb))), ("mixps", np.conj(np.einsum("ik,k,i,ik->", pL.conj(), ga_, mp * gp, Sb)))): piece[ev, k_][it, ib, ia] += zz * z * v_
                            tot += zz * z * (col["mm"] * mm + col["h10"] * hs + col["h5"] * hp + col["C10"] * mixs + col["C5"] * mixp)
                        corr[it, ib, ia] += tot
            for sd, L_, I_, C_, FF, SS in ((0, Lb, iphi, col["C5"], "b", "b"), (1, La, ipsi, col["C10"], "a", "a")):
                for x, (j, s, _) in enumerate(L_):
                    for y, (j2, s2, _) in enumerate(L_):
                        if j != j2: continue
                        m = I_.matter[j]["m"]
                        for it, t in enumerate(ts):
                            for z, zz in zip(zs, zw): G = np.exp(-t * (z + m * m)) / (z + m * m); Gd = G * (1 - .5 * z * (t + 1 / (z + m * m))); g = lambda M_: np.exp(-t * (z + M_ * M_)) / (z + M_ * M_); q4 = 2 * np.einsum("ik,i,k,ik->", FL[FF, x].conj(), Gd, g(Mf), FL[FF, y]); qs = np.einsum("ik,i,k,ik->", SR[SS, x].conj(), Gd, g(Ma), SR[SS, y]); piece[ev, "kb4" if sd == 0 else "ka4"][it, x, y] += zz * z * q4; piece[ev, "kbs" if sd == 0 else "kas"][it, x, y] += zz * z * qs; kin[sd, it, x, y] += zz * z * C_ * (2 * np.einsum("ik,i,k,ik->", FL[FF, x].conj(), Gd, g(Mf), FL[FF, y]) + np.einsum("ik,i,k,ik->", SR[SS, x].conj(), Gd, g(Ma), SR[SS, y])).real
        for it in range(len(ts)): corr[it] -= .5 * (kin[0, it] @ tree + tree @ kin[1, it])
        out[kind] = (tree, corr, kin, piece)
    return out
