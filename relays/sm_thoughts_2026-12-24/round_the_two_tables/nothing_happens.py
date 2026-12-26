"""a wave of the force that is only a change of description, alpha = grad(lambda): then every heavy sum of the program has a closed form, found by summing over places alone. Each line: the heavy sum | the sum over places"""
import sys, numpy as np
import where_the_sign_is_heard as W, fields as F, going_round as R
from going_round import SEG, TS, TW, VEC, DST, with_L, with_R
run, chi, nq, nr, top, ks = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), [int(x) for x in sys.argv[6].split(",")]
D = W.history(run); X, w, _ = F.nodes(D, nq, nr); P = R.Class(D, run, "00", X, w, 31, top, nq, nr); M = R.Class(D, run, chi, X, w, 31, top, nq, nr); cls = {"+": P, "-": M}; rt = D["vol"] ** .5
step, step2 = M.step, M.step2; H = np.einsum("pa,ma->pm", step, VEC); dH = np.einsum("pa,ami->pmi", step, DST[1]) + np.einsum("pa,ami->pmi", step2, DST[2])
def add(*fs):
    out = {}
    for c, f in fs:
        for s, g in f.items(): out[s] = out.get(s, 0) + c * g
    return out
def yuk(j1, j2, field, h):
    out = {}
    for s2, g in field.items():
        for s in SEG[j1]: out[s] = out.get(s, 0) + np.einsum("aib,pi,pb->pa", TW[j1, j2, s, s2], h, g, optimize=True)
    return out
def sigma(j, field, a):
    out = {}
    for s2, g in field.items():
        for s in SEG[j]: out[s] = out.get(s, 0) + np.einsum("amb,pm,pb->pa", TS[j, s, s2], a, g, optimize=True)
    return out
times = lambda lam, f: {s: lam[:, None] * g for s, g in f.items()}
inner = lambda f, g: sum(((f[s].conj() * g[s]).sum(1) * w).sum() for s in f if s in g)
def light(C, j): return [{s: g} for (jj, s, g) in C.light() if jj == j]
def no_light(C, j, f):
    for l in light(C, j): f = add((1, f), (-inner(l, f), l))
    return f
only = lambda C, j, f: {(k): v for k, v in f.items()}
worst = {}; loud = "--all" in sys.argv
def say(name, a, b, scale):
    e = abs(a - b) / scale; worst[name] = max(worst.get(name, 0), e); loud and print("   %-44s %s | %s" % (name, np.round(a, 5), np.round(b, 5)))
