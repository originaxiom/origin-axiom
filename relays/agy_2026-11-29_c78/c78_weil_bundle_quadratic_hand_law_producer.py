#!/usr/bin/env python3
"""Card AGY-C78 Producer: Direct Exact Answer to M29 and M30 on Diagonal & Curved Weil Bundles.

1. E1: GL(2, Z) / SL(2, Z) renamings (swap P, order-4 reversal g = L^-1 R^2, i -> -i) and exact
   cyclotomic Q(omega) bare-register Weil(N, r) hand-and-tick law across 14 odd levels (up to N = 243).
2. E2: Direct answer on C70 diagonal bundles O_{3^k} (x) Weil(N, r) across k in {2..6} (mod 9..729,
   up to 52,488 base states) and N in {3, 9, 27, 81, 243, 15, 5, 13}, r in {+1, -1}: both X_bundle and
   Y_bundle(T) carry F_k = |Fix(C_base)|, yielding the naming-free, level-free (k >= 3) quadratic law
   X_bundle * Y_bundle(T) = |Fix(C_base)|^2 * (-2/sqrt(3)) = 9 * (-2/sqrt(3)) = -6*sqrt(3) (and -8/sqrt(3)
   at k = 2; 0 on 1 mod 4 fiber primes 5 and 13), while per-fixed-point normalization gives 3 * (-2/sqrt(3)).
3. E3: Explicit DomainMatrix operator realization of anti-unitary J_P = (P_base (x) rho(S)) o K, unitary
   order-4 U_g = g_base (x) rho(g), r -> -r, and non-factorizable 216x216 Eisenstein Householder unitary
   basis-scrambling invariance on O_27 (x) Weil(3, 1).
4. E4: Mod-243 curved subbundle holonomy cancellation theorem explaining k >= 3 level-freedom: on
   O_243 / K_27 (216 = 3 x 72 states, K_27 = [C_base, A_243]), the 3 fixed mod-27 fibers carry holonomies
   {1, omega, omega^2}, giving tr_{B_1}(C) = tr_{B_2}(C) = tr_{B_1}(LRC) = tr_{B_2}(LRC) = 0 so 100% of
   -6*sqrt(3) resides on the flat mod-27 sector B_0.

Standalone read-only execution: python3 -I <path> [--control | optional_output_json]
"""

import json
import pathlib
import sys
import sympy as sp
from sympy.polys.matrices import DomainMatrix


def inv_perm(p):
    out = [0] * len(p)
    for i, j in enumerate(p):
        out[j] = i
    return out


def comp_perm(a, b):
    return [a[j] for j in b]


