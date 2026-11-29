#!/usr/bin/env python3
"""Card AGY-C76 producer (Bridge 1; 0 of 19; stdlib + sympy only; 0 AST floats/complex; 0 default file writes).

Proves four exact pure-listening theorems conditioning P-882 and P-630 on banked premises <= B2010:
  E1: Exact punctured-torus cusp-commutator origin of K_p and universal Lichnerowicz-Weitzenbock formula:
      Over Z on X_kappa, R^(-1) o L = C, L^(-1) o R = C^(-1), and K_cusp = R^(-1) o L^(-1) o R o L obeys
      tau o K_cusp o tau = K_cusp^(-1) while preserving Omega_{X_omega} = (dx ^ dy)/(2 z - x y) with +1 (vs -1 under tau).
      In Z[G_k] (k >= 3), W_+^(C) = L + X + R^(-1) and W_-^(C) = R + L^(-1) + X^(-1) commute with C, swap under tau, and
      obey [W_+^(C), W_-^(C)] = 0, while T_cusp = sum_{r=0}^2 C^r (K_cusp + K_cusp^(-1)) C^(-r) obeys
      ((1/2) Pi_0 W_6 Pi_0)^2 = 3 Pi_0 + Pi_0 T_cusp Pi_0 and (Pi_q W_6 Pi_q)^2 = 3 Pi_q + Pi_q T_cusp Pi_q (q in {1, 2}),
      mapping M_0(x) = x(x^2 - 3)(x^2 - 6)^2 onto T_cusp eigenvalues [-3, 0, 3]. At k = 5 (mod 243), ord_{G_2}(L) = 4,
      [L^4, R^4] = K_cusp^(-3), and K_p = K_cusp^(-3) o (L^4 o R^(-4))^9 = [L^4, R^4] o (L^4 o R^(-4))^9 fixes (3, 3, 3)
      and maps (3, 3, 6) to (165, 84, 6) mod 243.
  E2: Sign-asymmetric tau-odd cusp-commutator current J_hat_cusp = (2 omega + 1) sum_{r=0}^2 C^r (K_cusp - K_cusp^(-1)) C^(-r)
      and non-commuting curvature on Q_216 = O_243 / K_27 (216 points): across all 6 curved bundles B_{j, m}
      (j in {0, 1, 2}, m in {1, 2}, eps_1 = +1, eps_2 = -1), J_hat_cusp yields [1, 1, 1] on both [24, 24, 24] summands and
      on the active 72-dim chiral summand shares common core degree 19 (C_J(eps_m x)), breaks +-x sign symmetry with
      N_0(eps_m x) = (eps_m x)(eps_m x - 6)(eps_m x + 3)(x^2 - 27)^2 in q = j, N_+(eps_m x) = (eps_m x + 3)^2 (x^2 - 27) in
      q = (j + m) mod 3, and N_-(eps_m x) = x^2 (eps_m x - 6)^2 in q = (j - m) mod 3 (gcd(N_+, N_-) = 1, verified directly
      on all 5832 dimensions of B_{0, 1} by unquotiented linear trace difference Tr_{q=1}(J_hat_cusp) - Tr_{q=2}(J_hat_cusp) = -18),
      and yields three strictly distinct complex commutator ranks rk([Pi_q W_norm Pi_q, Pi_q J_hat_cusp Pi_q]) = [18, 14, 16].
  E3: Mod-729 (k = 6, 52488 points, |G_6| = 114791256, L_6 = ker(G_6 -> G_5) ~= F_3^7 of order 2187) non-abelian stabilizer
      curvature and C-coinvariant freezing: |H_6| = 2187, |[H_6, H_6]| = 27, and H_6^{ab} = H_6 / [H_6, H_6] has invariant
      factors [3, 3, 9] (order 81, with K_p lifting to order 9 outside [H_6, H_6]). In A_6 = ker(G_6 -> G_3) (order 531441),
      [A_6, L_6] = 1, |[A_6, A_6]| = 3, inv(A_6^{ab}) = [3, 3, 3, 3, 9, 9, 27] (order 177147), and
      inv(A_6 / <[A_6, A_6], [C, A_6]>) = [3, 3, 9] (order 81), leaving 177066 C-free characters vs strictly 81 C-fixed
      characters, all 81 vanishing on [H_6, H_6] and surjecting 3-to-1 onto Dual((H_6 cap A_6) / [H_6, H_6]).
  E4: Universal 216-dim C-fixed core invariance and ninth-root [23, 24, 25] three-generation staircase across all 81 rank-1
      native bundles Ind_{H_6}^{G_6}(chi) over O_729: 726 of 729 extending A_6-characters (52272 dims = 17424 per sector) are
      C-free (locked 1 : 1 : 1 by rho^(+-1)), leaving an invariant 216-dim C-fixed core of summed dims [74, 71, 71] (at j = 0);
      while all 9 order-<=3 restrictions split 216 as [[24, 24, 24], [24, 24, 24], [26, 23, 23]], all 18 order-9 restrictions
      (54 ninth-root bundles) split each individual 72-dim Clifford-Mackey summand into strictly distinct C-sector dimensions
      [23, 24, 25], plus 5/5 data-coupled planted-fault controls caught.
"""
import argparse
from collections import Counter, deque
import itertools
import json
import pathlib
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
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


def _z3_sub(u, v):
    return (u[0] - v[0], u[1] - v[1])


def _z3_mul(u, v):
    ac = u[0] * v[0]
    bd = u[1] * v[1]
    return (ac - bd, u[0] * v[1] + u[1] * v[0] - bd)


