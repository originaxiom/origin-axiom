#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0077: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one. Numerical where the card is exact
(eigenvalues matched to 1e-7, integers exact).
  E1 over Z: R^-1 L = C, L^-1 R = C^-1, tau K_cusp tau = K_cusp^-1, Omega's pullback under K_cusp and tau; on the bundles
     B_{j, m} = Ind_{H_5}^{G_5}(psi_{j, m}) over O_243: [W_+, W_-] = 0, [W_+-, C] = 0, W_norm|_q^2 = 3 + T_cusp|_q; ord(L) on O_9,
     [L^4, R^4] = K_cusp^-3, K_p(3, 3, 6); on the active block of B_{0, 1}: M_0 and T_cusp's q = 0 quotient.
  E2 on the active 72-dim block of each B_{j, m}: J_hat_cusp's core and quotients; Tr_1 - Tr_2 of J_hat on all of B_{0, 1};
     the commutator ranks on the active block of B_{0, 1}.
  E3 k = 6: |G_6|, H_6 and its derived subgroup and abelianization, A_6, L_6, [A_6, L_6], [A_6, A_6], Z(A_6), and the C-sector
     dimensions of the bundles Ind_{H_6}^{G_6}(chi) by Frobenius traces.
    python3 relays/claims/banking/q0077_own.py               the decisive run
    python3 relays/claims/banking/q0077_own.py --control     the failing control: J_hat_cusp built from K_cusp + K_cusp^-1
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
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

# shared set-up (the orbit, K_p, H_5)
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
    __import__("functools").reduce(lambda a_, _: comp(pKp, a_), range(r), list(range(N)))))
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
# the bundle machinery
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

# Q0077's operators: X = C L C^-1, X^-1 = C^-1 R C (as the card writes them), K_cusp = R^-1 L^-1 R L
MOV = {"L": ["L"], "R": ["R"], "Li": ["Li"], "Ri": ["Ri"], "C": ["C"], "X": ["Ci", "L", "C"], "Xi": ["C", "R", "Ci"],
       "K": ["L", "R", "Li", "Ri"], "Kinv": ["R", "L", "Ri", "Li"]}
HTb = {nm: htable(sw) for nm, sw in MOV.items()}
x_inverse = perm(F, O, ix, MOV["Xi"]) == inv(perm(F, O, ix, MOV["X"]))
import sympy as sp
xs_, ys_, zs_ = sp.symbols("x y z")
Fs = {"L": lambda v: (v[0], v[2], v[0] * v[2] - v[1]), "R": lambda v: (v[2], v[1], v[1] * v[2] - v[0]),
      "Li": lambda v: (v[0], v[0] * v[1] - v[2], v[1]), "Ri": lambda v: (v[0] * v[1] - v[2], v[1], v[0]),
      "C": lambda v: (v[1], v[2], v[0]), "Ci": lambda v: (v[2], v[0], v[1]), "tau": lambda v: (v[1], v[0], v[2])}
def sym(wd, v=(xs_, ys_, zs_)):
    for m_ in wd:
        v = tuple(sp.expand(t) for t in Fs[m_](v))
    return v
fX = xs_ ** 2 + ys_ ** 2 + zs_ ** 2 - xs_ * ys_ * zs_
over_Z = (sym(["L", "Ri"]) == sym(["C"]), sym(["R", "Li"]) == sym(["Ci"]))
tKt = sym(["tau"] + MOV["K"] + ["tau"]); Kinv_s = sym(MOV["Kinv"])
tau_k = all(sp.expand(a_ - b_) == 0 for a_, b_ in zip(tKt, Kinv_s))
def omega_ratio(wd, pts):
    a_, b_, c_ = sym(wd)
    fx, fy, fz = sp.diff(fX, xs_), sp.diff(fX, ys_), sp.diff(fX, zs_)
    zx, zy = -fx / fz, -fy / fz
    d = sp.diff
    coef = (d(a_, xs_) + d(a_, zs_) * zx) * (d(b_, ys_) + d(b_, zs_) * zy) - (d(a_, ys_) + d(a_, zs_) * zy) * (d(b_, xs_) + d(b_, zs_) * zx)
    fn = sp.lambdify((xs_, ys_, zs_), coef * fz / (2 * c_ - a_ * b_), "numpy")
    vals = [complex(fn(*p_)) for p_ in pts]
    return int(round(vals[0].real)) if max(abs(v_ - vals[0]) for v_ in vals) < 1e-8 else None
