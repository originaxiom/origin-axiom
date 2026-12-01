#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0055: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one. Numerical where the card is exact
(eigenvalues matched to 1e-7, integers exact).
  S |G_k| and |Stab(3, 3, 3)| for k = 3, 4, 5; C in G_3; K_p = K_cusp^-3 (L^4 R^-4)^9 at k = 5 (in ker(G_5 -> G_4) and in
    H_5), K_p(3, 3, 6), its fixed points, H_5 = <C> x <K_p>; tau C tau = C^-1, tau K_p tau = K_p^-1.
  B the six bundles B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m}), m = 1, 2, on O_243 by coset words; W_6 on the C-sectors (q = 0
    halved): the common core and each sector's remainder against M_0, M_+, M_-.
  K B_{0, 1}'s K_27-invariant part, split by A_243: the three 72-dim blocks' sector dims, cores and remainders.
  A dual(A_243) on B_{0, 1}: the characters of rho(A_243), their <L, R>-orbits, the C-free and the C-fixed ones.
  D O_3125 -> O_625 and -> O_125: deck orders; for the six lines of Deck(O_3125 / O_625), the column-sum l^1 norm of
    5 (W_+ Pi_line)^16 on O_3125 / H_slope, Pi_line = I - J_fib5 / 5.
  H the Hensel sheets for p = 5, 7, 11: |S(F_p)| and |S_0(Z / p^3 Z)|; the p = 2 and p = 3 counts.
    python3 relays/claims/banking/q0055_own.py               the decisive run
    python3 relays/claims/banking/q0055_own.py --control     the failing control: psi_{j, m} taken with m = 0
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import functools
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
from collections import deque
import itertools
import numpy as np
import scipy.sparse as sps
from sympy.combinatorics import Permutation, PermutationGroup

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False
w = np.exp(2j * np.pi / 3)

def moves(n):
    return {"L": lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), "R": lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
            "Li": lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), "Ri": lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
            "C": lambda v: (v[1], v[2], v[0]), "Ci": lambda v: (v[2], v[0], v[1]), "tau": lambda v: (v[1], v[0], v[2])}
INV = {"L": "Li", "R": "Ri", "Li": "L", "Ri": "R", "C": "Ci", "Ci": "C"}
def orbit(n, start):
    F = moves(n); O = [start]; ix = {start: 0}; word = {start: []}; q = deque([start])
    while q:
        v = q.popleft()
        for nm in ("L", "R"):
            u = F[nm](v)
            if u not in ix:
                ix[u] = len(O); O.append(u); word[u] = word[v] + [nm]; q.append(u)
    return O, ix, word
def perm(F, O, ix, wd):
    out = []
    for v in O:
        for m in wd:
            v = F[m](v)
        out.append(ix[v])
    return out

# S
Kc = ["L", "R", "Li", "Ri"]                              # K_cusp = R^-1 L^-1 R L: L acts first
Kci = [INV[m] for m in reversed(Kc)]
KP = (["Ri"] * 4 + ["L"] * 4) * 9 + Kci * 3               # K_p = K_cusp^-3 o (L^4 o R^-4)^9: the right factor acts first
ords = {}
for k in (3, 4, 5):
    n = 3 ** k; O, ix, _ = orbit(n, (3, 3, 3)); F = moves(n)
    G = PermutationGroup([Permutation(perm(F, O, ix, ["L"])), Permutation(perm(F, O, ix, ["R"]))])
    ords[k] = (len(O), G.order(), G.stabilizer(0).order())
    if k == 3:
        c_in = G.contains(Permutation(perm(F, O, ix, ["C"])))
n = 243; O, ix, word = orbit(n, (3, 3, 3)); F = moves(n); N = len(O)
pC, pKp, pT = perm(F, O, ix, ["C"]), perm(F, O, ix, KP), [ix[F["tau"](v)] for v in O]
comp = lambda p, q_: [p[q_[i]] for i in range(len(q_))]
inv = lambda p: [i for i, _ in sorted(enumerate(p), key=lambda t: t[1])]
O81, ix81, _ = orbit(81, (3, 3, 3))
kp_red = all(tuple(t % 81 for t in O[pKp[i]]) == tuple(t % 81 for t in O[i]) for i in range(N))
kp_336 = O[pKp[ix[(3, 3, 6)]]]
kp_fix = sum(1 for i in range(N) if pKp[i] == i)
kp_ord = next(r for r in range(1, 10) if (lambda p: all(p[i] == i for i in range(N)))(
    functools.reduce(lambda a_, _: comp(pKp, a_), range(r), list(range(N)))))
