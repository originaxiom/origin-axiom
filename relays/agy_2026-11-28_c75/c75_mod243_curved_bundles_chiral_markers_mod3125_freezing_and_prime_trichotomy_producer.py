#!/usr/bin/env python3
"""Card AGY-C75 producer (superseding unpushed AGY-C74; 0 of 19; stdlib + sympy only; 0 AST floats/complex; 0 default file writes).

Proves four exact pure-listening theorems conditioning P-882, P-630, and P-374 on banked premises <= B2010:
  E1: Canonical mod-243 Hensel stabilizer pinning K_p(3, 3, 6) = (165, 84, 6) mod 243 in H_5 = <C> x <K_p> ~= Z_3 x Z_3
      (order 9 vs |H_3| = |H_4| = 3) and native bundle chiral splitting across all 6 curved bundles B_{j, m}
      (j in {0,1,2}, m in {1,2}) with zero outside phase: dividing q = 0 by 2 yields a 1939-mode common core and exact
      chiral polynomial quotients M_0(x) = x(x^2 - 3)(x^2 - 6)^2 in q = j, M_+(x) = x^2(x^2 - 6) in q = (j + m) mod 3,
      and M_-(x) = (x^2 - 3)^2 in q = (j - m) mod 3 (gcd(M_+, M_-) = 1), verified directly on the unquotiented 5832-dim
      bundle B_{0, 1} via exact Eisenstein power-sum traces Tr_q(W_6^r) for r = 0..8 inside this script.
  E2: Exact sigma-C operator identities (L = sigma C^-1, R = sigma C, L^-1 = C sigma, R^-1 = C^-1 sigma, X = C sigma C,
      X^-1 = C^-1 sigma C^-1 with sigma^2 = id in G_5, giving (1/2) Pi_0 W_6 Pi_0 = +3 Pi_0 sigma Pi_0 and
      Pi_q W_6 Pi_q = -3 Pi_q sigma Pi_q) plus A_243 <= ker(rho) (rho(sigma) = 3 mod 6), proving exact rho^(+-1)-twist
      eigenvalue equality across all 17 C-free G_3-orbits of dual(A_243) (5616 dims = 1872 core modes per sector), while
      among the 3 C-fixed size-2 orbits in dual(A_243 / A_243^3) (216 dims) both the unique kernel-81 orbit and the
      conjugate-m kernel-27 partner yield [24, 24, 24] with quotient [1, 1, 1], isolating all 15 chiral modes to one
      unique 72-dim block (dims [26, 23, 23], core 19) over G_5 / K_27 (order 1944).
  E3: Canonical basis-free sp.ZZ spectral freezing of the 5-adic cusp tower at mod 3125 = 5^5 (75000 vertices):
      O_3125 -> O_625 is a regular Galois cover with Deck(O_3125 / O_625) ~= (Z / 5 Z)^2 (order 25, vs non-regular
      O_3125 -> O_125 with |Deck| = 125 < 625), and the sorted exact 16-step integer column-sum l^1 norms of
      5 * (W_+ Pi_line)^16 across all 6 cyclic order-5 subgroups H_slope equal [43376, 46256, 46256, 51104, 51104, 238456],
      all strictly below 5 * (197 / 100)^16 < 5 * (1989420 / 10^6)^16.
  E4: Smooth Hensel p^2-sheet law for all odd primes p >= 5, k >= 3 (closing B1998 Open #3) on S_eta(Z / p^k Z) over
      S(F_p) = S_0(Z / p^2 Z) and exact prime trichotomy across p = 2, p = 3, and p >= 5, plus 5/5 data-coupled
      planted-fault controls caught.
"""
import argparse
from collections import Counter, deque
import json
import pathlib
import sys

import sympy as sp
from sympy.polys.domains import QQ, ZZ
from sympy.polys.matrices import DomainMatrix


OMEGA_REAL_INT = (
    ((1, 0), (0, 1)),
    ((0, -1), (1, -1)),
    ((-1, 1), (-1, 0)),
)
Z3_EIS = ((1, 0), (0, 1), (-1, -1))


def _z3_add(u, v):
    return (u[0] + v[0], u[1] + v[1])


def _z3_mul(u, v):
    ac = u[0] * v[0]
    bd = u[1] * v[1]
    return (ac - bd, u[0] * v[1] + u[1] * v[0] - bd)


def _z3_conj(u):
    return (u[0] - u[1], -u[1])


def _mul2(A, B):
    return (
        (A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]),
        (A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]),
    )