import random as _r
_r.seed(77)
pts_ = []
for _ in range(5):
    a_, b_ = complex(_r.uniform(-1.5, 1.5), _r.uniform(-1.5, 1.5)), complex(_r.uniform(-1.5, 1.5), _r.uniform(-1.5, 1.5))
    pts_.append((a_, b_, complex(np.roots([1, -a_ * b_, a_ * a_ + b_ * b_])[0])))
om_signs = [omega_ratio(MOV["K"], pts_), omega_ratio(["tau"], pts_)]
O9, ix9, _ = orbit(9, (3, 3, 3)); F9 = moves(9)
pL9 = perm(F9, O9, ix9, ["L"]); ordL = next(r for r in range(1, 30) if __import__("functools").reduce(lambda a_, _: comp(pL9, a_), range(r), list(range(len(O9)))) == list(range(len(O9))))
def pw(p_, e):
    out = list(range(N))
    for _ in range(e):
        out = comp(p_, out)
    return out
pL_, pR_ = perm(F, O, ix, ["L"]), perm(F, O, ix, ["R"])
L4, R4 = pw(pL_, 4), pw(pR_, 4)
pKc = perm(F, O, ix, MOV["K"])
comm44 = comp(L4, comp(R4, comp(inv(L4), inv(R4))))
l4r4_ok = comm44 == pw(inv(pKc), 3)

# the active 72-dim block of a bundle: K_27-invariants, split by an element of A_243 outside <K_27, K_p>
O27, ix27, _ = orbit(27, (3, 3, 3))
def gen2(nm):
    return Permutation([ix[F[nm](v)] for v in O] + [N + ix27[tuple(t % 27 for t in F[nm](tuple(t % 27 for t in v)))] for v in O27])
G5c = PermutationGroup([gen2("L"), gen2("R")])
A243 = G5c.pointwise_stabilizer(list(range(N, N + len(O27))))
cP = gen2("C")
Kgens = [g for g in {(~cP * ~a_ * cP * a_) for a_ in A243.generate()} if not g.is_Identity]
KpG = PermutationGroup(Kgens + [Permutation(pKp + list(range(N, N + len(O27))))])
a_out = next(g for g in A243.generators if not KpG.contains(g)).array_form[:N]
def ptable(p):
    out = []
    for x in range(N):
        kx = p[x]
        code = tuple(ix[apply_inv(word[O[kx]], O[p[ix[apply(word[O[x]], O[d])]]])] for d in Dp)
        out.append((kx, sigH[code]))
    return out
KT = [ptable(g.array_form[:N]) for g in PermutationGroup(Kgens).generators]
AT = ptable(a_out)
def blocks_of(j, m):
    psi = lambda hc: w ** ((j * hc[0] + m * hc[1]) % 3)
    cls = [-1] * N; val = np.zeros(N, complex); nb = 0
    for x0 in range(N):
        if cls[x0] >= 0:
            continue
        cls[x0] = nb; val[x0] = 1; qq = deque([x0])
        while qq:
            x = qq.popleft()
            for t in KT:
                y, hc = t[x]
                if cls[y] < 0:
                    cls[y] = nb; val[y] = psi(hc) * val[x]; qq.append(y)
        nb += 1
    V = sps.csr_matrix((val / np.sqrt(N / nb), (list(range(N)), cls)), shape=(N, nb))
    Aop = op_from(AT, j, m)
    Ak = (V.conj().T @ Aop @ V).toarray()
    eva, eve = np.linalg.eig(Ak)
    out = []
    for lam in sorted({complex(np.round(e_, 6)) for e_ in eva}, key=lambda z: np.angle(z)):
        Qb, _ = np.linalg.qr(eve[:, np.abs(eva - lam) < 1e-6])
        out.append(V @ sps.csr_matrix(Qb))
    return out
