#!/usr/bin/env python3
"""Card AGY-C79 Zero-Trust Independent Countercheck (Guardrail 6, Remediating D1-D4):
Independently re-derives every claim in c79_out.json with ZERO shared code or producer imports:
1. RPF1 (E1): Direct 2x2 integer matrix verification of GL(2, Z) / SL(2, Z) renamings + explicit N x N
   matrix multiplication from defining (rho(L), rho(S)) for all prime-power levels N <= 27 cross-checked
   against true O(N) 1D completed-square Gauss-sum factorization up to N = 243 + CRT tensor factorization
   Weil(N1*N2, r) ~= Weil(N1, r*N2) (x) Weil(N2, r*N1) on composites 15, 21, 45.
2. RPF2 (E2): BFS-free Newton-Hensel congruence enumeration of O_{3^k} (k = 2..6, up to 52,488 triples
   mod 729), verifying sqrt(3)*X_bundle*Y_bundle = -2 * F_k^2 (-18 for k >= 3, -8 at k = 2, -6 per fixed
   point, 0 on 1 mod 4 primes 5 and 13).
3. RPF3 (E3): Explicit 216 x 216 DomainMatrix(ZZ) verification of J_P_216, U_g_216, r -> -r sign laws
   ([6, -3, -18] -> [-6, 3, -18] under J_P and r = -1; [6, -3, -18] under U_g), and independent skew-Hermitian
   Cayley unitary U_Cayley = (I - A)(I + A)^(-1) basis-scrambling gate on C^216.
4. RPF4 (E4): Full deduplicated normal-generator closure of A_243 (zero prefix slices), verifying G_5-normality
   of K_27 = [p_C, A_243] = [p_LRC, A_243] across all 5,832 states, full A_243 generator image {id, z_3, z_3^2}
   on O_243 / K_27 (216 states), and tr_{B_0} = 3, tr_{B_1} = tr_{B_2} = [0, 0].
5. RPF5 (Cross-Artifact Seal): Compares all decisive invariants against c79_out.json -> 0 discrepancies.

Standalone read-only execution: python3 -I <path> [optional_countercheck_out_json]
"""

import json
import pathlib
import sys
import sympy as sp
from sympy.polys.matrices import DomainMatrix


_CRT_CACHE = {}


def reduce_cyc_by_primes(cnt_map, M):
    """Reduce sparse {exp: coeff} in Z[zeta_M] to canonical CRT prime-power basis."""
    if M not in _CRT_CACHE:
        pf = sp.factorint(M)
        parts = []
        for p, a in sorted(pf.items()):
            pa = p ** a
            cof = M // pa
            inv_cof = pow(cof, -1, pa)
            parts.append((p, a, pa, cof, inv_cof))
        _CRT_CACHE[M] = parts
    crt_parts = _CRT_CACHE[M]

    cur = {}
    for e, v in cnt_map.items():
        if v:
            em = e % M
            nv = cur.get(em, 0) + v
            if nv:
                cur[em] = nv
            elif em in cur:
                del cur[em]

    basis_acc = {}

    def expand_slots(idx_s, cur_tuple, coeff):
        if idx_s == len(crt_parts):
            nv = basis_acc.get(cur_tuple, 0) + coeff
            if nv:
                basis_acc[cur_tuple] = nv
            elif cur_tuple in basis_acc:
                del basis_acc[cur_tuple]
            return
        p, _, pa, _, _ = crt_parts[idx_s]
        pa1 = pa // p
        lim = (p - 1) * pa1
        u = cur_tuple[idx_s]
        if u < lim:
            expand_slots(idx_s + 1, cur_tuple, coeff)
        else:
            rem = u - lim
            for t in range(p - 1):
                nxt = cur_tuple[:idx_s] + (t * pa1 + rem,) + cur_tuple[idx_s + 1:]
                expand_slots(idx_s + 1, nxt, -coeff)

    for e, val in cur.items():
        tup = tuple(((e * inv_cof) % pa) for _, _, pa, _, inv_cof in crt_parts)
        expand_slots(0, tup, val)
    return basis_acc, crt_parts