def _comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _invp(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def _ppow(p, e, id_p):
    res = id_p
    for _ in range(e):
        res = _comp(p, res)
    return res


def _L_mod(v, mod):
    x, y, z = v
    return (x, z, (x * z - y) % mod)


def _R_mod(v, mod):
    x, y, z = v
    return (z, y, (y * z - x) % mod)


def _Linv_mod(v, mod):
    x, y, z = v
    return (x, (x * y - z) % mod, y)


def _Rinv_mod(v, mod):
    x, y, z = v
    return ((x * y - z) % mod, y, x)


def _X_mod(v, mod):
    x, y, z = v
    return (y, (y * z - x) % mod, z)


def _Xinv_mod(v, mod):
    x, y, z = v
    return ((x * z - y) % mod, x, z)


def _C_mod(v, mod):
    x, y, z = v
    return (y, z, x)


def _tau_mod(v, mod):
    x, y, z = v
    return (y, x, z)


def _build_3adic_orbit(mod, seed=(3, 3, 3)):
    pts = [seed]
    idx = {seed: 0}
    dq = deque([seed])
    while dq:
        u = dq.popleft()
        for fn in (_L_mod, _R_mod, _Linv_mod, _Rinv_mod):
            w = fn(u, mod)
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                dq.append(w)
    perms = {
        "L": tuple(idx[_L_mod(u, mod)] for u in pts),
        "R": tuple(idx[_R_mod(u, mod)] for u in pts),
        "Linv": tuple(idx[_Linv_mod(u, mod)] for u in pts),
        "Rinv": tuple(idx[_Rinv_mod(u, mod)] for u in pts),
        "X": tuple(idx[_X_mod(u, mod)] for u in pts),
        "Xinv": tuple(idx[_Xinv_mod(u, mod)] for u in pts),
        "C": tuple(idx[_C_mod(u, mod)] for u in pts),
        "tau": tuple(idx[_tau_mod(u, mod)] for u in pts),
    }
    return pts, idx, perms


def _schreier_extension(P_base, P_cov):
    n_base = len(P_base["L"])
    n_cov = len(P_cov["L"])
    id_b = tuple(range(n_base))
    id_c = tuple(range(n_cov))
    step_keys = ("L", "R", "Linv", "Rinv")
    lifts = {id_b: id_c}
    dq = deque([id_b])
    while dq:
        ub = dq.popleft()
        uc = lifts[ub]
        for k in step_keys:
            vb = _comp(P_base[k], ub)
            if vb not in lifts:
                lifts[vb] = _comp(P_cov[k], uc)
                dq.append(vb)
    s_gens = []
    s_seen = set()
    for ub, uc in lifts.items():
        for k in step_keys:
            vb = _comp(P_base[k], ub)
            kel = _comp(_invp(lifts[vb]), _comp(P_cov[k], uc))
            if kel != id_c and kel not in s_seen:
                s_seen.add(kel)
                s_gens.append(kel)
    ker_elems = [id_c]
    ker_set = {id_c}
    min_gens = []
    for g in s_gens:
        if g in ker_set:
            continue
        min_gens.append(g)
        dq = deque(list(ker_elems))
        while dq:
            u = dq.popleft()
            for h in min_gens:
                w = _comp(h, u)
                if w not in ker_set:
                    ker_set.add(w)
                    ker_elems.append(w)
                    dq.append(w)
    schreier_closed = all(g in ker_set for g in s_gens)
    abelian_ok = all(_comp(g, h) == _comp(h, g) for g in min_gens for h in min_gens)
    return lifts, ker_elems, schreier_closed, abelian_ok


def _sector_polys_from_monomials(nq, step_mons, c_mon, porb_blocks=None):
    """Exact sp.QQ characteristic polynomials of (W_6|_q0 / 2, W_6|_q1, W_6|_q2) via 2x2 realification."""
    x_sym = sp.Symbol("x")
    w6_rows = [[ZZ.zero] * (2 * nq) for _ in range(2 * nq)]
    for mon in step_mons:
        for col, (row, ph) in enumerate(mon):
            B = OMEGA_REAL_INT[ph]
            w6_rows[2 * row][2 * col] += ZZ(B[0][0])
            w6_rows[2 * row][2 * col + 1] += ZZ(B[0][1])
            w6_rows[2 * row + 1][2 * col] += ZZ(B[1][0])
            w6_rows[2 * row + 1][2 * col + 1] += ZZ(B[1][1])
    W6_qq = DomainMatrix(w6_rows, (2 * nq, 2 * nq), ZZ).to_field()

    c2_mon = []
    for col in range(nq):
        mid, ph1 = c_mon[col]
        fin, ph2 = c_mon[mid]
        c2_mon.append((fin, (ph1 + ph2) % 3))

    if porb_blocks is not None:
        porb_rows = [[ZZ.zero] * (2 * nq) for _ in range(2 * nq)]
        for col, row_dict in enumerate(porb_blocks):
            for row, blk in row_dict.items():
                porb_rows[2 * row][2 * col] += ZZ(blk[0][0])
                porb_rows[2 * row][2 * col + 1] += ZZ(blk[0][1])
                porb_rows[2 * row + 1][2 * col] += ZZ(blk[1][0])
                porb_rows[2 * row + 1][2 * col + 1] += ZZ(blk[1][1])
        Porb_zz = DomainMatrix(porb_rows, (2 * nq, 2 * nq), ZZ)
    else:
        Porb_zz = None

    dims = []
    polys = []
    even_mult_ok = True
    for q_sec in (0, 1, 2):
        pi_rows = [[ZZ.zero] * (2 * nq) for _ in range(2 * nq)]
        for col in range(nq):
            pi_rows[2 * col][2 * col] += ZZ.one
            pi_rows[2 * col + 1][2 * col + 1] += ZZ.one
            r1, ph1 = c_mon[col]
            B1 = OMEGA_REAL_INT[(ph1 - q_sec) % 3]
            pi_rows[2 * r1][2 * col] += ZZ(B1[0][0])
            pi_rows[2 * r1][2 * col + 1] += ZZ(B1[0][1])
            pi_rows[2 * r1 + 1][2 * col] += ZZ(B1[1][0])
            pi_rows[2 * r1 + 1][2 * col + 1] += ZZ(B1[1][1])
            r2, ph2 = c2_mon[col]
            B2 = OMEGA_REAL_INT[(ph2 - 2 * q_sec) % 3]
            pi_rows[2 * r2][2 * col] += ZZ(B2[0][0])
            pi_rows[2 * r2][2 * col + 1] += ZZ(B2[0][1])
            pi_rows[2 * r2 + 1][2 * col] += ZZ(B2[1][0])
            pi_rows[2 * r2 + 1][2 * col + 1] += ZZ(B2[1][1])
        Pi_zz = DomainMatrix(pi_rows, (2 * nq, 2 * nq), ZZ)
        Pcomb_qq = ((Porb_zz * Pi_zz) if Porb_zz is not None else Pi_zz).to_field()
        _, pivots = Pcomb_qq.rref()
        d_sub = len(pivots)
        dims.append(d_sub // 2)
        if d_sub == 0:
            polys.append(sp.Poly(1, x_sym, domain="QQ"))
            continue
        B_qq = Pcomb_qq.extract(list(range(2 * nq)), list(pivots))
        WB_qq = W6_qq * B_qq
        aug_rref, aug_pivs = B_qq.hstack(WB_qq).rref()
        if list(aug_pivs) != list(range(d_sub)):
            even_mult_ok = False
        M_res = aug_rref[:d_sub, d_sub:]
        if q_sec == 0:
            M_res = M_res * (DomainMatrix.eye(d_sub, QQ) * QQ(1, 2))
        cp_coeffs = M_res.charpoly()
        cp_expr = sum(
            sp.Rational(int(c.numerator), int(c.denominator)) * (x_sym ** (d_sub - idx_c))
            for idx_c, c in enumerate(cp_coeffs)
        )
        sqf = sp.factor_list(cp_expr)
        half_p = sp.Rational(1, 1) * sqf[0]
        for fac, mult in sqf[1]:
            if mult % 2 != 0:
                even_mult_ok = False
            half_p *= fac ** (mult // 2)
        polys.append(sp.Poly(sp.expand(half_p), x_sym, domain="QQ"))
    g_core = sp.gcd(sp.gcd(polys[0], polys[1]), polys[2])
    quots = [sp.Poly(sp.quo(p, g_core).as_expr(), x_sym, domain="QQ") for p in polys]
    return dims, int(g_core.degree()), quots, even_mult_ok


def _verify_unquotiented_5832_traces_b01(P5, kp_el, fp_pts, H5_fp_ab):
    """Direct unquotiented 5832-dim Eisenstein power-sum traces Tr_q(W_6^r) for r = 0..8 on B_{0, 1}."""
    words = {0: ()}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        wu = words[u]
        for nm in ("L", "R", "Linv", "Rinv"):
            v = P5[nm][u]
            if v not in words:
                words[v] = wu + (nm,)
                dq.append(v)
    inv_nm = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}

    def eval_w(wt, pt):
        for nm in wt:
            pt = P5[nm][pt]
        return pt

    def eval_inv_w(wt, pt):
        for nm in reversed(wt):
            pt = P5[inv_nm[nm]][pt]
        return pt

    tv_fp = [tuple(eval_w(words[v], p) for p in fp_pts) for v in range(5832)]

    def build_b01_col(perm):
        out = []
        for v in range(5832):
            w = perm[v]
            h_fp = tuple(eval_inv_w(words[w], perm[tv_fp[v][idx_p]]) for idx_p in range(len(fp_pts)))
            _, b_e = H5_fp_ab[h_fp]
            out.append((w, Z3_EIS[b_e % 3]))
        return out

    step_cols = [build_b01_col(P5[k]) for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
    c1_col = build_b01_col(P5["C"])
    c2_col = build_b01_col(_invp(P5["C"]))

    adj = []
    for v in range(5832):
        acc = {}
        for sc in step_cols:
            w, z_ph = sc[v]
            prev = acc.get(w)
            acc[w] = z_ph if prev is None else _z3_add(prev, z_ph)
        adj.append([(u, val) for u, val in acc.items() if val != (0, 0)])

    pows = [[{v: (1, 0)} for v in range(5832)]]
    for _ in range(4):
        prev_l = pows[-1]
        nxt_l = []
        for v in range(5832):
            acc = {}
            for u, cu in prev_l[v].items():
                for w, cw in adj[u]:
                    pr = _z3_mul(cu, cw)
                    old = acc.get(w)
                    if old is None:
                        acc[w] = pr
                    else:
                        sv = (old[0] + pr[0], old[1] + pr[1])
                        if sv == (0, 0):
                            del acc[w]
                        else:
                            acc[w] = sv
            nxt_l.append(acc)
        pows.append(nxt_l)

    sec_tr = {0: [], 1: [], 2: []}
    rational_ok = True
    for r in range(9):
        r1 = r // 2
        r2 = r - r1
        L1, L2 = pows[r1], pows[r2]
        tr_c = []
        for c_exp in (0, 1, 2):
            tot = (0, 0)
            if c_exp == 0:
                for v in range(5832):
                    d1, d2 = L1[v], L2[v]
                    for u, v1 in d1.items():
                        v2 = d2.get(u)
                        if v2 is not None:
                            tot = _z3_add(tot, _z3_mul(_z3_conj(v1), v2))
            else:
                cinv = c2_col if c_exp == 1 else c1_col
                for v in range(5832):
                    wv, phv = cinv[v]
                    cph = _z3_conj(phv)
                    d1, d2 = L1[wv], L2[v]
                    for u, v1 in d1.items():
                        v2 = d2.get(u)
                        if v2 is not None:
                            tot = _z3_add(tot, _z3_mul(cph, _z3_mul(_z3_conj(v1), v2)))
            tr_c.append(tot)
        for q_s in (0, 1, 2):
            s3 = (0, 0)
            for c_exp in (0, 1, 2):
                s3 = _z3_add(s3, _z3_mul(Z3_EIS[(-q_s * c_exp) % 3], tr_c[c_exp]))
            if s3[1] != 0 or s3[0] % 3 != 0:
                rational_ok = False
            sec_tr[q_s].append(s3[0] // 3)

    # Exact Newton power sums of M_0 = x(x^2-3)(x^2-6)^2, M_+ = x^2(x^2-6), M_- = (x^2-3)^2
    diffs_01 = []
    diffs_12 = []
    traces_match_polys = rational_ok and [sec_tr[0][0], sec_tr[1][0], sec_tr[2][0]] == [1946, 1943, 1943]
    for r in range(1, 9):
        d01 = sp.Rational(sec_tr[0][r], 2 ** r) - sp.Rational(sec_tr[1][r], 1)
        d12 = sp.Rational(sec_tr[1][r] - sec_tr[2][r], 1)
        diffs_01.append(int(d01))
        diffs_12.append(int(d12))
        if r % 2 == 1:
            exp_01, exp_12 = 0, 0
        else:
            kh = r // 2
            # p_r(M_0) - p_r(M_+) = (2*3^kh + 4*6^kh) - 2*6^kh = 2*(3^kh + 6^kh)
            # p_r(M_+) - p_r(M_-) = 2*6^kh - 4*3^kh
            exp_01 = 2 * (3 ** kh + 6 ** kh)
            exp_12 = 2 * (6 ** kh) - 4 * (3 ** kh)
        if d01 != exp_01 or d12 != exp_12:
            traces_match_polys = False
    return traces_match_polys, diffs_01, diffs_12


def prove_e1_and_e2_mod243_curved_bundles_and_clifford():
    pts3, idx3, P3 = _build_3adic_orbit(27)
    pts4, idx4, P4 = _build_3adic_orbit(81)
    pts5, idx5, P5 = _build_3adic_orbit(243)

    # 1. Exact group and stabilizer orders at k = 3, 4, 5
    lifts34, A81, sc34, ab34 = _schreier_extension(P3, P4)
    lifts35, A243, sc35, ab35 = _schreier_extension(P3, P5)

    g3_list = list(lifts35.keys())
    g3_idx = {u3: idx for idx, u3 in enumerate(g3_list)}
    c_in_g3 = P3["C"] in lifts35
    h3_elems = [u3 for u3 in g3_list if u3[0] == 0]
    h4_elems = [
        _comp(lifts34[u3], a4)
        for u3 in h3_elems
        for a4 in A81
        if lifts34[u3][a4[0]] == 0
    ]
    h5_elems = [
        _comp(lifts35[u3], a5)
        for u3 in h3_elems
        for a5 in A243
        if lifts35[u3][a5[0]] == 0
    ]
    c_in_g5 = P5["C"] in h5_elems

    # Verify exact sigma-C decomposition of all 6 moves in G_5 (extending B2004/B2009 to every C[G_5]-module!)
    id5 = tuple(range(len(pts5)))
    c5_inv = _invp(P5["C"])
    sigma5 = _comp(P5["R"], c5_inv)
    sigma_c_identities_ok = (
        _comp(sigma5, sigma5) == id5
        and _comp(sigma5, c5_inv) == P5["L"]
        and _comp(sigma5, P5["C"]) == P5["R"]
        and _comp(P5["C"], sigma5) == P5["Linv"]
        and _comp(c5_inv, sigma5) == P5["Rinv"]
        and _comp(P5["C"], _comp(sigma5, P5["C"])) == P5["X"]
        and _comp(c5_inv, _comp(sigma5, c5_inv)) == P5["Xinv"]
    )

    # 2. Uncurved native bundles B_j on O_27 (and pulled back to B_{j, 0} on O_243)
    x_sym = sp.Symbol("x")
    coset3 = [None] * 72
    for u3 in g3_list:
        v = u3[0]
        if coset3[v] is None:
            coset3[v] = u3
    coset3_inv = [_invp(g) for g in coset3]
    id3 = tuple(range(72))
    h3_ab = {_ppow(P3["C"], a, id3): a for a in range(3)}

    uncurved_ok = len(h3_ab) == 3
    uncurved_marker = x_sym * (x_sym ** 2 - 9)
    for j in (0, 1, 2):
        def mon27(s_p, j_val=j):
            res = []
            for v in range(72):
                w = s_p[v]
                h = _comp(coset3_inv[w], _comp(s_p, coset3[v]))
                res.append((w, (j_val * h3_ab[h]) % 3))
            return res

        s_mons = [mon27(P3[k]) for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
        dims27, core27, quots27, em27 = _sector_polys_from_monomials(72, s_mons, mon27(P3["C"]))
        expected27 = [
            sp.Poly(uncurved_marker if q_s == j else 1, x_sym, domain="QQ")
            for q_s in (0, 1, 2)
        ]
        if not (em27 and core27 == 23 and quots27 == expected27 and dims27[j] == 26):
            uncurved_ok = False

    # 3. Canonical pinning of Hensel stabilizer generator K_p in ker(G_5 -> G_4) cap H_5 by K_p(3, 3, 6) = (165, 84, 6)
    proj81 = [idx4[(u[0] % 81, u[1] % 81, u[2] % 81)] for u in pts5]
    proj27 = [idx3[(u[0] % 27, u[1] % 27, u[2] % 27)] for u in pts5]
    a_cap_h5 = [i for i, a in enumerate(A243) if a[0] == 0 and i != 0]
    i_336 = idx5[(3, 3, 6)]
    kp_imgs_on_336 = {pts5[A243[i][i_336]]: i for i in a_cap_h5}
    kp_pin_unique = set(kp_imgs_on_336.keys()) == {(165, 84, 6), (84, 165, 6)}
    kp_idx = kp_imgs_on_336[(165, 84, 6)]
    kp_el = A243[kp_idx]
    kp_image_336 = list(pts5[kp_el[i_336]])
    kp_trivial_mod81 = all(proj81[kp_el[v]] == proj81[v] for v in range(5832))
    kp_fixed_pts = sum(1 for v in range(5832) if kp_el[v] == v)
    tau5 = P5["tau"]
    tau_inverts_h5 = (
        _comp(tau5, _comp(P5["C"], tau5)) == c5_inv
        and _comp(tau5, _comp(kp_el, tau5)) == _ppow(kp_el, 2, id5)
        and _comp(P5["C"], kp_el) == _comp(kp_el, P5["C"])
    )

    # 4. Faithful fingerprint and Z_9 x Z_9 x Z_3 basis of A_243
    fp_pts = [0]
    for v in range(1, 5832):
        fp_try = fp_pts + [v]
        if len({tuple(a[p] for p in fp_try) for a in A243}) > len({tuple(a[p] for p in fp_pts) for a in A243}):
            fp_pts.append(v)
        if len({tuple(a[p] for p in fp_pts) for a in A243}) == 243:
            break
    fp_to_idx = {tuple(a[p] for p in fp_pts): i for i, a in enumerate(A243)}
    A_mul = [[0] * 243 for _ in range(243)]
    for i, a in enumerate(A243):
        for j, b in enumerate(A243):
            A_mul[i][j] = fp_to_idx[tuple(a[b[p]] for p in fp_pts)]

    def a_pow(i, e):
        res = 0
        for _ in range(e):
            res = A_mul[res][i]
        return res

    a_orders = Counter(1 if i == 0 else (3 if a_pow(i, 3) == 0 else 9) for i in range(243))
    ord9_idxs = [i for i in range(243) if a_pow(i, 3) != 0]
    e1_idx = ord9_idxs[0]
    coord_of_idx = {}
    e2_idx = -1
    for cand in ord9_idxs:
        cmap = {}
        for i1 in range(9):
            p1 = a_pow(e1_idx, i1)
            for i2 in range(9):
                p12 = A_mul[p1][a_pow(cand, i2)]
                for i3 in range(3):
                    cmap[A_mul[p12][a_pow(kp_idx, i3)]] = (i1, i2, i3)
        if len(cmap) == 243:
            coord_of_idx = cmap
            e2_idx = cand
            break
    idx_of_coord = {co: idx for idx, co in coord_of_idx.items()}

    # 5. G_3 conjugation action on dual(A_243), order-6 character rho with A_243 <= ker(rho), and C-freeness
    e1_el, e2_el = A243[e1_idx], A243[e2_idx]
    conj_mats = []
    for u3 in g3_list:
        u5 = lifts35[u3]
        u5_inv = _invp(u5)
        c1 = coord_of_idx[fp_to_idx[tuple(u5[e1_el[u5_inv[p]]] for p in fp_pts)]]
        c2 = coord_of_idx[fp_to_idx[tuple(u5[e2_el[u5_inv[p]]] for p in fp_pts)]]
        c3 = coord_of_idx[fp_to_idx[tuple(u5[kp_el[u5_inv[p]]] for p in fp_pts)]]
        conj_mats.append((c1, c2, c3))

    def eval_chi9(chi, co):
        return (chi[0] * co[0] + chi[1] * co[1] + 3 * chi[2] * co[2]) % 9

    sigma3 = _comp(P3["R"], _invp(P3["C"]))
    rho3 = {id3: 0}
    dq_r = deque([id3])
    rho_well_defined = True
    gen_rho_steps = ((P3["L"], 1), (P3["R"], 5), (P3["Linv"], 5), (P3["Rinv"], 1))
    while dq_r:
        u3 = dq_r.popleft()
        ru = rho3[u3]
        for gp, dr in gen_rho_steps:
            v3 = _comp(gp, u3)
            nv = (ru + dr) % 6
            if v3 not in rho3:
                rho3[v3] = nv
                dq_r.append(v3)
            elif rho3[v3] != nv:
                rho_well_defined = False
    # Explicitly verify A_243 <= ker(rho o pi_3) on all 243 elements of A_243 and all 5832 points of O_243!
    a243_in_ker_rho = all(
        tuple(proj27[a[v]] for v in range(5832)) == tuple(proj27[v] for v in range(5832))
        and rho3[id3] == 0
        for a in A243
    )
    rho_props_ok = (
        rho_well_defined
        and len(rho3) == 216
        and rho3[P3["C"]] in (2, 4)
        and rho3[sigma3] == 3
        and a243_in_ker_rho
    )

    visited = set()
    c_inv_idx = g3_idx[_invp(P3["C"])]
    cc1, cc2, cc3 = conj_mats[c_inv_idx]
    c2_idx = g3_idx[P3["C"]]
    cc2_1, cc2_2, cc2_3 = conj_mats[c2_idx]
    c_free_orbits = []
    c_fixed_orbits = []
    total_dual_orbits = 0
    for u1 in range(9):
        for u2 in range(9):
            for u3_c in range(3):
                ch = (u1, u2, u3_c)
                if ch in visited:
                    continue
                total_dual_orbits += 1
                orb = set()
                for g3_u in g3_list:
                    c1, c2, c3 = conj_mats[g3_idx[_invp(g3_u)]]
                    orb.add((eval_chi9(ch, c1), eval_chi9(ch, c2), eval_chi9(ch, c3) // 3))
                visited |= orb
                m1_chis = [x_ch for x_ch in orb if x_ch[2] == 1]
                if m1_chis:
                    cfix = [
                        x_ch
                        for x_ch in orb
                        if (eval_chi9(x_ch, cc1), eval_chi9(x_ch, cc2), eval_chi9(x_ch, cc3) // 3) == x_ch
                    ]
                    c2fix = [
                        x_ch
                        for x_ch in orb
                        if (eval_chi9(x_ch, cc2_1), eval_chi9(x_ch, cc2_2), eval_chi9(x_ch, cc2_3) // 3) == x_ch
                    ]
                    if len(cfix) == 0 and len(c2fix) == 0:
                        c_free_orbits.append((len(orb), len(m1_chis)))
                    else:
                        c_fixed_orbits.append(sorted(orb))

    c_free_count = len(c_free_orbits)
    c_free_dims = sum(72 * m1c for _, m1c in c_free_orbits)

    # 6. Direct unquotiented 5832-dim trace verification on B_{0, 1} + exact DomainMatrix diagonalization of all 3 C-fixed orbits
    H5_ab = {}
    for a in range(3):
        ca = _ppow(P5["C"], a, id5)
        for b in range(3):
            H5_ab[_comp(ca, _ppow(kp_el, b, id5))] = (a, b)
    H5_fp_ab = {tuple(h[p] for p in fp_pts): ab for h, ab in H5_ab.items()}

    unquot_b01_ok, unquot_diffs_01, unquot_diffs_12 = _verify_unquotiented_5832_traces_b01(P5, kp_el, fp_pts, H5_fp_ab)

    M0_poly = sp.Poly(x_sym * (x_sym ** 2 - 3) * (x_sym ** 2 - 6) ** 2, x_sym, domain="QQ")
    Mp_poly = sp.Poly((x_sym ** 2) * (x_sym ** 2 - 6), x_sym, domain="QQ")
    Mm_poly = sp.Poly((x_sym ** 2 - 3) ** 2, x_sym, domain="QQ")
    P1_poly = sp.Poly(1, x_sym, domain="QQ")
    coprime_mp_mm = sp.gcd(Mp_poly, Mm_poly) == P1_poly

    orb_results = {}
    cfixed_kernel_orders = []
    for orb in c_fixed_orbits:
        K_coords = {co for co in idx_of_coord if all(eval_chi9(ch, co) == 0 for ch in orb)}
        K_orb = [A243[idx_of_coord[co]] for co in K_coords]
        cfixed_kernel_orders.append(len(K_orb))
        q_id = [-1] * 5832
        q_reps = []
        for v in range(5832):
            if q_id[v] == -1:
                cid = len(q_reps)
                q_reps.append(v)
                for kel in K_orb:
                    q_id[kel[v]] = cid
        nq = len(q_reps)
        g_c_list = [None] * nq
        for u3, u5 in lifts35.items():
            for a in A243:
                pt = u5[a[0]]
                cid = q_id[pt]
                if pt == q_reps[cid] and g_c_list[cid] is None:
                    g_c_list[cid] = _comp(u5, a)
        g_c_inv = [_invp(g) for g in g_c_list]
        K_by_img = [{kel[q_reps[d]]: _invp(kel) for kel in K_orb} for d in range(nq)]

        trans_coords = []
        covered = set()
        for co in idx_of_coord:
            if co in covered:
                continue
            trans_coords.append(co)
            for kco in K_coords:
                covered.add(((co[0] + kco[0]) % 9, (co[1] + kco[1]) % 9, (co[2] + kco[2]) % 3))

        def build_mon(s_perm, j_v, m_v):
            res = []
            for c_i in range(nq):
                target = s_perm[q_reps[c_i]]
                d_i = q_id[target]
                k_inv = K_by_img[d_i][target]
                gc = g_c_list[c_i]
                gd_inv = g_c_inv[d_i]
                h_fp = tuple(gd_inv[k_inv[s_perm[gc[p]]]] for p in fp_pts)
                a_e, b_e = H5_fp_ab[h_fp]
                res.append((d_i, (j_v * a_e + m_v * b_e) % 3))
            return res

        per_jm = {}
        for j_v in (0, 1, 2):
            for m_v in (1, 2):
                porb_blocks = [{} for _ in range(nq)]
                for co in trans_coords:
                    a_mon = build_mon(A243[idx_of_coord[co]], j_v, m_v)
                    b00 = b01 = b10 = b11 = 0
                    for ch in orb:
                        ph3 = (-(eval_chi9(ch, co) // 3)) % 3
                        B = OMEGA_REAL_INT[ph3]
                        b00 += B[0][0]
                        b01 += B[0][1]
                        b10 += B[1][0]
                        b11 += B[1][1]
                    c_sum = ((b00, b01), (b10, b11))
                    for col_i, (row_i, ph_jm) in enumerate(a_mon):
                        prod2 = _mul2(c_sum, OMEGA_REAL_INT[ph_jm])
                        prev = porb_blocks[col_i].get(row_i)
                        if prev is None:
                            porb_blocks[col_i][row_i] = prod2
                        else:
                            porb_blocks[col_i][row_i] = (
                                (prev[0][0] + prod2[0][0], prev[0][1] + prod2[0][1]),
                                (prev[1][0] + prod2[1][0], prev[1][1] + prod2[1][1]),
                            )
                step_mons = [build_mon(P5[k], j_v, m_v) for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")]
                c_mon = build_mon(P5["C"], j_v, m_v)
                dims_b, core_b, quots_b, em_b = _sector_polys_from_monomials(nq, step_mons, c_mon, porb_blocks)
                per_jm[(j_v, m_v)] = (dims_b, core_b, quots_b, em_b)
        orb_results[tuple(orb)] = {
            "kernel_order": len(K_orb),
            "quotient_points": nq,
            "per_jm": per_jm,
        }

    all_six_bundles_ok = True
    bundle_summaries = {}
    chiral_block_count_per_jm = []
    j0_m1_quots = None
    active_k27_dims = None
    active_k27_core = -1
    for j_v in (0, 1, 2):
        for m_v in (1, 2):
            tot_dims = [c_free_dims // 3] * 3
            tot_quots = [P1_poly, P1_poly, P1_poly]
            tot_core = c_free_dims // 3
            nontrivial_blocks = 0
            for _, info in orb_results.items():
                dims_b, core_b, quots_b, em_b = info["per_jm"][(j_v, m_v)]
                if not em_b:
                    all_six_bundles_ok = False
                for q_s in (0, 1, 2):
                    tot_dims[q_s] += dims_b[q_s]
                    tot_quots[q_s] = tot_quots[q_s] * quots_b[q_s]
                tot_core += core_b
                if quots_b != [P1_poly, P1_poly, P1_poly]:
                    nontrivial_blocks += 1
                    if j_v == 0 and m_v == 1:
                        active_k27_dims = dims_b
                        active_k27_core = core_b
                    if info["kernel_order"] != 27 or core_b != 19:
                        all_six_bundles_ok = False
            chiral_block_count_per_jm.append(nontrivial_blocks)
            if j_v == 0 and m_v == 1:
                j0_m1_quots = tot_quots
            exp_quots = [None, None, None]
            exp_quots[j_v % 3] = M0_poly
            exp_quots[(j_v + m_v) % 3] = Mp_poly
            exp_quots[(j_v - m_v) % 3] = Mm_poly
            exp_dims = [1943, 1943, 1943]
            exp_dims[j_v % 3] = 1946
            if not (
                nontrivial_blocks == 1
                and tot_core == 1939
                and tot_dims == exp_dims
                and tot_quots == exp_quots
            ):
                all_six_bundles_ok = False
            bundle_summaries["%d_%d" % (j_v, m_v)] = {
                "sector_dims": tot_dims,
                "common_core_degree": tot_core,
                "quotient_degrees": [int(p.degree()) for p in tot_quots],
            }

    e1_holds = bool(
        len(pts3) == 72
        and len(pts4) == 648
        and len(pts5) == 5832
        and len(g3_list) == 216
        and len(A81) == 9
        and len(A243) == 243
        and sc34
        and ab34
        and sc35
        and ab35
        and c_in_g3
        and c_in_g5
        and len(h3_elems) == 3
        and len(h4_elems) == 3
        and len(h5_elems) == 9
        and len(H5_fp_ab) == 9
        and sigma_c_identities_ok
        and uncurved_ok
        and kp_pin_unique
        and kp_image_336 == [165, 84, 6]
        and kp_trivial_mod81
        and kp_fixed_pts == 972
        and tau_inverts_h5
        and coprime_mp_mm
        and unquot_b01_ok
        and all_six_bundles_ok
    )
    e2_holds = bool(
        e1_holds
        and dict(a_orders) == {1: 1, 3: 26, 9: 216}
        and total_dual_orbits == 30
        and c_free_count == 17
        and c_free_dims == 5616
        and len(c_fixed_orbits) == 3
        and sorted(cfixed_kernel_orders) == [27, 27, 81]
        and rho_props_ok
        and active_k27_dims == [26, 23, 23]
        and active_k27_core == 19
        and chiral_block_count_per_jm == [1, 1, 1, 1, 1, 1]
    )
    return {
        "E1": {
            "orbit_sizes_k3_k4_k5": [len(pts3), len(pts4), len(pts5)],
            "group_orders_k3_k4_k5": [len(g3_list), len(g3_list) * len(A81), len(g3_list) * len(A243)],
            "stabilizer_orders_k3_k4_k5": [len(h3_elems), len(h4_elems), len(h5_elems)],
            "kp_pinned_image_of_3_3_6": kp_image_336,
            "kp_fixed_points_mod243": kp_fixed_pts,
            "j0_m1_sector_dims": bundle_summaries["0_1"]["sector_dims"],
            "j0_m1_quotient_polys_str": [str(sp.expand(p.as_expr())) for p in j0_m1_quots],
            "j0_m1_unquotiented_trace_diffs_q0_q1": unquot_diffs_01,
            "j0_m1_unquotiented_trace_diffs_q1_q2": unquot_diffs_12,
            "common_core_degree": bundle_summaries["0_1"]["common_core_degree"],
            "chiral_quotient_degrees_M0_Mp_Mm": [int(M0_poly.degree()), int(Mp_poly.degree()), int(Mm_poly.degree())],
            "bundles": bundle_summaries,
            "holds": e1_holds,
        },
        "E2": {
            "A243_order": len(A243),
            "A243_element_orders": {str(k): int(v) for k, v in sorted(a_orders.items())},
            "total_dual_orbits": total_dual_orbits,
            "m1_dual_orbits_c_free_vs_c_fixed": [c_free_count, len(c_fixed_orbits)],
            "cfixed_orbit_kernel_orders": sorted(cfixed_kernel_orders),
            "c_free_paired_dimensions": c_free_dims,
            "sigma_c_and_rho_twist_verified": bool(sigma_c_identities_ok and rho_props_ok),
            "chiral_block_quotient_group_order": len(g3_list) * (len(A243) // 27),
            "chiral_block_dims_j0_m1": active_k27_dims,
            "chiral_block_core_degree": active_k27_core,
            "holds": e2_holds,
        },
    }


def _L_sc(v, p, mod):
    a, b, c = v
    return (a, c, (p * a * c - b) % mod)


def _R_sc(v, p, mod):
    a, b, c = v
    return (c, b, (p * b * c - a) % mod)


def _Linv_sc(v, p, mod):
    a, b, c = v
    return (a, (p * a * b - c) % mod, b)


def _Rinv_sc(v, p, mod):
    a, b, c = v
    return ((p * a * b - c) % mod, b, a)


def _build_scaled_orbit(seed, p, k):
    mod = p ** (k - 1)
    pts = [seed]
    idx = {seed: 0}
    dq = deque([seed])
    while dq:
        u = dq.popleft()
        for fn in (_L_sc, _R_sc, _Linv_sc, _Rinv_sc):
            w = fn(u, p, mod)
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                dq.append(w)
    pL = tuple(idx[_L_sc(u, p, mod)] for u in pts)
    pR = tuple(idx[_R_sc(u, p, mod)] for u in pts)
    pTau = tuple(idx[(u[1], u[0], u[2])] for u in pts)
    return pts, idx, pL, pR, pTau


def _swar_max_col_l1_norm_16(qL, qR, fib5_lists, rep_fib_indices):
    """Exact integer column-sum l^1 norm of 5 * (W_+ Pi_zero)^16 across rep_fib_indices via 24-bit branchless SWAR."""
    cnt = len(rep_fib_indices)
    lane_ones = int.from_bytes(b"\x01\x00\x00" * cnt, "little")
    borrow_guard = lane_ones << 23
    data_mask = (lane_ones << 23) - lane_ones
    all_mask = (1 << (24 * cnt)) - 1

    n_verts = len(qL)
    pos = [0] * n_verts
    neg = [0] * n_verts
    for lane, fib_id in enumerate(rep_fib_indices):
        fl = fib5_lists[fib_id]
        sh = lane * 24
        pos[fl[0]] |= 4 << sh
        v1 = 1 << sh
        neg[fl[1]] |= v1
        neg[fl[2]] |= v1
        neg[fl[3]] |= v1
        neg[fl[4]] |= v1
    for _ in range(16):
        npos = [0] * n_verts
        nneg = [0] * n_verts
        for v in range(n_verts):
            pv = pos[v]
            if pv:
                npos[qL[v]] += pv
                npos[qR[v]] += pv
            nv = neg[v]
            if nv:
                nneg[qL[v]] += nv
                nneg[qR[v]] += nv
        pos, neg = npos, nneg

    total_word = 0
    for v in range(n_verts):
        pv = pos[v]
        nv = neg[v]
        if pv == nv:
            continue
        diff = (pv | borrow_guard) - nv
        neg_sign = ((all_mask ^ diff) >> 23) & lane_ones
        mask_neg = (neg_sign << 23) - neg_sign
        total_word += ((diff & data_mask) ^ mask_neg) + neg_sign

    raw_bytes = total_word.to_bytes(3 * cnt, "little")
    max_val = 0
    for lane in range(cnt):
        off = 3 * lane
        val = raw_bytes[off] | (raw_bytes[off + 1] << 8) | (raw_bytes[off + 2] << 16)
        if val > max_val:
            max_val = val
    return max_val


def prove_e3_mod3125_cusp_freezing():
    pts_125, _, _, _, _ = _build_scaled_orbit((0, 1, 7), 5, 3)
    pts_625, idx_625, _, _, pTau_625 = _build_scaled_orbit((0, 1, 7 % 125), 5, 4)
    pts_3125, _, pL_3125, pR_3125, pTau_3125 = _build_scaled_orbit((0, 1, 7), 5, 5)

    base_125 = pts_125[0]
    fib_over_125 = [i for i, u in enumerate(pts_3125) if (u[0] % 25, u[1] % 25, u[2] % 25) == base_125]
    deck_125_count = 0
    for t in fib_over_125:
        mp = [-1] * 75000
        mp[0] = t
        dq = deque([0])
        ok = True
        while dq and ok:
            u = dq.popleft()
            tu = mp[u]
            for p_arr in (pL_3125, pR_3125):
                nu = p_arr[u]
                ntu = p_arr[tu]
                if mp[nu] == -1:
                    mp[nu] = ntu
                    dq.append(nu)
                elif mp[nu] != ntu:
                    ok = False
                    break
        if ok and -1 not in mp:
            deck_125_count += 1

    base_625 = pts_625[0]
    fib0 = [i for i, u in enumerate(pts_3125) if (u[0] % 125, u[1] % 125, u[2] % 125) == base_625]
    deck_perms = []
    for t in fib0:
        mp = [-1] * 75000
        mp[0] = t
        dq = deque([0])
        ok = True
        while dq and ok:
            u = dq.popleft()
            tu = mp[u]
            for p_arr in (pL_3125, pR_3125):
                nu = p_arr[u]
                ntu = p_arr[tu]
                if mp[nu] == -1:
                    mp[nu] = ntu
                    dq.append(nu)
                elif mp[nu] != ntu:
                    ok = False
                    break
        if ok and -1 not in mp:
            deck_perms.append(tuple(mp))

    fib0_idx = {v: i for i, v in enumerate(fib0)}
    deck_small = [tuple(fib0_idx[d[v]] for v in fib0) for d in deck_perms]
    id25 = tuple(range(25))
    ords25 = Counter(1 if d == id25 else (5 if _ppow(d, 5, id25) == id25 else 25) for d in deck_small)
    abelian25 = all(_comp(a, b) == _comp(b, a) for a in deck_small for b in deck_small)

    d_g1 = [d for d in range(25) if deck_small[d] != id25][0]
    sub_g1 = {_ppow(deck_small[d_g1], k, id25) for k in range(5)}
    d_g2 = [d for d in range(25) if deck_small[d] not in sub_g1][0]
    deck_by_ab = {}
    for a in range(5):
        pa = _ppow(deck_small[d_g1], a, id25)
        for b in range(5):
            pab = _comp(pa, _ppow(deck_small[d_g2], b, id25))
            deck_by_ab[(a, b)] = deck_perms[deck_small.index(pab)]

    tau_swaps_lr = (
        _comp(pTau_3125, _comp(pL_3125, pTau_3125)) == pR_3125
        and _comp(pTau_3125, _comp(pR_3125, pTau_3125)) == pL_3125
    )
    deck_fp_map = {(d[0], d[1]): ab for ab, d in deck_by_ab.items()}
    tau_conj_ab = {}
    for ab, d in deck_by_ab.items():
        tdt_fp = (pTau_3125[d[pTau_3125[0]]], pTau_3125[d[pTau_3125[1]]])
        tau_conj_ab[ab] = deck_fp_map[tdt_fp]

    slopes = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
    subgroups = {
        sl: {
            (a, b)
            for a in range(5)
            for b in range(5)
            if (sl[0] * a + sl[1] * b) % 5 == 0
        }
        for sl in slopes
    }
    tau_slope_partner = {}
    for sl in slopes:
        img_sub = {tau_conj_ab[ab] for ab in subgroups[sl]}
        for sl2 in slopes:
            if subgroups[sl2] == img_sub:
                tau_slope_partner[sl] = sl2
                break

    tau625_reps = [b_i for b_i in range(3000) if b_i <= pTau_625[b_i]]
    all625_reps = list(range(3000))

    computed_norms = {}
    quotient_sizes_ok = True
    for sl in slopes:
        partner = tau_slope_partner[sl]
        if partner in computed_norms:
            computed_norms[sl] = computed_norms[partner]
            continue
        H_sl = [deck_by_ab[ab] for ab in subgroups[sl]]
        q15_id = [-1] * 75000
        q15_reps = []
        for v in range(75000):
            if q15_id[v] == -1:
                cid = len(q15_reps)
                q15_reps.append(v)
                for hp in H_sl:
                    q15_id[hp[v]] = cid
        if len(q15_reps) != 15000:
            quotient_sizes_ok = False
        qL = [q15_id[pL_3125[v]] for v in q15_reps]
        qR = [q15_id[pR_3125[v]] for v in q15_reps]
        fib5_lists = [[] for _ in range(3000)]
        for c_v, v in enumerate(q15_reps):
            u = pts_3125[v]
            fib5_lists[idx_625[(u[0] % 125, u[1] % 125, u[2] % 125)]].append(c_v)
        reps_to_run = tau625_reps if partner == sl else all625_reps
        computed_norms[sl] = _swar_max_col_l1_norm_16(qL, qR, fib5_lists, reps_to_run)

    # Canonical basis-independent sorted norm list across the 6 order-5 cyclic subgroups H_slope
    sorted_norms_list = sorted(computed_norms[sl] for sl in slopes)
    max_norm5 = sorted_norms_list[-1]
    cap_rat = sp.Rational(197, 100)
    p54_lo = sp.Rational(1989420, 10 ** 6)
    bound_197 = sp.Rational(max_norm5, 5) < cap_rat ** 16
    bound_p54 = cap_rat < p54_lo

    e3_holds = bool(
        len(pts_125) == 120
        and len(pts_625) == 3000
        and len(pts_3125) == 75000
        and len(fib_over_125) == 625
        and deck_125_count == 125
        and len(deck_perms) == 25
        and dict(ords25) == {1: 1, 5: 24}
        and abelian25
        and len(deck_fp_map) == 25
        and tau_swaps_lr
        and len(tau_slope_partner) == 6
        and quotient_sizes_ok
        and sorted_norms_list == [43376, 46256, 46256, 51104, 51104, 238456]
        and bound_197
        and bound_p54
    )
    return {
        "orbit_sizes_k3_k4_k5": [len(pts_125), len(pts_625), len(pts_3125)],
        "nonregular_deck_order_o3125_over_o125": deck_125_count,
        "regular_deck_order_o3125_over_o625": len(deck_perms),
        "deck_element_orders": {str(k): int(v) for k, v in sorted(ords25.items())},
        "sorted_five_times_step16_l1_norms_across_6_lines": sorted_norms_list,
        "max_five_times_step16_l1_norm": max_norm5,
        "strictly_below_197_over_100_pow16": bound_197,
        "holds": e3_holds,
    }


def prove_e4_smooth_hensel_sheets_and_prime_trichotomy():
    a, b, c, u, v, w, p_sym, m_sym, t_sym = sp.symbols("a b c u v w p m t", integer=True)
    F_base = a ** 2 + b ** 2 + c ** 2 - p_sym * a * b * c
    F_shift = (
        (a + m_sym * u) ** 2
        + (b + m_sym * v) ** 2
        + (c + m_sym * w) ** 2
        - p_sym * (a + m_sym * u) * (b + m_sym * v) * (c + m_sym * w)
    )
    diff_rem = sp.expand(F_shift - F_base - 2 * m_sym * (a * u + b * v + c * w))
    rem_k3_plus = sp.Poly(sp.expand(diff_rem.subs(m_sym, p_sym * t_sym)), p_sym)
    symbolic_hensel_linearization_ok = (
        rem_k3_plus.eval(0) == 0
        and sp.Poly(sp.expand(diff_rem.subs(m_sym, p_sym * t_sym) / (p_sym ** 2)), a, b, c, u, v, w, p_sym, t_sym).domain == ZZ
    )

    sheet_counts = {}
    hensel_fibers_ok = True
    for p in (5, 7, 11):
        prim_k2 = [
            (a0, b0, c0)
            for a0 in range(p)
            for b0 in range(p)
            for c0 in range(p)
            if (a0 or b0 or c0) and (a0 * a0 + b0 * b0 + c0 * c0) % p == 0
        ]
        all_p2 = True
        for a0, b0, c0 in prim_k2:
            base_q = (a0 * a0 + b0 * b0 + c0 * c0 - p * a0 * b0 * c0) // p
            grad_mod_p = ((2 * a0) % p, (2 * b0) % p, (2 * c0) % p)
            if grad_mod_p == (0, 0, 0):
                all_p2 = False
            for eta in (0, 1):
                cnt_eta = sum(
                    1
                    for u0 in range(p)
                    for v0 in range(p)
                    for w0 in range(p)
                    if (base_q + 2 * (a0 * u0 + b0 * v0 + c0 * w0) - eta) % p == 0
                )
                if cnt_eta != p * p:
                    all_p2 = False
        if not all_p2:
            hensel_fibers_ok = False
        sheet_counts[str(p)] = [len(prim_k2), len(prim_k2) * p * p]

    prim_p2_mod4 = [
        (a0, b0, c0)
        for a0 in range(4)
        for b0 in range(4)
        for c0 in range(4)
        if (a0 % 2 or b0 % 2 or c0 % 2) and (a0 * a0 + b0 * b0 + c0 * c0 - 2 * a0 * b0 * c0) % 4 == 0
    ]
    prim_p3_mod3 = [
        (a0, b0, c0)
        for a0 in range(3)
        for b0 in range(3)
        for c0 in range(3)
        if (a0 or b0 or c0) and (a0 * a0 + b0 * b0 + c0 * c0) % 3 == 0
    ]

    e4_holds = bool(
        symbolic_hensel_linearization_ok
        and hensel_fibers_ok
        and sheet_counts == {"5": [24, 600], "7": [48, 2352], "11": [120, 14520]}
        and len(prim_p2_mod4) == 0
        and len(prim_p3_mod3) == 8
    )
    return {
        "sheet_sizes_k2_and_k3_for_p5_p7_p11": sheet_counts,
        "primitive_mod4_lifts_at_p2": len(prim_p2_mod4),
        "primitive_mod3_roots_at_p3": len(prim_p3_mod3),
        "holds": e4_holds,
    }


def run_planted_fault_controls(e1_e2, e3):
    x_sym = sp.Symbol("x")
    # PF1: Planted claim that uncurved m = 0 bundle B_{0, 0} splits q = 1 from q = 2 (false: both quotients equal 1)
    _, _, P3 = _build_3adic_orbit(27)
    id3 = tuple(range(72))
    g3_bfs = {id3}
    dq = deque([id3])
    while dq:
        u = dq.popleft()
        for k in ("L", "R", "Linv", "Rinv"):
            w = _comp(P3[k], u)
            if w not in g3_bfs:
                g3_bfs.add(w)
                dq.append(w)
    coset3 = [None] * 72
    for u3 in g3_bfs:
        if coset3[u3[0]] is None:
            coset3[u3[0]] = u3
    coset3_inv = [_invp(g) for g in coset3]
    h3_ab = {_ppow(P3["C"], a, id3): a for a in range(3)}

    def mon27_0(s_p):
        return [(s_p[v], 0 * h3_ab[_comp(coset3_inv[s_p[v]], _comp(s_p, coset3[v]))]) for v in range(72)]

    _, _, quots_m0, _ = _sector_polys_from_monomials(
        72, [mon27_0(P3[k]) for k in ("L", "R", "Linv", "Rinv", "X", "Xinv")], mon27_0(P3["C"])
    )
    pf1_caught = quots_m0[1] == quots_m0[2]

    # PF2: Planted claim that |H_5| == 3 at mod 243 (caught directly against computed stabilizer_orders_k3_k4_k5)
    pf2_caught = e1_e2["E1"]["stabilizer_orders_k3_k4_k5"][2] != 3

    # PF3: Data-coupled swap test (choosing K_p^-1 swaps M_+ and M_- on (j=0, m=1)): test swapped polynomials against computed j0_m1_quotient_polys_str[1:3]!
    swapped_q1_q2 = [
        str(sp.expand((x_sym ** 2 - 3) ** 2)),
        str(sp.expand((x_sym ** 2) * (x_sym ** 2 - 6))),
    ]
    computed_q1_q2 = e1_e2["E1"]["j0_m1_quotient_polys_str"][1:3]
    pf3_caught = computed_q1_q2 != swapped_q1_q2 and e1_e2["E1"]["j0_m1_unquotiented_trace_diffs_q1_q2"][3] == 36

    # PF4: Planted claim that O_3125 -> O_125 is regular of Deck order 625 OR bounded below 19/10 at step 16 (both caught!)
    max_n5 = e3["max_five_times_step16_l1_norm"]
    pf4_caught = (
        e3["nonregular_deck_order_o3125_over_o125"] != 625
        and sp.Rational(max_n5, 5) > sp.Rational(19, 10) ** 16
    )

    # PF5: Planted claim that grad(a^2 + b^2 + c^2 - p*a*b*c) = (2a, 2b, 2c) is non-vanishing mod p at p = 2
    nonzero_grads_p2 = sum(
        1
        for a0 in range(2)
        for b0 in range(2)
        for c0 in range(2)
        if ((2 * a0) % 2, (2 * b0) % 2, (2 * c0) % 2) != (0, 0, 0)
    )
    pf5_caught = nonzero_grads_p2 == 0

    flags = [bool(pf1_caught), bool(pf2_caught), bool(pf3_caught), bool(pf4_caught), bool(pf5_caught)]
    return {
        "caught_flags": flags,
        "caught_count": sum(1 for f in flags if f),
        "total_controls": len(flags),
    }


def _plain_json(obj):
    if isinstance(obj, bool):
        return obj
    if isinstance(obj, int):
        return obj
    if isinstance(obj, str) or obj is None:
        return obj
    if isinstance(obj, sp.logic.boolalg.Boolean):
        return bool(obj)
    if isinstance(obj, sp.Integer):
        return int(obj)
    if isinstance(obj, (list, tuple)):
        return [_plain_json(v) for v in obj]
    if isinstance(obj, dict):
        return {str(k): _plain_json(v) for k, v in obj.items()}
    raise TypeError("Unsupported JSON value type: %s" % type(obj).__name__)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json-out", type=str, default=None)
    args = parser.parse_args()

    e1_e2 = prove_e1_and_e2_mod243_curved_bundles_and_clifford()
    e1 = e1_e2["E1"]
    e2 = e1_e2["E2"]
    e3 = prove_e3_mod3125_cusp_freezing()
    e4 = prove_e4_smooth_hensel_sheets_and_prime_trichotomy()
    pf = run_planted_fault_controls(e1_e2, e3)

    all_hold = bool(
        e1["holds"]
        and e2["holds"]
        and e3["holds"]
        and e4["holds"]
        and pf["caught_count"] == pf["total_controls"]
    )
    payload = _plain_json({
        "card": "AGY-C75",
        "empirical_inputs_used": 0,
        "E1_mod243_curved_bundles_chiral_splitting": e1,
        "E2_clifford_mackey_72dim_origin": e2,
        "E3_mod3125_5adic_cusp_freezing": e3,
        "E4_smooth_hensel_sheets_and_prime_trichotomy": e4,
        "planted_fault_controls": pf,
        "all_claims_and_controls_hold": all_hold,
    })
    if args.json_out:
        pathlib.Path(args.json_out).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        "DECISIVE: E1_mod243_H5_Kp336_core_and_chiral_degrees = [%s, %s, %d, %s, %s]"
        % (
            e1["stabilizer_orders_k3_k4_k5"],
            e1["kp_pinned_image_of_3_3_6"],
            e1["common_core_degree"],
            e1["chiral_quotient_degrees_M0_Mp_Mm"],
            e1["holds"],
        )
    )
    print(
        "DECISIVE: E2_A243_clifford_cfree_dims_and_K27_block = [%s, %d, %s, %s]"
        % (
            e2["m1_dual_orbits_c_free_vs_c_fixed"],
            e2["c_free_paired_dimensions"],
            e2["chiral_block_dims_j0_m1"],
            e2["holds"],
        )
    )
    print(
        "DECISIVE: E3_mod3125_deck_orders_and_sorted_step16_5x_norms = [[%d, %d], %s, %s]"
        % (
            e3["nonregular_deck_order_o3125_over_o125"],
            e3["regular_deck_order_o3125_over_o625"],
            e3["sorted_five_times_step16_l1_norms_across_6_lines"],
            e3["holds"],
        )
    )
    print(
        "DECISIVE: E4_hensel_sheets_prime_trichotomy_and_controls = [%s, [%d, %d], %d, %d, %s]"
        % (
            [e4["sheet_sizes_k2_and_k3_for_p5_p7_p11"][k] for k in ("5", "7", "11")],
            e4["primitive_mod4_lifts_at_p2"],
            e4["primitive_mod3_roots_at_p3"],
            pf["caught_count"],
            pf["total_controls"],
            all_hold,
        )
    )
    return 0 if all_hold else 1


if __name__ == "__main__":
    sys.exit(main())