def on_block(Bk, op):
    return (Bk.conj().T @ op @ Bk).toarray()
def sectorise(Cb):
    ec, vc = np.linalg.eig(Cb); out = {}
    for q in range(3):
        ii = np.abs(ec - w ** q) < 1e-6
        out[q] = np.linalg.qr(vc[:, ii])[0] if ii.any() else np.zeros((len(Cb), 0))
    return out
def herm_eigs(M_):
    return np.sort(np.linalg.eigvalsh((M_ + M_.conj().T) / 2)) if M_.shape[0] else np.array([])
def roots_of(expr):
    """the roots with multiplicity: each irreducible factor's roots, repeated by its multiplicity"""
    out = []
    for f_, mult in sp.factor_list(sp.expand(expr), sp.symbols("x"))[1]:
        rr = sp.Poly(f_, sp.symbols("x")).nroots(n=20, maxsteps=200)
        out += [complex(r_).real for r_ in rr] * mult
    return sorted(out)
xq = sp.symbols("x")
CJ = lambda e: (e * xq + 3) * (xq ** 3 - 27 * e * xq - 18) ** 3 * (xq ** 3 - 27 * e * xq + 36) ** 3   # C_J(e x) up to sign
def same(vals, expr_roots):
    return len(vals) == len(expr_roots) and (not len(vals) or max(abs(a_ - b_) for a_, b_ in zip(sorted(vals), expr_roots)) < 1e-6)
R_ = {"N0": lambda e: roots_of((e * xq) * (e * xq - 6) * (e * xq + 3) * (xq ** 2 - 27) ** 2),
      "N+": lambda e: roots_of((e * xq + 3) ** 2 * (xq ** 2 - 27)), "N-": lambda e: roots_of(xq ** 2 * (e * xq - 6) ** 2),
      "CJ": lambda e: sorted([v_ / e for v_ in roots_of((xq + 3) * (xq ** 3 - 27 * xq - 18) ** 3 * (xq ** 3 - 27 * xq + 36) ** 3)])}

e1 = dict(over_Z=over_Z, tau_K=bool(tau_k), omega=om_signs, X_inverse=x_inverse, ordL=ordL, L4R4=l4r4_ok, Kp336=O[pKp[ix[(3, 3, 6)]]])
def bundle_ops(j, m):
    ops = {nm: op_from(HTb[nm], j, m) for nm in MOV}
    Cm = ops["C"]; C2 = Cm @ Cm
    Wp = ops["L"] + ops["X"] + ops["Ri"]; Wm = ops["R"] + ops["Li"] + ops["Xi"]
    conj = lambda A_: A_ + Cm @ A_ @ C2 + C2 @ A_ @ Cm            # sum_r C^r A C^-r (C^-1 = C^2)
    T = conj(ops["K"] + ops["Kinv"])
    J = (2 * w + 1) * conj((ops["K"] + ops["Kinv"]) if CONTROL else (ops["K"] - ops["Kinv"]))
    return ops, Wp, Wm, T, J