tauC = comp(pT, comp(pC, pT)) == inv(pC)
tauK = comp(pT, comp(pKp, pT)) == inv(pKp)
Hel = {}
Ca = list(range(N))
for a in range(3):
    Kb = list(range(N))
    for b in range(3):
        Hel[(a, b)] = comp(Ca, Kb); Kb = comp(pKp, Kb)
    Ca = comp(pC, Ca)
H5_ok = len({tuple(p) for p in Hel.values()}) == 9 and all(Hel[k_][0] == 0 for k_ in Hel) and comp(pC, pKp) == comp(pKp, pC)
show("S (|O_{3^k}|, |G_k|, |Stab(3, 3, 3)|) for k = 3, 4, 5; C in G_3; K_p = K_cusp^-3 (L^4 R^-4)^9 on O_243: trivial mod 81, "
     "K_p(3, 3, 6), fixed points, order; <C, K_p> of order 9 fixing (3, 3, 3), abelian; tau C tau = C^-1; tau K_p tau = K_p^-1",
     (ords, bool(c_in), kp_red, kp_336, kp_fix, kp_ord, H5_ok, tauC, tauK),
     ords == {3: (72, 216, 3), 4: (648, 1944, 3), 5: (5832, 52488, 9)} and c_in and kp_red and kp_336 == (165, 84, 6) and
     kp_fix == 972 and kp_ord == 3 and H5_ok and tauC and tauK)

# B the induced bundles
keys = list(Hel)
Dp = []
while len({tuple(Hel[k_][d] for d in Dp) for k_ in keys}) < 9:
    Dp.append(max(range(N), key=lambda d: len({tuple(Hel[k_][dd] for dd in Dp + [d]) for k_ in keys})))
sigH = {tuple(Hel[k_][d] for d in Dp): k_ for k_ in keys}
def apply(wd, v):
    for m in wd:
        v = F[m](v)
    return v
def apply_inv(wd, v):
    for m in reversed(wd):
        v = F[INV[m]](v)
    return v
def htable(sw):
    out = []
    for x in O:
        sx = apply(sw, x)
        code = tuple(ix[apply_inv(word[sx], apply(sw, apply(word[x], O[d])))] for d in Dp)
        out.append((ix[sx], sigH[code]))
    return out
MOVES = {"L": ["L"], "R": ["R"], "Li": ["Li"], "Ri": ["Ri"], "X": ["R", "C"], "Xi": ["Ci", "Ri"], "C": ["C"]}
HT = {nm: htable(sw) for nm, sw in MOVES.items()}
def op_from(table, j, m):
    rows = [t[0] for t in table]; vals = [w ** ((j * t[1][0] + m * t[1][1]) % 3) for t in table]
    return sps.csr_matrix((vals, (rows, list(range(N)))), shape=(N, N))
def sector_basis(opC, support=None):
    Cc = opC.tocsc(); seen = np.zeros(N, bool); R_ = {0: [], 1: [], 2: []}
    sup = range(N) if support is None else support
    cnt = {0: 0, 1: 0, 2: 0}
    for x in sup:
        if seen[x]:
            continue
        y = int(Cc[:, x].nonzero()[0][0]); phx = Cc[y, x]
        if y == x:
            q = int(round(np.angle(phx) / (2 * np.pi / 3))) % 3
            R_[q].append([(x, 1.0)]); seen[x] = True; continue
        z = int(Cc[:, y].nonzero()[0][0]); phy = Cc[z, y]; seen[[x, y, z]] = True
        for q in range(3):
            c1 = phx * w ** (-q); c2 = c1 * phy * w ** (-q)
            R_[q].append([(x, 1 / np.sqrt(3)), (y, c1 / np.sqrt(3)), (z, c2 / np.sqrt(3))])
    out = {}
    for q in range(3):
        rr, cc, vv = [], [], []
        for col, ent in enumerate(R_[q]):
            for r_, v_ in ent:
                rr.append(r_); cc.append(col); vv.append(v_)
        out[q] = sps.csr_matrix((vv, (rr, cc)), shape=(N, len(R_[q])))
    return out
