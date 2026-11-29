#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0073. With the card's own generators C(x,y,z) = (y,z,x), sigma(x,y,z) = (y,x,xy - z), L = C sigma,
R = sigma C, X = L^-1 R, K_p = L R^-1 L^-1 R L^-1 R: the groups G_k on (3,3,3)'s orbit mod 27, 81, 243, the bundles B_j and B_{j,m} from
coset representatives, the charged trace towers Delta_r = Tr_{q=1}(W_6^r) - Tr_{q=2}(W_6^r); the Z/3 Weil factors of L_15 and L'_15;
the intertwiner dimensions; the theta-series Gram matrices and the Jarlskog invariant J. numpy, scipy, sympy, mpmath, the standard library.

    python3 relays/claims/banking/code/sm2_Q0073_markers.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0073_markers.py --control  # kappa = 0 and K_p's character conjugated: J and the tower assignment must fail
"""
import cmath, math, sys
from collections import Counter
import numpy as np
import scipy.sparse as sps
import mpmath as mp
from sympy.combinatorics import Permutation, PermutationGroup
CONTROL = "--control" in sys.argv
W3 = cmath.exp(2j * math.pi / 3)
ok = {}
inv = lambda p: np.argsort(p).astype(np.int32)
cmp = lambda a, b: a[b]                      # (a o b)(i) = a(b(i))

def setup(N):
    Cf = lambda v: (v[1], v[2], v[0]); sf = lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % N)
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for f in (Cf, sf):
            u = f(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    C = np.array([ix[Cf(v)] for v in O], dtype=np.int32); s = np.array([ix[sf(v)] for v in O], dtype=np.int32)
    return O, ix, C, s
def word(P, w):
    out = np.arange(len(P["C"]), dtype=np.int32)
    for g in w: out = cmp(out, P[g])          # w[0] o w[1] o ... : the last letter acts first
    return out
def cosets(P, n, b):
    T = {b: np.arange(n, dtype=np.int32)}; order = [b]; k = 0
    while k < len(order):
        v = order[k]; k += 1
        for g in ("C", "s"):
            u = int(P[g][v])
            if u not in T: T[u] = cmp(P[g], T[v]); order.append(u)
    return T
def stabiliser(P, n, b):
    T = cosets(P, n, b); Ti = {v: inv(t) for v, t in T.items()}
    els = {np.arange(n, dtype=np.int32).tobytes(): np.arange(n, dtype=np.int32)}
    for v in T:
        for g in ("C", "s"):
            u = int(P[g][v]); c = cmp(Ti[u], cmp(P[g], T[v])); els.setdefault(c.tobytes(), c)
    while True:
        new = {}
        for a in list(els.values()):
            for c in list(els.values()):
                d = cmp(a, c)
                if d.tobytes() not in els: new[d.tobytes()] = d
        if not new: break
        els.update(new)
    return T, Ti, list(els.values())

def towers(P, n, T, Ti, Hels, labels):
    gens = [P[g] for g in ("L", "R", "Li", "Ri", "X", "Xi")]
    probe = np.arange(0, n, max(1, n // 60))[:60]
    key = {tuple(h[probe]): h.tobytes() for h in Hels}
    def cocycle(g):
        rows = np.array([int(g[v]) for v in range(n)]); ph = [key[tuple(cmp(Ti[int(g[v])], cmp(g, T[v]))[probe])] for v in range(n)]
        return rows, ph
    cg = [cocycle(g) for g in gens]; cC = cocycle(P["C"]); cs = cocycle(P["s"])
    out = {}
    for name, psi in labels.items():
        mk = lambda c: sps.csc_matrix((np.array([psi[x] for x in c[1]]), (c[0], np.arange(n))), shape=(n, n))
        W = sum(mk(c) for c in cg); Cm = mk(cC); Sm = mk(cs)
        s2 = abs(Sm @ Sm - sps.identity(n)).max(); c3 = abs(Cm @ Cm @ Cm - sps.identity(n)).max()
        C2 = Cm @ Cm; Delta = []
        spec = {}
        for q in range(3):
            Pq = (sps.identity(n, dtype=complex, format="csc") + W3 ** (-q) * Cm + W3 ** (-2 * q) * C2) / 3
            seen = set(); cols = []
            for v in range(n):
                if v in seen: continue
                seen |= {v, int(P["C"][v]), int(P["C"][P["C"][v]])}
                col = Pq[:, v].toarray().ravel()
                if np.linalg.norm(col) > 1e-9: cols.append(col / np.linalg.norm(col))
            Q = sps.csc_matrix(np.array(cols).T)
            H = (Q.conj().T @ W @ Q).toarray()
            spec[q] = np.linalg.eigvalsh((H + H.conj().T) / 2)
        Delta = [int(round(float(np.sum(spec[1] ** r) - np.sum(spec[2] ** r)))) for r in range(7)]
        out[name] = (Delta, s2 < 1e-9 and c3 < 1e-9, spec)
    return out

def build(N, reading):
    O, ix, C, s = setup(N); n = len(O); b = ix[(3, 3, 3)]
    P = {"C": C, "s": s}
    if reading == "corrected":                      # my Q0055 moves: L, R as in B2004, X = C L C^-1
        P["Li"] = cmp(C, s); P["R"] = cmp(s, C); P["L"] = inv(P["Li"]); P["Ri"] = inv(P["R"])
        P["X"] = cmp(cmp(C, P["L"]), inv(C))
    else:
        c = cmp if reading == "right-to-left" else (lambda a, b_: b_[a])
        P["L"] = c(C, s); P["R"] = c(s, C); P["Li"] = inv(P["L"]); P["Ri"] = inv(P["R"])
        P["X"] = c(P["Li"], P["R"])
        P["cmp"] = c
    P["Xi"] = inv(P["X"])
    return O, ix, n, b, P
res = {}
for k, N in ((3, 27), (4, 81), (5, 243)):
    O, ix, n, b, P = build(N, "corrected")
    G = PermutationGroup([Permutation(P["C"].tolist()), Permutation(P["s"].tolist())])
    T, Ti, Hels = stabiliser(P, n, b)
    res[k] = dict(n=n, G=G.order(), H=len(Hels), P=P, T=T, Ti=Ti, Hels=Hels, O=O, ix=ix, b=b)
print("DECISIVE: |O| = %s, |G_k| = %s, |H_k| = %s for k = 3, 4, 5" % ([res[k]["n"] for k in (3, 4, 5)], [res[k]["G"] for k in (3, 4, 5)],
      [res[k]["H"] for k in (3, 4, 5)]))
ok["groups"] = [res[k]["G"] for k in (3, 4, 5)] == [216, 1944, 52488] and [res[k]["H"] for k in (3, 4, 5)] == [3, 3, 9]
want3 = [3, 0, 18, 0, 162, 0, 1458]
def bj_towers(r, P):
    e = np.arange(r["n"], dtype=np.int32)
    a_of = {e.tobytes(): 0, P["C"].tobytes(): 1, cmp(P["C"], P["C"]).tobytes(): 2}
    out = towers(P, r["n"], r["T"], r["Ti"], [np.frombuffer(h, dtype=np.int32) for h in a_of],
                 {j: {h: W3 ** (j * a) for h, a in a_of.items()} for j in range(3)})
    return {j: out[j][0] for j in range(3)}, all(out[j][1] for j in range(3))
# the card as written, both readings of its words, at mod 27 and 243
for reading in ("right-to-left", "left-to-right"):
    O, ix, n, b, P = build(243, reading); c = P["cmp"]
    K = np.arange(n, dtype=np.int32)
    for g in ["L", "Ri", "Li", "R", "Li", "R"]: K = c(K, P[g])
    r3 = dict(res[3]); O3, ix3, n3, b3, P3 = build(27, reading); r3.update(P=P3)
    D3, _ = bj_towers(r3, P3)
    print("DECISIVE: as written, read %s: K_p = L R^-1 L^-1 R L^-1 R fixes (3,3,3) mod 243: %s; X(3,3,3) = %s; Delta_r on B_1 at mod 27: %s"
          % (reading, int(K[b]) == b, O[int(P["X"][b])], D3[1]))
good = True; s2all = True
for k in (3, 4):
    D_, s2 = bj_towers(res[k], res[k]["P"]); s2all &= s2
    print("DECISIVE: corrected moves, mod %d: Delta_r (r = 0..6) on B_0, B_1, B_2: %s" % (3 ** k, [D_[j] for j in range(3)]))
    good &= D_[0] == [0] * 7 and sorted([D_[1], D_[2]]) == sorted([want3, [-x for x in want3]])
r = res[5]; P = r["P"]; n = r["n"]; e = np.arange(n, dtype=np.int32); O = r["O"]
O81 = {v: i for i, v in enumerate(sorted({tuple(t % 81 for t in v) for v in O}))}
redix = np.array([O81[tuple(t % 81 for t in v)] for v in O])
kern = [h for h in r["Hels"] if np.array_equal(redix[h], redix) and not np.array_equal(h, e)]
Kp = kern[0]
ab = {}
for a in range(3):
    for bb in range(3):
        g = e.copy()
        for _ in range(a): g = cmp(P["C"], g)
        for _ in range(bb): g = cmp(Kp, g)
        ab[g.tobytes()] = (a, bb)
sg = -1 if CONTROL else 1
out = towers(P, n, r["T"], r["Ti"], r["Hels"], {(j, m): {h: W3 ** (j * a + sg * m * bq) for h, (a, bq) in ab.items()} for j in range(3) for m in range(3)})
D5 = {jm: out[jm][0] for jm in out}; s2all &= all(out[jm][1] for jm in out)
for j in range(3):
    print("DECISIVE: corrected moves, mod 243 (K_p a generator of ker(G_5 -> G_4) in H_5): Delta_r on B_{%d,0}, B_{%d,1}, B_{%d,2}: %s"
          % (j, j, j, [D5[(j, m)] for m in range(3)]))
dual = all(D5[((-j) % 3, (-m) % 3)] == [-x for x in D5[(j, m)]] for j in range(3) for m in range(3))
print("DECISIVE: sigma^2 = I and C^3 = I on every bundle: %s; Delta(B_{-j,-m}) = -Delta(B_{j,m}) on all nine: %s" % (s2all, dual))
good &= len(ab) == 9 and dual and s2all and D5[(0, 0)] == [0] * 7 and sorted([D5[(1, 0)], D5[(2, 0)]]) == sorted([want3, [-x for x in want3]]) \
        and sorted([D5[(0, 1)], D5[(0, 2)]]) == sorted([[0, 0, 0, 0, 36, 0, 324], [0, 0, 0, 0, -36, 0, -324]]) \
        and sorted([D5[(1, 1)], D5[(1, 2)]]) == sorted([[3, 0, 18, 0, 90, 0, 486], [3, 0, 18, 0, 126, 0, 810]])
ok["towers_corrected"] = good
kappa = abs(D5[(0, 1)][4]) / (72 + 36)
print("   kappa_ch = |Delta_4(B_{0,1})| / 108 = %s" % kappa)

# the Z/3 Weil factors
w = cmath.exp(2j * math.pi / 3)
Pf = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex)
def factor(sgn):
    T = np.diag([1, w ** (2 if sgn == 2 else 1), w ** (2 if sgn == 2 else 1)])
    S = np.array([[(1j if sgn == 2 else -1j) / math.sqrt(3) * w ** ((-a * c) if sgn == 2 else (a * c)) for c in range(3)] for a in range(3)])
    return T, S
wf = {}
for name, sgn in (("L_15", 2), ("L'_15", 1)):
    T, S = factor(sgn)
    wf[name] = (np.allclose(S @ S, -Pf), np.allclose(np.linalg.matrix_power(S @ T, 3), -Pf), T, S)
F3 = np.array([[w ** (a * c) for c in range(3)] for a in range(3)]) / math.sqrt(3)
Dch = F3.conj().T @ np.diag([0, 1, -1]) @ F3
Sh = np.roll(np.eye(3), 1, axis=0)
alt = [np.allclose(Dch, (1j / math.sqrt(3)) * (X_ - np.linalg.inv(X_))) for X_ in (Sh, Sh.T)]
anti = np.allclose(Dch @ Pf + Pf @ Dch, 0)
print("DECISIVE: S^2 = -P_flip and (ST)^3 = -P_flip for L_15, L'_15: %s; D_ch = F_3^H diag(0,1,-1) F_3 equals (i/sqrt 3)(T_3 - T_3^-1) "
      "for T_3 the cyclic shift (or its inverse): %s; {D_ch, P_flip} = 0: %s" % ([wf[k][:2] for k in wf], alt, anti))
ok["weil"] = all(all(wf[k][:2]) for k in wf) and any(alt) and anti

# intertwiners at mod 27: SL(2, Z) -> G_3 by S -> sigma, T -> sigma C (so that ST -> C)
r = res[3]; P = r["P"]; n = r["n"]; e = np.arange(n, dtype=np.int32)
a_of = {e.tobytes(): 0, P["C"].tobytes(): 1, cmp(P["C"], P["C"]).tobytes(): 2}
probe = np.arange(n)
key = {tuple(np.frombuffer(h, dtype=np.int32)): h for h in a_of}
def rep(g, j):
    M = np.zeros((n, n), dtype=complex)
    for v in range(n):
        u = int(g[v]); c = cmp(r["Ti"][u], cmp(g, r["T"][v])); M[u, v] = W3 ** (j * a_of[key[tuple(c)]])
    return M
homs = {}
for name in wf:
    T, S = wf[name][2], wf[name][3]
    vm = np.array([0, 1, -1]) / math.sqrt(2)
    tch = (vm.conj() @ T @ vm); sch = (vm.conj() @ S @ vm)
    dims = []
    for j in range(3):
        Sg, Tg = rep(P["s"], j), rep(cmp(P["s"], P["C"]), j)
        A = np.vstack([Sg - sch * np.eye(n), Tg - tch * np.eye(n)])
        dims.append(int(n - np.linalg.matrix_rank(A, tol=1e-8)))
    homs[name] = (complex(np.round(sch, 9)), complex(np.round(tch, 9)), dims)
print("DECISIVE: H_3^- (odd vector): (S, T) eigenvalues and dim Hom into B_0, B_1, B_2 at mod 27 under S -> sigma, T -> sigma C: %s; "
      "H_3^+ has S^2 = -I, so Hom into any B_j (where sigma^2 = I) is 0" % homs)
ok["hom"] = homs["L_15"][2] == [0, 0, 1] and homs["L'_15"][2] == [0, 1, 0]

# theta-series Gram matrices and J
mp.mp.dps = 45
def gram(Q, tau):
    a, b_, c = Q
    g = (mp.mpf(2 * c) / 15, mp.mpf(-b_) / 15)
    def theta(rr):
        tot = mp.mpc(0)
        for x in range(-12, 13):
            for y in range(-12, 13):
                vx, vy = x + rr * g[0], y + rr * g[1]
                tot += mp.exp(2j * mp.pi * tau * (a * vx * vx + b_ * vx * vy + c * vy * vy))
        return tot
    th = {rr: theta(rr) for rr in range(15)}
    M = mp.matrix(3, 5)
    for a3 in range(3):
        for a5 in range(5): M[a3, a5] = th[(10 * a3 + 6 * a5) % 15]
    return M * M.H
def J(Hu, Hd):
    Cm = Hu * Hd - Hd * Hu
    eu = sorted(mp.eighe(Hu)[0]); ed = sorted(mp.eighe(Hd)[0])
    du = (eu[1] - eu[0]) * (eu[2] - eu[0]) * (eu[2] - eu[1]); dd = (ed[1] - ed[0]) * (ed[2] - ed[0]) * (ed[2] - ed[1])
    return -mp.im(mp.det(Cm)) / (2 * du * dd)
tau = mp.mpc(mp.mpf(1) / 5, mp.mpf(3) / 2)
H1, H2 = gram((1, 1, 4), tau), gram((2, 1, 2), tau)
Dm = mp.matrix(Dch.tolist())
kap = mp.mpf(0) if CONTROL else mp.mpf(1) / 3
K = mp.eye(3) + kap * Dm
U = mp.expm(1j * kap * Dm)
Jraw = J(H1, H2)
variants = {"H_u = B H(L_15) B^dag, H_d = H(L'_15)": lambda B: J(B * H1 * B.H, H2),
            "H_u = H(L_15), H_d = B H(L'_15) B^dag": lambda B: J(H1, B * H2 * B.H)}
vals = {name: (f(K), f(U)) for name, f in variants.items()}
print("DECISIVE: J with no bridge: %s; with the bridges K_spin, U_spin at kappa = 1/3, tau = 1/5 + 3i/2: %s"
      % (mp.nstr(Jraw, 6), {k: (mp.nstr(v[0], 13), mp.nstr(v[1], 13)) for k, v in vals.items()}))
match = [k for k, v in vals.items() if abs(v[0] - mp.mpf("0.007462751934")) < 1e-11 and abs(v[1] - mp.mpf("0.002567502350")) < 1e-11]
print("DECISIVE: readings that give the card's J = 0.007462751934 and 0.002567502350: %s" % match)
ok["J"] = abs(Jraw) < mp.mpf(10) ** -38 and bool(match)
print("NOT COMPUTED: the three-lock vanishing at Re(tau) = 0 and kappa = 0 beyond this point, the Haar U(3) invariance, the mirror and "
      "P_flip parities of J, and the GF(1009)/GF(1033) ranks (my ranks are over C)")
print("RESULT: %s" % ", ".join("%s %s" % (k_, "holds" if v else "fails") for k_, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