res2, e1b = {}, {}
for j in range(3):
    for m in (1, 2):
        eps = 1 if m == 1 else -1
        ops, Wp, Wm, T, J = bundle_ops(j, m)
        W6 = Wp + Wm
        if (j, m) == (0, 1):
            Bq = sector_basis(ops["C"])
            lich = 0.0; trs = []
            for q in range(3):
                Wq = (Bq[q].conj().T @ W6 @ Bq[q]).toarray() * (0.5 if q == 0 else 1)
                Tq = (Bq[q].conj().T @ T @ Bq[q]).toarray()
                lich = max(lich, np.abs(Wq @ Wq - 3 * np.eye(len(Wq)) - Tq).max())
                trs.append(np.trace((Bq[q].conj().T @ J @ Bq[q]).toarray()))
            e1b = dict(comm="%.0e" % abs(Wp @ Wm - Wm @ Wp).max(), withC="%.0e" % max(abs(Wp @ ops["C"] - ops["C"] @ Wp).max(), abs(Wm @ ops["C"] - ops["C"] @ Wm).max()),
                       lich="%.0e" % lich, trdiff="%.6f %+.6fi" % ((trs[1] - trs[2]).real + 0.0, round((trs[1] - trs[2]).imag, 6) + 0.0))
        act = None
        for Bk in blocks_of(j, m):
            Cb = on_block(Bk, ops["C"]); sec = sectorise(Cb)
            if sorted(sec[q].shape[1] for q in range(3)) != [24, 24, 24]:
                act = (Bk, Cb, sec)
        Bk, Cb, sec = act
        Wb, Tb, Jb = on_block(Bk, W6), on_block(Bk, T), on_block(Bk, J)
        Wsp = {q: herm_eigs(sec[q].conj().T @ Wb @ sec[q] * (0.5 if q == 0 else 1)) for q in range(3)}
        Jsp = {q: herm_eigs(sec[q].conj().T @ Jb @ sec[q]) for q in range(3)}
        Jcore, Jrem = core_split(Jsp)
        Jcore_vals = sorted(set(np.round(np.concatenate([Jsp[q] for q in range(3)]), 6)))
        ok_q = (same(Jrem[j], R_["N0"](eps)), same(Jrem[(j + m) % 3], R_["N+"](eps)), same(Jrem[(j - m) % 3], R_["N-"](eps)))
        dims_ = [sec[q].shape[1] for q in range(3)]
        qa = (j + m) % 3; rem_left = list(Jrem[qa]); core_vals = []
        for v_ in Jsp[qa]:
            hit = [i for i, r_ in enumerate(rem_left) if abs(r_ - v_) < 1e-7]
            if hit:
                rem_left.pop(hit[0])
            else:
                core_vals.append(v_)
        entry = [dims_, Jcore, [len(Jrem[q]) for q in range(3)], tuple(bool(t) for t in ok_q), bool(same(core_vals, R_["CJ"](eps)))]
        if (j, m) == (0, 1):
            Wc, Wr = core_split(Wsp)
            Tsp = {q: herm_eigs(sec[q].conj().T @ Tb @ sec[q]) for q in range(3)}
            Tc, Tr = core_split(Tsp)
            ranks = []
            for q in range(3):
                Wq = sec[q].conj().T @ Wb @ sec[q]; Jq = sec[q].conj().T @ Jb @ sec[q]
                ranks.append(int(np.linalg.matrix_rank(Wq @ Jq - Jq @ Wq, tol=1e-8)))
            e1b.update(M0=name_of(Wr[0]), Tq0=[float(t) + 0.0 for t in np.round(sorted(Tr[0]), 6)], ranks=ranks)
        res2[(j, m)] = entry