def sector_spectra(W, B):
    out = {}
    for q in range(3):
        Wq = (B[q].conj().T @ W @ B[q]).toarray()
        if q == 0:
            Wq = Wq / 2
        out[q] = np.sort(np.linalg.eigvalsh((Wq + Wq.conj().T) / 2))
    return out
def core_split(sp_):
    rem = {q: list(sp_[q]) for q in range(3)}; core = 0
    for v in list(sp_[0]):
        hits = []
        for q in (1, 2):
            if rem[q]:
                i = int(np.argmin(np.abs(np.array(rem[q]) - v)))
                if abs(rem[q][i] - v) < 1e-7:
                    hits.append((q, i))
        if len(hits) == 2:
            core += 1
            for q, i in hits:
                rem[q].pop(i)
            rem[0].pop(int(np.argmin(np.abs(np.array(rem[0]) - v))))
    return core, rem
ROOTS = {"M_0": sorted([0.0, -3 ** .5, 3 ** .5, -6 ** .5, -6 ** .5, 6 ** .5, 6 ** .5]), "M_+": sorted([0.0, 0.0, -6 ** .5, 6 ** .5]),
         "M_-": sorted([-3 ** .5, -3 ** .5, 3 ** .5, 3 ** .5])}
def name_of(vals):
    vals = sorted(vals)
    for nm, r_ in ROOTS.items():
        if len(r_) == len(vals) and max(abs(a - b) for a, b in zip(r_, vals)) < 1e-6:
            return nm
    return "other(%d)" % len(vals)
res = {}
for j in range(3):
    for m in (1, 2):
        mm = 0 if CONTROL else m
        ops = {nm: op_from(HT[nm], j, mm) for nm in MOVES}
        W6 = ops["L"] + ops["R"] + ops["Li"] + ops["Ri"] + ops["X"] + ops["Xi"]
        Bq = sector_basis(ops["C"])
        core, rem = core_split(sector_spectra(W6, Bq))
        res[(j, m)] = (core, name_of(rem[j]), name_of(rem[(j + m) % 3]), name_of(rem[(j - m) % 3]))
        if (j, m) == (0, 1):
            keep = (ops, W6)
show("B the six bundles B_{j, m} (j = 0, 1, 2; m = 1, 2), psi_{j, m}(C^a K_p^b) = omega^(ja + mb): (common core of W_6 across "
     "the three C-sectors, q = 0 halved; the remainder in q = j, q = j + m, q = j - m, named by the card's M_0, M_+, M_-)",
     res, all(v == (1939, "M_0", "M_+", "M_-") for v in res.values()))

# K: B_{0, 1}'s K_27-invariant part
ops01, W01 = keep
O27, ix27, _ = orbit(27, (3, 3, 3))
def gen2(nm):
    return Permutation([ix[F[nm](v)] for v in O] + [N + ix27[tuple(t % 27 for t in F[nm](tuple(t % 27 for t in v)))] for v in O27])
G5c = PermutationGroup([gen2("L"), gen2("R")])
A243 = G5c.pointwise_stabilizer(list(range(N, N + len(O27))))
cP = gen2("C")
Kgens = [g for g in {(~cP * ~a_ * cP * a_) for a_ in A243.generate()} if not g.is_Identity]
K27 = PermutationGroup(Kgens)
def ptable(p):
    """h(k, x) for a group element given by its permutation of O_243"""
    out = []
    for x in range(N):
        kx = p[x]
        code = tuple(ix[apply_inv(word[O[kx]], O[p[ix[apply(word[O[x]], O[d])]]])] for d in Dp)
        out.append((kx, sigH[code]))
    return out
kg = [g.array_form[:N] for g in K27.generators]
kt = [ptable(p) for p in kg]
psi = lambda hc: w ** ((0 * hc[0] + 1 * hc[1]) % 3)
cls = [-1] * N; val = np.zeros(N, complex); norb = 0; consistent = True
for x0 in range(N):
    if cls[x0] >= 0:
        continue
    cls[x0] = norb; val[x0] = 1; qq = deque([x0])
    while qq:
        x = qq.popleft()
        for t in kt:
            y, hc = t[x]; vy = psi(hc) * val[x]
            if cls[y] < 0:
                cls[y] = norb; val[y] = vy; qq.append(y)
            elif abs(val[y] - vy) > 1e-9:
                consistent = False
    norb += 1
