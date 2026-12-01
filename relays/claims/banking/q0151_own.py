#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0151: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one. Exact (integers, python-flint). L and R are
read as L = sigma C^-1, R = sigma C with the card's C and sigma (the card leaves L and R to the lane).
  E1 G_3 on O_27: [G_3, G_3], V_4 K_3, N_3, Q_6, Fix(C) on Q_6; the fixed-point cancellation on G_3 \\ N_3 and on
     G_4 \\ pi^-1(N_3); the twist by eta; |G_p^ab| and the orbit sizes for p = 5, 7;
  E2 W_tot on O_45, O_63, O_135, O_189: the H_1 charpoly, the 2x pairing against Fix(C), paired and unpaired modes.
    python3 relays/claims/banking/q0151_own.py               the decisive run
    python3 relays/claims/banking/q0151_own.py --control     the failing control: the pairing test without the factor 2 (f(x) against Fix(C))
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import deque, Counter
import numpy as np
import flint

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


def moves(n):
    C = lambda v: (v[1], v[2], v[0])
    Ci = lambda v: (v[2], v[0], v[1])
    sg = lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % n)
    return {"L": lambda v: sg(Ci(v)), "R": lambda v: sg(C(v)), "C": C}


def orbit(n):
    mv = moves(n)
    start = tuple(3 % n for _ in range(3))
    seen = {start}; dq = deque([start])
    while dq:
        v = dq.popleft()
        for k in ("L", "R"):
            u = mv[k](v)
            if u not in seen:
                seen.add(u); dq.append(u)
    O = sorted(seen)
    ix = {v: i for i, v in enumerate(O)}
    perm = {k: np.array([ix[f(v)] for v in O]) for k, f in mv.items()}
    return O, ix, perm


def close(gens, N):
    e = tuple(range(N))
    G = {e}; dq = deque([e])
    while dq:
        a = dq.popleft()
        for g in gens:
            b = tuple(g[list(a)])
            if b not in G:
                G.add(b); dq.append(b)
    return G


comp = lambda a, b: tuple(a[i] for i in b)      # a o b on tuples
def inv(a):
    out = [0] * len(a)
    for i, x in enumerate(a):
        out[x] = i
    return tuple(out)
def derived(G):
    Gl = list(G)
    gens = {comp(comp(x, y), comp(inv(x), inv(y))) for x in Gl for y in Gl}
    N = len(Gl[0])
    return close([np.array(g) for g in gens], N)


O27, ix27, P27 = orbit(27)
O9, ix9, P9 = orbit(9)
G3 = close([P27["L"], P27["R"]], len(O27))
D3 = derived(G3)
proj = [ix9[tuple(c % 9 for c in v)] for v in O27]
def induced(g, proj_, m):
    out = [None] * m
    for i, j in enumerate(g):
        out[proj_[i]] = proj_[j]
    return tuple(out)
img3 = {g: induced(g, proj, len(O9)) for g in G3}
G2 = set(img3.values())
V4 = derived(derived(G2))
V4K3 = {g for g in G3 if img3[g] in V4}
N3 = V4K3 & D3
blocks, seen = [], set()
for i in range(len(O27)):
    if i in seen:
        continue
    b = frozenset(g[i] for g in N3)
    seen |= b; blocks.append(b)
bidx = {i: k for k, b in enumerate(blocks) for i in b}
def fixQ6(g):
    return sum(1 for b in blocks if bidx[g[next(iter(b))]] == bidx[next(iter(b))])
Cg = tuple(P27["C"]); Ci = inv(Cg)
fixQ6C = fixQ6(Cg)
outside = [g for g in G3 if g not in N3]
canc3 = all(sum(1 for i, j in enumerate(g) if i == j) == fixQ6(g) for g in outside)
conjC = {comp(comp(h, Cg), inv(h)) for h in G3} | {comp(comp(h, Ci), inv(h)) for h in G3}
fix3 = [g for g in outside if sum(1 for i, j in enumerate(g) if i == j) == 3]
fix3_conj = all(g in conjC for g in fix3)
# G_4 on O_81 and the cancellation outside pi^-1(N_3)
O81, ix81, P81 = orbit(81)
G4 = close([P81["L"], P81["R"]], len(O81))
proj81 = [ix27[tuple(c % 27 for c in v)] for v in O81]
outside4, canc4 = 0, True
for g in G4:
    h = induced(g, proj81, len(O27))
    if h in N3:
        continue
    outside4 += 1
    if sum(1 for i, j in enumerate(g) if i == j) != fixQ6(h):
        canc4 = False
# eta: G_3 -> mu_6 with eta(C) = w, eta(sigma) = -1, so eta(L) = -w^-1, eta(R) = -w (exponents mod 6: w = 2, -1 = 3)
eta = {tuple(range(len(O27))): 0}
dq = deque([tuple(range(len(O27)))])
gexp = {"L": (3 - 2) % 6, "R": (3 + 2) % 6}
eta_ok = True
while dq:
    a = dq.popleft()
    for k in ("L", "R"):
        b = comp(tuple(P27[k]), a)
        e = (eta[a] + gexp[k]) % 6
        if b in eta:
            eta_ok &= eta[b] == e
        else:
            eta[b] = e; dq.append(b)