show("E1 over Z: (R^-1 L = C, L^-1 R = C^-1); tau K_cusp tau = K_cusp^-1; Omega's ratio under K_cusp and tau; X^-1 as written "
     "is X's inverse; ord(L) on O_9; [L^4, R^4] = K_cusp^-3 on O_243; K_p(3, 3, 6); on B_{0, 1}: |[W_+, W_-]|, |[W_+-, C]|, "
     "the largest deviation of W_norm|_q^2 = 3 + T_cusp|_q over q, Tr_{q=1} J - Tr_{q=2} J; on its active block: W's q = 0 "
     "remainder, T_cusp's q = 0 remainder, rk[W_norm|_q, J|_q]",
     (e1, e1b),
     e1["over_Z"] == (True, True) and e1["tau_K"] and e1["omega"] == [1, -1] and e1["ordL"] == 4 and e1["L4R4"] and
     e1["Kp336"] == (165, 84, 6) and float(e1b["comm"]) < 1e-9 and float(e1b["withC"]) < 1e-9 and float(e1b["lich"]) < 1e-9 and
     e1b["trdiff"] == "-18.000000 +0.000000i" and e1b["M0"] == "M_0" and e1b["Tq0"] == [-3.0, 0.0, 0.0, 3.0, 3.0, 3.0, 3.0] and e1b["ranks"] == [18, 14, 16])
show("E2 on the active 72-dim block of each B_{j, m}: (C-sector dims, J_hat_cusp's common core, the remainders' sizes, whether "
     "q = j, j + m, j - m carry N_0, N_+, N_- in eps_m x, and whether the core is C_J(eps_m x))", res2,
     all(v[1] == 19 and v[2] == [7 if q == j else 4 for q in range(3)] and all(v[3]) and v[4] for (j, m), v in res2.items()))

# E3 at k = 6: a random Schreier-Sims on numpy permutations (Schreier vectors, no stored transversals)
import random as _rr
class Chain:
    """random Schreier-Sims on permutations given as numpy int arrays; base prefix forced"""
    def __init__(self, gens, n, prefix=(), seed=0):
        self.n = n; self.rng = _rr.Random(seed)
        self.base, self.gens, self.sv = [], [], []
        self.prefix = list(prefix)
        self.idg = np.arange(n)
        for g in gens: self._insert(g, 0)
        self._random_fill(gens)
    def _orbit(self, i):
        b = self.base[i]; gens = self.gens[i]
        par = -np.ones(self.n, dtype=np.int64); gi = -np.ones(self.n, dtype=np.int64)
        par[b] = b; frontier = np.array([b])
        while len(frontier):
            new = []
            for k, g in enumerate(gens):
                img = g[frontier]; fresh = par[img] < 0
                img_f = img[fresh]; src = frontier[fresh]
                img_f, ui = np.unique(img_f, return_index=True)
                par[img_f] = src[ui]; gi[img_f] = k; new.append(img_f)
            frontier = np.unique(np.concatenate(new)) if new else np.array([], dtype=np.int64)
            frontier = frontier[par[frontier] >= 0] if len(frontier) else frontier
        self.sv[i] = (par, gi)
    def rep(self, i, x):
        """u with u[base[i]] = x, as a product along the Schreier tree"""
        par, gi = self.sv[i]; u = self.idg; path = []
        while x != self.base[i]:
            path.append(gi[x]); x = par[x]
        for k in reversed(path):
            u = self.gens[i][k][u]
        return u
    def sift(self, g):
        for i in range(len(self.base)):
            x = g[self.base[i]]
            if self.sv[i][0][x] < 0: return g, i
            u = self.rep(i, x); uinv = np.empty_like(u); uinv[u] = self.idg
            g = uinv[g]
        return g, len(self.base)
    def _insert(self, g, level):
        h, i = self.sift(g)
        if np.array_equal(h, self.idg): return False
        if i == len(self.base):
            moved = np.nonzero(h != self.idg)[0]
            cand = [p for p in self.prefix if p not in self.base and h[p] != p]
            self.base.append(cand[0] if cand else int(moved[0])); self.gens.append([]); self.sv.append(None)
        for j in range(i + 1):
            if not any(np.array_equal(h, q) for q in self.gens[j]):
                self.gens[j].append(h)
            self._orbit(j)
        return True
    def _random_fill(self, gens, stop=40):
        pool = [g.copy() for g in gens] * 2 + [self.idg.copy()]
        acc = self.idg.copy(); hits = 0
        for _ in range(60):
            self._prod(pool)
        while hits < stop:
            g = self._prod(pool)
            if self._insert(g, 0): hits = 0
            else: hits += 1
    def _prod(self, pool):
        i, j = self.rng.sample(range(len(pool) - 1), 2)
        if self.rng.random() < .5: pool[i] = pool[i][pool[j]]
        else: pool[i] = pool[j][pool[i]]
        pool[-1] = pool[-1][pool[i]]
        return pool[-1].copy()
    def order(self):
        o = 1
        for i in range(len(self.base)): o *= int((self.sv[i][0] >= 0).sum())
        return o
    def contains(self, g):
        h, _ = self.sift(g); return np.array_equal(h, self.idg)
    def level_gens(self, i):
        """generators of the pointwise stabilizer of base[:i]"""
        out = []
        for j in range(i, len(self.base)): out += self.gens[j]
        return out