V = sps.csr_matrix((val / np.sqrt(N / norb), (list(range(N)), cls)), shape=(N, norb))
inv_res = abs(W01 @ V - V @ (V.conj().T @ W01 @ V)).max()
Wk = (V.conj().T @ W01 @ V).toarray(); Ck = (V.conj().T @ ops01["C"] @ V).toarray()
KpG = PermutationGroup(Kgens + [Permutation(pKp + list(range(N, N + len(O27))))])
a_out = next(g for g in A243.generators if not KpG.contains(g))
Ak = (V.conj().T @ op_from(ptable(g_ := a_out.array_form[:N]), 0, 1) @ V).toarray()
eva, eve = np.linalg.eig(Ak)
blocks = []
for lam in sorted({complex(np.round(e_, 6)) for e_ in eva}, key=lambda z: np.angle(z)):
    idx = np.abs(eva - lam) < 1e-6
    Qb, _ = np.linalg.qr(eve[:, idx])
    Cb = Qb.conj().T @ Ck @ Qb; Wb = Qb.conj().T @ Wk @ Qb
    ec, vc = np.linalg.eig(Cb)
    sp_ = {}
    for q in range(3):
        ii = np.abs(ec - w ** q) < 1e-6
        Qq, _ = np.linalg.qr(vc[:, ii]) if ii.any() else (np.zeros((len(Cb), 0)), None)
        Wq = Qq.conj().T @ Wb @ Qq
        if q == 0:
            Wq = Wq / 2
        sp_[q] = np.sort(np.linalg.eigvalsh((Wq + Wq.conj().T) / 2)) if Qq.shape[1] else np.array([])
    core, rem = core_split(sp_)
    blocks.append(([len(sp_[q]) for q in range(3)], core, [name_of(rem[q]) if rem[q] else "none" for q in range(3)]))
blocks.sort()
show("K B_{0, 1}: |A_243|, |K_27|; the K_27-invariant part (consistent, its dimension, W_6-invariant); split by an element of "
     "A_243 outside <K_27, K_p>: each block's (C-sector dims, core, remainders in q = 0, 1, 2)",
     (A243.order(), K27.order(), consistent, norb, "%.0e" % inv_res, blocks),
     A243.order() == 243 and K27.order() == 27 and consistent and norb == 216 and inv_res < 1e-9 and
     blocks == sorted([([24, 24, 24], 24, ["none", "none", "none"])] * 2 + [([26, 23, 23], 19, ["M_0", "M_+", "M_-"])]))

# A dual(A_243) on B_{0, 1}: rho(A_243) diagonalised orbit by orbit, its characters, their <L, R>-orbits by conjugation
Agens = [a_.array_form[:N] for a_ in A243.generators]
Aops = [op_from(ptable(p_), 0, 0 if CONTROL else 1) for p_ in Agens]
aorb = [-1] * N; nao = 0
for x in range(N):
    if aorb[x] < 0:
        aorb[x] = nao; qq = deque([x])
        while qq:
            u = qq.popleft()
            for p_ in Agens:
                if aorb[p_[u]] < 0:
                    aorb[p_[u]] = nao; qq.append(p_[u])
        nao += 1
rngA = np.random.default_rng(55)
chars = {}
lab = lambda v, ops_: tuple(int(round(np.angle(np.vdot(v, b_ @ v)) / (2 * np.pi / 9))) % 9 for b_ in ops_)
for o_ in range(nao):
    idx = [i for i in range(N) if aorb[i] == o_]
    blks = [op_[idx][:, idx].toarray() for op_ in Aops]
    ev_, vec_ = np.linalg.eig(sum(rngA.normal() * b_ for b_ in blks))
    for kc in range(len(idx)):
        v = vec_[:, kc] / np.linalg.norm(vec_[:, kc]); key = lab(v, blks)
        full = np.zeros(N, complex); full[idx] = v
        if key not in chars:
            chars[key] = [0, full]
        chars[key][0] += 1