def build_o_mod_3k(k):
    """BFS on O_{3^k} using collision-free integer keys (avoids Python 3-tuple hash collisions at k=6!)."""
    m = 3 ** k
    m1 = 3 ** (k - 1)
    m1_sq = m1 * m1

    def pack(x, y, z):
        return (x // 3) * m1_sq + (y // 3) * m1 + (z // 3)

    seed = (3 % m, 3 % m, 3 % m)
    orb_keys = [pack(*seed)]
    orb = [seed]
    seen = {orb_keys[0]}
    qi = 0
    while qi < len(orb):
        x, y, z = orb[qi]
        qi += 1
        for nx, ny, nz in (
            (x, z, (x * z - y) % m),
            (z, y, (y * z - x) % m),
            (x, (x * y - z) % m, y),
            ((y * x - z) % m, y, x),
        ):
            ky = pack(nx, ny, nz)
            if ky not in seen:
                seen.add(ky)
                orb_keys.append(ky)
                orb.append((nx, ny, nz))
    order = sorted(range(len(orb)), key=orb_keys.__getitem__)
    orb = [orb[i] for i in order]
    idx = {orb_keys[order[i]]: i for i in range(len(orb))}
    pL = [idx[pack(x, z, (x * z - y) % m)] for x, y, z in orb]
    pR = [idx[pack(z, y, (y * z - x) % m)] for x, y, z in orb]
    pP = [idx[pack(y, x, z)] for x, y, z in orb]
    pXYZ = [idx[pack(y, z, x)] for x, y, z in orb]
    return orb, pL, pR, pP, pXYZ


# ---------------------------------------------------------------------------
# Exact Cyclotomic Polynomial -> Q(omega) Arithmetic (Zero Floats)
# ---------------------------------------------------------------------------

class ExactCyclotomicQOmega:
    """Exact arithmetic in Z[zeta_M]/(Phi_M) projecting verified traces to a + b*omega in Q(omega)."""

    def __init__(self, M):
        self.M = M
        x = sp.Symbol("x")
        phi_poly = sp.Poly(sp.cyclotomic_poly(M, x), x, domain="ZZ")
        self.deg = phi_poly.degree()
        self.phi_asc = list(reversed([int(c) for c in phi_poly.all_coeffs()]))
        s3 = M // 3
        w_cnt = [0] * M
        w_cnt[s3] = 1
        self.w_vec = self.reduce_counts(w_cnt)
        self.idx_w = next(i for i in range(1, self.deg) if self.w_vec[i] != 0)

    def reduce_counts(self, cnt):
        buf = list(cnt)
        deg = self.deg
        pa = self.phi_asc
        for k in range(len(buf) - 1, deg - 1, -1):
            v = buf[k]
            if v:
                base = k - deg
                for j in range(deg):
                    buf[base + j] -= v * pa[j]
                buf[k] = 0
        return buf[:deg]

    def mul_counts(self, a_cnt, b_cnt):
        M = self.M
        out = [0] * M
        nza = [(i, v) for i, v in enumerate(a_cnt) if v]
        nzb = [(j, w) for j, w in enumerate(b_cnt) if w]
        for i, v in nza:
            for j, w in nzb:
                out[(i + j) % M] += v * w
        return out

    def to_q_omega(self, cnt, denom):
        """Return (a, b, in_subspace_ok) for (sum cnt[e]*zeta_M^e)/denom = a + b*omega."""
        vec = self.reduce_counts(cnt)
        wv = self.w_vec
        iw = self.idx_w
        b = sp.Rational(vec[iw], wv[iw] * denom)
        a = sp.Rational(vec[0], denom) - b * wv[0]
        ok = True
        for i in range(self.deg):
            target = (a if i == 0 else sp.Integer(0)) + b * wv[i]
            if sp.Rational(vec[i], denom) != target:
                ok = False
                break
        return a, b, ok


def q_omega_index_and_phase(n_dim_val, tr_k, tr_k2, tr_t, tr_tk, tr_tk2):
    """Given exact (a, b) pairs in Q(omega) for tr(I)=n_dim_val, tr(K), tr(K^2), tr(T), tr(TK), tr(TK^2):
    Compute exact d_0, d_1, d_2, X = d_1 - d_2, and sqrt3_Y = sqrt(3) * Im tr(T(Pi_1 + Pi_2)).
    Recall omega = -1/2 + i*sqrt(3)/2, omega^2 = -1 - omega:
      (a1 + b1*omega)*omega^2 + (a2 + b2*omega)*omega
        = (-a1 + (b1 - a1)*omega) + (-b2 + (a2 - b2)*omega)
        = (-a1 - b2) + (a2 - a1 + b1 - b2)*omega.
    And Im(A + B*omega) = (sqrt(3)/2) * B, so sqrt(3) * Im(A + B*omega) = (3/2) * B!
    """
    a1, b1 = tr_k
    a2, b2 = tr_k2
    # tr(I + K + K^2) = (n + a1 + a2) + (b1 + b2)*omega
    s0_a = sp.Integer(n_dim_val) + a1 + a2
    s0_b = b1 + b2
    # tr(I + omega^-1 K + omega^-2 K^2) = tr(I + omega^2 K + omega K^2)
    # Note (a1 + b1*omega)*omega^2 = (b1 - a1) - a1*omega, and (a2 + b2*omega)*omega = -b2 + (a2 - b2)*omega!
    s1_a = sp.Integer(n_dim_val) + b1 - a1 - b2
    s1_b = a2 - b2 - a1
    # tr(I + omega^-2 K + omega^-1 K^2) = tr(I + omega K + omega^2 K^2)
    s2_a = sp.Integer(n_dim_val) + b2 - a2 - b1
    s2_b = a1 - b1 - a2
    real_dims_ok = (s0_b == 0 and s1_b == 0 and s2_b == 0 and s0_a % 3 == 0 and s1_a % 3 == 0 and s2_a % 3 == 0)
    d0 = s0_a / sp.Integer(3)
    d1 = s1_a / sp.Integer(3)
    d2 = s2_a / sp.Integer(3)
    x_idx = d1 - d2

    # Pi_1 + Pi_2 = (2*I - K - K^2) / 3 => tr(T(Pi_1 + Pi_2)) = (2*tr(T) - tr(TK) - tr(TK^2)) / 3
    ta, tb = tr_t
    tka, tkb = tr_tk
    tk2a, tk2b = tr_tk2
    ch_b = (sp.Integer(2) * tb - tkb - tk2b) / sp.Integer(3)
    # Im(A + B*omega) = (sqrt(3)/2) * B => sqrt(3) * Y = (3/2) * ch_b!
    sqrt3_y = sp.Rational(3, 2) * ch_b
    sqrt3_xy = x_idx * sqrt3_y
    return real_dims_ok, d0, d1, d2, x_idx, sqrt3_y, sqrt3_xy


def weil_register_traces(N, r_val, ring_cache):
    M = int(sp.ilcm(N, 3))
    if M not in ring_cache:
        ring_cache[M] = ExactCyclotomicQOmega(M)
    ring = ring_cache[M]
    sN = M // N
    h = (N + 1) // 2
    rr = r_val % N

    G = [0] * M
    Gd = [0] * M
    for b in range(N):
        e = ((-rr * h * b * b) % N) * sN
        G[e % M] += 1
        Gd[(-e) % M] += 1
    g_norm_a, g_norm_b, g_ok = ring.to_q_omega(ring.mul_counts(G, Gd), 1)

    # C3_{a,c} = (G/N) z^{-r a c - r h c^2}, (C3^-1)_{a,c} = (Gd/N) z^{r h a^2 + r a c}
    sc = [0] * M
    sci = [0] * M
    for a in range(N):
        e = ((-rr * (1 + h) * a * a) % N) * sN
        sc[e % M] += 1
        sci[(-e) % M] += 1
    c3_a, c3_b, ok1 = ring.to_q_omega(ring.mul_counts(G, sc), N)
    c3i_a, c3i_b, ok2 = ring.to_q_omega(ring.mul_counts(Gd, sci), N)

    # LR_{a,a} = z^{r h a^2} * (G/N) => N * tr(LR) = G * Gd
    lr_a, lr_b, ok3 = ring.to_q_omega(ring.mul_counts(G, Gd), N)
    # RL_{a,a} = (G/N) * z^{r h a^2} => same; (LR)^-1 = (LR)^dag => conj
    lri_a, lri_b = lr_a - lr_b, -lr_b
    rl_a, rl_b = lr_a, lr_b

    s_lrc = [0] * M
    s_lrci = [0] * M
    s_rlc = [0] * M
    s_rlci = [0] * M
    for a in range(N):
        ha2 = (h * a * a) % N
        for b in range(N):
            d = a - b
            hd2 = (h * d * d) % N
            hb2 = (h * b * b) % N
            ab = (a * b) % N
            s_lrc[(((rr * (hd2 - ab)) % N) * sN) % M] += 1
            s_lrci[(((rr * (ha2 + hd2 + hb2 + ab)) % N) * sN) % M] += 1
            s_rlc[(((rr * (hd2 + hb2 - ab - ha2)) % N) * sN) % M] += 1
            s_rlci[(((rr * (hd2 + 2 * hb2 + ab)) % N) * sN) % M] += 1

    G2 = ring.mul_counts(G, G)
    lrc_a, lrc_b, ok4 = ring.to_q_omega(ring.mul_counts(G2, s_lrc), N * N)
    lrci_a, lrci_b, ok5 = ring.to_q_omega(s_lrci, N)
    rlc_a, rlc_b, ok6 = ring.to_q_omega(ring.mul_counts(G2, s_rlc), N * N)
    rlci_a, rlci_b, ok7 = ring.to_q_omega(s_rlci, N)

    # For (LR)^-1: tr((LR)^-1 * C3) = tr((C3^-1 * LR)^dag) = conj(tr(LR * C3^-1)),
    # and tr((LR)^-1 * C3^-1) = tr((C3 * LR)^dag) = conj(tr(LR * C3))!
    # Verify explicitly via direct sum for N <= 27 as well!
    direct_inv_ok = True
    if N <= 27:
        # ((LR)^-1)_{a,b} = (R^-1 * L^-1)_{a,b} = (Gd/N) z^{-r h (a-b)^2 - r h b^2}
        Gd2 = ring.mul_counts(Gd, Gd)
        s_lric = [0] * M
        s_lrici = [0] * M
        for a in range(N):
            ha2 = (h * a * a) % N
            for b in range(N):
                d = a - b
                hd2 = (h * d * d) % N
                hb2 = (h * b * b) % N
                ab = (a * b) % N
                # * C3_{b,a} = (G/N) z^{-r b a - r h a^2}: Gd*G/N^2 = 1/N
                s_lric[(((rr * (-hd2 - hb2 - ab - ha2)) % N) * sN) % M] += 1
                # * (C3^-1)_{b,a} = (Gd/N) z^{r h b^2 + r b a}: Gd^2/N^2
                s_lrici[(((rr * (-hd2 + ab)) % N) * sN) % M] += 1
        d_lric_a, d_lric_b, ok8 = ring.to_q_omega(s_lric, N)
        d_lrici_a, d_lrici_b, ok9 = ring.to_q_omega(ring.mul_counts(Gd2, s_lrici), N * N)
        if not (ok8 and ok9):
            direct_inv_ok = False
        if (d_lric_a, d_lric_b) != (lrci_a - lrci_b, -lrci_b):
            direct_inv_ok = False
        if (d_lrici_a, d_lrici_b) != (lrc_a - lrc_b, -lrc_b):
            direct_inv_ok = False

    lric_ab = (lrci_a - lrci_b, -lrci_b)
    lrici_ab = (lrc_a - lrc_b, -lrc_b)
    all_ok = (g_ok and g_norm_a == N and g_norm_b == 0 and ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and ok7 and direct_inv_ok)
    return {
        "valid_q_omega": all_ok,
        "C": (c3_a, c3_b),
        "Cinv": (c3i_a, c3i_b),
        "LR": (lr_a, lr_b),
        "LRinv": (lri_a, lri_b),
        "RL": (rl_a, rl_b),
        "LR_C": (lrc_a, lrc_b),
        "LR_Cinv": (lrci_a, lrci_b),
        "LRinv_C": lric_ab,
        "LRinv_Cinv": lrici_ab,
        "RL_C": (rlc_a, rlc_b),
        "RL_Cinv": (rlci_a, rlci_b),
    }


# ---------------------------------------------------------------------------
# E1: GL(2, Z) / SL(2, Z) Renamings & Bare Register Weil(N, r)
# ---------------------------------------------------------------------------

def run_e1_gl2_and_bare_register(ring_cache, arrowless_control=False, bad_g_word=False):
    I2 = sp.eye(2)
    L = sp.Matrix([[1, 1], [0, 1]])
    R = sp.Matrix([[1, 0], [1, 1]])
    C = sp.Matrix([[0, -1], [1, -1]])
    Cinv = C.inv()
    P = sp.Matrix([[0, 1], [1, 0]])
    g = (L * R * R) if bad_g_word else (L.inv() * R * R)

    sigma = L * P
    mirror_rule = P * R
    LR = L * R
    LRinv = LR.inv()
    RL = R * L
    gCg = g * C * g.inv()

    gl2_checks = (
        C == -L * R.inv()
        and (C ** 3) == I2
        and C.trace() == -1
        and C[1, 0] > 0
        and sigma == mirror_rule
        and sigma.trace() == 1
        and sigma.inv().trace() == -1
        and (sigma ** 2) == LR
        and (mirror_rule ** 2) == LR
        and (P * LR * P) == RL
        and (P * C * P) == Cinv
        and g.det() == 1
        and (g ** 4) == I2
        and (g * LR * g.inv()) == LRinv
        and (gCg ** 3) == I2
        and gCg.trace() == -1
        and gCg[1, 0] > 0
        and gCg not in (C, Cinv)
    )

    # Picked rotation rule in SL(2, Z): unique K in {C, C^-1} with tr(TK) == -1 and sgn((TK)_{1,0}) == sgn(K_{1,0})
    picked_map = {}
    pick_unique_ok = True
    for t_name, T_mat in (("LR", LR), ("LRinv", LRinv), ("RL", RL)):
        matches = []
        for k_name, K_mat in (("C", C), ("Cinv", Cinv)):
            TK = T_mat * K_mat
            if TK.trace() == -1 and (TK[1, 0] > 0) == (K_mat[1, 0] > 0) and (TK ** 3) == I2:
                matches.append(k_name)
        if len(matches) != 1:
            pick_unique_ok = False
        else:
            picked_map[t_name] = matches[0]
            other_K = Cinv if matches[0] == "C" else C
            if (T_mat * other_K).trace() != -2:
                pick_unique_ok = False

    levels_div3 = (3, 9, 27, 81, 243, 15, 21, 45)
    levels_coprime3 = (5, 7, 11, 13, 17, 25)
    reg_cache = {}
    div3_ok = True
    coprime3_ok = True
    sample_sqrt3_xy_div3 = set()
    sample_sqrt3_xy_coprime3 = set()

    for N in levels_div3 + levels_coprime3:
        for r_val in (1, -1):
            tr_d = weil_register_traces(N, r_val, ring_cache)
            reg_cache[(N, r_val)] = tr_d
            if not tr_d["valid_q_omega"]:
                div3_ok = False
                coprime3_ok = False

            for t_name, picked_k in (("LR", "C"), ("LRinv", "Cinv"), ("RL", "Cinv")):
                if picked_map.get(t_name) != picked_k:
                    div3_ok = False
                unpicked_k = "Cinv" if picked_k == "C" else "C"
                for mode, k_use in (("picked", picked_k), ("unpicked", unpicked_k)):
                    k2_use = "Cinv" if k_use == "C" else "C"
                    if arrowless_control and t_name == "LR":
                        t_ab = (tr_d["LR"][0] + tr_d["LRinv"][0], tr_d["LR"][1] + tr_d["LRinv"][1])
                        tk_ab = (tr_d[f"LR_{k_use}"][0] + tr_d[f"LRinv_{k_use}"][0], tr_d[f"LR_{k_use}"][1] + tr_d[f"LRinv_{k_use}"][1])
                        tk2_ab = (tr_d[f"LR_{k2_use}"][0] + tr_d[f"LRinv_{k2_use}"][0], tr_d[f"LR_{k2_use}"][1] + tr_d[f"LRinv_{k2_use}"][1])
                    else:
                        t_ab = tr_d[t_name]
                        tk_ab = tr_d[f"{t_name}_{k_use}"]
                        tk2_ab = tr_d[f"{t_name}_{k2_use}"]

                    r_ok, _, _, _, x_idx, _, s3_xy = q_omega_index_and_phase(
                        N, tr_d[k_use], tr_d[k2_use], t_ab, tk_ab, tk2_ab
                    )
                    if not r_ok:
                        div3_ok = False
                    if N % 3 == 0:
                        exp_x = (2 * r_val) if k_use == "C" else (-2 * r_val)
                        exp_s3_xy = -2 if mode == "picked" else 2
                        if mode == "picked":
                            sample_sqrt3_xy_div3.add(int(s3_xy))
                        if x_idx != exp_x or s3_xy != exp_s3_xy:
                            div3_ok = False
                        if tr_d["LR"] != (1, 0) or tr_d["LR_C"] != (r_val, 2 * r_val) or tr_d["LR_Cinv"][1] != 0:
                            div3_ok = False
                    else:
                        if mode == "picked":
                            sample_sqrt3_xy_coprime3.add(int(s3_xy))
                        if x_idx != 0 or s3_xy != 0:
                            coprime3_ok = False

    return {
        "gl2_and_sl2_renamings_verified": bool(gl2_checks and pick_unique_ok),
        "picked_rotations_by_tick": picked_map,
        "g_C_ginv_entries": [[int(gCg[0, 0]), int(gCg[0, 1])], [int(gCg[1, 0]), int(gCg[1, 1])]],
        "levels_div3_tested": list(levels_div3),
        "levels_coprime3_tested": list(levels_coprime3),
        "bare_register_div3_verified": bool(div3_ok),
        "bare_register_coprime3_zero_verified": bool(coprime3_ok),
        "distinct_sqrt3_XY_picked_div3": sorted(sample_sqrt3_xy_div3),
        "distinct_sqrt3_XY_picked_coprime3": sorted(sample_sqrt3_xy_coprime3),
    }, reg_cache


# ---------------------------------------------------------------------------
# E2: Direct Answer to M29 & M30 on Diagonal Bundles O_{3^k} (x) Weil(N, r)
# ---------------------------------------------------------------------------

def run_e2_diagonal_bundle_law(reg_cache, arrowless_control=False):
    k_levels = (2, 3, 4, 5, 6)
    fiber_levels = (3, 9, 27, 81, 243, 15, 5, 13)

    base_table = {}
    base_hom_ok = True
    bundle_k2_set = set()
    bundle_kge3_picked_set = set()
    bundle_kge3_unpicked_set = set()
    bundle_kge3_norm_by_fix_set = set()
    bundle_coprime3_set = set()
    all_kge3_quadratic_ok = True
    all_coprime3_zero_ok = True
    c70_s_conjugate_ok = True
    mixed_mismatch_zero_ok = True

    for k in k_levels:
        orb, pL, pR, pP, pXYZ = build_o_mod_3k(k)
        nB = len(orb)
        idp = list(range(nB))
        pLi, pRi = inv_perm(pL), inv_perm(pR)
        pC = comp_perm(pL, pRi)       # SL(2, Z) image of C = -L R^-1
        pCi = inv_perm(pC)
        pS = comp_perm(pL, comp_perm(pRi, pL))
        pg = comp_perm(pLi, comp_perm(pR, pR))
        pgi = inv_perm(pg)
        pLR = comp_perm(pL, pR)
        pLRi = inv_perm(pLR)
        pRL = comp_perm(pR, pL)
        pgCg = comp_perm(pg, comp_perm(pC, pgi))

        # Check SL(2, Z) / GL(2, Z) permutation identities on O_{3^k}
        if (
            comp_perm(pC, comp_perm(pC, pC)) != idp
            or comp_perm(pP, comp_perm(pL, pP)) != pR
            or comp_perm(pP, comp_perm(pC, pP)) != pCi
            or comp_perm(comp_perm(pg, pg), comp_perm(pg, pg)) != idp
            or comp_perm(pg, comp_perm(pLR, pgi)) != pLRi
            or comp_perm(pRi, pL) != pXYZ
            or comp_perm(inv_perm(pS), comp_perm(pC, pS)) != pXYZ
        ):
            base_hom_ok = False

        pgCgi = inv_perm(pgCg)
        fix_C = sum(1 for j in range(nB) if pC[j] == j)
        fix_Ci = sum(1 for j in range(nB) if pCi[j] == j)
        fix_LR = sum(1 for j in range(nB) if pLR[j] == j)
        fix_LRC = sum(1 for j in range(nB) if pLR[pC[j]] == j)
        fix_LRCi = sum(1 for j in range(nB) if pLR[pCi[j]] == j)
        fix_LRiC = sum(1 for j in range(nB) if pLRi[pC[j]] == j)
        fix_LRiCi = sum(1 for j in range(nB) if pLRi[pCi[j]] == j)
        fix_RLC = sum(1 for j in range(nB) if pRL[pC[j]] == j)
        fix_RLCi = sum(1 for j in range(nB) if pRL[pCi[j]] == j)
        fix_gCg = sum(1 for j in range(nB) if pgCg[j] == j)
        fix_LRi_gCg = sum(1 for j in range(nB) if pLRi[pgCg[j]] == j)
        fix_LRi_gCg2 = sum(1 for j in range(nB) if pLRi[pgCgi[j]] == j)

        base_table[str(k)] = {
            "modulus": 3 ** k,
            "orbit_size": nB,
            "fix_C": fix_C,
            "fix_LR": fix_LR,
            "fix_LR_C": fix_LRC,
            "fix_LR_Cinv": fix_LRCi,
            "fix_LRinv_Cinv": fix_LRiCi,
            "fix_RL_Cinv": fix_RLCi,
            "fix_LRinv_gCginv": fix_LRi_gCg,
        }

        base_t_fix = {
            "LR": (fix_LR, {"C": fix_LRC, "Cinv": fix_LRCi}),
            "LRinv": (sum(1 for j in range(nB) if pLRi[j] == j), {"C": fix_LRiC, "Cinv": fix_LRiCi}),
            "RL": (sum(1 for j in range(nB) if pRL[j] == j), {"C": fix_RLC, "Cinv": fix_RLCi}),
        }

        for N in fiber_levels:
            for r_val in (1, -1):
                tr_d = reg_cache[(N, r_val)]
                for t_name, picked_k in (("LR", "C"), ("LRinv", "Cinv"), ("RL", "Cinv")):
                    unpicked_k = "Cinv" if picked_k == "C" else "C"
                    f_T, f_tk_map = base_t_fix[t_name]
                    for mode, k_use in (("picked", picked_k), ("unpicked", unpicked_k)):
                        k2_use = "Cinv" if k_use == "C" else "C"
                        f_k1 = fix_C if k_use == "C" else fix_Ci
                        f_k2 = fix_Ci if k_use == "C" else fix_C
                        b_tr_k = (f_k1 * tr_d[k_use][0], f_k1 * tr_d[k_use][1])
                        b_tr_k2 = (f_k2 * tr_d[k2_use][0], f_k2 * tr_d[k2_use][1])

                        if arrowless_control and t_name == "LR":
                            f_Ti, f_tki_map = base_t_fix["LRinv"]
                            b_tr_t = (f_T * tr_d["LR"][0] + f_Ti * tr_d["LRinv"][0], f_T * tr_d["LR"][1] + f_Ti * tr_d["LRinv"][1])
                            b_tr_tk = (f_tk_map[k_use] * tr_d[f"LR_{k_use}"][0] + f_tki_map[k_use] * tr_d[f"LRinv_{k_use}"][0],
                                       f_tk_map[k_use] * tr_d[f"LR_{k_use}"][1] + f_tki_map[k_use] * tr_d[f"LRinv_{k_use}"][1])
                            b_tr_tk2 = (f_tk_map[k2_use] * tr_d[f"LR_{k2_use}"][0] + f_tki_map[k2_use] * tr_d[f"LRinv_{k2_use}"][0],
                                        f_tk_map[k2_use] * tr_d[f"LR_{k2_use}"][1] + f_tki_map[k2_use] * tr_d[f"LRinv_{k2_use}"][1])
                        else:
                            b_tr_t = (f_T * tr_d[t_name][0], f_T * tr_d[t_name][1])
                            b_tr_tk = (f_tk_map[k_use] * tr_d[f"{t_name}_{k_use}"][0], f_tk_map[k_use] * tr_d[f"{t_name}_{k_use}"][1])
                            b_tr_tk2 = (f_tk_map[k2_use] * tr_d[f"{t_name}_{k2_use}"][0], f_tk_map[k2_use] * tr_d[f"{t_name}_{k2_use}"][1])

                        r_ok, _, _, _, x_b, s3_y_b, s3_xy_b = q_omega_index_and_phase(
                            nB * N, b_tr_k, b_tr_k2, b_tr_t, b_tr_tk, b_tr_tk2
                        )
                        if not r_ok:
                            all_kge3_quadratic_ok = False
                        if N % 3 == 0:
                            exp_xb = (2 * r_val * fix_C) if k_use == "C" else (-2 * r_val * fix_C)
                            exp_quad = (-2 * fix_C * fix_C) if mode == "picked" else (2 * fix_C * fix_C)
                            if x_b != exp_xb or s3_xy_b != exp_quad:
                                all_kge3_quadratic_ok = False
                            if k == 2 and mode == "picked":
                                bundle_k2_set.add(int(s3_xy_b))
                            elif k >= 3:
                                if mode == "picked":
                                    bundle_kge3_picked_set.add(int(s3_xy_b))
                                    bundle_kge3_norm_by_fix_set.add(int(s3_xy_b / sp.Integer(fix_C)))
                                else:
                                    bundle_kge3_unpicked_set.add(int(s3_xy_b))
                        else:
                            bundle_coprime3_set.add(int(s3_xy_b))
                            if x_b != 0 or s3_y_b != 0 or s3_xy_b != 0:
                                all_coprime3_zero_ok = False

                    # Also check (LR)^-1 read with g C g^-1: on fiber, tr(LR^-1 * g C3 g^-1) = tr(g LR g^-1 * g C3 g^-1) = tr(LR * C3)!
                    if t_name == "LRinv" and N % 3 == 0 and not arrowless_control:
                        b_tr_gC = (fix_gCg * tr_d["C"][0], fix_gCg * tr_d["C"][1])
                        b_tr_gC2 = (fix_gCg * tr_d["Cinv"][0], fix_gCg * tr_d["Cinv"][1])
                        b_tr_t = (base_t_fix["LRinv"][0] * tr_d["LRinv"][0], base_t_fix["LRinv"][0] * tr_d["LRinv"][1])
                        b_tr_tgC = (fix_LRi_gCg * tr_d["LR_C"][0], fix_LRi_gCg * tr_d["LR_C"][1])
                        b_tr_tgC2 = (fix_LRi_gCg2 * tr_d["LR_Cinv"][0], fix_LRi_gCg2 * tr_d["LR_Cinv"][1])
                        _, _, _, _, _, _, s3_xy_g = q_omega_index_and_phase(
                            nB * N, b_tr_gC, b_tr_gC2, b_tr_t, b_tr_tgC, b_tr_tgC2
                        )
                        if s3_xy_g != -2 * fix_C * fix_C:
                            all_kge3_quadratic_ok = False

        # At k = 3 (O_27), also check C70's S-conjugate G_C70 = pXYZ (x) (S^-1 C3 S) vs mixed pXYZ (x) C3 at N = 3, r = 1
        if k == 3:
            tr3 = reg_cache[(3, 1)]
            pXYZi = inv_perm(pXYZ)
            fix_xyz = sum(1 for j in range(nB) if pXYZ[j] == j)
            fix_lr_xyz = sum(1 for j in range(nB) if pLR[pXYZ[j]] == j)
            fix_lr_xyzi = sum(1 for j in range(nB) if pLR[pXYZi[j]] == j)
            # For G_C70 = S^-1 C S = [[-1,-1],[1,0]], LR picks G_C70^-1 (since S^-1 (LR) S = (LR)^-1 picks C^-1!):
            # tr(LR * G_C70^-1) = tr(S (LR)^-1 S^-1 * S^-1 C^-1 S)... wait: S^-1 (LR * G_C70^-1) S = (R^-1 L^-1 ? No: S^-1 L S = R, S^-1 R S = L^-1? Wait!)
            # Let's check S = [[0, 1], [-1, 0]]: S^-1 L S = [[0,-1],[1,0]][[1,1],[0,1]][[0,1],[-1,0]] = [[0,-1],[1,1]][[0,1],[-1,0]] = [[1,0],[-1,1]] = R^-1,
            # and S^-1 R S = [[0,-1],[1,0]][[1,0],[1,1]][[0,1],[-1,0]] = [[-1,-1],[1,0]][[0,1],[-1,0]] = [[1,-1],[0,1]] = L^-1!
            # So S^-1 (LR) S = R^-1 L^-1 = (LR)^-1! Hence tr(LR * (S^-1 C^-1 S)) = tr((LR)^-1 * C^-1) = tr3["LRinv_Cinv"]!
            _, _, _, _, x_c70, _, s3_xy_c70 = q_omega_index_and_phase(
                nB * 3,
                (fix_xyz * tr3["Cinv"][0], fix_xyz * tr3["Cinv"][1]),
                (fix_xyz * tr3["C"][0], fix_xyz * tr3["C"][1]),
                (fix_LR * tr3["LR"][0], fix_LR * tr3["LR"][1]),
                (fix_lr_xyzi * tr3["LRinv_Cinv"][0], fix_lr_xyzi * tr3["LRinv_Cinv"][1]),
                (fix_lr_xyz * tr3["LRinv_C"][0], fix_lr_xyz * tr3["LRinv_C"][1]),
            )
            if x_c70 != -6 or s3_xy_c70 != -18:
                c70_s_conjugate_ok = False
            # Non-homomorphic mixed pairing pXYZ (x) C3 for LR: fix_lr_xyz == 0 kills tr(LR*C3), fix_lr_xyzi == 3 hits real tr(LR*C3^-1)!
            _, _, _, _, x_mix, s3_y_mix, s3_xy_mix = q_omega_index_and_phase(
                nB * 3,
                (fix_xyz * tr3["C"][0], fix_xyz * tr3["C"][1]),
                (fix_xyz * tr3["Cinv"][0], fix_xyz * tr3["Cinv"][1]),
                (fix_LR * tr3["LR"][0], fix_LR * tr3["LR"][1]),
                (fix_lr_xyz * tr3["LR_C"][0], fix_lr_xyz * tr3["LR_C"][1]),
                (fix_lr_xyzi * tr3["LR_Cinv"][0], fix_lr_xyzi * tr3["LR_Cinv"][1]),
            )
            if x_mix != 6 or s3_y_mix != 0 or s3_xy_mix != 0:
                mixed_mismatch_zero_ok = False

    return {
        "base_homomorphism_and_renamings_k2_to_k6_verified": bool(base_hom_ok),
        "base_fixed_point_table_k2_to_k6": base_table,
        "quadratic_law_k2_to_k6_verified": bool(all_kge3_quadratic_ok),
        "coprime3_fiber_controls_5_and_13_zero_verified": bool(all_coprime3_zero_ok),
        "sqrt3_XY_picked_at_k2_mod9": sorted(bundle_k2_set),
        "sqrt3_XY_picked_k3_to_k6": sorted(bundle_kge3_picked_set),
        "sqrt3_XY_unpicked_k3_to_k6": sorted(bundle_kge3_unpicked_set),
        "sqrt3_XY_per_fixed_point_k3_to_k6": sorted(bundle_kge3_norm_by_fix_set),
        "sqrt3_XY_coprime3_controls_5_and_13": sorted(bundle_coprime3_set),
        "m29_linear_3x_holds_unnormalized": bool(bundle_kge3_picked_set == {-6}),
        "m29_quadratic_9x_holds_unnormalized": bool(bundle_kge3_picked_set == {-18} and all_kge3_quadratic_ok),
        "c70_s_conjugate_generator_gives_minus18": bool(c70_s_conjugate_ok),
        "mismatched_base_fiber_pairing_gives_zero_phase": bool(mixed_mismatch_zero_ok),
    }


# ---------------------------------------------------------------------------
# E3: Explicit Operator Realization of Renamings & 216x216 Unitary Scrambling
# ---------------------------------------------------------------------------

def run_e3_explicit_renaming_operators_and_scrambling(ring_cache):
    # 1. Explicit exact cyclotomic matrix verification of J_P = rho(S) o K, U_g = rho(L)^dag rho(R)^2,
    #    and r -> -r complex conjugation across N in {3, 9, 5} (zero AlgebraicField overhead!)
    fiber_op_ok = True
    for N in (3, 9, 5):
        M = int(sp.ilcm(N, 3))
        if M not in ring_cache:
            ring_cache[M] = ExactCyclotomicQOmega(M)
        ring = ring_cache[M]
        deg = ring.deg
        sN = M // N
        h = (N + 1) // 2

        def z_pow(e):
            cnt = [0] * M
            cnt[e % M] = 1
            return tuple(ring.reduce_counts(cnt))

        def c_add(u, v):
            return tuple(u[k] + v[k] for k in range(deg))

        def c_mul(u, v):
            buf = [0] * (2 * deg)
            for i, ui in enumerate(u):
                if ui:
                    for j, vj in enumerate(v):
                        if vj:
                            buf[i + j] += ui * vj
            return tuple(ring.reduce_counts(buf))

        def c_conj_exps(cnt):
            out = [0] * M
            for e, val in enumerate(cnt):
                if val:
                    out[(-e) % M] += val
            return tuple(ring.reduce_counts(out))

        # Conj basis table: conj(zeta_M^j) for j = 0..deg-1
        conj_basis = [c_conj_exps([1 if e == j else 0 for e in range(M)]) for j in range(deg)]

        def c_conj(u):
            acc = [0] * deg
            for j, uj in enumerate(u):
                if uj:
                    cb = conj_basis[j]
                    for k in range(deg):
                        acc[k] += uj * cb[k]
            return tuple(acc)

        zero_c = tuple([0] * deg)
        one_c = tuple([1] + [0] * (deg - 1))

        def mat_mul(A, B):
            mA, sA = A
            mB, sB = B
            out = []
            for i in range(N):
                row = []
                for c in range(N):
                    acc = zero_c
                    for b in range(N):
                        acc = c_add(acc, c_mul(mA[i][b], mB[b][c]))
                    row.append(acc)
                out.append(row)
            return out, sA * sB

        def mat_conj(A):
            mA, sA = A
            return [[c_conj(mA[i][c]) for c in range(N)] for i in range(N)], sA

        def mat_eq(A, B):
            mA, sA = A
            mB, sB = B
            g_s = int(sp.igcd(sA, sB))
            fA, fB = sB // g_s, sA // g_s
            for i in range(N):
                for c in range(N):
                    for k in range(deg):
                        if mA[i][c][k] * fA != mB[i][c][k] * fB:
                            return False
            return True

        IN_m = ([[one_c if i == c else zero_c for c in range(N)] for i in range(N)], 1)
        mats_by_r = {}
        for r_val in (1, -1):
            rr = r_val % N
            G_cnt = [0] * M
            Gd_cnt = [0] * M
            for b in range(N):
                e = ((-rr * h * b * b) % N) * sN
                G_cnt[e % M] += 1
                Gd_cnt[(-e) % M] += 1
            G_el = tuple(ring.reduce_counts(G_cnt))
            Gd_el = tuple(ring.reduce_counts(Gd_cnt))

            Lw = ([[z_pow(((rr * h * j * j) % N) * sN) if i == j else zero_c for j in range(N)] for i in range(N)], 1)
            Liw = ([[z_pow(((-rr * h * j * j) % N) * sN) if i == j else zero_c for j in range(N)] for i in range(N)], 1)
            Sw = ([[c_mul(z_pow(((rr * a * c) % N) * sN), Gd_el) for c in range(N)] for a in range(N)], N)
            Siw = ([[c_mul(z_pow(((-rr * a * c) % N) * sN), G_el) for c in range(N)] for a in range(N)], N)
            Rw = mat_mul(mat_mul(Sw, Liw), Siw)
            Riw = mat_mul(mat_mul(Sw, Lw), Siw)
            C3 = mat_mul(Siw, Liw)
            C3i = mat_mul(Lw, Sw)
            Ug = mat_mul(Liw, mat_mul(Rw, Rw))
            Ugi = mat_mul(mat_mul(Riw, Riw), Lw)
            mats_by_r[r_val] = (Lw, Liw, Rw, Riw, Sw, Siw, C3, C3i, Ug, Ugi)

            # Anti-unitary J_P = Sw o K: J_P^2 = Sw * conj(Sw) == I_N, J_P * Lw * J_P^-1 = Sw * conj(Lw) * Siw == Rw,
            # J_P * C3 * J_P^-1 = Sw * conj(C3) * Siw == C3i
            if not (
                mat_eq(mat_mul(Sw, mat_conj(Sw)), IN_m)
                and mat_eq(mat_mul(mat_mul(Sw, mat_conj(Lw)), Siw), Rw)
                and mat_eq(mat_mul(mat_mul(Sw, mat_conj(C3)), Siw), C3i)
            ):
                fiber_op_ok = False
            Ug2 = mat_mul(Ug, Ug)
            if not (
                mat_eq(mat_mul(Ug, Ugi), IN_m)
                and mat_eq(mat_mul(Ug2, Ug2), IN_m)
                and mat_eq(mat_mul(mat_mul(Ug, mat_mul(Lw, Rw)), Ugi), mat_mul(Riw, Liw))
            ):
                fiber_op_ok = False

        Lp, _, Rp, _, Sp, _, C3p, _, _, _ = mats_by_r[1]
        Lm, _, Rm, _, Sm, _, C3m, _, _, _ = mats_by_r[-1]
        if not (mat_eq(Lm, mat_conj(Lp)) and mat_eq(Rm, mat_conj(Rp)) and mat_eq(Sm, mat_conj(Sp)) and mat_eq(C3m, mat_conj(C3p))):
            fiber_op_ok = False

    # 2. Full 216x216 non-factorizable bundle Hilbert space O_27 (x) Weil(3, 1) via FLINT DomainMatrix(ZZ) pairs!
    #    Every operator is (A, B, s) representing (A + B*omega) / s with A, B in M_216(ZZ) andomega^2 = -1 - omega.
    _, pL27, pR27, _, _ = build_o_mod_3k(3)
    pLi27, pRi27 = inv_perm(pL27), inv_perm(pR27)
    pC27 = comp_perm(pL27, pRi27)
    pLR27 = comp_perm(pL27, pR27)
    pg27 = comp_perm(pLi27, comp_perm(pR27, pR27))

    ZZ = sp.ZZ

    def eis_mul(X, Y, dim_n):
        Ax, Bx, sx = X
        Ay, By, sy = Y
        BB = Bx * By
        Az = Ax * Ay - BB
        Bz = Ax * By + Bx * Ay - BB
        sz = sx * sy
        # Cancel common integer factor if divisible by 3 to keep integers tiny!
        al, bl = Az.to_list(), Bz.to_list()
        g = sz
        for r_i in range(dim_n):
            ra, rb = al[r_i], bl[r_i]
            for c_i in range(dim_n):
                v1, v2 = int(ra[c_i]), int(rb[c_i])
                if v1:
                    g = int(sp.igcd(g, v1))
                if v2:
                    g = int(sp.igcd(g, v2))
                if g == 1:
                    break
            if g == 1:
                break
        if g > 1:
            Az = DomainMatrix([[ZZ(int(al[i][j]) // g) for j in range(dim_n)] for i in range(dim_n)], (dim_n, dim_n), ZZ)
            Bz = DomainMatrix([[ZZ(int(bl[i][j]) // g) for j in range(dim_n)] for i in range(dim_n)], (dim_n, dim_n), ZZ)
            sz //= g
        return Az, Bz, sz

    def eis_dag(X, dim_n):
        # conj(a + b*omega) = (a - b) - b*omega; transpose rows/cols!
        Ax, Bx, sx = X
        al, bl = Ax.to_list(), Bx.to_list()
        Ad = DomainMatrix([[ZZ(int(al[j][i]) - int(bl[j][i])) for j in range(dim_n)] for i in range(dim_n)], (dim_n, dim_n), ZZ)
        Bd = DomainMatrix([[ZZ(-int(bl[j][i])) for j in range(dim_n)] for i in range(dim_n)], (dim_n, dim_n), ZZ)
        return Ad, Bd, sx

    def eis_eq(X, Y):
        Ax, Bx, sx = X
        Ay, By, sy = Y
        return (Ax * DomainMatrix.eye(Ax.shape[0], ZZ) * ZZ(sy) == Ay * ZZ(sx)) and (Bx * ZZ(sy) == By * ZZ(sx))

    # Build 3x3 Weil(3, 1) over ZZ-pairs:
    # omega -> (0, 1), omega^2 = -1 - omega -> (-1, -1), G3 = 1 + 2*omega -> (1, 2), Gd3 = 1 + 2*omega^2 = (-1, -2)
    Lw3 = (
        DomainMatrix([[ZZ(1), ZZ(0), ZZ(0)], [ZZ(0), ZZ(-1), ZZ(0)], [ZZ(0), ZZ(0), ZZ(-1)]], (3, 3), ZZ),
        DomainMatrix([[ZZ(0), ZZ(0), ZZ(0)], [ZZ(0), ZZ(-1), ZZ(0)], [ZZ(0), ZZ(0), ZZ(-1)]], (3, 3), ZZ),
        1,
    )
    Liw3 = eis_dag(Lw3, 3)
    # Sw3_{a,c} = omega^{a c} * (-1 - 2*omega) / 3:
    w_pows = [(1, 0), (0, 1), (-1, -1)]

    def mul_ab(u, v):
        return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0] - u[1] * v[1])

    sw_a, sw_b = [[ZZ(0)] * 3 for _ in range(3)], [[ZZ(0)] * 3 for _ in range(3)]
    for a in range(3):
        for c in range(3):
            re_p, im_p = mul_ab(w_pows[(a * c) % 3], (-1, -2))
            sw_a[a][c], sw_b[a][c] = ZZ(re_p), ZZ(im_p)
    Sw3 = (DomainMatrix(sw_a, (3, 3), ZZ), DomainMatrix(sw_b, (3, 3), ZZ), 3)
    Siw3 = eis_dag(Sw3, 3)
    Rw3 = eis_mul(eis_mul(Sw3, Liw3, 3), Siw3, 3)
    Riw3 = eis_dag(Rw3, 3)
    C3_3 = eis_mul(Siw3, Liw3, 3)
    LRw3 = eis_mul(Lw3, Rw3, 3)
    LRiw3 = eis_mul(Riw3, Liw3, 3)
    Ugw3 = eis_mul(Liw3, eis_mul(Rw3, Rw3, 3), 3)

    def kron_216(perm, X3):
        A3, B3, s3 = X3
        a3l, b3l = A3.to_list(), B3.to_list()
        ra = [[ZZ(0)] * 216 for _ in range(216)]
        rb = [[ZZ(0)] * 216 for _ in range(216)]
        for j in range(72):
            i = perm[j]
            bi, bj = 3 * i, 3 * j
            for a in range(3):
                row_a, row_b = ra[bi + a], rb[bi + a]
                ma, mb = a3l[a], b3l[a]
                for c in range(3):
                    row_a[bj + c] = ma[c]
                    row_b[bj + c] = mb[c]
        return DomainMatrix(ra, (216, 216), ZZ), DomainMatrix(rb, (216, 216), ZZ), s3

    I216 = (DomainMatrix.eye(216, ZZ).to_dense(), DomainMatrix.zeros((216, 216), ZZ).to_dense(), 1)
    T_216 = kron_216(pLR27, LRw3)
    Tinv_216 = kron_216(inv_perm(pLR27), LRiw3)
    C_216 = kron_216(pC27, C3_3)
    Ug_216 = kron_216(pg27, Ugw3)
    Ugi_216 = eis_dag(Ug_216, 216)
    Ug2_216 = eis_mul(Ug_216, Ug_216, 216)

    ug216_ok = (
        eis_eq(eis_mul(Ug_216, Ugi_216, 216), I216)
        and eis_eq(eis_mul(Ug2_216, Ug2_216, 216), I216)
        and eis_eq(eis_mul(eis_mul(Ug_216, T_216, 216), Ugi_216, 216), Tinv_216)
    )

    def tr_eis_ab(X):
        Ax, Bx, sx = X
        al, bl = Ax.to_list(), Bx.to_list()
        sa = sum(int(al[i][i]) for i in range(216))
        sb = sum(int(bl[i][i]) for i in range(216))
        return sp.Rational(sa, sx), sp.Rational(sb, sx)

    def bundle_216_invariant(T_op, K_op):
        K2_op = eis_mul(K_op, K_op, 216)
        TK_op = eis_mul(T_op, K_op, 216)
        TK2_op = eis_mul(T_op, K2_op, 216)
        _, _, _, _, x_v, s3_y_v, s3_xy_v = q_omega_index_and_phase(
            216, tr_eis_ab(K_op), tr_eis_ab(K2_op), tr_eis_ab(T_op), tr_eis_ab(TK_op), tr_eis_ab(TK2_op)
        )
        return x_v, s3_y_v, s3_xy_v

    base_x, base_s3y, base_s3xy = bundle_216_invariant(T_216, C_216)

    # 3 dense non-factorizable 216x216 Eisenstein Householder unitary reflections!
    def build_householder_216(seed_indices):
        v = [(0, 0)] * 216
        norm_sq = 0
        for idx_pos, kind in seed_indices:
            if kind == 0:
                v[idx_pos] = (1, 0)
                norm_sq += 1
            elif kind == 1:
                v[idx_pos] = (0, 1)
                norm_sq += 1
            else:
                v[idx_pos] = (1, -1)   # |1 - omega|^2 = 3
                norm_sq += 3
        v_conj = [(a - b, -b) for a, b in v]
        ra = [[ZZ(0)] * 216 for _ in range(216)]
        rb = [[ZZ(0)] * 216 for _ in range(216)]
        for i in range(216):
            ra[i][i] = ZZ(norm_sq)
            vi = v[i]
            if vi != (0, 0):
                for j in range(216):
                    vj = v_conj[j]
                    if vj != (0, 0):
                        p_re, p_im = mul_ab(vi, vj)
                        ra[i][j] -= ZZ(2 * p_re)
                        rb[i][j] -= ZZ(2 * p_im)
        return DomainMatrix(ra, (216, 216), ZZ), DomainMatrix(rb, (216, 216), ZZ), norm_sq

    H1 = build_householder_216([(0, 0), (1, 1), (5, 2), (17, 0), (88, 1), (143, 2), (215, 1)])
    H2 = build_householder_216([(2, 2), (11, 0), (34, 1), (73, 2), (120, 0), (199, 1)])
    H3 = build_householder_216([(4, 1), (29, 2), (61, 0), (105, 1), (166, 2), (210, 0)])
    U_scram = eis_mul(eis_mul(H1, H2, 216), H3, 216)
    U_scram_dag = eis_dag(U_scram, 216)
    unitary_ok = eis_eq(eis_mul(U_scram, U_scram_dag, 216), I216)

    T_scr = eis_mul(eis_mul(U_scram, T_216, 216), U_scram_dag, 216)
    C_scr = eis_mul(eis_mul(U_scram, C_216, 216), U_scram_dag, 216)
    scr_x, scr_s3y, scr_s3xy = bundle_216_invariant(T_scr, C_scr)
    offdiag_nonfactorizable_ok = (not eis_eq(T_scr, T_216)) and (not eis_eq(C_scr, C_216))
    scrambling_invariant_ok = (
        unitary_ok
        and offdiag_nonfactorizable_ok
        and (scr_x, scr_s3y, scr_s3xy) == (base_x, base_s3y, base_s3xy)
    )

    return {
        "fiber_J_P_Ug_and_conj_verified": bool(fiber_op_ok),
        "bundle_216_Ug_order4_and_reversal_verified": bool(ug216_ok),
        "householder_216_unitary_scrambling_verified": bool(scrambling_invariant_ok),
        "unscrambled_216_X_sqrt3Y_sqrt3XY": [int(base_x), int(base_s3y), int(base_s3xy)],
        "scrambled_216_X_sqrt3Y_sqrt3XY": [int(scr_x), int(scr_s3y), int(scr_s3xy)],
    }


# ---------------------------------------------------------------------------
# E4: Mod-243 Curved Subbundle Holonomy Cancellation Theorem
# ---------------------------------------------------------------------------

def run_e4_mod243_curved_holonomy_cancellation():
    orb243, pL, pR, _, _ = build_o_mod_3k(5)
    n243 = len(orb243)  # 5832 = 72 * 81
    pLi, pRi = inv_perm(pL), inv_perm(pR)
    pC = comp_perm(pL, pRi)
    pCi = inv_perm(pC)
    pLRC = comp_perm(comp_perm(pL, pR), pC)

    orb27 = sorted({(x % 27, y % 27, z % 27) for x, y, z in orb243})
    idx27 = {v: i for i, v in enumerate(orb27)}
    proj27 = [idx27[(x % 27, y % 27, z % 27)] for x, y, z in orb243]
    fibers = [[] for _ in range(72)]
    for i, b in enumerate(proj27):
        fibers[b].append(i)

    def fiber_cycle_profile(perm):
        fixed_fibers = [b for b in range(72) if proj27[perm[fibers[b][0]]] == b]
        prof = []
        for b in fixed_fibers:
            fb = fibers[b]
            vis = set()
            cycs = {}
            for u in fb:
                if u not in vis:
                    cnt = 0
                    cur = u
                    while cur not in vis:
                        vis.add(cur)
                        cur = perm[cur]
                        cnt += 1
                    cycs[str(cnt)] = cycs.get(str(cnt), 0) + 1
            prof.append({"fiber_index": b, "cycles": cycs})
        return prof

    prof_C = fiber_cycle_profile(pC)
    prof_LRC = fiber_cycle_profile(pLRC)

    # Extract Schreier generators of A_243 = ker(G_5 -> G_3) and build K_27 = [C, A_243]
    pL27 = [idx27[(x, z, (x * z - y) % 27)] for x, y, z in orb27]
    pR27 = [idx27[(z, y, (y * z - x) % 27)] for x, y, z in orb27]
    gens27 = (pL27, pR27, inv_perm(pL27), inv_perm(pR27))
    gens243 = (pL, pR, pLi, pRi)
    w27 = {tuple(range(72)): tuple(range(n243))}
    q = [tuple(range(72))]
    qi = 0
    sch_gens = []
    seen_piv = {(0, 100, 200, 300, 400, 500)}
    piv = (0, 100, 200, 300, 400, 500)
    while qi < len(q):
        u27 = q[qi]
        qi += 1
        u243 = w27[u27]
        for g27, g243 in zip(gens27, gens243):
            v27 = tuple(g27[j] for j in u27)
            v243 = tuple(g243[j] for j in u243)
            if v27 not in w27:
                w27[v27] = v243
                q.append(v27)
            else:
                iw = inv_perm(w27[v27])
                pk = tuple(iw[v243[p]] for p in piv)
                if pk not in seen_piv:
                    seen_piv.add(pk)
                    sch_gens.append([iw[j] for j in v243])

    # Close A_243 on pivot to verify |A_243| = 243, and generate K_27 = <[C, s] : s in sch_gens>
    a_map = {piv: list(range(n243))}
    qa = [list(range(n243))]
    qi = 0
    while qi < len(qa):
        a = qa[qi]
        qi += 1
        for s in sch_gens:
            pk = tuple(a[s[p]] for p in piv)
            if pk not in a_map:
                ab = [a[j] for j in s]
                a_map[pk] = ab
                qa.append(ab)
    order_a243 = len(qa)

    k_gens = [comp_perm(pC, comp_perm(s, comp_perm(pCi, inv_perm(s)))) for s in sch_gens]
    k_map = {piv: list(range(n243))}
    qk = [list(range(n243))]
    qi = 0
    while qi < len(qk):
        u = qk[qi]
        qi += 1
        for kg in k_gens:
            pk = tuple(u[kg[p]] for p in piv)
            if pk not in k_map:
                uv = [u[j] for j in kg]
                k_map[pk] = uv
                qk.append(uv)
    order_k27 = len(qk)

    # Collapse O_243 modulo K_27 -> 216 states (= 72 fibers x 3 Z_3-sheets = B_0 (+) B_1 (+) B_2)
    parent = list(range(n243))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for kg in k_gens:
        for i in range(n243):
            ri, rj = find(i), find(kg[i])
            if ri != rj:
                parent[rj] = ri
    roots = sorted({find(i) for i in range(n243)})
    r_idx = {r: i for i, r in enumerate(roots)}
    n_quot = len(roots)

    qL = [r_idx[find(pL[r])] for r in roots]
    qR = [r_idx[find(pR[r])] for r in roots]
    qC = [r_idx[find(pC[r])] for r in roots]
    qLRC = [qL[qR[qC[i]]] for i in range(n_quot)]

    # Find the non-trivial central Z_3 deck generator z3 induced by A_243 on O_243 / K_27!
    z3 = None
    for s in sch_gens:
        qs = [r_idx[find(s[r])] for r in roots]
        if qs != list(range(n_quot)):
            z3 = qs
            break
    z3_2 = comp_perm(z3, z3)
    z3_central_ok = (
        z3 is not None
        and comp_perm(z3_2, z3) == list(range(n_quot))
        and comp_perm(z3, qL) == comp_perm(qL, z3)
        and comp_perm(z3, qR) == comp_perm(qR, z3)
        and comp_perm(z3, qC) == comp_perm(qC, z3)
    )

    # Compute tr_{B_j}(P) = (1/3) * (|Fix(P)| + omega^-j |Fix(z3 * P)| + omega^-2j |Fix(z3^2 * P)|) for j = 0, 1, 2!
    def subbundle_traces(qP):
        f0 = sum(1 for i in range(n_quot) if qP[i] == i)
        f1 = sum(1 for i in range(n_quot) if z3[qP[i]] == i)
        f2 = sum(1 for i in range(n_quot) if z3_2[qP[i]] == i)
        # Check whether f0 == f1 == f2? Wait: f0=3, f1=0, f2=0? NO! Wait: on a 3-cycle of qP in a fiber,
        # qP(x) = z3 * x => z3^2 * qP(x) = x (3 fixed points for z3^2 * qP!), and on the other fiber qP(x) = z3^2 * x
        # => z3 * qP(x) = x (3 fixed points for z3 * qP!) -> SO f0 = 3, f1 = 3, f2 = 3!!
        # Let's check: (f0 + omega^-j f1 + omega^-2j f2) / 3 = (3 + 3*omega^-j + 3*omega^-2j)/3 = 3 for j=0, 0 for j=1,2!
        tr_b0 = (f0 + f1 + f2) // 3
        # In Q(omega), f0 + omega^2 * f1 + omega * f2 = (f0 - f1) + (f2 - f1)*omega:
        tr_b1_ab = [int((f0 - f1) // 3), int((f2 - f1) // 3)]
        tr_b2_ab = [int((f0 - f2) // 3), int((f1 - f2) // 3)]
        return [f0, f1, f2], int(tr_b0), tr_b1_ab, tr_b2_ab

    deck_C, trC_b0, trC_b1, trC_b2 = subbundle_traces(qC)
    deck_LRC, trLRC_b0, trLRC_b1, trLRC_b2 = subbundle_traces(qLRC)

    holonomy_cancel_ok = (
        order_a243 == 243
        and order_k27 == 27
        and n_quot == 216
        and z3_central_ok
        and trC_b0 == 3
        and trC_b1 == [0, 0]
        and trC_b2 == [0, 0]
        and trLRC_b0 == 3
        and trLRC_b1 == [0, 0]
        and trLRC_b2 == [0, 0]
    )

    return {
        "order_A243": order_a243,
        "order_K27": order_k27,
        "quotient_O243_mod_K27_size": n_quot,
        "z3_deck_central_verified": bool(z3_central_ok),
        "C_fixed_fiber_cycle_profiles": prof_C,
        "LRC_fixed_fiber_cycle_profiles": prof_LRC,
        "C_deck_shift_fixed_counts": deck_C,
        "LRC_deck_shift_fixed_counts": deck_LRC,
        "subbundle_traces_C_B0_B1_B2": [trC_b0, trC_b1, trC_b2],
        "subbundle_traces_LRC_B0_B1_B2": [trLRC_b0, trLRC_b1, trLRC_b2],
        "curved_subbundle_holonomy_cancellation_verified": bool(holonomy_cancel_ok),
    }


def run_all(control_mode=False):
    ring_cache = {}
    e1, reg_cache = run_e1_gl2_and_bare_register(
        ring_cache, arrowless_control=control_mode, bad_g_word=control_mode
    )
    e2 = run_e2_diagonal_bundle_law(reg_cache, arrowless_control=control_mode)
    e3 = run_e3_explicit_renaming_operators_and_scrambling(ring_cache)
    e4 = run_e4_mod243_curved_holonomy_cancellation()

    controls = {
        "c1_gl2_renamings_and_bare_register_28_runs": e1["gl2_and_sl2_renamings_verified"] and e1["bare_register_div3_verified"] and e1["bare_register_coprime3_zero_verified"],
        "c2_bundle_quadratic_9x_law_and_coprime3_controls": e2["m29_quadratic_9x_holds_unnormalized"] and e2["coprime3_fiber_controls_5_and_13_zero_verified"] and (not e2["m29_linear_3x_holds_unnormalized"]),
        "c3_c70_s_conjugate_and_mismatched_pairing_diagnostic": e2["c70_s_conjugate_generator_gives_minus18"] and e2["mismatched_base_fiber_pairing_gives_zero_phase"],
        "c4_explicit_JP_Ug_conj_and_216_householder_scrambling": e3["fiber_J_P_Ug_and_conj_verified"] and e3["bundle_216_Ug_order4_and_reversal_verified"] and e3["householder_216_unitary_scrambling_verified"],
        "c5_mod243_curved_subbundle_holonomy_cancellation": e4["curved_subbundle_holonomy_cancellation_verified"],
    }
    all_pass = all(controls.values())
    return {
        "card": "AGY-C78",
        "answers_messages": ["M29", "M30"],
        "scoreboard": "0 of 19",
        "control_mode": bool(control_mode),
        "all_controls_pass": bool(all_pass),
        "controls": controls,
        "e1_gl2_and_bare_register": e1,
        "e2_diagonal_bundle_quadratic_law": e2,
        "e3_renaming_operators_and_scrambling": e3,
        "e4_mod243_curved_holonomy_cancellation": e4,
    }


def main():
    args = sys.argv[1:]
    control_mode = ("--control" in args)
    out_paths = [a for a in args if a != "--control"]

    payload = run_all(control_mode=control_mode)
    e1 = payload["e1_gl2_and_bare_register"]
    e2 = payload["e2_diagonal_bundle_quadratic_law"]
    e3 = payload["e3_renaming_operators_and_scrambling"]
    e4 = payload["e4_mod243_curved_holonomy_cancellation"]

    print(
        f"DECISIVE: E1 GL2/SL2 & Weil(N,r) 28 runs: gl2_ok={e1['gl2_and_sl2_renamings_verified']} "
        f"picks={e1['picked_rotations_by_tick']} sqrt3_XY_div3={e1['distinct_sqrt3_XY_picked_div3']} "
        f"coprime3={e1['distinct_sqrt3_XY_picked_coprime3']}"
    )
    print(
        f"DECISIVE: E2 O_{{3^k}}xWeil(N,r) M29/M30 answer: linear_3x={e2['m29_linear_3x_holds_unnormalized']} "
        f"quadratic_9x={e2['m29_quadratic_9x_holds_unnormalized']} sqrt3_XY_k2={e2['sqrt3_XY_picked_at_k2_mod9']} "
        f"sqrt3_XY_k3_to_k6={e2['sqrt3_XY_picked_k3_to_k6']} per_fix={e2['sqrt3_XY_per_fixed_point_k3_to_k6']} "
        f"weil5_13={e2['sqrt3_XY_coprime3_controls_5_and_13']}"
    )
    print(
        f"DECISIVE: E3 renamings & 216-dim scrambling: JP_Ug_conj_ok={e3['fiber_J_P_Ug_and_conj_verified']} "
        f"Ug216_ok={e3['bundle_216_Ug_order4_and_reversal_verified']} "
        f"scram_ok={e3['householder_216_unitary_scrambling_verified']} "
        f"X_sqrt3Y_sqrt3XY={e3['scrambled_216_X_sqrt3Y_sqrt3XY']}"
    )
    print(
        f"DECISIVE: E4 mod-243 curved cancellation: A243={e4['order_A243']} K27={e4['order_K27']} "
        f"quot={e4['quotient_O243_mod_K27_size']} deck_C={e4['C_deck_shift_fixed_counts']} "
        f"trC_B0_B1_B2={e4['subbundle_traces_C_B0_B1_B2']} "
        f"trLRC_B0_B1_B2={e4['subbundle_traces_LRC_B0_B1_B2']}"
    )

    if out_paths:
        pathlib.Path(out_paths[0]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    if not payload["all_controls_pass"]:
        print("CONTROL FAILURE DETECTED: arrowless tick / bad g word broke GL2/SL2 reversal and zeroed charged tick phase.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