def kgroup(k_):
    return orbit(3 ** k_, (3, 3, 3))
O6, ix6, _ = kgroup(6); N6 = len(O6); F6 = moves(729)
red = {}
for kk in (5, 3):
    Ok, ixk, _ = kgroup(kk); red[kk] = (Ok, ixk)
def combined(nm):
    """the move on O_729, then on O_243, then on O_27 (one permutation of N6 + 5832 + 72 points)"""
    out = [ix6[F6[nm](v)] for v in O6]; off = N6
    for kk in (5, 3):
        Ok, ixk = red[kk]; Fk = moves(3 ** kk)
        out += [off + ixk[Fk[nm](v)] for v in Ok]; off += len(Ok)
    return np.array(out)
gL6, gR6, gC6 = combined("L"), combined("R"), combined("C")
NT = len(gL6)
idT = np.arange(NT)
inv_ = lambda g: np.argsort(g)
cm = lambda a_, b_: a_[b_[inv_(a_)[inv_(b_)]]]          # [a, b] = a o b o a^-1 o b^-1 (maps compose right to left)
G6 = Chain([gL6, gR6], NT, prefix=[0], seed=6)
H6 = Chain(G6.level_gens(1), NT, seed=7)
def normal_closure(gens, by, seed):
    ch = Chain(gens, NT, seed=seed); changed = True
    while changed:
        changed = False
        for g in list(ch.level_gens(0)):
            for h in by:
                c_ = h[g[inv_(h)]]
                if not ch.contains(c_):
                    ch = Chain(ch.level_gens(0) + [c_], NT, seed=seed); changed = True
    return ch
Hg = H6.level_gens(0)
DH = normal_closure([cm(a_, b_) for a_ in Hg for b_ in Hg if not np.array_equal(a_, b_)] or [idT], Hg, 8)
H3 = Chain(DH.level_gens(0) + [g[g[g]] for g in Hg], NT, seed=9)
o243 = list(range(N6, N6 + 5832)); o27 = list(range(N6 + 5832, NT))
G6b = Chain([gL6, gR6], NT, prefix=o27 + o243, seed=10)
n27 = sum(1 for b_ in G6b.base if b_ in set(o27)); n243 = n27 + sum(1 for b_ in G6b.base if b_ in set(o243))
A6 = Chain(G6b.level_gens(n27), NT, seed=11)
L6 = Chain(G6b.level_gens(n243), NT, seed=12)
Ag, Lg = A6.level_gens(0), L6.level_gens(0)
AL = all(np.array_equal(a_[l_], l_[a_]) for a_ in Ag for l_ in Lg)
DA = normal_closure([cm(a_, b_) for a_ in Ag for b_ in Ag] or [idT], Ag, 13)
DA_elems = [g for g in DA.level_gens(0) if not np.array_equal(g, idT)]
DA_meets_H = any(g[0] == 0 for g in DA_elems) if DA.order() == 3 else None
def powers_rank(base_gens, gens, p_):
    ch = Chain(base_gens + [np.linalg.matrix_power(np.eye(1), 1) and g for g in gens], NT, seed=14) if False else None
    out = []
    for e in (3, 9, 27):
        pw_ = []
        for g in gens:
            h = idT
            for _ in range(e):
                h = g[h]
            pw_.append(h)
        out.append(Chain(base_gens + pw_, NT, seed=15 + e).order())
    return out