def conj_ops(pg):
    pgi = inv(pg)
    return [op_from(ptable(comp(pgi, comp(p_, pg))), 0, 0 if CONTROL else 1) for p_ in Agens]
CO = {nm: conj_ops(perm(F, O, ix, [nm])) for nm in ("L", "R", "C")}
act = lambda nm, key: lab(chars[key][1], CO[nm])
Kpop = op_from(ptable(pKp), 0, 0 if CONTROL else 1)
seenA, dorbs = set(), []
for key in chars:
    if key in seenA:
        continue
    orb = {key}; qq = deque([key])
    while qq:
        u = qq.popleft()
        for nm in ("L", "R"):
            t_ = act(nm, u)
            if t_ in chars and t_ not in orb:
                orb.add(t_); qq.append(t_)
    seenA |= orb
    cfix = sum(1 for kk in orb if act("C", kk) == kk)
    kpv = sorted({int(round(np.angle(np.vdot(chars[kk][1], Kpop @ chars[kk][1])) / (2 * np.pi / 3))) % 3 for kk in orb})
    dorbs.append((len(orb), sum(chars[kk][0] for kk in orb), cfix, kpv))
cfree = [d_ for d_ in dorbs if d_[2] == 0 and d_[3] != [0]]
cfixed = [d_ for d_ in dorbs if d_[2] > 0]
show("A dual(A_243) on B_{0, 1}: A_243-orbits on O_243 (count, size); characters met and their total dimension; <L, R>-orbits of "
     "characters; the C-free ones carrying a non-trivial K_p value (count, dimension); the C-fixed ones (sizes, dimension)",
     ((nao, sorted({aorb.count(o_) for o_ in range(nao)})), (len(chars), sum(c_[0] for c_ in chars.values())), len(dorbs),
      (len(cfree), sum(d_[1] for d_ in cfree)), (sorted(d_[0] for d_ in cfixed), sum(d_[1] for d_ in cfixed))),
     (len(cfree), sum(d_[1] for d_ in cfree)) == (17, 5616) and sorted(d_[0] for d_ in cfixed) == [2, 2, 2] and
     sum(d_[1] for d_ in cfixed) == 216)

# D the 5-adic cover O_3125 -> O_625 (-> O_125)
def top_points(p_, k):
    n_ = p_ ** k; r_ = np.arange(0, n_, p_)
    X, Y, Z = np.meshgrid(r_, r_, r_, indexing="ij")
    msk = ((X * X + Y * Y + Z * Z - X * Y * Z) % n_ == 0) & ~((X % (p_ * p_) == 0) & (Y % (p_ * p_) == 0) & (Z % (p_ * p_) == 0))
    return zip(X[msk].tolist(), Y[msk].tolist(), Z[msk].tolist())
def lifts(s_):
    return [(s_[0] + 625 * a_, s_[1] + 625 * b_, s_[2] + 625 * c_) for a_ in range(5) for b_ in range(5) for c_ in range(5)
            if ((s_[0] + 625 * a_) ** 2 + (s_[1] + 625 * b_) ** 2 + (s_[2] + 625 * c_) ** 2
                - (s_[0] + 625 * a_) * (s_[1] + 625 * b_) * (s_[2] + 625 * c_)) % 3125 == 0]
lift = next(l_[0] for l_ in (lifts(s_) for s_ in top_points(5, 4)) if l_)          # the first top point mod 625 that lifts
O5, ix5, _ = orbit(3125, lift); N5 = len(O5); F5 = moves(3125)
pL5 = np.array([ix5[F5["L"](v)] for v in O5]); pR5 = np.array([ix5[F5["R"](v)] for v in O5])
def deck_maps(mod):
    p0 = O5[0]; fib = [i for i, v in enumerate(O5) if all((a_ - b_) % mod == 0 for a_, b_ in zip(v, p0))]
    maps = []
    for q0 in fib:
        img = -np.ones(N5, dtype=np.int64); img[0] = q0; qq = deque([0]); good = True
        while qq and good:
            u = qq.popleft()
            for pp in (pL5, pR5):
                a_, b_ = pp[u], pp[img[u]]
                if img[a_] < 0:
                    img[a_] = b_; qq.append(a_)
                elif img[a_] != b_:
                    good = False; break
        if good:
            maps.append(img)
    return maps, len(fib)