def extract_q_omega_crt(cnt_map, M, denom):
    basis_acc, crt_parts = reduce_cyc_by_primes(cnt_map, M)
    zero_tup = tuple(0 for _ in crt_parts)
    w_acc, _ = reduce_cyc_by_primes({M // 3: 1}, M)
    w_key = next(k for k in w_acc if k != zero_tup)
    b = sp.Rational(basis_acc.get(w_key, 0), w_acc[w_key] * denom)
    a = sp.Rational(basis_acc.get(zero_tup, 0), denom) - b * w_acc.get(zero_tup, 0)
    all_keys = set(basis_acc.keys()) | {zero_tup} | set(w_acc.keys())
    ok = True
    for k in all_keys:
        lhs = sp.Rational(basis_acc.get(k, 0), denom)
        rhs = (a if k == zero_tup else sp.Integer(0)) + b * w_acc.get(k, 0)
        if lhs != rhs:
            ok = False
            break
    return a, b, ok


def mul_sparse(A, B, M):
    out = {}
    for ea, va in A.items():
        if va:
            for eb, vb in B.items():
                if vb:
                    ek = (ea + eb) % M
                    nv = out.get(ek, 0) + va * vb
                    if nv:
                        out[ek] = nv
                    elif ek in out:
                        del out[ek]
    return out


# ---------------------------------------------------------------------------
# Kronecker-Packed Explicit N x N Matrix Algebra (N <= 27) + O(N) 1D Gauss Sums
# ---------------------------------------------------------------------------

def explicit_matrix_weil_le27(N, r_val):
    """Explicit N x N matrix construction & multiplication from defining (rho(L), rho(S)) for N <= 27
    using exact non-negative Kronecker integer polynomial packing in Z[x]/(x^M - 1)!
    """
    M = int(sp.ilcm(N, 3))
    sN = M // N
    h = (N + 1) // 2
    rr = r_val % N

    # Max coefficient after multiplying 4 matrices of dim <= 27 with |G_coeff| <= 27 is <= 27^6 < 2^30:
    # Pack non-negative polynomial sum_{e=0}^{M-1} c_e * B^e with B = 2^36 (all entries in Lw, Sw have c_e >= 0!!)!
    SHIFT = 36
    MASK = (1 << SHIFT) - 1

    def pack_exps(exp_list):
        acc = 0
        for e in exp_list:
            acc += 1 << ((e % M) * SHIFT)
        return acc

    def fold_mod_xm(poly_int):
        """Fold degree < 2*M non-negative packed polynomial modulo x^M - 1."""
        low_mask = (1 << (M * SHIFT)) - 1
        lo = poly_int & low_mask
        hi = poly_int >> (M * SHIFT)
        while hi:
            lo = (lo + hi)
            hi = lo >> (M * SHIFT)
            lo &= low_mask
        return lo

    def unpack_to_dict(poly_int):
        d = {}
        cur = poly_int
        for e in range(M):
            if not cur:
                break
            c = cur & MASK
            if c:
                d[e] = c
            cur >>= SHIFT
        return d

    G_packed = pack_exps([((-rr * h * b * b) % N) * sN for b in range(N)])
    Gd_packed = pack_exps([((rr * h * b * b) % N) * sN for b in range(N)])

    L_diag = [1 << ((((rr * h * j * j) % N) * sN % M) * SHIFT) for j in range(N)]
    Li_diag = [1 << ((((-rr * h * j * j) % N) * sN % M) * SHIFT) for j in range(N)]
    S_mat = [[fold_mod_xm(Gd_packed << ((((rr * a * c) % N) * sN % M) * SHIFT)) for c in range(N)] for a in range(N)]
    Si_mat = [[fold_mod_xm(G_packed << ((((-rr * a * c) % N) * sN % M) * SHIFT)) for c in range(N)] for a in range(N)]

    def pmat_mul_diag_right(A, d_vec):
        return [[fold_mod_xm(A[i][j] * d_vec[j]) for j in range(N)] for i in range(N)]

    def pmat_mul_diag_left(d_vec, A):
        return [[fold_mod_xm(d_vec[i] * A[i][j]) for j in range(N)] for i in range(N)]

    def pmat_mul(A, B):
        # Transpose B for fast inner loop
        BT = [[B[j][c] for j in range(N)] for c in range(N)]
        out = []
        for i in range(N):
            ri = A[i]
            row = []
            for c in range(N):
                cb = BT[c]
                s = 0
                for j in range(N):
                    s += fold_mod_xm(ri[j] * cb[j])
                row.append(fold_mod_xm(s))
            out.append(row)
        return out

    def tr_pmat(A, denom):
        s = 0
        for i in range(N):
            s += A[i][i]
        return extract_q_omega_crt(unpack_to_dict(fold_mod_xm(s)), M, denom)

    def tr_prod_pmat(A, B, denom):
        s = 0
        for i in range(N):
            ri = A[i]
            for j in range(N):
                s += fold_mod_xm(ri[j] * B[j][i])
        return extract_q_omega_crt(unpack_to_dict(fold_mod_xm(s)), M, denom)

    # R = S * L^dag * S^dag (denom N^2), R^dag = S * L * S^dag (denom N^2)
    R_mat = pmat_mul(pmat_mul_diag_right(S_mat, Li_diag), Si_mat)
    Ri_mat = pmat_mul(pmat_mul_diag_right(S_mat, L_diag), Si_mat)
    # C3 = S^dag * L^dag (denom N), C3^-1 = L * S (denom N)
    C3_mat = pmat_mul_diag_right(Si_mat, Li_diag)
    C3i_mat = pmat_mul_diag_left(L_diag, S_mat)
    # LR = L * R (denom N^2), (LR)^-1 = R^dag * L^dag (denom N^2), RL = R * L (denom N^2)
    LR_mat = pmat_mul_diag_left(L_diag, R_mat)
    LRi_mat = pmat_mul_diag_right(Ri_mat, Li_diag)
    RL_mat = pmat_mul_diag_right(R_mat, L_diag)

    c3_a, c3_b, o1 = tr_pmat(C3_mat, N)
    c3i_a, c3i_b, o2 = tr_pmat(C3i_mat, N)
    lr_a, lr_b, o3 = tr_pmat(LR_mat, N * N)
    lri_a, lri_b, o4 = tr_pmat(LRi_mat, N * N)
    rl_a, rl_b, o5 = tr_pmat(RL_mat, N * N)
    lrc_a, lrc_b, o6 = tr_prod_pmat(LR_mat, C3_mat, N ** 3)
    lrci_a, lrci_b, o7 = tr_prod_pmat(LR_mat, C3i_mat, N ** 3)
    lric_a, lric_b, o8 = tr_prod_pmat(LRi_mat, C3_mat, N ** 3)
    lrici_a, lrici_b, o9 = tr_prod_pmat(LRi_mat, C3i_mat, N ** 3)
    rlc_a, rlc_b, o10 = tr_prod_pmat(RL_mat, C3_mat, N ** 3)
    rlci_a, rlci_b, o11 = tr_prod_pmat(RL_mat, C3i_mat, N ** 3)
    return {
        "ok": all((o1, o2, o3, o4, o5, o6, o7, o8, o9, o10, o11)),
        "C": (c3_a, c3_b), "Cinv": (c3i_a, c3i_b),
        "LR": (lr_a, lr_b), "LRinv": (lri_a, lri_b), "RL": (rl_a, rl_b),
        "LR_C": (lrc_a, lrc_b), "LR_Cinv": (lrci_a, lrci_b),
        "LRinv_C": (lric_a, lric_b), "LRinv_Cinv": (lrici_a, lrici_b),
        "RL_C": (rlc_a, rlc_b), "RL_Cinv": (rlci_a, rlci_b),
    }


def gauss_1d_weil_o_n(N, r_val):
    """True O(N) 1D completed-square Gauss-sum factorization (zero 2D loop, zero shared producer formulas!).
    With G_1(c) = sum_{u=0}^{N-1} zeta_N^{c u^2} and h = (N+1)//2 (2*h == 1 mod N):
      G = G_1(-r*h),  G^dag = G_1(r*h),  |G|^2 = N,
      N * tr(C_3)      = G * G_1(-r*(1 + h)),
      N * tr(C_3^-1)   = G^dag * G_1(r*(1 + h)),
      N^2 * tr(LR*C_3)   = G^2 * G_1(-r) * G_1(r*(h + h^2)),
      N * tr(LR*C_3^-1)  = G_1(2*r) * G^dag,
      N^2 * tr(RL*C_3)   = G^2 * G_1(-r) * G_1(r),
      N * tr(RL*C_3^-1)  = G_1(2*r) * G_1(r*(h - h^3)).
    """
    M = int(sp.ilcm(N, 3))
    sN = M // N
    h = (N + 1) // 2
    rr = r_val % N

    def g1(mult_c):
        mc = mult_c % N
        d = {}
        for u in range(N):
            e = (((mc * u * u) % N) * sN) % M
            d[e] = d.get(e, 0) + 1
        return d

    G = g1(-rr * h)
    Gd = g1(rr * h)
    G2 = mul_sparse(G, G, M)
    gn_a, gn_b, gn_ok = extract_q_omega_crt(mul_sparse(G, Gd, M), M, 1)

    c3_a, c3_b, o1 = extract_q_omega_crt(mul_sparse(G, g1(-rr * (1 + h)), M), M, N)
    c3i_a, c3i_b, o2 = extract_q_omega_crt(mul_sparse(Gd, g1(rr * (1 + h)), M), M, N)
    lr_a, lr_b, o3 = extract_q_omega_crt(mul_sparse(G, Gd, M), M, N)

    g_mr = g1(-rr)
    g_2r = g1(2 * rr)
    lrc_a, lrc_b, o4 = extract_q_omega_crt(mul_sparse(G2, mul_sparse(g_mr, g1(rr * (h + h * h)), M), M), M, N * N)
    lrci_a, lrci_b, o5 = extract_q_omega_crt(mul_sparse(g_2r, Gd, M), M, N)
    rlc_a, rlc_b, o6 = extract_q_omega_crt(mul_sparse(G2, mul_sparse(g_mr, g1(rr), M), M), M, N * N)
    rlci_a, rlci_b, o7 = extract_q_omega_crt(mul_sparse(g_2r, g1(rr * (h - h * h * h)), M), M, N)

    return {
        "ok": gn_ok and gn_a == N and gn_b == 0 and all((o1, o2, o3, o4, o5, o6, o7)),
        "C": (c3_a, c3_b), "Cinv": (c3i_a, c3i_b),
        "LR": (lr_a, lr_b), "LRinv": (lr_a - lr_b, -lr_b), "RL": (lr_a, lr_b),
        "LR_C": (lrc_a, lrc_b), "LR_Cinv": (lrci_a, lrci_b),
        "LRinv_C": (lrci_a - lrci_b, -lrci_b), "LRinv_Cinv": (lrc_a - lrc_b, -lrc_b),
        "RL_C": (rlc_a, rlc_b), "RL_Cinv": (rlci_a, rlci_b),
    }


def mul_q_omega(u, v):
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0] - u[1] * v[1])