for kind in "de":
    cphi, cpsi = ("+", "-") if kind == "d" else ("-", "+"); Lb, La = cls[cphi].light(), cls[cpsi].light()
    for ev in ("even", "odd"):
        bos = P if ev == "even" else M; iphi, ipsi = (cls[cphi], cls[cpsi]) if ev == "even" else (cls[cpsi], cls[cphi]); hh = M if ev == "even" else P; Mf, f = bos.f; Ma, a_ = bos.a; mu, h_ = hh.h
        for k in ks:
            lam = f[:, k] / Mf[k]; al = a_[:, k]; print(kind, ev, "wave of the force number", k, "weight %.3f" % Mf[k])
            # does the kept step come out as the gradient, with which sign? D(lambda L) = -i sigma.grad(lambda) L for a light L
            for ib, (jb, sb, gb) in enumerate(Lb):
                for ia, (ja, sa, ga) in enumerate(La):
                    if (ib, ia) not in ((0, 0), (1, 0), (1, 1), (2, 2), (0, 1)): continue
                    A, B = {sa: ga.astype(complex)}, {sb: gb.astype(complex)}; mA, mB = ipsi.matter[ja], iphi.matter[jb]; h = lambda m: np.where(m["m"] > 0, 1 / np.where(m["m"] > 0, m["m"], 1), 0)
                    SA, SB = with_R(mA, {s: g[:, :, None] for s, g in sigma(ja, A, al).items()}, w)[:, 0], with_R(mB, {s: g[:, :, None] for s, g in sigma(jb, B, al).items()}, w)[:, 0]
                    FA = with_L(mA, {s: g[:, :, None] for s, g in times(f[:, k], A).items()}, w)[:, 0]
                    say("sign and size of the gradient (leg a)", (np.abs(SA) ** 2 * (mA["m"] > 0)).sum(), (np.abs(mA["m"] * FA / Mf[k]) ** 2).sum(), 1); sgn = (SA.conj() * mA["m"] * FA).sum() / (np.abs(SA) ** 2).sum() / Mf[k]
                    hA, hB = no_light(ipsi, ja, times(lam, A)), no_light(iphi, jb, times(lam, B))                                   # heavy part of lambda L
                    # sgn: <R|sigma alpha|L> = conj... : m <L_i|lambda|L> = <R_i|D lambda|L> = -i <R_i|sigma grad lambda|L>, so sigma alpha = i sgn' D lambda
                    c = 1 / sgn                                                                                                     # sigma.alpha L = c D(lambda L), c = i times a sign
                    say("the leg's own norm", (np.abs(SA * h(mA)) ** 2).sum(), inner(hA, hA), 1)
                    ee = np.zeros((len(mB["m"]), len(mA["m"])), complex)
                    for s1 in SEG[jb]:
                        for s2 in SEG[ja]:
                            if mB["L"][s1].shape[1] and mA["L"][s2].shape[1]: Y = np.matmul(mA["L"][s2], np.einsum("aib,pi->pba", TW[jb, ja, s1, s2], H)); ee[np.ix_(mB["Li"][s1], mA["Li"][s2])] += R.flat(mB["L"][s1] * w[:, None, None]) @ R.flat(Y).T
                    say("between the legs", ((SB * h(mB)).conj() @ ee @ (SA * h(mA))), inner(hB, yuk(jb, ja, hA, H)), 1)
                    # a light wave that borrows from a heavy one
                    ext = cls[cpsi].matter[ja]; amp = with_L(ext, {s: g[:, :, None] for s, g in yuk(ja, jb, B, H).items()}, w)[:, 0]; o = ext["U"] @ np.where(ext["m"] > 0, amp * h(ext), 0); eta = {s: ext["O"][s].transpose(0, 2, 1) @ o[ext["Oi"][s]] for s in ext["O"] if ext["O"][s].shape[1]}
                    eL = with_L(mA, {s: g[:, :, None] for s, g in sigma(ja, eta, al).items()}, w)[:, 0]; heavy = (eL.conj() * h(mA) * SA).sum(); lam2 = add((-.5, times(lam ** 2, A)), (1, times(lam, add((1, times(lam, A)), (-1, hA))))); lam2 = no_light(cls[cpsi], ja, lam2); say("borrowing, by a kept step", heavy, inner(yuk(ja, jb, B, H), lam2), 1)
                    eR = with_R(mA, {s: g[:, :, None] for s, g in times(f[:, k], eta).items()}, w)[:, 0]; say("borrowing, by a number", (eR.conj() * mA["m"] * FA).sum(), inner(times(f[:, k], eta), sigma(ja, A, al)) * Mf[k] * (SA.conj() * mA["m"] * FA).sum() / (np.abs(SA) ** 2).sum() / Mf[k], 1)
                    # from the leg to what gives mass: response of the letter: 2 alpha.grad w + (div alpha) w, over the letter's weight
                    # what gives mass: turned with the rest it is lambda w, and (weight of the letter's wave squared less that of the force) <h_j|lambda w> = -2 int h_j.(alpha.grad) w
                    sg = (1j * sgn).real; Oj = np.einsum("pjm,pkm->jk", h_, np.einsum("pmi,pm->pi", dH, al)[:, None, :] * w[:, None, None])[:, 0]; lw = np.einsum("pjm,pm->j", h_, (lam * w)[:, None] * H); q = -2 * sg * Oj; r = (mu ** 2 - Mf[k] ** 2) * lw
                    if ib == 0 and ia == 0: say("what gives mass, all its waves up to 5", 1. - (np.abs(q - r)[mu < 5] ** 2).sum() ** .5 / (np.abs(r)[mu < 5] ** 2).sum() ** .5, 1., 1)
                    Yb = with_L(mA, {s: np.einsum("aib,pji,pb->paj", TW[ja, jb, s, sb], h_, gb, optimize=True) for s in SEG[ja]}, w).conj(); Ya = with_L(mB, {s: np.einsum("aib,pji,pb->paj", TW[jb, ja, s, sa], h_, ga, optimize=True) for s in SEG[jb]}, w); hw = np.einsum("pjm,j->pm", h_, lw)
                    say("from leg a to what gives mass", ((Yb * h(mA)[:, None] * SA[:, None]).sum(0) * lw).sum(), c * inner(yuk(ja, jb, B, hw), hA), 1); say("from leg b to what gives mass", ((Ya * h(mB)[:, None] * SB.conj()[:, None]).sum(0) * lw).sum(), np.conj(c) * inner(hB, yuk(jb, ja, A, hw)), 1)
print("worst of all:", {k: "%.1e" % v for k, v in worst.items()})