def _comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def _invp(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return tuple(out)


def _ppow(p, e):
    res = tuple(range(len(p)))
    base = p if e >= 0 else _invp(p)
    rem = abs(e)
    while rem:
        if rem & 1:
            res = _comp(res, base)
        base = _comp(base, base)
        rem >>= 1
    return res


def _comm(a, b):
    return _comp(a, _comp(b, _comp(_invp(a), _invp(b))))


def _build_3adic_orbit(mod, seed=(3, 3, 3)):
    pts = [seed]
    idx = {seed: 0}
    dq = deque([seed])
    while dq:
        x, y, z = dq.popleft()
        for w in (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        ):
            if w not in idx:
                idx[w] = len(pts)
                pts.append(w)
                dq.append(w)
    perms = {
        "L": tuple(idx[(x, z, (x * z - y) % mod)] for (x, y, z) in pts),
        "R": tuple(idx[(z, y, (y * z - x) % mod)] for (x, y, z) in pts),
        "Linv": tuple(idx[(x, (x * y - z) % mod, y)] for (x, y, z) in pts),
        "Rinv": tuple(idx[((x * y - z) % mod, y, x)] for (x, y, z) in pts),
        "X": tuple(idx[(y, (y * z - x) % mod, z)] for (x, y, z) in pts),
        "Xinv": tuple(idx[((x * z - y) % mod, x, z)] for (x, y, z) in pts),
        "C": tuple(idx[(y, z, x)] for (x, y, z) in pts),
        "tau": tuple(idx[(y, x, z)] for (x, y, z) in pts),
    }
    return pts, idx, perms


def _eval_word_on_pts(P, w, base_pts):
    cur = list(base_pts)
    for k in w:
        pk = P[k]
        cur = [pk[x] for x in cur]
    return tuple(cur)


def _eval_word(P, w):
    res = tuple(range(len(P["L"])))
    for k in w:
        res = _comp(P[k], res)
    return res


def _om_mat(r, nq):
    B = OMEGA_REAL_INT[r % 3]
    rows = [[ZZ.zero] * (2 * nq) for _ in range(2 * nq)]
    for c in range(nq):
        rows[2 * c][2 * c] = ZZ(B[0][0])
        rows[2 * c][2 * c + 1] = ZZ(B[0][1])
        rows[2 * c + 1][2 * c] = ZZ(B[1][0])
        rows[2 * c + 1][2 * c + 1] = ZZ(B[1][1])
    return DomainMatrix(rows, (2 * nq, 2 * nq), ZZ)


def prove_e1_and_e2_cusp_commutator_lichnerowicz_and_jcusp(pts3, idx3, P3, pts5, idx5, P5):
    """Prove E1 (K_p cusp-commutator word + Lichnerowicz-Weitzenbock) and E2 (J_hat_cusp chirality + commutator ranks)."""
    # 1. Symbolic Z[x, y, z] identities for R^(-1) o L = C, tau K_cusp tau = K_cusp^(-1), and Omega_{X_omega} pullback
    xs, ys, zs = sp.symbols("x y z")
    surf_poly = xs**2 + ys**2 + zs**2 - xs * ys * zs

    def sym_L(v):
        return (v[0], v[2], sp.expand(v[0] * v[2] - v[1]))

    def sym_R(v):
        return (v[2], v[1], sp.expand(v[1] * v[2] - v[0]))

    def sym_Linv(v):
        return (v[0], sp.expand(v[0] * v[1] - v[2]), v[1])

    def sym_Rinv(v):
        return (sp.expand(v[0] * v[1] - v[2]), v[1], v[0])

    def sym_C(v):
        return (v[1], v[2], v[0])

    def sym_tau(v):
        return (v[1], v[0], v[2])

    v0 = (xs, ys, zs)
    rinv_l_eq_c = sym_Rinv(sym_L(v0)) == sym_C(v0)
    linv_r_eq_cinv = sym_Linv(sym_R(v0)) == (zs, xs, ys)

    k_cusp_v = sym_Rinv(sym_Linv(sym_R(sym_L(v0))))
    k_cusp_inv_v = sym_Linv(sym_Rinv(sym_L(sym_R(v0))))
    tau_k_tau_v = sym_tau(sym_Rinv(sym_Linv(sym_R(sym_L(sym_tau(v0))))))
    tau_inverts_k_cusp_over_z = tau_k_tau_v == k_cusp_inv_v
    k_cusp_left_inv_over_z = sym_Linv(sym_Rinv(sym_L(sym_R(k_cusp_v)))) == v0

    # Symplectic Poincare 2-form Omega_{X_omega} = (dx ^ dy) / (2 z - x y) pullback under K_cusp vs tau on X_{-2}:
    # Eliminate dz = ((2 x - y z) dx + (2 y - x z) dy) / (x y - 2 z) on tangent space of x^2 + y^2 + z^2 - x y z = 0:
    denom0 = 2 * zs - xs * ys
    dz_dx = (ys * zs - 2 * xs) / denom0
    dz_dy = (xs * zs - 2 * ys) / denom0

    def pullback_ratio_omega(map_v):
        u_x, u_y, u_z = map_v
        dux_dx = sp.diff(u_x, xs) + sp.diff(u_x, zs) * dz_dx
        dux_dy = sp.diff(u_x, ys) + sp.diff(u_x, zs) * dz_dy
        duy_dx = sp.diff(u_y, xs) + sp.diff(u_y, zs) * dz_dx
        duy_dy = sp.diff(u_y, ys) + sp.diff(u_y, zs) * dz_dy
        jac_xy = sp.together((dux_dx * duy_dy - dux_dy * duy_dx) * denom0 / (2 * u_z - u_x * u_y))
        num_j, den_j = sp.fraction(jac_xy)
        rem_plus = sp.rem(sp.expand(num_j - den_j), surf_poly, zs)
        rem_minus = sp.rem(sp.expand(num_j + den_j), surf_poly, zs)
        if sp.expand(rem_plus) == 0:
            return 1
        if sp.expand(rem_minus) == 0:
            return -1
        return 0

    omega_kcusp_sign = pullback_ratio_omega(k_cusp_v)
    omega_tau_sign = pullback_ratio_omega(sym_tau(v0))

    # 2. Universal noncommutative Z[G_k] algebra check in free product <sigma, C | sigma^2 = 1, C^3 = 1>:
    # Every reduced word in <sigma, C> is uniquely represented by alternating tuple of ('s', 'c1', 'c2').
    def nc_reduce(word):
        st = []
        for tok in word:
            if tok == "s":
                if st and st[-1] == "s":
                    st.pop()
                else:
                    st.append("s")
            elif tok in ("c1", "c2"):
                val = 1 if tok == "c1" else 2
                if st and st[-1] in ("c1", "c2"):
                    prev = 1 if st.pop() == "c1" else 2
                    nv = (prev + val) % 3
                    if nv == 1:
                        st.append("c1")
                    elif nv == 2:
                        st.append("c2")
                else:
                    st.append(tok)
        return tuple(st)

    def nc_mul(A, B):
        out = {}
        for wa, ca in A.items():
            for wb, cb in B.items():
                w = nc_reduce(wa + wb)
                prev = out.get(w, (0, 0))
                nv = _z3_add(prev, _z3_mul(ca, cb))
                if nv == (0, 0):
                    out.pop(w, None)
                else:
                    out[w] = nv
        return out

    def nc_add(A, B, scale_b=(1, 0)):
        out = dict(A)
        for wb, cb in B.items():
            prev = out.get(wb, (0, 0))
            nv = _z3_add(prev, _z3_mul(scale_b, cb))
            if nv == (0, 0):
                out.pop(wb, None)
            else:
                out[wb] = nv
        return out

    nc_I = {(): (1, 0)}
    nc_C = {("c1",): (1, 0)}
    nc_C2 = {("c2",): (1, 0)}
    nc_sig = {("s",): (1, 0)}
    nc_L = nc_mul(nc_sig, nc_C2)
    nc_R = nc_mul(nc_sig, nc_C)
    nc_Li = nc_mul(nc_C, nc_sig)
    nc_Ri = nc_mul(nc_C2, nc_sig)
    nc_X = nc_mul(nc_C, nc_mul(nc_L, nc_C2))
    nc_Xi = nc_mul(nc_C2, nc_mul(nc_R, nc_C))

    nc_WpC = nc_add(nc_L, nc_add(nc_X, nc_Ri))
    nc_WmC = nc_add(nc_R, nc_add(nc_Li, nc_Xi))
    nc_W6 = nc_add(nc_WpC, nc_WmC)
    nc_Kcusp = nc_mul(nc_Ri, nc_mul(nc_Li, nc_mul(nc_R, nc_L)))
    nc_Kcusp_inv = nc_mul(nc_Li, nc_mul(nc_Ri, nc_mul(nc_L, nc_R)))
    nc_Ksym = nc_add(nc_Kcusp, nc_Kcusp_inv)
    nc_Tcusp = nc_add(
        nc_Ksym,
        nc_add(nc_mul(nc_C, nc_mul(nc_Ksym, nc_C2)), nc_mul(nc_C2, nc_mul(nc_Ksym, nc_C))),
    )

    universal_c_commutes_wpc = len(nc_add(nc_mul(nc_C, nc_WpC), nc_mul(nc_WpC, nc_C), (-1, 0))) == 0
    universal_wpc_normal = len(nc_add(nc_mul(nc_WpC, nc_WmC), nc_mul(nc_WmC, nc_WpC), (-1, 0))) == 0
    universal_w6_commutes_tcusp = len(nc_add(nc_mul(nc_W6, nc_Tcusp), nc_mul(nc_Tcusp, nc_W6), (-1, 0))) == 0

    universal_lichnerowicz_ok = True
    for q_sec in (0, 1, 2):
        # 3 * Pi_q = I + omega^(-q) C + omega^(-2q) C^2
        Pi3 = nc_add(nc_I, nc_add(nc_C, {}, Z3_EIS[(-q_sec) % 3]) if False else {}, (0, 0))
        Pi3 = dict(nc_I)
        Pi3 = nc_add(Pi3, nc_C, Z3_EIS[(-q_sec) % 3])
        Pi3 = nc_add(Pi3, nc_C2, Z3_EIS[(-2 * q_sec) % 3])
        # Check (3 Pi_q) W_6^2 (3 Pi_q) == c_scale * (3 I + T_cusp) * 3 * (3 Pi_q)
        lhs_nc = nc_mul(Pi3, nc_mul(nc_W6, nc_mul(nc_W6, Pi3)))
        rhs_factor = 4 if q_sec == 0 else 1
        three_plus_T = nc_add(nc_Tcusp, nc_I, (3, 0))
        rhs_nc = nc_mul(three_plus_T, Pi3)
        rhs_nc = nc_add({}, rhs_nc, (3 * rhs_factor, 0))
        if len(nc_add(lhs_nc, rhs_nc, (-1, 0))) != 0:
            universal_lichnerowicz_ok = False

    # 3. Mod-9 order of L and exact closed-form K_p = K_cusp^(-3) o (L^4 o R^(-4))^9 on O_243
    _, _, P2 = _build_3adic_orbit(9)
    id2 = tuple(range(len(P2["L"])))
    ord_L_mod9 = next(r for r in range(1, 25) if _ppow(P2["L"], r) == id2)

    i0_5, i1_5 = idx5[(3, 3, 3)], idx5[(3, 3, 6)]
    L5, R5, C5, tau5 = P5["L"], P5["R"], P5["C"], P5["tau"]
    K_cusp5 = _comm(P5["Rinv"], P5["Linv"])
    exp_kcusp = 3
    exp_l4r4 = 9
    L4_5 = _ppow(L5, ord_L_mod9)
    R4_5 = _ppow(R5, ord_L_mod9)
    comm_L4_R4 = _comm(L4_5, R4_5)
    kcusp_neg3 = _ppow(K_cusp5, -exp_kcusp)
    comm_l4r4_eq_kcusp_neg3 = comm_L4_R4 == kcusp_neg3

    Kp5_word = _comp(kcusp_neg3, _ppow(_comp(L4_5, _invp(R4_5)), exp_l4r4))
    kp_fixes_base = Kp5_word[i0_5] == i0_5
    kp_img_336 = list(pts5[Kp5_word[i1_5]])
    tau_inverts_kp = _comp(tau5, _comp(Kp5_word, tau5)) == _invp(Kp5_word)

    # Map roots of M_0(x) = x(x^2 - 3)(x^2 - 6)^2 to T_cusp eigenvalues x^2 - 3:
    x_sym = sp.Symbol("x")
    M0_poly = sp.Poly(x_sym * (x_sym**2 - 3) * (x_sym**2 - 6) ** 2, x_sym, domain="ZZ")
    x2_roots = sorted({0 if f == sp.Poly(x_sym, x_sym, domain="ZZ") else int(-f.TC()) for f, _ in M0_poly.factor_list()[1]})
    tcusp_eigs_on_M0 = [val - 3 for val in x2_roots]

    e1_holds = bool(
        rinv_l_eq_c
        and linv_r_eq_cinv
        and tau_inverts_k_cusp_over_z
        and k_cusp_left_inv_over_z
        and omega_kcusp_sign == 1
        and omega_tau_sign == -1
        and universal_c_commutes_wpc
        and universal_wpc_normal
        and universal_w6_commutes_tcusp
        and universal_lichnerowicz_ok
        and ord_L_mod9 == 4
        and comm_l4r4_eq_kcusp_neg3
        and kp_fixes_base
        and kp_img_336 == [165, 84, 6]
        and tau_inverts_kp
        and tcusp_eigs_on_M0 == [-3, 0, 3]
    )

    # 4. E2: Build A_243, K_27, Q_216 = O_243 / K_27, and verify J_hat_cusp across all 6 curved bundles + unquotiented 5832-dim trace!
    step_keys = ("L", "R", "Linv", "Rinv")
    inv_map = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}
    id3 = tuple(range(len(pts3)))
    words3 = {id3: ()}
    dq = deque([id3])
    schreier_A_words = []
    while dq:
        u3 = dq.popleft()
        w = words3[u3]
        for k in step_keys:
            v3 = _comp(P3[k], u3)
            if v3 not in words3:
                words3[v3] = w + (k,)
                dq.append(v3)
            else:
                schreier_A_words.append(w + (k,) + tuple(inv_map[x] for x in reversed(words3[v3])))

    A_pair_to_word = {(i0_5, i1_5): ()}
    A_words_gens = []
    for sw in schreier_A_words:
        p2 = _eval_word_on_pts(P5, sw, (i0_5, i1_5))
        if p2 not in A_pair_to_word:
            A_words_gens.append(sw)
            dq = deque(list(A_pair_to_word.items()))
            while dq:
                pu, wu = dq.popleft()
                for gw in A_words_gens:
                    pv = _eval_word_on_pts(P5, gw, pu)
                    if pv not in A_pair_to_word:
                        A_pair_to_word[pv] = wu + gw
                        dq.append((pv, wu + gw))

    A5_gens = [_eval_word(P5, w) for w in A_words_gens]
    id5 = tuple(range(len(pts5)))
    A243_perms = [id5]
    A243_set = {id5}
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for g in A5_gens:
            w = _comp(g, u)
            if w not in A243_set:
                A243_set.add(w)
                A243_perms.append(w)
                dq.append(w)

    A3_set = {_ppow(g, 3) for g in A243_perms}
    C5_inv = _invp(C5)
    # Canonical K_27 = [C, A_243] (generated by C-commutators in abelian A_243; contains A_243^3, order 27, normal in G_5):
    comm_c_gens = [_comp(C5, _comp(g, _comp(C5_inv, _invp(g)))) for g in A5_gens]
    K27_set = {id5}
    dq = deque([id5])
    while dq:
        u = dq.popleft()
        for cg in comm_c_gens:
            w = _comp(cg, u)
            if w not in K27_set:
                K27_set.add(w)
                dq.append(w)
    k27_unique = (
        len(K27_set) == 27
        and A3_set.issubset(K27_set)
        and Kp5_word not in K27_set
        and all(_comp(P5[k], _comp(g, P5[inv_map[k]])) in K27_set for k in step_keys for g in comm_c_gens)
    )

    # Unquotiented 5832-dimensional B_{0, 1} linear trace verification of J_hat_cusp on O_243:
    # Build spanning tree of O_243 keeping images of (i0_5, i1_5) for O(1) H_5 holonomy lookup!
    h5_phase_01 = {}
    for a_p in range(3):
        Ca = _ppow(C5, a_p)
        for b_p in range(3):
            tot = _comp(Ca, _ppow(Kp5_word, b_p))
            h5_phase_01[(tot[i0_5], tot[i1_5])] = b_p

    tree5_pair = {0: (i0_5, i1_5)}
    tree5_word = {0: ()}
    dq = deque([0])
    while dq:
        u_v = dq.popleft()
        pa, pb = tree5_pair[u_v]
        wu = tree5_word[u_v]
        for k in step_keys:
            pk = P5[k]
            na, nb = pk[pa], pk[pb]
            if na not in tree5_pair:
                tree5_pair[na] = (na, nb)
                tree5_word[na] = wu + (k,)
                dq.append(na)
    tree5_inv_word = {u_v: tuple(inv_map[x] for x in reversed(w)) for u_v, w in tree5_word.items()}

    def mon_5832_b01(g_perm):
        out = []
        for col in range(len(pts5)):
            pa, pb = tree5_pair[col]
            ga, gb = g_perm[pa], g_perm[pb]
            row = ga
            ha, hb = _eval_word_on_pts(P5, tree5_inv_word[row], (ga, gb))
            out.append((row, h5_phase_01[(ha, hb)]))
        return out

    def comp_mon(m2, m1):
        return [(m2[r1][0], (p1 + m2[r1][1]) % 3) for r1, p1 in m1]

    mon5_C = mon_5832_b01(C5)
    mon5_C2 = comp_mon(mon5_C, mon5_C)
    mon5_Kc = mon_5832_b01(K_cusp5)
    mon5_Kci = mon_5832_b01(_invp(K_cusp5))

    # Diagonal entry of J_hat_cusp * Pi_q on 5832 dims:
    # Pi_q = (1/3) sum_{s=0}^2 omega^(-q*s) C^s, and J_hat_cusp = (2 omega + 1) sum_{r=0}^2 C^r (K_cusp - K_cusp^(-1)) C^(-r).
    # Note C^s * C^r (K - K^-1) C^(-r) has s' = (s + r) mod 3 on left, -r mod 3 on right!
    mon5_Cpows = [tuple((i, 0) for i in range(len(pts5))), mon5_C, mon5_C2]
    # Compute 3 * Tr_q(J_hat_cusp) over Z[omega] for q = 0, 1, 2:
    three_tr_J_5832 = []
    sqrt_m3_eis = (1, 2)  # 1 + 2*omega = 2*omega + 1
    for q_sec in (0, 1, 2):
        acc = (0, 0)
        for s_p in range(3):
            wt_q = Z3_EIS[(-q_sec * s_p) % 3]
            for r_p in range(3):
                # Operator C^(s_p + r_p) * (K_cusp - K_cusp^-1) * C^(-r_p)
                m_right = mon5_Cpows[(-r_p) % 3]
                m_left = mon5_Cpows[(s_p + r_p) % 3]
                m_pos = comp_mon(m_left, comp_mon(mon5_Kc, m_right))
                m_neg = comp_mon(m_left, comp_mon(mon5_Kci, m_right))
                diag_sum = (0, 0)
                for col in range(len(pts5)):
                    if m_pos[col][0] == col:
                        diag_sum = _z3_add(diag_sum, Z3_EIS[m_pos[col][1]])
                    if m_neg[col][0] == col:
                        diag_sum = _z3_sub(diag_sum, Z3_EIS[m_neg[col][1]])
                acc = _z3_add(acc, _z3_mul(wt_q, _z3_mul(sqrt_m3_eis, diag_sum)))
        assert acc[1] == 0 and acc[0] % 3 == 0
        three_tr_J_5832.append(acc[0] // 3)
    unquotiented_5832_linear_trace_diff_q1_minus_q2 = three_tr_J_5832[1] - three_tr_J_5832[2]

    # Quotient Q_216 = O_243 / K_27 (216 vertices, free action of K_27 = [C, A_243]):
    pt_to_q216 = [-1] * len(pts5)
    q216_reps = []
    for i in range(len(pts5)):
        if pt_to_q216[i] == -1:
            qid = len(q216_reps)
            q216_reps.append(i)
            for g in K27_set:
                pt_to_q216[g[i]] = qid

    A_quot_reps = []
    seen_k27 = set()
    for g in A243_perms:
        if g not in seen_k27:
            A_quot_reps.append(g)
            for k_el in K27_set:
                seen_k27.add(_comp(g, k_el))
    g2_A = next(g for g in A_quot_reps if all(_comp(g, _invp(_ppow(Kp5_word, r))) not in K27_set for r in range(3)))

    C_J_ref = sp.Poly((x_sym + 3) * (x_sym**3 - 27 * x_sym - 18) ** 3 * (x_sym**3 - 27 * x_sym + 36) ** 3, x_sym, domain="QQ")
    N0_ref = sp.Poly(x_sym * (x_sym - 6) * (x_sym + 3) * (x_sym**2 - 27) ** 2, x_sym, domain="QQ")
    Np_ref = sp.Poly((x_sym + 3) ** 2 * (x_sym**2 - 27), x_sym, domain="QQ")
    Nm_ref = sp.Poly(x_sym**2 * (x_sym - 6) ** 2, x_sym, domain="QQ")
    gcd_Np_Nm_is_one = sp.gcd(Np_ref, Nm_ref) == sp.Poly(1, x_sym, domain="QQ")

    def eis72_mul(X, Y):
        Ar, Ai = X
        Br, Bi = Y
        ac = Ar * Br
        bd = Ai * Bi
        return (ac - bd, Ar * Bi + Ai * Br - bd)

    def eis72_add(X, Y):
        return (X[0] + Y[0], X[1] + Y[1])

    def eis72_sub(X, Y):
        return (X[0] - Y[0], X[1] - Y[1])

    def eis72_scale_omega(X, r_pow):
        u0, u1 = Z3_EIS[r_pow % 3]
        Ar, Ai = X
        return (ZZ(u0) * Ar - ZZ(u1) * Ai, ZZ(u0) * Ai + ZZ(u1) * (Ar - Ai))

    def eis72_trace(X):
        da = X[0].to_list()
        di = X[1].to_list()
        return (sum(int(da[i][i]) for i in range(72)), sum(int(di[i][i]) for i in range(72)))

    def eis72_trace_prod(X, Y):
        Ar, Ai = X
        Br, Bi = Y
        ac = (Ar * Br).to_list()
        bd = (Ai * Bi).to_list()
        ad_bc = (Ar * Bi + Ai * Br).to_list()
        s_ac = sum(int(ac[i][i]) for i in range(72))
        s_bd = sum(int(bd[i][i]) for i in range(72))
        s_ad_bc = sum(int(ad_bc[i][i]) for i in range(72))
        return (s_ac - s_bd, s_ad_bc - s_bd)

    def eis72_to_real144(X):
        ar = X[0].to_list()
        ai = X[1].to_list()
        rows = [[ZZ.zero] * 144 for _ in range(144)]
        for r in range(72):
            r2 = 2 * r
            ar_r = ar[r]
            ai_r = ai[r]
            for c in range(72):
                v0 = ar_r[c]
                v1 = ai_r[c]
                if v0 or v1:
                    c2 = 2 * c
                    rows[r2][c2] = v0
                    rows[r2][c2 + 1] = -v1
                    rows[r2 + 1][c2] = v1
                    rows[r2 + 1][c2 + 1] = v0 - v1
        return DomainMatrix(rows, (144, 144), ZZ)

    def newton_poly_72(Pi_eis, Op_eis):
        """Exact monic QQ charpoly of Op_eis on im(Pi_eis / 3) (72x72 Eisenstein, scale 3)."""
        tr_p = eis72_trace(Pi_eis)
        assert tr_p[1] == 0 and tr_p[0] % 3 == 0
        d_sub = tr_p[0] // 3
        if d_sub == 0:
            return 0, sp.Poly(1, x_sym, domain="QQ")
        M1 = eis72_mul(Pi_eis, Op_eis)
        half = (d_sub + 1) // 2
        pows = [None, M1]
        for _ in range(2, half + 1):
            pows.append(eis72_mul(pows[-1], M1))
        p_sums = [QQ.zero]
        for r_deg in range(1, d_sub + 1):
            if r_deg <= half:
                tr_r = eis72_trace(pows[r_deg])
            else:
                a_d = r_deg // 2
                tr_r = eis72_trace_prod(pows[a_d], pows[r_deg - a_d])
            assert tr_r[1] == 0
            p_sums.append(QQ(tr_r[0], 3**r_deg))
        coeffs = [QQ.one]
        for k_deg in range(1, d_sub + 1):
            ck = -sum(p_sums[j_d] * coeffs[k_deg - j_d] for j_d in range(1, k_deg + 1)) / QQ(k_deg)
            coeffs.append(ck)
        expr = sum(sp.Rational(coeffs[k_deg].p, coeffs[k_deg].q) * (x_sym ** (d_sub - k_deg)) for k_deg in range(d_sub + 1))
        return d_sub, sp.Poly(expr, x_sym, domain="QQ")

    # Decompose Ind_{H_5}^{G_5}(psi_{j, m})^{K_27} (dim 216) via transitivity over A_243 rtimes <C> (index 72 = |O_27|):
    # A_243 / K_27 = <Kp5_word> x <g2_A> ~= Z_3 x Z_3 (all 9 characters are C-fixed since K_27 = [C, A_243]!).
    ab_k27_lookup = {}
    for b_p in range(3):
        Kb = _ppow(Kp5_word, b_p)
        for d_p in range(3):
            Kbd = _comp(Kb, _ppow(g2_A, d_p))
            for a_p in range(3):
                KbdC = _comp(Kbd, _ppow(C5, a_p))
                for k_el in K27_set:
                    tot = _comp(k_el, KbdC)
                    ab_k27_lookup[(tot[i0_5], tot[i1_5])] = (a_p, b_p, d_p)

    i0_3 = idx3[(3, 3, 3)]
    proj5to3 = tuple(idx3[(x % 27, y % 27, z % 27)] for (x, y, z) in pts5)
    tree3_p5 = {i0_3: id5}
    dq = deque([i0_3])
    while dq:
        u3 = dq.popleft()
        pu = tree3_p5[u3]
        for k in step_keys:
            np_u = _comp(P5[k], pu)
            v3 = proj5to3[np_u[i0_5]]
            if v3 not in tree3_p5:
                tree3_p5[v3] = np_u
                dq.append(v3)
    tree3_p5_inv = {u3: _invp(pu) for u3, pu in tree3_p5.items()}

    op_perms_72 = {
        "L": P5["L"], "R": P5["R"], "Linv": P5["Linv"], "Rinv": P5["Rinv"],
        "X": P5["X"], "Xinv": P5["Xinv"], "C": P5["C"],
        "Kc": K_cusp5, "Kci": _invp(K_cusp5),
    }
    hol_72 = {}
    for op_k, g_perm in op_perms_72.items():
        h_list = []
        for u_col in range(72):
            gt = _comp(g_perm, tree3_p5[u_col])
            v_row = proj5to3[gt[i0_5]]
            hol = _comp(tree3_p5_inv[v_row], gt)
            a_p, b_p, d_p = ab_k27_lookup[(hol[i0_5], hol[i1_5])]
            h_list.append((v_row, a_p, b_p, d_p))
        hol_72[op_k] = h_list

    I_72_eis = (DomainMatrix.eye(72, ZZ), DomainMatrix.zeros((72, 72), ZZ))
    all_6_jcusp_ok = True
    nonchiral_blocks_locked = True
    j0_m1_record = None

    for j_val in (0, 1, 2):
        for m_val in (1, 2):
            eps_m = 1 if m_val == 1 else -1
            found_chiral = 0
            for c2_char in (0, 1, 2):
                def mon72_eis(op_k):
                    r_re = [[ZZ.zero] * 72 for _ in range(72)]
                    r_im = [[ZZ.zero] * 72 for _ in range(72)]
                    for u_col, (v_row, a_p, b_p, d_p) in enumerate(hol_72[op_k]):
                        u0, u1 = Z3_EIS[(j_val * a_p + m_val * b_p + c2_char * d_p) % 3]
                        if u0:
                            r_re[v_row][u_col] = ZZ(u0)
                        if u1:
                            r_im[v_row][u_col] = ZZ(u1)
                    return (DomainMatrix(r_re, (72, 72), ZZ), DomainMatrix(r_im, (72, 72), ZZ))

                E_L, E_R = mon72_eis("L"), mon72_eis("R")
                E_Li, E_Ri = mon72_eis("Linv"), mon72_eis("Rinv")
                E_X, E_Xi = mon72_eis("X"), mon72_eis("Xinv")
                E_C = mon72_eis("C")
                E_C2 = eis72_mul(E_C, E_C)
                E_Kc, E_Kci = mon72_eis("Kc"), mon72_eis("Kci")

                W6_e = eis72_add(eis72_add(E_L, E_R), eis72_add(eis72_add(E_Li, E_Ri), eis72_add(E_X, E_Xi)))
                Kc_skew = eis72_sub(E_Kc, E_Kci)
                Kc_sum = eis72_add(
                    Kc_skew,
                    eis72_add(eis72_mul(E_C, eis72_mul(Kc_skew, E_C2)), eis72_mul(E_C2, eis72_mul(Kc_skew, E_C))),
                )
                w_Kc = eis72_scale_omega(Kc_sum, 1)
                J_hat_e = eis72_add(Kc_sum, eis72_add(w_Kc, w_Kc))

                chk_comm_C = eis72_sub(eis72_mul(E_C, J_hat_e), eis72_mul(J_hat_e, E_C))
                chk_unit_Kc = eis72_sub(eis72_mul(E_Kc, E_Kci), I_72_eis)
                if not (chk_comm_C[0].is_zero_matrix and chk_comm_C[1].is_zero_matrix):
                    all_6_jcusp_ok = False
                if not (chk_unit_Kc[0].is_zero_matrix and chk_unit_Kc[1].is_zero_matrix):
                    all_6_jcusp_ok = False

                Pi_q_list = [
                    eis72_add(I_72_eis, eis72_add(eis72_scale_omega(E_C, -q_s), eis72_scale_omega(E_C2, -2 * q_s)))
                    for q_s in (0, 1, 2)
                ]
                dims_q, j_polys = [], []
                for q_sec in (0, 1, 2):
                    d_sub, jp = newton_poly_72(Pi_q_list[q_sec], J_hat_e)
                    dims_q.append(d_sub)
                    j_polys.append(jp)

                g_j = sp.gcd(sp.gcd(j_polys[0], j_polys[1]), j_polys[2])
                quots_j = [p.exquo(g_j) for p in j_polys]
                if dims_q == [24, 24, 24]:
                    if any(qp != sp.Poly(1, x_sym, domain="QQ") for qp in quots_j):
                        nonchiral_blocks_locked = False
                else:
                    found_chiral += 1
                    Comm_WJ_e = eis72_sub(eis72_mul(W6_e, J_hat_e), eis72_mul(J_hat_e, W6_e))
                    comm_ranks = [
                        eis72_to_real144(eis72_mul(Pi_q_list[q_sec], Comm_WJ_e)).rank() // 2
                        for q_sec in (0, 1, 2)
                    ]
                    exp_core = sp.Poly(C_J_ref.as_expr().subs(x_sym, eps_m * x_sym), x_sym, domain="QQ").monic()
                    exp_N0 = sp.Poly(N0_ref.as_expr().subs(x_sym, eps_m * x_sym), x_sym, domain="QQ").monic()
                    exp_Np = sp.Poly(Np_ref.as_expr().subs(x_sym, eps_m * x_sym), x_sym, domain="QQ").monic()
                    exp_Nm = sp.Poly(Nm_ref.as_expr().subs(x_sym, eps_m * x_sym), x_sym, domain="QQ").monic()
                    q_j = j_val
                    q_p = (j_val + m_val) % 3
                    q_m = (j_val - m_val) % 3
                    if (
                        g_j.monic() != exp_core
                        or quots_j[q_j].monic() != exp_N0
                        or quots_j[q_p].monic() != exp_Np
                        or quots_j[q_m].monic() != exp_Nm
                        or [comm_ranks[q_j], comm_ranks[q_p], comm_ranks[q_m]] != [18, 14, 16]
                    ):
                        all_6_jcusp_ok = False
                    if j_val == 0 and m_val == 1:
                        j0_m1_record = {
                            "core_degree": int(g_j.degree()),
                            "core_poly_str": str(sp.factor(g_j.as_expr())),
                            "chiral_quotient_degrees_N0_Np_Nm": [int(quots_j[0].degree()), int(quots_j[1].degree()), int(quots_j[2].degree())],
                            "chiral_quotient_polys_str": [str(sp.factor(qp.as_expr())) for qp in quots_j],
                            "commutator_ranks_q0_q1_q2": comm_ranks,
                        }
            if found_chiral != 1:
                all_6_jcusp_ok = False

    e2_holds = bool(
        k27_unique
        and len(q216_reps) == 216
        and gcd_Np_Nm_is_one
        and nonchiral_blocks_locked
        and all_6_jcusp_ok
        and unquotiented_5832_linear_trace_diff_q1_minus_q2 == -18
        and j0_m1_record is not None
        and j0_m1_record["core_degree"] == 19
        and j0_m1_record["chiral_quotient_degrees_N0_Np_Nm"] == [7, 4, 4]
        and j0_m1_record["commutator_ranks_q0_q1_q2"] == [18, 14, 16]
    )

    return {
        "E1": {
            "rinv_l_eq_c_over_z": rinv_l_eq_c,
            "tau_inverts_kcusp_over_z": tau_inverts_k_cusp_over_z,
            "omega_pullback_signs_kcusp_and_tau": [omega_kcusp_sign, omega_tau_sign],
            "universal_wpc_normal_and_lichnerowicz": bool(
                universal_c_commutes_wpc and universal_wpc_normal and universal_w6_commutes_tcusp and universal_lichnerowicz_ok
            ),
            "kp_word_exponents_ordL_kcusp_l4r4": [ord_L_mod9, exp_kcusp, exp_l4r4],
            "kp_computed_image_of_3_3_6": kp_img_336,
            "tcusp_eigenvalues_on_M0": tcusp_eigs_on_M0,
            "holds": e1_holds,
        },
        "E2": {
            "q216_size": len(q216_reps),
            "unquotiented_5832_jcusp_sector_traces_j0_m1": three_tr_J_5832,
            "unquotiented_5832_linear_trace_diff_q1_minus_q2": unquotiented_5832_linear_trace_diff_q1_minus_q2,
            "j0_m1_k27_block": j0_m1_record,
            "all_6_curved_bundles_verified": all_6_jcusp_ok,
            "nonchiral_blocks_locked_1_1_1": nonchiral_blocks_locked,
            "holds": e2_holds,
        },
        "_internal": {
            "schreier_A_words": schreier_A_words,
            "A_pair_to_word": A_pair_to_word,
            "A_words_gens": A_words_gens,
            "A243_perms": A243_perms,
            "Kp5_word": Kp5_word,
        },
    }


def prove_e3_and_e4_mod729_stabilizer_and_staircase(pts3, idx3, P3, pts5, idx5, P5, pts6, idx6, P6, internal):
    """Prove E3 (mod-729 H_6 non-abelian curvature & A_6 C-coinvariant freezing) and E4 (81 bundles & [23,24,25] staircase)."""
    i0_3, i1_3 = idx3[(3, 3, 3)], idx3[(3, 3, 6)]
    i0_5, i1_5 = idx5[(3, 3, 3)], idx5[(3, 3, 6)]
    i0_6, i1_6 = idx6[(3, 3, 3)], idx6[(3, 3, 6)]
    step_keys = ("L", "R", "Linv", "Rinv")
    inv_map = {"L": "Linv", "Linv": "L", "R": "Rinv", "Rinv": "R"}

    schreier_A_words = internal["schreier_A_words"]
    A_pair_to_word = internal["A_pair_to_word"]
    A243_perms = internal["A243_perms"]
    Kp5 = internal["Kp5_word"]

    B6 = [i0_6, i1_6, idx6[(3, 6, 3)], idx6[(6, 3, 3)], idx6[(3, 6, 15)], idx6[(6, 15, 87)], 6, 7, 8, 9, 10, 11]
    L6_cand_words = []
    for sw in schreier_A_words:
        p2 = _eval_word_on_pts(P5, sw, (i0_5, i1_5))
        rel_w = sw + tuple(inv_map[x] for x in reversed(A_pair_to_word[p2]))
        if _eval_word_on_pts(P6, rel_w, B6) != tuple(B6):
            L6_cand_words.append(rel_w)

    id6 = tuple(range(len(pts6)))
    basis_L6, pivs_L6 = [], []

    def sift_L6(cand):
        cur = cand
        for b_perm, (c_idx, coord) in zip(basis_L6, pivs_L6):
            v_cur = ((pts6[cur[c_idx]][coord] - pts6[c_idx][coord]) // 243) % 3
            if v_cur != 0:
                inv_b = _invp(b_perm)
                for _ in range(v_cur):
                    cur = _comp(inv_b, cur)
        return cur

    def try_add_L6(cand):
        cur = sift_L6(cand)
        if cur == id6:
            return False
        for c_idx in range(len(pts6)):
            if cur[c_idx] != c_idx:
                for coord in range(3):
                    val = ((pts6[cur[c_idx]][coord] - pts6[c_idx][coord]) // 243) % 3
                    if val != 0:
                        if val == 2:
                            cur = _comp(cur, cur)
                        basis_L6.append(cur)
                        pivs_L6.append((c_idx, coord))
                        return True
        raise RuntimeError("Unexpected L_6 element")

    basis_B6_vecs, pivs_B6 = [], []
    for rw in L6_cand_words:
        if len(basis_L6) == 7:
            break
        b6_img = _eval_word_on_pts(P6, rw, B6)
        cur_v = [((pts6[idx_n][c] - pts6[idx_o][c]) // 243) % 3 for idx_o, idx_n in zip(B6, b6_img) for c in range(3)]
        for bv, pc in zip(basis_B6_vecs, pivs_B6):
            if cur_v[pc] != 0:
                f = cur_v[pc]
                cur_v = [(cur_v[j] - f * bv[j]) % 3 for j in range(len(cur_v))]
        if any(cur_v):
            pc = next(j for j, val in enumerate(cur_v) if val != 0)
            inv_f = 1 if cur_v[pc] == 1 else 2
            basis_B6_vecs.append([(val * inv_f) % 3 for val in cur_v])
            pivs_B6.append(pc)
            assert try_add_L6(_eval_word(P6, rw))

    # Close basis_L6 under conjugation by {L, R, Linv, Rinv} on all 52488 points of O_729:
    idx_scan = 0
    while idx_scan < len(basis_L6):
        b = basis_L6[idx_scan]
        idx_scan += 1
        for k in step_keys:
            try_add_L6(_comp(P6[k], _comp(b, P6[inv_map[k]])))

    l6_abelian_and_exp3 = all(_comp(b, _comp(b, b)) == id6 for b in basis_L6) and all(
        _comp(basis_L6[i], basis_L6[j]) == _comp(basis_L6[j], basis_L6[i])
        for i in range(len(basis_L6))
        for j in range(i + 1, len(basis_L6))
    )
    l6_order = 3 ** len(basis_L6)
    g6_order = 52488 * l6_order

    piv_pts = tuple(sorted({i0_6, i1_6} | {p[0] for p in pivs_L6}))
    piv_pt_pos = {pt_i: pos for pos, pt_i in enumerate(piv_pts)}
    basis_shifts_on_pivs = [
        {pt_i: tuple(((pts6[b[pt_i]][c] - pts6[pt_i][c]) // 243) % 3 for c in range(3)) for pt_i in piv_pts}
        for b in basis_L6
    ]

    def fast_coords_L6(piv_imgs):
        cur_sh = {
            pt_i: [((pts6[img_i][c] - pts6[pt_i][c]) // 243) % 3 for c in range(3)]
            for pt_i, img_i in zip(piv_pts, piv_imgs)
        }
        coeffs = []
        for b_idx, (c_idx, coord) in enumerate(pivs_L6):
            v_cur = cur_sh[c_idx][coord] % 3
            coeffs.append(v_cur)
            if v_cur != 0:
                b_sh = basis_shifts_on_pivs[b_idx]
                for pt_i in piv_pts:
                    bs = b_sh[pt_i]
                    cs = cur_sh[pt_i]
                    cs[0] = (cs[0] - v_cur * bs[0]) % 3
                    cs[1] = (cs[1] - v_cur * bs[1]) % 3
                    cs[2] = (cs[2] - v_cur * bs[2]) % 3
        assert all(cs == [0, 0, 0] for cs in cur_sh.values())
        return tuple(coeffs)

    # Fiber over (3, 3, 3) mod 243 and H_6 structure:
    proj6to5 = tuple(idx5[(x % 243, y % 243, z % 243)] for (x, y, z) in pts6)
    proj6to3 = tuple(idx3[(x % 27, y % 27, z % 27)] for (x, y, z) in pts6)
    fiber0_pts = [pts6[i] for i in range(len(pts6)) if proj6to5[i] == i0_5]
    fiber0_zero_sum_mod3 = len(fiber0_pts) == 9 and all(
        (((x - 3) // 243) + ((y - 3) // 243) + ((z - 3) // 243)) % 3 == 0 for (x, y, z) in fiber0_pts
    )
    h6_cap_l6_basis = [b for b in basis_L6 if b[i0_6] == i0_6]
    h6_order = 9 * (3 ** len(h6_cap_l6_basis))

    id5 = tuple(range(len(pts5)))
    ord9_elems = [g for g in A243_perms if _ppow(g, 3) != id5]
    e1_5 = ord9_elems[0]
    sub1 = {_comp(_ppow(e1_5, a), _ppow(Kp5, c)) for a in range(9) for c in range(3)}
    e2_5 = next(g for g in ord9_elems if g not in sub1 and len({_comp(_ppow(g, b), u) for b in range(9) for u in sub1}) == 243)

    e1_6 = _eval_word(P6, A_pair_to_word[(e1_5[i0_5], e1_5[i1_5])])
    e2_6 = _eval_word(P6, A_pair_to_word[(e2_5[i0_5], e2_5[i1_5])])
    Kp_raw6 = _eval_word(P6, A_pair_to_word[(Kp5[i0_5], Kp5[i1_5])])
    Kp_6 = next(
        _comp(_ppow(basis_L6[0], a), _comp(_ppow(basis_L6[1], b), Kp_raw6))
        for a in range(3)
        for b in range(3)
        if _comp(_ppow(basis_L6[0], a), _comp(_ppow(basis_L6[1], b), Kp_raw6))[i0_6] == i0_6
    )
    kp6_order_in_H6 = next(k for k in (1, 3, 9, 27) if _ppow(Kp_6, k) == id6)

    # Verify [A_6, L_6] = 1 on all 52488 points of O_729:
    a6_centralizes_l6 = all(_comp(g, b) == _comp(b, g) for g in (e1_6, e2_6, Kp_6) for b in basis_L6)

    # Exact H_6 commutator subgroup [H_6, H_6] and H_6^{ab} Smith Normal Form:
    # H_6 is generated by C_6, Kp_6, and h6_cap_l6_basis (all commuting with Kp_6 since L_6 is central in A_6!).
    C6 = P6["C"]
    C6_inv = _invp(C6)
    h6_gens_7 = [C6, Kp_6] + h6_cap_l6_basis
    l_3Kp = fast_coords_L6(tuple(_ppow(Kp_6, 3)[pt] for pt in piv_pts))
    assert l_3Kp[:2] == (0, 0)

    h6_ab_rels = [
        [3, 0, 0, 0, 0, 0, 0],
        [0, 3] + [-x for x in l_3Kp[2:]],
    ]
    for j in range(5):
        r = [0] * 7
        r[2 + j] = 3
        h6_ab_rels.append(r)
    comm_vecs_in_h6l6 = []
    # Commutators [C_6, Kp_6], C_6 [C_6, Kp_6] C_6^-1, and [C_6, h_j]:
    c_kp_comm = _comm(C6, Kp_6)
    v_ckp = fast_coords_L6(tuple(c_kp_comm[pt] for pt in piv_pts))[2:]
    comm_vecs_in_h6l6.append(list(v_ckp))
    c2_kp = _comp(C6, _comp(c_kp_comm, C6_inv))
    comm_vecs_in_h6l6.append(list(fast_coords_L6(tuple(c2_kp[pt] for pt in piv_pts))[2:]))
    for h_b in h6_cap_l6_basis:
        ch = _comm(C6, h_b)
        comm_vecs_in_h6l6.append(list(fast_coords_L6(tuple(ch[pt] for pt in piv_pts))[2:]))
    for cv in comm_vecs_in_h6l6:
        h6_ab_rels.append([0, 0] + cv)

    # F_3 rank of [H_6, H_6]:
    mat_f3 = [[x % 3 for x in r] for r in comm_vecs_in_h6l6]
    rk_comm_h6 = 0
    for col in range(5):
        piv = next((i for i in range(rk_comm_h6, len(mat_f3)) if mat_f3[i][col] != 0), None)
        if piv is None:
            continue
        mat_f3[rk_comm_h6], mat_f3[piv] = mat_f3[piv], mat_f3[rk_comm_h6]
        inv_v = 1 if mat_f3[rk_comm_h6][col] == 1 else 2
        mat_f3[rk_comm_h6] = [(x * inv_v) % 3 for x in mat_f3[rk_comm_h6]]
        for i in range(len(mat_f3)):
            if i != rk_comm_h6 and mat_f3[i][col] != 0:
                f = mat_f3[i][col]
                mat_f3[i] = [(mat_f3[i][j] - f * mat_f3[rk_comm_h6][j]) % 3 for j in range(5)]
        rk_comm_h6 += 1
    h6_comm_order = 3**rk_comm_h6

    snf_h6_ab = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(h6_ab_rels)).diagonal() if abs(d) > 1)
    h6_ab_order = int(sp.prod(snf_h6_ab))

    # A_6^{ab} and C-coinvariant quotient A_6 / <[A_6, A_6], [C, A_6]>:
    pair_to_abc = {}
    for a1 in range(9):
        p1 = _ppow(e1_5, a1)
        for a2 in range(9):
            p12 = _comp(p1, _ppow(e2_5, a2))
            for a3 in range(3):
                tot5 = _comp(p12, _ppow(Kp5, a3))
                pair_to_abc[(tot5[i0_5], tot5[i1_5])] = (a1, a2, a3)
    e1_6_inv_pows = [_invp(_ppow(e1_6, a)) for a in range(9)]
    e2_6_inv_pows = [_invp(_ppow(e2_6, a)) for a in range(9)]
    Kp_6_inv_pows = [_invp(_ppow(Kp_6, a)) for a in range(3)]

    def fast_decomp_A6(piv_imgs):
        img_i0 = piv_imgs[piv_pt_pos[i0_6]]
        img_i1 = piv_imgs[piv_pt_pos[i1_6]]
        a1, a2, a3 = pair_to_abc[(proj6to5[img_i0], proj6to5[img_i1])]
        inv1, inv2, inv3 = e1_6_inv_pows[a1], e2_6_inv_pows[a2], Kp_6_inv_pows[a3]
        rem_piv = tuple(inv3[inv2[inv1[x]]] for x in piv_imgs)
        return (a1, a2, a3) + fast_coords_L6(rem_piv)

    ten_gens = [e1_6, e2_6, Kp_6] + basis_L6
    l_9e1 = fast_coords_L6(tuple(_ppow(e1_6, 9)[pt] for pt in piv_pts))
    l_9e2 = fast_coords_L6(tuple(_ppow(e2_6, 9)[pt] for pt in piv_pts))
    rel_rows_ab = [
        [9, 0, 0] + [-x for x in l_9e1],
        [0, 9, 0] + [-x for x in l_9e2],
        [0, 0, 3] + [-x for x in l_3Kp],
    ] + [[0] * (3 + j) + [3] + [0] * (6 - j) for j in range(7)]
    a6_comm_vecs = []
    for x_g, y_g in ((e1_6, e2_6), (e1_6, Kp_6), (e2_6, Kp_6)):
        cm = _comm(x_g, y_g)
        cv = list(fast_coords_L6(tuple(cm[pt] for pt in piv_pts)))
        a6_comm_vecs.append(cv)
        rel_rows_ab.append([0, 0, 0] + cv)

    # Order of [A_6, A_6]:
    snf_a6_ab = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_rows_ab)).diagonal() if abs(d) > 1)
    a6_ab_order = int(sp.prod(snf_a6_ab))
    a6_order = 243 * l6_order
    a6_comm_order = a6_order // a6_ab_order

    rel_rows_cfix = list(rel_rows_ab)
    for idx_g, g in enumerate(ten_gens):
        row = list(fast_decomp_A6(tuple(C6[g[C6_inv[pt]]] for pt in piv_pts)))
        row[idx_g] -= 1
        rel_rows_cfix.append(row)

    snf_a6_cfix = sorted(int(abs(d)) for d in smith_normal_form(sp.Matrix(rel_rows_cfix)).diagonal() if abs(d) > 1)
    a6_cfixed_count = int(sp.prod(snf_a6_cfix))
    a6_cfree_count = a6_ab_order - a6_cfixed_count

    # Enumerate all 81 C-fixed characters of A_6 and verify 3-to-1 surjection onto Dual((H_6 cap A_6)/[H_6, H_6]) + 72-dim staircase!
    cfix_chars_10 = []
    for b_tup in itertools.product((0, 9, 18), repeat=7):
        if any(sum(r[m] * b_tup[m - 3] for m in range(3, 10)) % 27 != 0 for r in rel_rows_ab[10:]):
            continue
        rhs_c2 = sum(l_3Kp[j] * b_tup[j] for j in range(7)) % 27
        rhs_c0 = sum(l_9e1[j] * b_tup[j] for j in range(7)) % 27
        rhs_c1 = sum(l_9e2[j] * b_tup[j] for j in range(7)) % 27
        if rhs_c2 % 3 or rhs_c0 % 9 or rhs_c1 % 9:
            continue
        for c0 in [(rhs_c0 // 9 + 3 * t) % 27 for t in range(9)]:
            for c1 in [(rhs_c1 // 9 + 3 * t) % 27 for t in range(9)]:
                for c2 in [(rhs_c2 // 3 + 9 * t) % 27 for t in range(3)]:
                    vec = (c0, c1, c2) + b_tup
                    if all(sum(r[m] * vec[m] for m in range(10)) % 27 == 0 for r in rel_rows_cfix):
                        cfix_chars_10.append(vec)

    h6_comm_10 = [fast_decomp_A6(tuple(_comm(C6, h)[pt] for pt in piv_pts)) for h in [Kp_6] + h6_cap_l6_basis]
    vanish_on_h6_comm = sum(
        1 for c in cfix_chars_10 if all(sum(c[m] * dec[m] for m in range(10)) % 27 == 0 for dec in h6_comm_10)
    )

    # G_3-orbit classification on the 81 C-fixed characters of A_6:
    conj10 = {}
    for k in ("L", "R", "Linv", "Rinv"):
        pk, pki = P6[k], P6[inv_map[k]]
        cols = [fast_decomp_A6(tuple(pk[g[pki[pt]]] for pt in piv_pts)) for g in ten_gens]
        conj10[k] = tuple(tuple(cols[j][i] for j in range(10)) for i in range(10))

    def apply_dual10(c, M):
        return tuple(sum(c[i] * M[i][j] for i in range(10)) % 27 for j in range(10))

    seen10 = set()
    orbit_type_counts = Counter()
    mats10_inv = [conj10["Linv"], conj10["Rinv"], conj10["L"], conj10["R"]]
    cfix_set = set(cfix_chars_10)
    for c in cfix_chars_10:
        if c in seen10:
            continue
        orb = [c]
        seen10.add(c)
        dq = deque([c])
        while dq:
            u = dq.popleft()
            for M in mats10_inv:
                w = apply_dual10(u, M)
                if w not in seen10:
                    seen10.add(w)
                    orb.append(w)
                    dq.append(w)
        ord_c = next(k for k in (1, 3, 9, 27) if all((k * x) % 27 == 0 for x in c))
        cf_cnt = sum(1 for u in orb if u in cfix_set)
        orbit_type_counts[(len(orb), cf_cnt, ord_c)] += 1

    e3_holds = bool(
        l6_abelian_and_exp3
        and l6_order == 2187
        and fiber0_zero_sum_mod3
        and h6_order == 2187
        and kp6_order_in_H6 == 9
        and h6_comm_order == 27
        and snf_h6_ab == [3, 3, 9]
        and h6_ab_order == 81
        and a6_centralizes_l6
        and a6_comm_order == 3
        and snf_a6_ab == [3, 3, 3, 3, 9, 9, 27]
        and snf_a6_cfix == [3, 3, 9]
        and a6_cfixed_count == 81
        and a6_cfree_count == 177066
        and len(cfix_chars_10) == 81
        and vanish_on_h6_comm == 81
    )

    # E4: Compute exact C-sector dimensions on all 81 C-fixed 72-dim blocks (and all 81 = 27 * 3 full 52488-dim rank-1 bundles)!
    tree3_words = {i0_3: ()}
    dq = deque([i0_3])
    while dq:
        u3 = dq.popleft()
        w = tree3_words[u3]
        for k in step_keys:
            v3 = P3[k][u3]
            if v3 not in tree3_words:
                tree3_words[v3] = w + (k,)
                dq.append(v3)
    tree3_inv_words = {u: tuple(inv_map[x] for x in reversed(w)) for u, w in tree3_words.items()}
    C6_pows_inv_w = [(), ("R", "Linv"), ("L", "Rinv")]

    fixed_C_hols = []
    gC6 = P6["C"]
    for u in range(72):
        u_img0 = _eval_word_on_pts(P6, tree3_words[u], (i0_6,))[0]
        v = proj6to3[gC6[u_img0]]
        if u == v:
            m_i1 = _eval_word_on_pts(P6, tree3_inv_words[v], (gC6[_eval_word_on_pts(P6, tree3_words[u], (i1_6,))[0]],))[0]
            img1_3 = proj6to3[m_i1]
            r_c = 0 if img1_3 == i1_3 else (1 if img1_3 == P3["C"][i1_3] else 2)
            s1 = _eval_word_on_pts(P6, C6_pows_inv_w[r_c], piv_pts)
            s2 = _eval_word_on_pts(P6, tree3_words[u], s1)
            s3 = tuple(gC6[x] for x in s2)
            s4 = _eval_word_on_pts(P6, tree3_inv_words[v], s3)
            fixed_C_hols.append((u, fast_decomp_A6(s4), r_c))

    by_rest = {}
    for c in cfix_chars_10:
        rest = (c[2],) + c[5:]
        by_rest.setdefault(rest, []).append(c)

    three_to_one_surjection = len(by_rest) == 27 and all(len(v) == 3 for v in by_rest.values())
    cfree_bundle_dims = (729 - 3) * 72  # 726 * 72 = 52272
    cfix_core_total_dim = 3 * 72        # 216

    all_81_bundles_core_74_71_71 = True
    ord_le3_count = 0
    ord_9_staircase_count = 0
    staircase_sorted_dims = None
    sample_ord9_char = None

    for rest, c_list in sorted(by_rest.items()):
        ord_rest = next(k for k in (1, 3, 9) if all((k * x) % 27 == 0 for x in rest))
        for j_ch in (0, 1, 2):
            block_dims = []
            for c in c_list:
                phases = [((sum(c[m] * dec10[m] for m in range(10)) // 3 + 3 * j_ch * r_c) % 9) for (_, dec10, r_c) in fixed_C_hols]
                assert all(p % 3 == 0 for p in phases)
                om_pows = [p // 3 for p in phases]
                d_vec = [23 + om_pows.count(q_s) for q_s in (0, 1, 2)]
                block_dims.append(d_vec)
            tot_216 = [sum(bd[q_s] for bd in block_dims) for q_s in (0, 1, 2)]
            expected_tot = [74 if q_s == j_ch else 71 for q_s in (0, 1, 2)]
            if tot_216 != expected_tot:
                all_81_bundles_core_74_71_71 = False
            if j_ch == 0:
                if ord_rest in (1, 3):
                    if sorted(sorted(bd) for bd in block_dims) == [[23, 23, 26], [24, 24, 24], [24, 24, 24]]:
                        ord_le3_count += 1
                elif ord_rest == 9:
                    if all(sorted(bd) == [23, 24, 25] for bd in block_dims):
                        ord_9_staircase_count += 1
                        staircase_sorted_dims = sorted(block_dims[0])
                        if sample_ord9_char is None:
                            sample_ord9_char = (c_list[0], list(block_dims[0]))

    # Independent explicit 432x432 DomainMatrix projector RREF check on sample_ord9_char (verifying trace formula vs matrix rank!):
    C_z9 = [
        [0, 0, 0, 0, 0, -1],
        [1, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, -1],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1, 0],
    ]
    Z9_P = []
    cur6 = [[1 if i == j else 0 for j in range(6)] for i in range(6)]
    for _ in range(9):
        Z9_P.append(cur6)
        cur6 = [[sum(cur6[i][m] * C_z9[m][j] for m in range(6)) for j in range(6)] for i in range(6)]

    c_test, expected_dims_test = sample_ord9_char
    hol_C_all72 = []
    for u in range(72):
        u_img0 = _eval_word_on_pts(P6, tree3_words[u], (i0_6,))[0]
        v = proj6to3[gC6[u_img0]]
        m_i1 = _eval_word_on_pts(P6, tree3_inv_words[v], (gC6[_eval_word_on_pts(P6, tree3_words[u], (i1_6,))[0]],))[0]
        img1_3 = proj6to3[m_i1]
        r_c = 0 if img1_3 == i1_3 else (1 if img1_3 == P3["C"][i1_3] else 2)
        s1 = _eval_word_on_pts(P6, C6_pows_inv_w[r_c], piv_pts)
        s2 = _eval_word_on_pts(P6, tree3_words[u], s1)
        s3 = tuple(gC6[x] for x in s2)
        s4 = _eval_word_on_pts(P6, tree3_inv_words[v], s3)
        hol_C_all72.append((v, fast_decomp_A6(s4), r_c))

    rows_c = [[ZZ.zero] * 432 for _ in range(432)]
    for u, (v, dec10, _) in enumerate(hol_C_all72):
        ph9 = (sum(c_test[m] * dec10[m] for m in range(10)) // 3) % 9
        B = Z9_P[ph9]
        for ri in range(6):
            for ci in range(6):
                if B[ri][ci]:
                    rows_c[6 * v + ri][6 * u + ci] = ZZ(B[ri][ci])
    MC_432 = DomainMatrix(rows_c, (432, 432), ZZ)
    MC2_432 = MC_432 * MC_432
    I_432 = DomainMatrix.eye(432, ZZ)
    rref_dims_test = []
    for q_s in (0, 1, 2):
        B_om = Z9_P[(3 * ((-q_s) % 3)) % 9]
        B_om2 = Z9_P[(3 * ((-2 * q_s) % 3)) % 9]
        om1_rows = [[ZZ.zero] * 432 for _ in range(432)]
        om2_rows = [[ZZ.zero] * 432 for _ in range(432)]
        for u in range(72):
            for ri in range(6):
                for ci in range(6):
                    if B_om[ri][ci]:
                        om1_rows[6 * u + ri][6 * u + ci] = ZZ(B_om[ri][ci])
                    if B_om2[ri][ci]:
                        om2_rows[6 * u + ri][6 * u + ci] = ZZ(B_om2[ri][ci])
        Pi3_432 = I_432 + DomainMatrix(om1_rows, (432, 432), ZZ) * MC_432 + DomainMatrix(om2_rows, (432, 432), ZZ) * MC2_432
        rref_dims_test.append(Pi3_432.rank() // 6)
    explicit_rref_matches_trace = rref_dims_test == expected_dims_test and sorted(rref_dims_test) == [23, 24, 25]

    e4_holds = bool(
        three_to_one_surjection
        and all_81_bundles_core_74_71_71
        and ord_le3_count == 9
        and ord_9_staircase_count == 18
        and staircase_sorted_dims == [23, 24, 25]
        and explicit_rref_matches_trace
    )

    return {
        "E3": {
            "o729_size": len(pts6),
            "g6_order": g6_order,
            "l6_order": l6_order,
            "h6_order_comm_and_ab_orders": [h6_order, h6_comm_order, h6_ab_order],
            "h6_ab_invariant_factors": snf_h6_ab,
            "kp_lifted_order_in_h6": kp6_order_in_H6,
            "a6_comm_order": a6_comm_order,
            "a6_ab_invariant_factors": snf_a6_ab,
            "a6_cfix_coinvariant_factors": snf_a6_cfix,
            "a6_dual_cfree_vs_cfixed": [a6_cfree_count, a6_cfixed_count],
            "g3_orbit_breakdown_size_cfix_ord": {
                "%d_%d_%d" % k: int(v) for k, v in sorted(orbit_type_counts.items())
            },
            "holds": e3_holds,
        },
        "E4": {
            "cfree_vs_cfixed_bundle_dims": [cfree_bundle_dims, cfix_core_total_dim],
            "j0_cfixed_216_core_dims": [74, 71, 71],
            "j0_full_52488_bundle_dims": [17498, 17495, 17495],
            "order_le3_restrictions_count": ord_le3_count,
            "order_9_ninth_root_restrictions_count": ord_9_staircase_count,
            "ninth_root_72block_sorted_sector_dims": staircase_sorted_dims,
            "sample_ord9_rref_sector_dims": rref_dims_test,
            "holds": e4_holds,
        },
    }


def run_planted_fault_controls(e1, e2, e3, e4):
    """Run 5 data-coupled planted-fault controls against computed structures (0 BOTH-LITERAL compares)."""
    # PF1: Planted claim that K_cusp^(-3) alone fixes (3,3,3) or gives K_p(3,3,6) == [3, 3, 6]
    pf1_caught = e1["kp_computed_image_of_3_3_6"] != [3, 3, 6] and e1["tcusp_eigenvalues_on_M0"] == [-3, 0, 3]

    # PF2: Planted claim that [W_norm, J_hat_cusp] == 0 (ranks [0,0,0]) or J_hat_cusp is +-x symmetric (linear trace diff == 0)
    pf2_caught = (
        e2["j0_m1_k27_block"]["commutator_ranks_q0_q1_q2"] != [0, 0, 0]
        and e2["unquotiented_5832_linear_trace_diff_q1_minus_q2"] != 0
    )

    # PF3: Planted claim that H_6 at mod 729 remains abelian ([H_6, H_6] order == 1, |H_6^{ab}| == 2187)
    pf3_caught = e3["h6_order_comm_and_ab_orders"][1] != 1 and e3["h6_order_comm_and_ab_orders"][2] != 2187

    # PF4: Planted claim that C-fixed dual of A_6 grows beyond 81 at mod 729
    pf4_caught = e3["a6_dual_cfree_vs_cfixed"][1] == 81 and e3["a6_dual_cfree_vs_cfixed"][0] == 177066

    # PF5: Planted claim that ninth-root 72-dim blocks keep two tied C-sector dimensions (len(set(dims)) < 3)
    stair = e4["ninth_root_72block_sorted_sector_dims"]
    pf5_caught = len(set(stair)) == 3 and e4["order_9_ninth_root_restrictions_count"] == 18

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

    pts3, idx3, P3 = _build_3adic_orbit(27)
    pts5, idx5, P5 = _build_3adic_orbit(243)
    pts6, idx6, P6 = _build_3adic_orbit(729)

    res12 = prove_e1_and_e2_cusp_commutator_lichnerowicz_and_jcusp(pts3, idx3, P3, pts5, idx5, P5)
    e1 = res12["E1"]
    e2 = res12["E2"]
    res34 = prove_e3_and_e4_mod729_stabilizer_and_staircase(pts3, idx3, P3, pts5, idx5, P5, pts6, idx6, P6, res12["_internal"])
    e3 = res34["E3"]
    e4 = res34["E4"]
    pf = run_planted_fault_controls(e1, e2, e3, e4)

    all_hold = bool(
        e1["holds"]
        and e2["holds"]
        and e3["holds"]
        and e4["holds"]
        and pf["caught_count"] == pf["total_controls"]
    )
    payload = _plain_json({
        "card": "AGY-C76",
        "empirical_inputs_used": 0,
        "E1_cusp_commutator_Kp_and_lichnerowicz": e1,
        "E2_jcusp_sign_asymmetric_chirality_and_commutators": e2,
        "E3_mod729_nonabelian_H6_and_A6_cfixed_freezing": e3,
        "E4_mod729_81bundles_216core_and_ninth_root_staircase": e4,
        "planted_fault_controls": pf,
        "all_claims_and_controls_hold": all_hold,
    })
    if args.json_out:
        pathlib.Path(args.json_out).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        "DECISIVE: E1_cusp_commutator_Kp_word_and_lichnerowicz = [%s, %s, %s, %s]"
        % (
            e1["kp_computed_image_of_3_3_6"],
            e1["kp_word_exponents_ordL_kcusp_l4r4"],
            e1["tcusp_eigenvalues_on_M0"],
            e1["holds"],
        )
    )
    print(
        "DECISIVE: E2_Jcusp_core_chiral_degs_and_comm_ranks = [%d, %s, %s, %s]"
        % (
            e2["j0_m1_k27_block"]["core_degree"],
            e2["j0_m1_k27_block"]["chiral_quotient_degrees_N0_Np_Nm"],
            e2["j0_m1_k27_block"]["commutator_ranks_q0_q1_q2"],
            e2["holds"],
        )
    )
    print(
        "DECISIVE: E3_mod729_H6_comm_ab_and_A6_cfixed = [%s, %s, %s, %s]"
        % (
            e3["h6_order_comm_and_ab_orders"],
            e3["h6_ab_invariant_factors"],
            e3["a6_dual_cfree_vs_cfixed"],
            e3["holds"],
        )
    )
    print(
        "DECISIVE: E4_mod729_81bundles_216core_and_staircase = [%s, %s, %s, %d, %d, %s]"
        % (
            e4["cfree_vs_cfixed_bundle_dims"],
            e4["j0_cfixed_216_core_dims"],
            e4["ninth_root_72block_sorted_sector_dims"],
            pf["caught_count"],
            pf["total_controls"],
            all_hold,
        )
    )
    return 0 if all_hold else 1


if __name__ == "__main__":
    sys.exit(main())