def invariants(order_, sub_orders):
    """the invariants of an abelian 3-group of the given order from |A^(3^i) A'| (i = 1, 2, 3)"""
    q = [order_] + [order_ // s for s in sub_orders]            # |A / A^(3^i)| for i = 0..3, with |A/A^1| = 1 replaced below
    sizes = [1] + [order_ // s for s in sub_orders]             # |A / 3^i A|
    ranks = [round(np.log(sizes[i + 1] / sizes[i]) / np.log(3)) for i in range(3)]
    inv = []
    for i, r_ in enumerate(ranks):
        nxt = ranks[i + 1] if i + 1 < len(ranks) else 0
        inv += [3 ** (i + 1)] * (r_ - nxt)
    return sorted(inv)
Hab = H6.order() // DH.order()
inv_H = invariants(Hab, [o // DH.order() * DH.order() // DH.order() for o in powers_rank(DH.level_gens(0), Hg, 3)]) if False else None
def ab_invariants(ch_sub, gens):
    orders = powers_rank(ch_sub.level_gens(0), gens, 3)
    tot = A_order = None
    return orders
Hpw = powers_rank(DH.level_gens(0), Hg, 3); Apw = powers_rank(DA.level_gens(0), Ag, 3)
def inv_from(order_all, order_der, pw):
    ab = order_all // order_der
    sizes = [1] + [order_all // o for o in pw]                    # |A^ab / (A^ab)^(3^i)|, i = 1, 2, 3
    ranks = [round(np.log(sizes[i + 1] / sizes[i]) / np.log(3)) for i in range(3)]
    out = []
    for i in range(3):
        nxt = ranks[i + 1] if i + 1 < 3 else 0
        out += [3 ** (i + 1)] * (ranks[i] - nxt)
    rest = ab // int(np.prod(out)) if out else ab
    return sorted(out), rest
CA = [cm(gC6, a_) for a_ in Ag]
NCA = normal_closure(DA.level_gens(0) + CA, Ag + [gC6], 16)
NApw = powers_rank(NCA.level_gens(0), Ag, 3)
show("E3 at k = 6: |O_729|, |G_6|; |H_6|, |[H_6, H_6]|, invariants of H_6^ab; |A_6| (kernel to G_3), |L_6| (kernel to G_5), "
     "[A_6, L_6] = 1; |[A_6, A_6]| and whether it meets H_6; invariants of A_6^ab; |A_6 / <[A_6, A_6], [C, A_6]>| and its invariants "
     "(invariants read from |A^(3^i) A'|, i = 1, 2, 3, with any factor beyond 27 left as a remainder)",
     (N6, G6.order(), H6.order(), DH.order(), inv_from(H6.order(), DH.order(), Hpw), A6.order(), L6.order(), AL, DA.order(),
      DA_meets_H, inv_from(A6.order(), DA.order(), Apw), A6.order() // NCA.order(), inv_from(A6.order(), NCA.order(), NApw)),
     N6 == 52488 and G6.order() == 114791256 and H6.order() == 2187 and DH.order() == 27 and
     inv_from(H6.order(), DH.order(), Hpw) == ([3, 3, 9], 1) and A6.order() == 531441 and L6.order() == 2187 and AL and
     DA.order() == 3 and DA_meets_H is False and inv_from(A6.order(), DA.order(), Apw) == ([3, 3, 3, 3, 9, 9, 27], 1) and
     A6.order() // NCA.order() == 81 and inv_from(A6.order(), NCA.order(), NApw) == ([3, 3, 9], 1))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
