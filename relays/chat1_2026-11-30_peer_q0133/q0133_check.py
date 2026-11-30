#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0133 (fam3-v1-high-03): a second computation in other code. It imports
nothing of the producer's and reads no file of theirs, nor any file of the card it verifies (SM-R614). The 27's
charge table it compares with is main's, B1303's b1303_zprime.py at origin/main, copied below (main's .py is readable).

    python3 relays/chat1_2026-11-30_peer_q0133/q0133_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-30_peer_q0133/q0133_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-30_peer_q0133/q0133_check.py --plant F3   # one plant alone (F1-F7); exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. It read the card through the mask (its multiplet table and several counts are masked).
By hand before writing this: eta = (3 chi - 5 psi)/4 on main's table gives L and H_d the same (Y, eta) = (-1/2, 1),
so no element of the torus spanned by the SM Cartan and eta can tell them apart. It has not seen SM-R614 or Q0022.
This seat is not blind to the mass ratios (W-L1); nothing here touches them.

THE DEFINITIONS USED: the card's, as this seat's masked copy shows them. Bourbaki E_6: A_ii = 2, A_ij = -1 on the edges
(1,3), (3,4), (4,2), (4,5), (5,6). Roots in simple-root coordinates c, Dynkin labels d_i = sum_j c_j A_ji; weights in
Dynkin labels mu; Cartan elements x in the coroot basis, pairing mu . x = sum mu_i x_i; a root alpha_j commutes with x
iff (A x)_j = 0. This seat generates the 72 roots and the 27 weights as Weyl orbits (of the simple roots, and of
(1, 0, 0, 0, 0, 0)), not by string lowering. psi = 3 A^-1 e_1. chi: chi_1 = 0, (A chi)_j = 0 for j = 3..6, chi(w_nu^c)
= -5 with w_nu^c the unique psi = +1 weight with mu_3 = .. = mu_6 = 0. Y: Y_1 = Y_2 = 0, (A Y)_j = 0 for j = 3, 5, 6,
Y(w_e^c) = 1 with w_e^c the unique weight with psi = 1, chi = -1, mu_3 = mu_5 = mu_6 = 0. eta = (3 chi - 5 psi)/4.
V_SM = span(e_3, e_5, e_6, Y) (this seat's reading of the masked "span_R(e_#, e_#, e_#, Y)": the coroots of SU(2) =
{3} and SU(3) = {5, 6}, and Y), V_5 = V_SM + R eta, V_6 = R^6. The residual of a vev weight matrix W on V:
{x in V : W x in Z^m} / ((V cap ker W) + (V cap Z^6)); its order is computed here as the product of the nonzero
invariant factors of W L^T, L a basis of V cap Z^6 (an equal index: the column lattice of W L^T in its rational span).
A matter parity is x in V modulo V cap Z^6 with (A x)_j in Z for j = 3, 5, 6, w . x in Z on H_u, H_d and the vev set,
w . x in 1/2 + Z on Q, u^c, d^c, L, e^c; counted exactly by a Smith decomposition. The stabiliser of a weight set W:
Cartan dimension 6 - rank W plus the roots with sum_i w_i c_i = 0 for every w in W. The E5 census: h in F_2^6 with
h . w_nu^c = h . w_N = 0 mod 2; commuting if (A h)_j = 0 mod 2 for j = 3, 5, 6; a hit if moreover h . w is odd on every
weight of Q, u^c, d^c, L, e^c and even on every weight of H_u, H_d (and the two vevs, by the first condition).

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if F1 to F7
all hold:
  F1. 72 roots and 27 weights.
  F2. psi = (4, 3, 5, 6, 4, 2), taking the values -2, 1, 4 on 10, 16, 1 weights, the 4 on w_N = (1, 0, 0, 0, 0, 0);
      w_nu^c = (1, -1, 0, 0, 0, 0) unique and chi = (0, 5, 3, 6, 4, 2); w_e^c = (1, 1, 0, -1, 0, 0) unique and
      Y = (0, 0, -1/2, -1, -2/3, -1/3); eta = (-5, 0, -4, -3, -2, -1) with eta(w_nu^c) = eta(w_N) = -5; and
      eta/5 - ((3/5) Y - (1/2) e_3) = (-1, 0, 0, 0, 0, 0).
  F3. The 27 split by (Y, psi, chi) into the 11 multiplets of main's B1303 table, with its state counts; and L and H_d
      have the same (Y, eta).
  F4. The residual has order 1 for the vev sets {nu^c}, {N}, {nu^c, N}, in V_5 and in V_6.
  F5. Matter parities: 0 in V_5 for each of the three vev sets; in V_6, 20, 0, 0 for {N}, {nu^c}, {nu^c, N}.
  F6. Stabilisers (dim, rank, roots): (45, 5, 40) for {N} and for {nu^c}, (24, 4, 20) for {nu^c, N}; and
      w_N - w_nu^c is the Dynkin label of a root.
  F7. The E5 census: 16 vectors, 2 commuting, 0 hits.
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which (V_SM's
  basis, the residual's and the parity's counting, and "commuting" are this seat's readings).
Information lines, outside the verdict: the multiplets' weights, the invariant factors, the parities found.

PRIOR, by hand, before the run: F2 and F3 hold (main's table); F5's 0 in V_5 holds; the rest unknown.

RUNS. Run 1 (9c579b9da) printed F1 to F7 and the verdict; its F1 plant (a Cartan matrix with a cycle, so an infinite
root system) never ended. Run 2 (this version) caps each Weyl orbit at 5000 elements, which changes nothing for E_6
(72 and 27); the condition is unchanged.

NOT CHECKED HERE: the comparison with SM-R614 (not opened); B1303's other results; the card's controls, float
literals and seal history; the string-lowering construction itself (the weights come from a Weyl orbit here).
"""
import itertools
import sys
from fractions import Fraction as Fr

import sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp

PLANTS = {"F1", "F2", "F3", "F4", "F5", "F6", "F7"}
if "--control" in sys.argv:
    PLANT = set(PLANTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
    assert PLANT <= PLANTS
else:
    PLANT = set()

# main's B1303 table (frontier/B1303_the_sm_closings_z_prime/verification/b1303_zprime.py at origin/main, lines 18-23):
# name: (states, colour dim (3 / -3 for 3bar / 1), su2 dim, Y, psi, chi)
MAIN = {'Q': (6, 3, 2, Fr(1, 6), 1, -1), 'u^c': (3, -3, 1, Fr(-2, 3), 1, -1), 'e^c': (1, 1, 1, Fr(1), 1, -1),
        'd^c': (3, -3, 1, Fr(1, 3), 1, 3), 'L': (2, 1, 2, Fr(-1, 2), 1, 3), 'nu^c': (1, 1, 1, Fr(0), 1, -5),
        'H_u': (2, 1, 2, Fr(1, 2), -2, 2), 'D': (3, 3, 1, Fr(-1, 3), -2, 2),
        'H_d': (2, 1, 2, Fr(-1, 2), -2, -2), 'Dbar': (3, -3, 1, Fr(1, 3), -2, -2), 'N': (1, 1, 1, Fr(0), 4, 0)}


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  " + text, flush=True)


def cartan(edges):
    M = sp.zeros(6)
    for i in range(6):
        M[i, i] = 2
    for i, j in edges:
        M[i - 1, j - 1] = M[j - 1, i - 1] = -1
    return M


EDGES = [(1, 3), (3, 4), (4, 2), (4, 5), (5, 6)]
A = cartan(EDGES)


def orbit(start, refl, cap=5000):
    out, st = {start}, [start]
    while st and len(out) <= cap:                         # the cap ends an infinite orbit (run 2: F1's plant)
        v = st.pop()
        for i in range(6):
            w = refl(v, i)
            if w not in out:
                out.add(w)
                st.append(w)
    return out


def roots_and_weights(M):
    def refl_root(c, i):                                 # s_i(c) = c - d_i e_i, d_i = sum_j c_j A_ji
        d = sum(c[j] * M[j, i] for j in range(6))
        return tuple(c[k] - (d if k == i else 0) for k in range(6))

    def refl_weight(mu, i):                              # s_i(mu) = mu - mu_i (row i of A)
        return tuple(mu[k] - mu[i] * M[i, k] for k in range(6))
    R = set()
    for i in range(6):
        R |= orbit(tuple(1 if k == i else 0 for k in range(6)), refl_root)
        if len(R) > 1000:
            break
    W = orbit((1, 0, 0, 0, 0, 0), refl_weight) if len(R) <= 1000 else set()
    return R, sorted(W)


ROOTS, W27 = roots_and_weights(A)


def dot(mu, x):
    return sum(Fr(int(mu[i])) * Fr(x[i]) for i in range(6))


def solve_line(conds_rows, norm_mu, value):
    """the x with the given homogeneous rows (each a 6-vector) and mu . x = value at norm_mu"""
    M = sp.Matrix(conds_rows)
    ns = M.nullspace()
    assert len(ns) == 1, len(ns)
    v = ns[0]
    s = sum(norm_mu[i] * v[i] for i in range(6))
    return tuple(Fr(str(sp.nsimplify(value * v[i] / s))) for i in range(6))


def lattice_basis(V):
    """an integral basis of span_Q(V) cap Z^6 (rows), by a Smith decomposition of the annihilator"""
    B = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in v] for v in V])
    ann = B.nullspace()
    if not ann:
        return [tuple(1 if k == i else 0 for k in range(6)) for i in range(6)]
    C = sp.Matrix.hstack(*ann).T
    den = sp.ilcm(*[sp.fraction(x)[1] for x in C])
    C = (C * den).applyfunc(int)
    D, U, Vm = smith_normal_decomp(C, domain=sp.ZZ)
    r = sum(1 for i in range(min(D.shape)) if D[i, i] != 0)
    return [tuple(int(Vm[k, j]) for k in range(6)) for j in range(r, 6)]


def nonzero_factors_product(M):
    D = sp.matrices.normalforms.smith_normal_form(M, domain=sp.ZZ)
    p = 1
    for i in range(min(D.shape)):
        if D[i, i] != 0:
            p *= abs(int(D[i, i]))
    return p


def count_solutions(Mrows, targets):
    """the number of c in (R/Z)^k with M c = t mod Z^n (None if infinite)"""
    M = sp.Matrix(Mrows)
    n, k = M.shape
    D, U, Vm = smith_normal_decomp(M, domain=sp.ZZ)
    t = sp.Matrix([sp.Rational(x.numerator, x.denominator) for x in targets])
    Ut = U * t
    d = [D[i, i] if i < min(n, k) else 0 for i in range(n)]
    if any(d[i] == 0 and sp.Rational(Ut[i]).q != 1 for i in range(n)):
        return 0                                          # inconsistent
    if n < k or any(d[i] == 0 for i in range(k)):
        return None                                       # a free direction
    total = 1
    for i in range(k):
        total *= abs(int(d[i]))
    return total


def main():
    res = {}
    if "F1" in PLANT:                                     # wrong on purpose (F1): the edge (4, 2) read as (4, 1)
        R1, W1 = roots_and_weights(cartan([(1, 3), (3, 4), (4, 1), (4, 5), (5, 6)]))
    else:
        R1, W1 = ROOTS, W27
    res["F1"] = len(R1) == 72 and len(W1) == 27
    say("F1 roots %d, weights %d: %s" % (len(R1), len(W1), res["F1"]))
    psi = tuple(Fr(str(x)) for x in (3 * A.inv() * sp.Matrix([1, 0, 0, 0, 0, 0])))
    pv = {mu: dot(mu, psi) for mu in W27}
    cnt = {v: sum(1 for m in W27 if pv[m] == v) for v in (-2, 1, 4)}
    wN = [m for m in W27 if pv[m] == 4]
    nuc = [m for m in W27 if pv[m] == 1 and all(m[j] == 0 for j in (2, 3, 4, 5))]
    rows_chi = [[1, 0, 0, 0, 0, 0]] + [list(A.row(j)) for j in (2, 3, 4, 5)]
    chi = solve_line(rows_chi, nuc[0], -5) if len(nuc) == 1 else None
    cv = {mu: dot(mu, chi) for mu in W27} if chi else {}
    ec = [m for m in W27 if pv[m] == 1 and cv.get(m) == -1 and all(m[j] == 0 for j in (2, 4, 5))]
    rows_y = [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0]] + [list(A.row(j)) for j in (2, 4, 5)]
    Y = solve_line(rows_y, ec[0], 1) if len(ec) == 1 else None
    sg = 1 if "F2" in PLANT else -1                      # wrong on purpose (F2): eta = (3 chi + 5 psi)/4
    eta = tuple((3 * chi[i] + sg * 5 * psi[i]) / 4 for i in range(6)) if chi else None
    shift = tuple(eta[i] / 5 - (Fr(3, 5) * Y[i] - (Fr(1, 2) if i == 2 else 0)) for i in range(6)) if Y else None
    res["F2"] = (psi == (4, 3, 5, 6, 4, 2) and cnt == {-2: 10, 1: 16, 4: 1} and wN == [(1, 0, 0, 0, 0, 0)]
                 and nuc == [(1, -1, 0, 0, 0, 0)] and chi == (0, 5, 3, 6, 4, 2) and ec == [(1, 1, 0, -1, 0, 0)]
                 and Y == (0, 0, Fr(-1, 2), -1, Fr(-2, 3), Fr(-1, 3)) and eta == (-5, 0, -4, -3, -2, -1)
                 and dot(nuc[0], eta) == -5 and dot(wN[0], eta) == -5 and shift == (-1, 0, 0, 0, 0, 0))
    say("F2 psi %s (values %s), w_N %s; w_nu^c %s, chi %s; w_e^c %s, Y %s; eta %s, at nu^c and N %s, %s; eta/5 - "
        "((3/5) Y - e_3/2) = %s: %s" % (list(psi), cnt, wN, nuc, chi and list(chi), ec, Y and [str(x) for x in Y],
                                       eta and [str(x) for x in eta], dot(nuc[0], eta), dot(wN[0], eta),
                                       shift and [str(x) for x in shift], res["F2"]))
    table = dict(MAIN)
    if "F3" in PLANT:                                     # wrong on purpose (F3): L's Y read as +1/2
        table['L'] = (2, 1, 2, Fr(1, 2), 1, 3)
    groups = {}
    for m in W27:
        groups.setdefault((dot(m, Y), pv[m], cv[m]), []).append(m)
    match, mult = True, {}
    for name, (st, col, su2, y, p, c) in table.items():
        g = groups.get((y, p, c), [])
        mult[name] = g
        match = match and len(g) == st and st == abs(col) * su2
    match = match and sum(len(g) for g in mult.values()) == 27 and len(groups) == 11
    etaof = {n: dot(mult[n][0], eta) for n in mult if mult[n]}
    lhd = bool(mult['L'] and mult['H_d']) and dot(mult['L'][0], Y) == dot(mult['H_d'][0], Y) \
        and etaof.get('L') == etaof.get('H_d')
    for n in mult:
        info("%s: %d weights, (Y, psi, chi, eta) = (%s, %s, %s, %s)" % (
            n, len(mult[n]), *(str(v) for v in table[n][3:6]), etaof.get(n)))
    res["F3"] = match and lhd
    say("F3 the 27 split into main's eleven multiplets with their counts %s; L and H_d share (Y, eta) %s: %s"
        % (match, lhd, res["F3"]))
    e3, e5, e6 = [tuple(1 if k == j else 0 for k in range(6)) for j in (2, 4, 5)]
    V5 = [e3, e5, e6, Y, eta]
    spaces = {"V_5": lattice_basis(V5), "V_6": [tuple(1 if k == i else 0 for k in range(6)) for i in range(6)]}
    vevs = {"nu^c": [nuc[0]], "N": [wN[0]], "nu^c, N": [nuc[0], wN[0]]}
    resid, ok4 = {}, True
    for sn, Lb in spaces.items():
        for vn, Wv in vevs.items():
            Wm = [[(2 if ("F4" in PLANT and vn == "N") else 1) * int(x) for x in w] for w in Wv]   # (F4): w_N doubled
            M = sp.Matrix(Wm) * sp.Matrix(Lb).T
            o = nonzero_factors_product(M)
            resid[(sn, vn)] = o
            ok4 = ok4 and o == 1
    info("lattice basis of V_5 cap Z^6: %s" % spaces["V_5"])
    res["F4"] = ok4
    say("F4 residual orders %s: %s" % ({"%s {%s}" % k: v for k, v in resid.items()}, res["F4"]))
    odd = ['Q', 'u^c', 'd^c', 'L', 'e^c']
    even = ['H_u', 'H_d']
    if "F5" in PLANT:                                     # wrong on purpose (F5): L read as even
        odd, even = ['Q', 'u^c', 'd^c', 'e^c'], ['H_u', 'H_d', 'L']
    counts = {}
    for sn, Lb in spaces.items():
        for vn, Wv in vevs.items():
            rows, tg = [], []
            Lm = sp.Matrix(Lb).T                          # 6 x k
            for n in odd + even:
                for w in mult[n]:
                    rows.append(list(sp.Matrix([list(w)]) * Lm))
                    tg.append(Fr(1, 2) if n in odd else Fr(0))
            for w in Wv:
                rows.append(list(sp.Matrix([list(w)]) * Lm))
                tg.append(Fr(0))
            for j in (2, 4, 5):
                rows.append(list(A.row(j) * Lm))
                tg.append(Fr(0))
            counts[(sn, vn)] = count_solutions(rows, tg)
    res["F5"] = (all(counts[("V_5", v)] == 0 for v in vevs) and
                 (counts[("V_6", "N")], counts[("V_6", "nu^c")], counts[("V_6", "nu^c, N")]) == (20, 0, 0))
    say("F5 matter parities %s: %s" % ({"%s {%s}" % k: v for k, v in counts.items()}, res["F5"]))

    def stab(Ws):
        rk = sp.Matrix([list(w) for w in Ws]).rank() + (1 if "F6" in PLANT else 0)   # (F6): the rank one too high
        rr = [c for c in ROOTS if all(sum(int(w[i]) * c[i] for i in range(6)) == 0 for w in Ws)]
        return (6 - rk + len(rr), 6 - rk, len(rr))
    st = {vn: stab(Wv) for vn, Wv in vevs.items()}
    labels = {tuple(sum(c[j] * A[j, i] for j in range(6)) for i in range(6)) for c in ROOTS}
    diff = tuple(wN[0][i] - nuc[0][i] for i in range(6))
    res["F6"] = st["N"] == (45, 5, 40) and st["nu^c"] == (45, 5, 40) and st["nu^c, N"] == (24, 4, 20) \
        and diff in labels
    say("F6 stabilisers %s; w_N - w_nu^c = %s a root's labels %s: %s" % (st, diff, diff in labels, res["F6"]))
    tot, com, hit = 0, 0, 0
    for h in itertools.product((0, 1), repeat=6):
        if "F7" not in PLANT and sum(h[i] * nuc[0][i] for i in range(6)) % 2 != 0:   # (F7): this condition dropped
            continue
        if sum(h[i] * wN[0][i] for i in range(6)) % 2 != 0:
            continue
        tot += 1
        if all(sum(A[j, i] * h[i] for i in range(6)) % 2 == 0 for j in (2, 4, 5)):
            com += 1
            par = all(sum(h[i] * w[i] for i in range(6)) % 2 == 1 for n in ['Q', 'u^c', 'd^c', 'L', 'e^c']
                      for w in mult[n]) and all(sum(h[i] * w[i] for i in range(6)) % 2 == 0
                                                for n in ['H_u', 'H_d'] for w in mult[n])
            hit += int(par)
    res["F7"] = (tot, com, hit) == (16, 2, 0)
    say("F7 the E5 census: %d vectors, %d commuting, %d hits: %s" % (tot, com, hit, res["F7"]))
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (F1-F7): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