eta_ok &= eta[Cg] == 2 and all(eta[g] == 0 for g in D3)
chiB_ok = all((sum(1 for i, j in enumerate(g) if i == j) - fixQ6(g)) == 0 or eta[g] == 0 for g in G3)
abp, sizes = {}, {}
for p in (5, 7):
    Op, _, Pp = orbit(p)
    from sympy.combinatorics import Permutation, PermutationGroup
    Gp = PermutationGroup([Permutation(list(Pp["L"])), Permutation(list(Pp["R"]))])
    abp[p] = int(Gp.order() // Gp.derived_subgroup().order())
    sizes[p] = (len(Op), len(orbit(9 * p)[0]), len(orbit(27 * p)[0]))
goursat = all(sizes[p][1] == 8 * sizes[p][0] and sizes[p][2] == 72 * sizes[p][0] for p in (5, 7))
show("E1 |G_3|, |[G_3,G_3]|, |V_4 K_3|, |N_3|, |Q_6|, |Fix_Q6(C)|; cancellation on G_3 \\ N_3 (count), fix-3 elements (count, all "
     "conjugate to C^+-1); on G_4 \\ pi^-1(N_3) (count); eta well defined with B_k twisted by eta equal to B_k; |G_p^ab| and "
     "(|O_p|, |O_9p|, |O_27p|), p = 5, 7:",
     (len(G3), len(D3), len(V4K3), len(N3), len(blocks), fixQ6C, (canc3, len(outside)), (len(fix3), fix3_conj),
      (canc4, outside4), bool(eta_ok and chiB_ok), abp, sizes),
     (len(G3), len(D3), len(V4K3), len(N3), len(blocks), fixQ6C) == (216, 36, 36, 12, 6, 3) and canc3 and len(outside) == 204
     and len(fix3) == 48 and fix3_conj and canc4 and outside4 == 1836 and eta_ok and chiB_ok and abp == {5: 2, 7: 2} and goursat)


def pairing(n):
    O, ix, P = orbit(n)
    N = len(O)
    c_ = P["C"]; ci_ = np.argsort(c_)
    Lp = P["L"]; Li = np.argsort(Lp); Rp = P["R"]
    second = Li
    W = np.zeros((N, N), dtype=np.int64)
    cj, cij = np.arange(N), np.arange(N)
    for j in range(3):
        for g in (Lp, second):
            h = cj[g[cij]]                        # C^j o g o C^-j as a map x -> h[x]
            np.add.at(W, (h, np.arange(N)), 1)
        cj, cij = c_[cj], cij[ci_]
    Cperm = P["C"]
    orbs, seen = [], set()
    for x in range(N):
        if x in seen:
            continue
        o = [x]
        y = Cperm[x]
        while y != x:
            o.append(y); y = Cperm[y]
        seen |= set(o); orbs.append(o)
    # H_0: indicator of each C-orbit
    oid = {x: k for k, o in enumerate(orbs) for x in o}
    W0 = np.zeros((len(orbs), len(orbs)), dtype=np.int64)
    for k, o in enumerate(orbs):
        v = W[:, o].sum(axis=1)
        for k2, o2 in enumerate(orbs):
            W0[k2, k] = v[o2[0]]
    # H_ch: for each 3-orbit (x, Cx, C^2 x), u1 = e_x - e_Cx, u2 = e_Cx - e_C2x; coordinates c1 = v_x, c2 = v_x + v_Cx
    tri = [o for o in orbs if len(o) == 3]
    cols = []
    for o in tri:
        for (p_, q_) in ((o[0], o[1]), (o[1], o[2])):
            v = W[:, p_] - W[:, q_]
            cols.append([c for oo in tri for c in (v[oo[0]], v[oo[0]] + v[oo[1]])])
    Wch = np.array(cols, dtype=np.int64).T
    c0 = flint.fmpz_mat(W0.tolist()).charpoly()
    cch = flint.fmpz_mat(Wch.tolist()).charpoly()
    _, fac_ch = cch.factor()
    _, fac_0 = c0.factor()
    m0 = {tuple(int(c) for c in f.coeffs()): m for f, m in fac_0}
    paired, d1, odd = 0, len(tri), False
    paired_factors = []
    for f, m in fac_ch:
        if m % 2:
            odd = True
        mg = m // 2
        d = f.degree()
        coeffs = [int(c) for c in f.coeffs()]                 # low to high
        ft = list(coeffs) if CONTROL else [c * 2 ** (d - k) for k, c in enumerate(coeffs)]   # 2^d f(x/2)
        from math import gcd
        gg = 0
        for c in ft:
            gg = gcd(gg, c)
        ft = [c // gg for c in ft]
        if ft[-1] < 0:
            ft = [-c for c in ft]
        mm = m0.get(tuple(ft), 0)
        k = min(mg, mm)
        paired += d * k
        if k:
            paired_factors += [str(f)] * k
    return d1, paired, d1 - paired, odd, sorted(paired_factors)


res = {n: pairing(n) for n in (45, 63, 135, 189)}
want63 = sorted(["x^2 + (-1)", "x^2 + (-1)", "x^2 + (-2)*x + (-1)", "x^2 + 2*x + (-1)"])
alt63 = sorted(["x + (-1)", "x + (-1)", "x + 1", "x + 1", "x^2 + (-2)*x + (-1)", "x^2 + 2*x + (-1)"])
show("E2 (d_1, paired, unpaired) on O_45, O_63, O_135, O_189; O_63's paired factors:",
     ({n: res[n][:3] for n in res}, res[63][4]),
     res[45][1] == 4 and res[63][1] == 8 and res[189][:3] == (671, 663, 8) and res[135][2] == 10
     and not any(res[n][3] for n in res))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