D625, f625 = deck_maps(625)
D125, f125 = deck_maps(125)
ident5 = np.arange(N5)
nonid = [d for d in D625 if not np.array_equal(d, ident5)]
lines, seenl = [], set()
for d in nonid:
    if tuple(d[:3]) in seenl:
        continue
    pw = [ident5]; cur = d.copy()
    while not np.array_equal(cur, ident5):
        pw.append(cur); cur = d[cur]
    for e in pw[1:]:
        seenl.add(tuple(e[:3]))
    lines.append(pw)
red625 = [tuple(t % 625 for t in v) for v in O5]
norms = []
for pw in lines:
    cl = -np.ones(N5, dtype=np.int64); nc = 0
    for i in range(N5):
        if cl[i] < 0:
            for e in pw:
                cl[e[i]] = nc
            nc += 1
    rep = np.zeros(nc, dtype=np.int64); rep[cl] = np.arange(N5)
    Wq = sps.csr_matrix((np.ones(2 * nc), (np.concatenate([cl[pL5[rep]], cl[pR5[rep]]]), np.concatenate([np.arange(nc)] * 2))), shape=(nc, nc))
    base = {}
    for c_ in range(nc):
        base.setdefault(red625[rep[c_]], []).append(c_)
    fibres = list(base.values())
    best = 0.0
    for s0 in range(0, len(fibres), 500):
        chunk = fibres[s0:s0 + 500]
        U = np.zeros((nc, len(chunk)))
        for jj, fb in enumerate(chunk):
            U[fb, jj] -= 1.0; U[fb[0], jj] += 5.0
        for _ in range(16):
            U = Wq @ U
        best = max(best, float(np.abs(U).sum(axis=0).max()))
    norms.append(int(round(best)))
norms.sort()
show("D O_3125 (size) over O_625: deck maps (fibre); over O_125: deck maps (fibre); the six lines of Deck(O_3125 / O_625); the "
     "sorted column-sum l^1 norms of 5 (W_+ Pi_line)^16 on O_3125 / H_slope (Pi_line = I - J_fib5 / 5, one column per O_625 "
     "fibre, the others equal by the residual deck), all below 5 (197/100)^16",
     (N5, (len(D625), f625), (len(D125), f125), len(lines), norms, all(v_ < 5 * 1.97 ** 16 for v_ in norms)),
     N5 == 75000 and len(D625) == 25 and len(D125) == 125 and len(lines) == 6 and
     norms == [43376, 46256, 46256, 51104, 51104, 238456] and all(v_ < 5 * 1.97 ** 16 for v_ in norms))

# H the Hensel sheets
def sheets(p_):
    m_ = p_ * p_; r_ = np.arange(m_)
    A, B_, Cc = np.meshgrid(r_, r_, r_, indexing="ij")
    prim = ~((A % p_ == 0) & (B_ % p_ == 0) & (Cc % p_ == 0))
    base = int(sum(1 for t in itertools.product(range(p_), repeat=3) if any(t) and (t[0] ** 2 + t[1] ** 2 + t[2] ** 2) % p_ == 0))
    s0 = int(((((A * A + B_ * B_ + Cc * Cc - p_ * A * B_ * Cc) % m_) == 0) & prim).sum())
    return [base, s0]
hs = [sheets(p_) for p_ in (5, 7, 11)]
p2 = sum(1 for t in itertools.product(range(4), repeat=3) if any(v_ % 2 for v_ in t) and (t[0] ** 2 + t[1] ** 2 + t[2] ** 2 - 2 * t[0] * t[1] * t[2]) % 4 == 0)
p3 = sum(1 for t in itertools.product(range(3), repeat=3) if any(t) and (t[0] ** 2 + t[1] ** 2 + t[2] ** 2) % 3 == 0)
show("H [|S(F_p)|, |S_0(Z/p^3 Z)|] for p = 5, 7, 11 (the fibre p^2); primitive mod-4 solutions of a^2 + b^2 + c^2 = 2abc; primitive "
     "mod-3 roots of a^2 + b^2 + c^2", (hs, [p2, p3]),
     hs == [[24, 600], [48, 2352], [120, 14520]] and [p2, p3] == [0, 8])
sys.exit(0 if not CONTROL else (1 if not ok else 0))