def eval_xy_from_q_omega(dim_tot, trK, trK2, trT, trTK, trTK2):
    p1 = mul_q_omega(trK, (-1, -1))
    p2 = mul_q_omega(trK2, (0, 1))
    q1 = mul_q_omega(trK, (0, 1))
    q2 = mul_q_omega(trK2, (-1, -1))
    s1 = (sp.Integer(dim_tot) + p1[0] + p2[0], p1[1] + p2[1])
    s2 = (sp.Integer(dim_tot) + q1[0] + q2[0], q1[1] + q2[1])
    ok = (s1[1] == 0 and s2[1] == 0 and s1[0] % 3 == 0 and s2[0] % 3 == 0)
    x_val = (s1[0] - s2[0]) / sp.Integer(3)
    ch_b = (sp.Integer(2) * trT[1] - trTK[1] - trTK2[1]) / sp.Integer(3)
    s3_y = sp.Rational(3, 2) * ch_b
    return ok, x_val, s3_y, x_val * s3_y


# ---------------------------------------------------------------------------
# Independent Hensel Algebraic Construction of O_{3^k} (Zero BFS!)
# ---------------------------------------------------------------------------

def hensel_enumerate_o_mod_3k(k):
    m = 3 ** k
    m1 = 3 ** (k - 1)
    if k == 2:
        triples = [(3 * a1, 3 * a2, 3 * a3) for a1 in (1, 2) for a2 in (1, 2) for a3 in (1, 2)]
        triples.sort()
    else:
        mb = 3 ** (k - 2)
        a_vals = [r0 + 3 * b for r0 in (1, 2) for b in range(mb)]
        triples = []
        for a1 in a_vals:
            for a2 in a_vals:
                for r3 in (1, 2):
                    a3 = r3
                    cur_mod = 3
                    inv_fp_mod3 = 2 if r3 == 1 else 1
                    while cur_mod < m1:
                        nxt_mod = cur_mod * 3
                        f_val = (a3 * a3 - 3 * a1 * a2 * a3 + a1 * a1 + a2 * a2) % nxt_mod
                        step_digit = ((f_val // cur_mod) * inv_fp_mod3) % 3
                        a3 = (a3 - step_digit * cur_mod) % nxt_mod
                        cur_mod = nxt_mod
                    triples.append((3 * a1, 3 * a2, 3 * a3))
        triples.sort()

    m1_sq = m1 * m1
    pack = lambda x, y, z: (x // 3) * m1_sq + (y // 3) * m1 + (z // 3)
    idx = {pack(*t): i for i, t in enumerate(triples)}
    closure_ok = True
    pL, pR, pP, pXYZ = [], [], [], []
    for x, y, z in triples:
        kl = pack(x, z, (x * z - y) % m)
        kr = pack(z, y, (y * z - x) % m)
        if kl not in idx or kr not in idx:
            closure_ok = False
            break
        pL.append(idx[kl])
        pR.append(idx[kr])
        pP.append(idx[pack(y, x, z)])
        pXYZ.append(idx[pack(y, z, x)])
    return triples, pL, pR, pP, pXYZ, closure_ok


def inv_p(p):
    o = [0] * len(p)
    for i, j in enumerate(p):
        o[j] = i
    return o


def comp_p(a, b):
    return [a[j] for j in b]


# ---------------------------------------------------------------------------
# Execute RPF1 - RPF5 Independent Checks
# ---------------------------------------------------------------------------

def run_countercheck():
    # RPF1: GL(2,Z)/SL(2,Z) + Explicit N <= 27 Matrix Algebra + O(N) 1D Gauss Sums + CRT Composites
    L2 = [[1, 1], [0, 1]]
    R2 = [[1, 0], [1, 1]]
    C2 = [[0, -1], [1, -1]]
    C2i = [[-1, 1], [-1, 0]]
    P2 = [[0, 1], [1, 0]]
    g2 = [[-1, -1], [2, 1]]

    def m2_mul(A, B):
        return [
            [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
            [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]],
        ]

    def m2_inv(A):
        d = A[0][0] * A[1][1] - A[0][1] * A[1][0]
        return [[A[1][1] // d, -A[0][1] // d], [-A[1][0] // d, A[0][0] // d]]

    I2 = [[1, 0], [0, 1]]
    LR2 = m2_mul(L2, R2)
    LR2i = m2_inv(LR2)
    RL2 = m2_mul(R2, L2)
    g2i = m2_inv(g2)
    gCg2 = m2_mul(m2_mul(g2, C2), g2i)
    gl2_ok = (
        m2_mul(C2, m2_mul(C2, C2)) == I2
        and m2_mul(L2, P2) == m2_mul(P2, R2)
        and m2_mul(m2_mul(L2, P2), m2_mul(L2, P2)) == LR2
        and m2_mul(m2_mul(P2, LR2), P2) == RL2
        and m2_mul(m2_mul(P2, C2), P2) == C2i
        and m2_mul(m2_mul(g2, g2), m2_mul(g2, g2)) == I2
        and m2_mul(m2_mul(g2, LR2), g2i) == LR2i
        and gCg2 == [[-5, -3], [7, 4]]
    )

    prime_powers = (3, 9, 27, 81, 243, 5, 7, 11, 13, 17, 25)
    composites = ((15, 3, 5), (21, 3, 7), (45, 9, 5))
    trace_keys = ("C", "Cinv", "LR", "LRinv", "RL", "LR_C", "LR_Cinv", "LRinv_C", "LRinv_Cinv", "RL_C", "RL_Cinv")
    reg_traces = {}
    crt_and_matrix_ok = True

    for N in prime_powers:
        for r_val in (1, -1):
            d_1d = gauss_1d_weil_o_n(N, r_val)
            if not d_1d["ok"]:
                crt_and_matrix_ok = False
            if N <= 27:
                d_mat = explicit_matrix_weil_le27(N, r_val)
                if (not d_mat["ok"]) or any(d_mat[k] != d_1d[k] for k in trace_keys):
                    crt_and_matrix_ok = False
            reg_traces[(N, r_val)] = d_1d

    for N, N1, N2 in composites:
        for r_val in (1, -1):
            d_direct = gauss_1d_weil_o_n(N, r_val)
            d1 = explicit_matrix_weil_le27(N1, (r_val * N2) % N1)
            d2 = explicit_matrix_weil_le27(N2, (r_val * N1) % N2)
            if (not d_direct["ok"]) or any(mul_q_omega(d1[k], d2[k]) != d_direct[k] for k in trace_keys):
                crt_and_matrix_ok = False
            reg_traces[(N, r_val)] = d_direct

    div3_set, cop3_set = set(), set()
    e1_reg_ok = crt_and_matrix_ok
    for N in (3, 9, 27, 81, 243, 15, 21, 45, 5, 7, 11, 13, 17, 25):
        for r_val in (1, -1):
            td = reg_traces[(N, r_val)]
            for t_name, pk in (("LR", "C"), ("LRinv", "Cinv"), ("RL", "Cinv")):
                uk = "Cinv" if pk == "C" else "C"
                ok_p, xp, _, s3_xyp = eval_xy_from_q_omega(N, td[pk], td[uk], td[t_name], td[f"{t_name}_{pk}"], td[f"{t_name}_{uk}"])
                ok_u, _, _, s3_xyu = eval_xy_from_q_omega(N, td[uk], td[pk], td[t_name], td[f"{t_name}_{uk}"], td[f"{t_name}_{pk}"])
                if not (ok_p and ok_u):
                    e1_reg_ok = False
                if N % 3 == 0:
                    div3_set.add(int(s3_xyp))
                    if s3_xyp != -2 or s3_xyu != 2 or abs(int(xp)) != 2:
                        e1_reg_ok = False
                else:
                    cop3_set.add(int(s3_xyp))
                    if s3_xyp != 0 or s3_xyu != 0 or xp != 0:
                        e1_reg_ok = False
    rpf1 = bool(gl2_ok and e1_reg_ok)

    # RPF2: Direct Hensel O_{3^k} Enumeration (k = 2..6) & Quadratic Bundle Law
    hensel_base_table = {}
    rpf2_ok = True
    k2_vals, k36_vals, k36_unpicked, k36_per_fix, cop_vals = set(), set(), set(), set(), set()

    for k in (2, 3, 4, 5, 6):
        triples, pL, pR, pP, pXYZ, cl_ok = hensel_enumerate_o_mod_3k(k)
        if not cl_ok:
            rpf2_ok = False
        nB = len(triples)
        pLi, pRi = inv_p(pL), inv_p(pR)
        pC = comp_p(pL, pRi)
        pCi = inv_p(pC)
        pLR = comp_p(pL, pR)
        pLRi = inv_p(pLR)
        pRL = comp_p(pR, pL)
        pg = comp_p(pLi, comp_p(pR, pR))
        pgi = inv_p(pg)
        pgCg = comp_p(pg, comp_p(pC, pgi))
        pgCgi = inv_p(pgCg)

        fC = sum(1 for j in range(nB) if pC[j] == j)
        fLR = sum(1 for j in range(nB) if pLR[j] == j)
        fLRC = sum(1 for j in range(nB) if pLR[pC[j]] == j)
        fLRCi = sum(1 for j in range(nB) if pLR[pCi[j]] == j)
        fLRiC = sum(1 for j in range(nB) if pLRi[pC[j]] == j)
        fLRiCi = sum(1 for j in range(nB) if pLRi[pCi[j]] == j)
        fRLC = sum(1 for j in range(nB) if pRL[pC[j]] == j)
        fRLCi = sum(1 for j in range(nB) if pRL[pCi[j]] == j)
        fLRi_gCg = sum(1 for j in range(nB) if pLRi[pgCg[j]] == j)
        fLRi_gCg2 = sum(1 for j in range(nB) if pLRi[pgCgi[j]] == j)

        hensel_base_table[str(k)] = {
            "modulus": 3 ** k,
            "orbit_size": nB,
            "fix_C": fC,
            "fix_LR": fLR,
            "fix_LR_C": fLRC,
            "fix_LR_Cinv": fLRCi,
            "fix_LRinv_Cinv": fLRiCi,
            "fix_RL_Cinv": fRLCi,
            "fix_LRinv_gCginv": fLRi_gCg,
        }
        t_fix = {
            "LR": (fLR, {"C": fLRC, "Cinv": fLRCi}),
            "LRinv": (sum(1 for j in range(nB) if pLRi[j] == j), {"C": fLRiC, "Cinv": fLRiCi}),
            "RL": (sum(1 for j in range(nB) if pRL[j] == j), {"C": fRLC, "Cinv": fRLCi}),
        }

        for N in (3, 9, 27, 81, 243, 15, 5, 13):
            for r_val in (1, -1):
                td = reg_traces[(N, r_val)]
                for t_name, pk in (("LR", "C"), ("LRinv", "Cinv"), ("RL", "Cinv")):
                    uk = "Cinv" if pk == "C" else "C"
                    fT, ftk = t_fix[t_name]
                    ok_p, xb, _, s3_xyp = eval_xy_from_q_omega(
                        nB * N,
                        (fC * td[pk][0], fC * td[pk][1]),
                        (fC * td[uk][0], fC * td[uk][1]),
                        (fT * td[t_name][0], fT * td[t_name][1]),
                        (ftk[pk] * td[f"{t_name}_{pk}"][0], ftk[pk] * td[f"{t_name}_{pk}"][1]),
                        (ftk[uk] * td[f"{t_name}_{uk}"][0], ftk[uk] * td[f"{t_name}_{uk}"][1]),
                    )
                    ok_u, _, _, s3_xyu = eval_xy_from_q_omega(
                        nB * N,
                        (fC * td[uk][0], fC * td[uk][1]),
                        (fC * td[pk][0], fC * td[pk][1]),
                        (fT * td[t_name][0], fT * td[t_name][1]),
                        (ftk[uk] * td[f"{t_name}_{uk}"][0], ftk[uk] * td[f"{t_name}_{uk}"][1]),
                        (ftk[pk] * td[f"{t_name}_{pk}"][0], ftk[pk] * td[f"{t_name}_{pk}"][1]),
                    )
                    if not (ok_p and ok_u):
                        rpf2_ok = False
                    if N % 3 == 0:
                        if s3_xyp != -2 * fC * fC or s3_xyu != 2 * fC * fC or abs(int(xb)) != 2 * fC:
                            rpf2_ok = False
                        if k == 2:
                            k2_vals.add(int(s3_xyp))
                        else:
                            k36_vals.add(int(s3_xyp))
                            k36_unpicked.add(int(s3_xyu))
                            k36_per_fix.add(int(s3_xyp / sp.Integer(fC)))
                    else:
                        cop_vals.add(int(s3_xyp))
                        if s3_xyp != 0 or xb != 0:
                            rpf2_ok = False
                if N % 3 == 0:
                    _, _, _, s3_xyg = eval_xy_from_q_omega(
                        nB * N,
                        (fC * td["C"][0], fC * td["C"][1]),
                        (fC * td["Cinv"][0], fC * td["Cinv"][1]),
                        (t_fix["LRinv"][0] * td["LRinv"][0], t_fix["LRinv"][0] * td["LRinv"][1]),
                        (fLRi_gCg * td["LR_C"][0], fLRi_gCg * td["LR_C"][1]),
                        (fLRi_gCg2 * td["LR_Cinv"][0], fLRi_gCg2 * td["LR_Cinv"][1]),
                    )
                    if s3_xyg != -2 * fC * fC:
                        rpf2_ok = False

    rpf2 = bool(rpf2_ok and k2_vals == {-8} and k36_vals == {-18} and k36_unpicked == {18} and k36_per_fix == {-6} and cop_vals == {0})

    # RPF3: Explicit 216x216 J_P, U_g, r -> -r Sign Laws + Skew-Hermitian Cayley Scrambling
    _, pL27, pR27, pP27, _, _ = hensel_enumerate_o_mod_3k(3)
    pLi27, pRi27 = inv_p(pL27), inv_p(pR27)
    pC27 = comp_p(pL27, pRi27)
    pCi27 = inv_p(pC27)
    pLR27 = comp_p(pL27, pR27)
    pRL27 = comp_p(pR27, pL27)

    ZZ = sp.ZZ

    def build_cayley_layer_216(stride, offset, z_ab):
        za, zb = z_ab
        nsq = za * za - za * zb + zb * zb
        d_diag = 1 - nsq
        scale = 1 + nsq
        ra = [[ZZ(0)] * 216 for _ in range(216)]
        rb = [[ZZ(0)] * 216 for _ in range(216)]
        perm = [((offset + stride * t) % 216) for t in range(216)]
        for k_pair in range(108):
            u = perm[2 * k_pair]
            v = perm[2 * k_pair + 1]
            ra[u][u] = ZZ(d_diag)
            ra[v][v] = ZZ(d_diag)
            ra[u][v] = ZZ(-2 * za)
            rb[u][v] = ZZ(-2 * zb)
            ra[v][u] = ZZ(2 * (za - zb))
            rb[v][u] = ZZ(-2 * zb)
        return DomainMatrix(ra, (216, 216), ZZ), DomainMatrix(rb, (216, 216), ZZ), scale

    def zpair_mul(X, Y):
        Ax, Bx, sx = X
        Ay, By, sy = Y
        BB = Bx * By
        Az = Ax * Ay - BB
        Bz = Ax * By + Bx * Ay - BB
        sz = sx * sy
        al, bl = Az.to_list(), Bz.to_list()
        g = sz
        for i in range(216):
            ra, rb = al[i], bl[i]
            for j in range(216):
                if ra[j]:
                    g = int(sp.igcd(g, int(ra[j])))
                if rb[j]:
                    g = int(sp.igcd(g, int(rb[j])))
                if g == 1:
                    break
            if g == 1:
                break
        if g > 1:
            Az = DomainMatrix([[ZZ(int(al[i][j]) // g) for j in range(216)] for i in range(216)], (216, 216), ZZ)
            Bz = DomainMatrix([[ZZ(int(bl[i][j]) // g) for j in range(216)] for i in range(216)], (216, 216), ZZ)
            sz //= g
        return Az, Bz, sz

    def zpair_dag(X):
        Ax, Bx, sx = X
        al, bl = Ax.to_list(), Bx.to_list()
        Ad = DomainMatrix([[ZZ(int(al[j][i]) - int(bl[j][i])) for j in range(216)] for i in range(216)], (216, 216), ZZ)
        Bd = DomainMatrix([[ZZ(-int(bl[j][i])) for j in range(216)] for i in range(216)], (216, 216), ZZ)
        return Ad, Bd, sx

    def zpair_conj_only(X):
        Ax, Bx, sx = X
        al, bl = Ax.to_list(), Bx.to_list()
        Ac = DomainMatrix([[ZZ(int(al[i][j]) - int(bl[i][j])) for j in range(216)] for i in range(216)], (216, 216), ZZ)
        Bc = DomainMatrix([[ZZ(-int(bl[i][j])) for j in range(216)] for i in range(216)], (216, 216), ZZ)
        return Ac, Bc, sx

    def zpair_eq(X, Y):
        return (X[0] * ZZ(Y[2]) == Y[0] * ZZ(X[2])) and (X[1] * ZZ(Y[2]) == Y[1] * ZZ(X[2]))

    wp = [(1, 0), (0, 1), (-1, -1)]
    r3_mat = [[mul_q_omega((1, 2), wp[(2 * (a - c) * (a - c)) % 3]) for c in range(3)] for a in range(3)]
    c3_mat = [[mul_q_omega((1, 2), wp[((-a * c - 2 * c * c) % 3)]) for c in range(3)] for a in range(3)]
    lr3_mat = [[mul_q_omega(wp[(2 * a * a) % 3], r3_mat[a][c]) for c in range(3)] for a in range(3)]
    rl3_mat = [[mul_q_omega(r3_mat[a][c], wp[(2 * c * c) % 3]) for c in range(3)] for a in range(3)]
    sw3_mat = [[mul_q_omega((-1, -2), wp[(a * c) % 3]) for c in range(3)] for a in range(3)]

    def kron_from_3x3(perm, m3, s3):
        ra = [[ZZ(0)] * 216 for _ in range(216)]
        rb = [[ZZ(0)] * 216 for _ in range(216)]
        for j in range(72):
            i = perm[j]
            for a in range(3):
                for c in range(3):
                    ra[3 * i + a][3 * j + c] = ZZ(m3[a][c][0])
                    rb[3 * i + a][3 * j + c] = ZZ(m3[a][c][1])
        return DomainMatrix(ra, (216, 216), ZZ), DomainMatrix(rb, (216, 216), ZZ), s3

    I216 = (DomainMatrix.eye(216, ZZ).to_dense(), DomainMatrix.zeros((216, 216), ZZ).to_dense(), 1)
    L216 = kron_from_3x3(pL27, [[wp[(2 * a * a) % 3] if a == c else (0, 0) for c in range(3)] for a in range(3)], 1)
    R216 = kron_from_3x3(pR27, r3_mat, 3)
    T216 = kron_from_3x3(pLR27, lr3_mat, 3)
    Tinv216 = zpair_dag(T216)
    RL216 = kron_from_3x3(pRL27, rl3_mat, 3)
    C216 = kron_from_3x3(pC27, c3_mat, 3)
    Cinv216 = zpair_dag(C216)
    Li216 = zpair_dag(L216)
    Ug216 = zpair_mul(Li216, zpair_mul(R216, R216))
    Ugi216 = zpair_dag(Ug216)
    UP216 = kron_from_3x3(pP27, sw3_mat, 3)
    UPi216 = zpair_dag(UP216)

    jp216_ok = (
        zpair_eq(zpair_mul(UP216, zpair_conj_only(UP216)), I216)
        and zpair_eq(zpair_mul(zpair_mul(UP216, zpair_conj_only(L216)), UPi216), R216)
        and zpair_eq(zpair_mul(zpair_mul(UP216, zpair_conj_only(C216)), UPi216), Cinv216)
    )
    ug216_ok = (
        zpair_eq(zpair_mul(Ug216, Ugi216), I216)
        and zpair_eq(zpair_mul(zpair_mul(Ug216, Ug216), zpair_mul(Ug216, Ug216)), I216)
        and zpair_eq(zpair_mul(zpair_mul(Ug216, T216), Ugi216), Tinv216)
    )

    def tr_zpair(X):
        al, bl = X[0].to_list(), X[1].to_list()
        return (
            sp.Rational(sum(int(al[i][i]) for i in range(216)), X[2]),
            sp.Rational(sum(int(bl[i][i]) for i in range(216)), X[2]),
        )

    def eval_216_op(Top, Kop):
        K2op = zpair_mul(Kop, Kop)
        TKop = zpair_mul(Top, Kop)
        TK2op = zpair_mul(Top, K2op)
        ok_v, xv, s3yv, s3xyv = eval_xy_from_q_omega(216, tr_zpair(Kop), tr_zpair(K2op), tr_zpair(Top), tr_zpair(TKop), tr_zpair(TK2op))
        return ok_v, [int(xv), int(s3yv), int(s3xyv)]

    ok_jp_v, inv_jp_216 = eval_216_op(RL216, Cinv216)
    ok_rm_v, inv_rm_216 = eval_216_op(zpair_conj_only(T216), zpair_conj_only(C216))
    ok_ug_v, inv_ug_216 = eval_216_op(Tinv216, zpair_mul(zpair_mul(Ug216, C216), Ugi216))

    U_c1 = build_cayley_layer_216(35, 7, (1, 2))
    U_c2 = build_cayley_layer_216(53, 19, (2, 1))
    U_cay = zpair_mul(U_c1, U_c2)
    U_cay_dag = zpair_dag(U_cay)
    cay_unitary_ok = zpair_eq(zpair_mul(U_cay, U_cay_dag), I216)
    T_cay = zpair_mul(zpair_mul(U_cay, T216), U_cay_dag)
    C_cay = zpair_mul(zpair_mul(U_cay, C216), U_cay_dag)
    ok_cay, inv_cay_216 = eval_216_op(T_cay, C_cay)

    rpf3 = bool(
        jp216_ok
        and ug216_ok
        and cay_unitary_ok
        and ok_jp_v and ok_rm_v and ok_ug_v and ok_cay
        and (not zpair_eq(T_cay, T216))
        and inv_jp_216 == [-6, 3, -18]
        and inv_rm_216 == [-6, 3, -18]
        and inv_ug_216 == [6, -3, -18]
        and inv_cay_216 == [6, -3, -18]
    )

    # RPF4: Full Deduplicated Normal-Generator Closure of A_243 & K_27 = [p_C, A_243] = [p_LRC, A_243] (Zero Slices!)
    tri243, pL5, pR5, _, _, _ = hensel_enumerate_o_mod_3k(5)
    n5 = len(tri243)
    pLi5, pRi5 = inv_p(pL5), inv_p(pR5)
    pC5 = comp_p(pL5, pRi5)
    pCi5 = inv_p(pC5)
    pLRC5 = comp_p(comp_p(pL5, pR5), pC5)
    pLRCi5 = inv_p(pLRC5)

    def p_pow(p, e):
        res = list(range(len(p)))
        base = list(p)
        ee = e
        while ee > 0:
            if ee & 1:
                res = comp_p(res, base)
            base = comp_p(base, base)
            ee >>= 1
        return res

    pKcusp5 = comp_p(pRi5, comp_p(pLi5, comp_p(pR5, pL5)))
    seeds_a = [p_pow(pL5, 12), p_pow(pR5, 12), p_pow(pKcusp5, 3), p_pow(comp_p(pL5, pR5), 12)]
    seeds_mod27_ok = all(
        all((tri243[s[i]][c] - tri243[i][c]) % 27 == 0 for i in range(n5) for c in range(3))
        for s in seeds_a
    )

    piv = (0, 81, 162, 243, 324, 405)
    gens5 = [(pL5, pLi5), (pR5, pRi5), (pLi5, pL5), (pRi5, pR5)]
    # Step 1: Close seeds_a under G_5-conjugation to get full deduplicated normal generating set norm_gens!
    norm_dict = {}
    norm_gens = []
    q_conj = []
    for s in seeds_a:
        pk = tuple(s[p] for p in piv)
        if pk != piv and pk not in norm_dict:
            norm_dict[pk] = s
            norm_gens.append(s)
            q_conj.append(s)
    qci = 0
    while qci < len(q_conj):
        u = q_conj[qci]
        qci += 1
        for g, gi in gens5:
            pk = tuple(g[u[gi[p]]] for p in piv)
            if pk != piv and pk not in norm_dict:
                cu = [g[u[gi[j]]] for j in range(n5)]
                norm_dict[pk] = cu
                norm_gens.append(cu)
                q_conj.append(cu)

    # Step 2: Close A_243 under group multiplication using ALL norm_gens!
    a_dict = {piv: list(range(n5))}
    qa = [list(range(n5))]
    qi = 0
    while qi < len(qa):
        u = qa[qi]
        qi += 1
        for ng in norm_gens:
            pk = tuple(u[ng[p]] for p in piv)
            if pk not in a_dict:
                uv = [u[ng[j]] for j in range(n5)]
                a_dict[pk] = uv
                qa.append(uv)
    ord_a243 = len(qa)

    # Step 3: Close BOTH [p_C, norm_gens] and [p_LRC, norm_gens] using ALL norm_gens!
    def close_rot_comm(p_rot, p_rot_i):
        c_dict = {piv: list(range(n5))}
        qc = [list(range(n5))]
        comms = []
        for ng in norm_gens:
            ngi = inv_p(ng)
            cm = [p_rot[ng[p_rot_i[ngi[j]]]] for j in range(n5)]
            pk = tuple(cm[p] for p in piv)
            if pk not in c_dict:
                c_dict[pk] = cm
                qc.append(cm)
                comms.append(cm)
        idx_c = 0
        while idx_c < len(qc):
            u = qc[idx_c]
            idx_c += 1
            for cm in comms:
                pk = tuple(u[cm[p]] for p in piv)
                if pk not in c_dict:
                    uv = [u[cm[j]] for j in range(n5)]
                    c_dict[pk] = uv
                    qc.append(uv)
        return comms, c_dict

    c_comms, k_dict = close_rot_comm(pC5, pCi5)
    _, k_lrc_dict = close_rot_comm(pLRC5, pLRCi5)
    ord_k27 = len(k_dict)
    lrc_eq_k27_ok = (set(k_dict.keys()) == set(k_lrc_dict.keys()))

    parent = list(range(n5))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for cm in c_comms:
        for i in range(n5):
            ri, rj = find(i), find(cm[i])
            if ri != rj:
                parent[rj] = ri
    roots = sorted({find(i) for i in range(n5)})
    r_map = {r: i for i, r in enumerate(roots)}
    n_q = len(roots)

    g5_norm_ok = all(
        find(pL5[i]) == find(pL5[find(i)]) and find(pR5[i]) == find(pR5[find(i)])
        for i in range(n5)
    )
    qL = [r_map[find(pL5[r])] for r in roots]
    qR = [r_map[find(pR5[r])] for r in roots]
    qC = [r_map[find(pC5[r])] for r in roots]
    qLRC = [r_map[find(pLRC5[r])] for r in roots]

    idp_q = tuple(range(n_q))
    img_set = {tuple(r_map[find(ng[r])] for r in roots) for ng in norm_gens}
    img_set.add(idp_q)
    z3_t = next((im for im in img_set if im != idp_q), None)
    z3 = list(z3_t) if z3_t is not None else list(idp_q)
    z3_2 = comp_p(z3, z3)
    all_ng_in_z3_ok = (
        z3_t is not None
        and img_set == {idp_q, tuple(z3), tuple(z3_2)}
        and tuple(comp_p(z3_2, z3)) == idp_q
        and comp_p(z3, qL) == comp_p(qL, z3)
        and comp_p(z3, qR) == comp_p(qR, z3)
    )

    deck_c = [
        sum(1 for i in range(n_q) if qC[i] == i),
        sum(1 for i in range(n_q) if z3[qC[i]] == i),
        sum(1 for i in range(n_q) if z3_2[qC[i]] == i),
    ]
    deck_lrc = [
        sum(1 for i in range(n_q) if qLRC[i] == i),
        sum(1 for i in range(n_q) if z3[qLRC[i]] == i),
        sum(1 for i in range(n_q) if z3_2[qLRC[i]] == i),
    ]
    tr_c_subs = [
        (deck_c[0] + deck_c[1] + deck_c[2]) // 3,
        [(deck_c[0] - deck_c[1]) // 3, (deck_c[2] - deck_c[1]) // 3],
        [(deck_c[0] - deck_c[2]) // 3, (deck_c[1] - deck_c[2]) // 3],
    ]
    tr_lrc_subs = [
        (deck_lrc[0] + deck_lrc[1] + deck_lrc[2]) // 3,
        [(deck_lrc[0] - deck_lrc[1]) // 3, (deck_lrc[2] - deck_lrc[1]) // 3],
        [(deck_lrc[0] - deck_lrc[2]) // 3, (deck_lrc[1] - deck_lrc[2]) // 3],
    ]
    rpf4 = bool(
        seeds_mod27_ok
        and ord_a243 == 243
        and ord_k27 == 27
        and lrc_eq_k27_ok
        and g5_norm_ok
        and all_ng_in_z3_ok
        and n_q == 216
        and tr_c_subs == [3, [0, 0], [0, 0]]
        and tr_lrc_subs == [3, [0, 0], [0, 0]]
    )

    # RPF5: Cross-check against sealed c79_out.json AFTER all independent computations complete
    prod_json_path = pathlib.Path(__file__).with_name("c79_out.json")
    prod_data = json.loads(prod_json_path.read_text(encoding="utf-8"))
    discrepancies = []
    if sorted(div3_set) != prod_data["e1_gl2_and_bare_register"]["distinct_sqrt3_XY_picked_div3"]:
        discrepancies.append("e1_div3_mismatch")
    if sorted(cop3_set) != prod_data["e1_gl2_and_bare_register"]["distinct_sqrt3_XY_picked_coprime3"]:
        discrepancies.append("e1_coprime3_mismatch")
    if hensel_base_table != prod_data["e2_diagonal_bundle_quadratic_law"]["base_fixed_point_table_k2_to_k6"]:
        discrepancies.append("e2_base_table_mismatch")
    if sorted(k36_vals) != prod_data["e2_diagonal_bundle_quadratic_law"]["sqrt3_XY_picked_k3_to_k6"]:
        discrepancies.append("e2_k3_to_k6_picked_mismatch")
    if sorted(k2_vals) != prod_data["e2_diagonal_bundle_quadratic_law"]["sqrt3_XY_picked_at_k2_mod9"]:
        discrepancies.append("e2_k2_picked_mismatch")
    if inv_jp_216 != prod_data["e3_renaming_operators_and_scrambling"]["jp_swapped_216_X_sqrt3Y_sqrt3XY"]:
        discrepancies.append("e3_jp_216_mismatch")
    if inv_cay_216 != prod_data["e3_renaming_operators_and_scrambling"]["scrambled_216_X_sqrt3Y_sqrt3XY"]:
        discrepancies.append("e3_216_scrambling_mismatch")
    if tr_c_subs != prod_data["e4_mod243_curved_holonomy_cancellation"]["subbundle_traces_C_B0_B1_B2"]:
        discrepancies.append("e4_subbundle_C_mismatch")
    if tr_lrc_subs != prod_data["e4_mod243_curved_holonomy_cancellation"]["subbundle_traces_LRC_B0_B1_B2"]:
        discrepancies.append("e4_subbundle_LRC_mismatch")

    rpf5 = (len(discrepancies) == 0)
    rpf = {
        "RPF1_gl2_explicit_matrix_le27_1d_gauss_and_crt": rpf1,
        "RPF2_hensel_o3k_quadratic_9x_law_and_controls": rpf2,
        "RPF3_explicit_216_JP_Ug_rminus_and_cayley_scrambling": rpf3,
        "RPF4_full_normal_closure_g5_normal_mod243_cancellation": rpf4,
        "RPF5_zero_discrepancies_against_c79_out_json": rpf5,
    }
    return {
        "card": "AGY-C79-COUNTERCHECK",
        "all_rpf_pass": bool(all(rpf.values())),
        "discrepancy_count": len(discrepancies),
        "discrepancies": discrepancies,
        "rpf_gates": rpf,
        "independent_results": {
            "bare_register_sqrt3_XY_div3": sorted(div3_set),
            "bare_register_sqrt3_XY_coprime3": sorted(cop3_set),
            "hensel_base_fixed_point_table_k2_to_k6": hensel_base_table,
            "bundle_sqrt3_XY_k2": sorted(k2_vals),
            "bundle_sqrt3_XY_k3_to_k6_picked": sorted(k36_vals),
            "bundle_sqrt3_XY_k3_to_k6_unpicked": sorted(k36_unpicked),
            "bundle_sqrt3_XY_k3_to_k6_per_fix": sorted(k36_per_fix),
            "jp_216_X_sqrt3Y_sqrt3XY": inv_jp_216,
            "r_minus_216_X_sqrt3Y_sqrt3XY": inv_rm_216,
            "ug_216_X_sqrt3Y_sqrt3XY": inv_ug_216,
            "cayley_216_scrambled_X_sqrt3Y_sqrt3XY": inv_cay_216,
            "mod243_orders_A243_K27_quot": [ord_a243, ord_k27, n_q],
            "mod243_subbundle_traces_C_LRC": [tr_c_subs, tr_lrc_subs],
        },
    }


def main():
    out = run_countercheck()
    ind = out["independent_results"]
    print(
        f"COUNTERCHECK DECISIVE: RPF_all={out['all_rpf_pass']} discrepancies={out['discrepancy_count']} "
        f"reg_div3={ind['bare_register_sqrt3_XY_div3']} bun_k2={ind['bundle_sqrt3_XY_k2']} "
        f"bun_k3_to_k6={ind['bundle_sqrt3_XY_k3_to_k6_picked']} JP216={ind['jp_216_X_sqrt3Y_sqrt3XY']} "
        f"cayley216={ind['cayley_216_scrambled_X_sqrt3Y_sqrt3XY']} mod243_C={ind['mod243_subbundle_traces_C_LRC'][0]}"
    )
    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not out["all_rpf_pass"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
