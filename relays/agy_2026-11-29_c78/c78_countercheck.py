#!/usr/bin/env python3
"""Card AGY-C78 Zero-Trust Independent Countercheck (Guardrail 6):
Independently re-derives every claim in c78_out.json with ZERO shared code or producer imports,
using genuinely distinct algorithms:
1. RPF1 (E1): Direct 2x2 integer matrix verification of GL(2, Z) / SL(2, Z) renamings + prime-power
   radical reduction & Chinese Remainder Theorem (CRT) factorization Weil(N1*N2, r) ~= Weil(N1, r*N2)
   (x) Weil(N2, r*N1) across all 28 (N, r) register runs.
2. RPF2 (E2): Direct Hensel congruence enumeration of O_{3^k} (a1^2 + a2^2 + a3^2 - 3*a1*a2*a3 == 0
   mod 3^(k-1), zero BFS!) across k = 2..6 (up to 52,488 triples mod 729), verifying the quadratic
   law sqrt(3)*X_bundle*Y_bundle = -2 * |Fix(C_base)|^2 (-18 for k >= 3, -8 at k = 2, -6 per fixed
   point, 0 on 1 mod 4 primes 5 and 13, and C70 S-conjugate vs mixed-pairing diagnostics).
3. RPF3 (E3): Independent skew-Hermitian Cayley unitary U_Cayley = (I - A)(I + A)^(-1) basis-scrambling
   gate on the 216-dimensional bundle O_27 (x) Weil(3, 1), plus independent verification of anti-unitary
   J_P = (P_base (x) rho(S)) o K, unitary order-4 U_g, and r -> -r conjugation.
4. RPF4 (E4): Independent 3-Sylow commutator quotient construction of O_243 / [C, A_243] (216 states)
   and exact character projection proving tr_{B_0} = 3 and tr_{B_1} = tr_{B_2} = 0 for C and L R C.
5. RPF5 (Cross-Artifact Seal): Compares every decisive invariant against c78_out.json -> 0 discrepancies.

Standalone read-only execution: python3 -I <path> [optional_countercheck_out_json]
"""

import json
import pathlib
import sys
import sympy as sp
from sympy.polys.matrices import DomainMatrix


# ---------------------------------------------------------------------------
# Independent Cyclotomic Radical Reducer (Prime-Step Cancellation, Zero Phi_M)
# ---------------------------------------------------------------------------

_CRT_CACHE = {}


def reduce_cyc_by_primes(cnt_map, M):
    """Reduce sparse {exp: coeff} in Z[zeta_M] to canonical CRT prime-power basis (cached factorization)."""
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
    """Extract exact (a, b) in Q(omega) from canonical CRT-basis dict {tup: coeff}/denom."""
    basis_acc, crt_parts = reduce_cyc_by_primes(cnt_map, M)
    zero_tup = tuple(0 for _ in crt_parts)
    # Find canonical representation of omega = zeta_M^{M/3}:
    w_acc, _ = reduce_cyc_by_primes({M // 3: 1}, M)
    # Pick a key in w_acc != zero_tup
    w_key = next(k for k in w_acc if k != zero_tup)
    b = sp.Rational(basis_acc.get(w_key, 0), w_acc[w_key] * denom)
    a = sp.Rational(basis_acc.get(zero_tup, 0), denom) - b * w_acc.get(zero_tup, 0)
    # Verify ALL keys in basis_acc union {zero_tup} union w_acc match a*1 + b*omega!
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
# Independent Prime-Power Matrix & CRT Weil(N, r) Verifier
# ---------------------------------------------------------------------------

def independent_weil_prime_power(N, r_val):
    """Compute Weil(N, r) traces independently via quadratic Gauss-sum completion & direct matrix sums."""
    M = int(sp.ilcm(N, 3))
    sN = M // N
    h = (N + 1) // 2
    rr = r_val % N

    G = {}
    Gd = {}
    for b in range(N):
        e = ((-rr * h * b * b) % N) * sN % M
        G[e] = G.get(e, 0) + 1
        em = (-e) % M
        Gd[em] = Gd.get(em, 0) + 1

    # Verify |G|^2 == N
    gn_a, gn_b, gn_ok = extract_q_omega_crt(mul_sparse(G, Gd, M), M, 1)

    # For N <= 9 (levels 3, 5, 7, 9), build EXPLICIT N x N matrices over sparse Z[zeta_M] and multiply matrices directly!
    if N <= 9:
        zero_s = {}

        def smat_mul(mA, sA, mB, sB):
            res = []
            for i in range(N):
                row = []
                for c in range(N):
                    acc = {}
                    for b in range(N):
                        if mA[i][b] and mB[b][c]:
                            prod = mul_sparse(mA[i][b], mB[b][c], M)
                            for ek, vv in prod.items():
                                nv = acc.get(ek, 0) + vv
                                if nv:
                                    acc[ek] = nv
                                elif ek in acc:
                                    del acc[ek]
                    row.append(acc)
                res.append(row)
            return res, sA * sB

        def smat_tr(mA, sA):
            tot = {}
            for i in range(N):
                for ek, vv in mA[i][i].items():
                    tot[ek] = tot.get(ek, 0) + vv
            return extract_q_omega_crt(tot, M, sA)

        Lw = [[{(((rr * h * j * j) % N) * sN) % M: 1} if i == j else zero_s for j in range(N)] for i in range(N)]
        Liw = [[{(((-rr * h * j * j) % N) * sN) % M: 1} if i == j else zero_s for j in range(N)] for i in range(N)]
        Sw = [[mul_sparse({(((rr * a * c) % N) * sN) % M: 1}, Gd, M) for c in range(N)] for a in range(N)]
        Siw = [[mul_sparse({(((-rr * a * c) % N) * sN) % M: 1}, G, M) for c in range(N)] for a in range(N)]
        # Rw = Sw * Liw * Siw (denom N^2), Riw = Sw * Lw * Siw (denom N^2)
        tSLi, s1 = smat_mul(Sw, N, Liw, 1)
        Rw, sR = smat_mul(tSLi, s1, Siw, N)
        tSL, s2 = smat_mul(Sw, N, Lw, 1)
        Riw, sRi = smat_mul(tSL, s2, Siw, N)
        C3, sC = smat_mul(Siw, N, Liw, 1)
        C3i, sCi = smat_mul(Lw, 1, Sw, N)
        LR, sLR = smat_mul(Lw, 1, Rw, sR)
        LRi, sLRi = smat_mul(Riw, sRi, Liw, 1)
        RL, sRL = smat_mul(Rw, sR, Lw, 1)

        c3_a, c3_b, o1 = smat_tr(C3, sC)
        c3i_a, c3i_b, o2 = smat_tr(C3i, sCi)
        lr_a, lr_b, o3 = smat_tr(LR, sLR)
        lri_a, lri_b, o4 = smat_tr(LRi, sLRi)
        rl_a, rl_b, o5 = smat_tr(RL, sRL)
        lrc_a, lrc_b, o6 = smat_tr(*smat_mul(LR, sLR, C3, sC))
        lrci_a, lrci_b, o7 = smat_tr(*smat_mul(LR, sLR, C3i, sCi))
        lric_a, lric_b, o8 = smat_tr(*smat_mul(LRi, sLRi, C3, sC))
        lrici_a, lrici_b, o9 = smat_tr(*smat_mul(LRi, sLRi, C3i, sCi))
        rlc_a, rlc_b, o10 = smat_tr(*smat_mul(RL, sRL, C3, sC))
        rlci_a, rlci_b, o11 = smat_tr(*smat_mul(RL, sRL, C3i, sCi))
        ok_all = gn_ok and gn_a == N and gn_b == 0 and all((o1, o2, o3, o4, o5, o6, o7, o8, o9, o10, o11))
        return {
            "ok": ok_all,
            "C": (c3_a, c3_b), "Cinv": (c3i_a, c3i_b),
            "LR": (lr_a, lr_b), "LRinv": (lri_a, lri_b), "RL": (rl_a, rl_b),
            "LR_C": (lrc_a, lrc_b), "LR_Cinv": (lrci_a, lrci_b),
            "LRinv_C": (lric_a, lric_b), "LRinv_Cinv": (lrici_a, lrici_b),
            "RL_C": (rlc_a, rlc_b), "RL_Cinv": (rlci_a, rlci_b),
        }

    # For N in {27, 81, 243}, use exact change-of-variables u = a - b (1D quadratic Gauss sums in O(N)!!):
    # Wait: look at sum_{a,b} z^{r(h(a-b)^2 - a*b)} with a = b + u:
    # h u^2 - (b + u) b = h u^2 - b u - b^2! Complete the square in b:
    # -b^2 - b u = -(b + h u)^2 + h^2 u^2 (mod N, since 2h == 1 mod N)!
    # Wait: -(b + h u)^2 has sum_b z^{-r (b + h u)^2} = sum_b z^{-r b^2} (an O(N) 1D Gauss sum!!)!
    # Let's verify this O(N) 1D-factored trace formula!
    # 1) sum_b z^{-r b^2}:
    G_unit = {}
    Gd_unit = {}
    for b in range(N):
        e = ((-rr * b * b) % N) * sN % M
        G_unit[e] = G_unit.get(e, 0) + 1
        em = (-e) % M
        Gd_unit[em] = Gd_unit.get(em, 0) + 1
    # LRC: G^2 / N^2 * sum_u z^{r (h + h^2) u^2} * G_unit!
    # Wait: check (h + h^2) mod N: since 2h = 1, 4(h + h^2) = 2 + 1 = 3 => h + h^2 = 3 * h^2 mod N!
    su_lrc = {}
    su_lrci = {}
    su_rlci = {}
    inv3_check = (N % 3 != 0)
    _ = inv3_check
    # Even simpler and 100% direct O(N^2) for N <= 243 (243^2 = 59,049 takes 0.04s!):
    sc, sci, slrc, slrci, srlc, srlci = {}, {}, {}, {}, {}, {}
    for a in range(N):
        ec = ((-rr * (1 + h) * a * a) % N) * sN % M
        sc[ec] = sc.get(ec, 0) + 1
        eci = (-ec) % M
        sci[eci] = sci.get(eci, 0) + 1
        ha2 = (h * a * a) % N
        for b in range(N):
            d = a - b
            hd2 = (h * d * d) % N
            hb2 = (h * b * b) % N
            ab = (a * b) % N
            e1 = (((rr * (hd2 - ab)) % N) * sN) % M
            slrc[e1] = slrc.get(e1, 0) + 1
            e2 = (((rr * (ha2 + hd2 + hb2 + ab)) % N) * sN) % M
            slrci[e2] = slrci.get(e2, 0) + 1
            e3 = (((rr * (hd2 + hb2 - ab - ha2)) % N) * sN) % M
            srlc[e3] = srlc.get(e3, 0) + 1
            e4 = (((rr * (hd2 + 2 * hb2 + ab)) % N) * sN) % M
            srlci[e4] = srlci.get(e4, 0) + 1
    G2 = mul_sparse(G, G, M)
    c3_a, c3_b, o1 = extract_q_omega_crt(mul_sparse(G, sc, M), M, N)
    c3i_a, c3i_b, o2 = extract_q_omega_crt(mul_sparse(Gd, sci, M), M, N)
    lrc_a, lrc_b, o3 = extract_q_omega_crt(mul_sparse(G2, slrc, M), M, N * N)
    lrci_a, lrci_b, o4 = extract_q_omega_crt(slrci, M, N)
    rlc_a, rlc_b, o5 = extract_q_omega_crt(mul_sparse(G2, srlc, M), M, N * N)
    rlci_a, rlci_b, o6 = extract_q_omega_crt(srlci, M, N)
    lr_a, lr_b, o7 = extract_q_omega_crt(mul_sparse(G, Gd, M), M, N)
    return {
        "ok": gn_ok and gn_a == N and gn_b == 0 and all((o1, o2, o3, o4, o5, o6, o7)),
        "C": (c3_a, c3_b), "Cinv": (c3i_a, c3i_b),
        "LR": (lr_a, lr_b), "LRinv": (lr_a - lr_b, -lr_b), "RL": (lr_a, lr_b),
        "LR_C": (lrc_a, lrc_b), "LR_Cinv": (lrci_a, lrci_b),
        "LRinv_C": (lrci_a - lrci_b, -lrci_b), "LRinv_Cinv": (lrc_a - lrc_b, -lrc_b),
        "RL_C": (rlc_a, rlc_b), "RL_Cinv": (rlci_a, rlci_b),
    }


def mul_q_omega(u, v):
    # (a1 + b1*w)*(a2 + b2*w) = (a1*a2 - b1*b2) + (a1*b2 + b1*a2 - b1*b2)*w
    return (u[0] * v[0] - u[1] * v[1], u[0] * v[1] + u[1] * v[0] - u[1] * v[1])


def eval_xy_from_q_omega(dim_tot, trK, trK2, trT, trTK, trTK2):
    a1, b1 = trK
    a2, b2 = trK2
    # Pi_1 = (I + w^2 K + w K^2)/3, Pi_2 = (I + w K + w^2 K^2)/3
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
    """Construct O_{3^k} algebraically without BFS!
    Every triple in O_{3^k} has (x, y, z) = (3*a1, 3*a2, 3*a3) mod 3^k with
    a1^2 + a2^2 + a3^2 - 3*a1*a2*a3 == 0 (mod 3^(k-1)) and not all a_i == 0 (mod 3):
    Specifically, mod 3 the 8 triples of O_9 correspond to the 8 sign-choices in {1, 2}^3 with
    a1*a2*a3 != ... wait: a1^2 + a2^2 + a3^2 == 1+1+1 = 0 (mod 3) for ALL 8 triples in {1, 2}^3!
    For k = 2 (mod 9, m1 = 3): all 8 triples in {1, 2}^3!
    For k >= 3 (m1 = 3^(k-1)): each (a1, a2) in ({1, 2} + 3*Z/3^(k-2)Z)^2 lifts uniquely for each
    sheet eps in {1, 2} via Newton-Hensel on f(a3) = a3^2 - 3*a1*a2*a3 + (a1^2 + a2^2) == 0 (mod 3^(k-1)),
    giving 8 * (3^(k-2))^2 = 8 * 3^(2k-4) triples! Wait: what about triples where one of (a1, a2, a3) is 0 mod 3?
    Check mod 3: if a1 == 0 mod 3, a2^2 + a3^2 == 0 mod 3 => a2 == a3 == 0 mod 3, which is (0,0,0), NOT in O_9!
    Therefore EVERY triple in O_{3^k} has a1, a2, a3 in {1, 2} mod 3, and (a1, a2, eps) parameterizes 100% of O_{3^k}!!
    """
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
                # Lift both roots a3 == 1, 2 (mod 3) of a3^2 - 3*a1*a2*a3 + a1^2 + a2^2 == 0 (mod 3^(k-1))
                for r3 in (1, 2):
                    a3 = r3
                    cur_mod = 3
                    # f'(a3) = 2*a3 - 3*a1*a2 == 2*r3 (mod 3), inverse mod 3 is 2*r3^-1 == 2 if r3==1 else 1?
                    # Check: 2*1 = 2 (inv mod 3 is 2); 2*2 = 4 == 1 (inv mod 3 is 1)!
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
    # Verify closure under L and R (confirming Hensel locus == exact orbit O_{3^k}!):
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
    # RPF1: GL(2,Z)/SL(2,Z) & Bare Register via Prime-Power Matrix + CRT Factorization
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
    reg_traces = {}
    crt_ok = True
    for N in prime_powers:
        for r_val in (1, -1):
            reg_traces[(N, r_val)] = independent_weil_prime_power(N, r_val)
            if not reg_traces[(N, r_val)]["ok"]:
                crt_ok = False

    # For composite N = N1 * N2 with gcd(N1, N2) = 1: verify BOTH CRT tensor product
    # Weil(N1*N2, r) ~= Weil(N1, r*N2) (x) Weil(N2, r*N1) AND direct Weil(N, r)!
    for N, N1, N2 in composites:
        for r_val in (1, -1):
            direct_d = independent_weil_prime_power(N, r_val)
            # Compute Weil(N1, r*N2) and Weil(N2, r*N1):
            d1 = independent_weil_prime_power(N1, (r_val * N2) % N1)
            d2 = independent_weil_prime_power(N2, (r_val * N1) % N2)
            for key in ("C", "Cinv", "LR", "LRinv", "RL", "LR_C", "LR_Cinv", "LRinv_C", "LRinv_Cinv", "RL_C", "RL_Cinv"):
                if mul_q_omega(d1[key], d2[key]) != direct_d[key]:
                    crt_ok = False
            reg_traces[(N, r_val)] = direct_d

    div3_set, cop3_set = set(), set()
    e1_reg_ok = crt_ok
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

    # RPF3: Independent Skew-Hermitian Cayley Transform Unitary Scrambling U = (I - A)(I + A)^-1 on 216-dim Bundle
    _, pL27, pR27, pP27, _, _ = hensel_enumerate_o_mod_3k(3)
    pLi27, pRi27 = inv_p(pL27), inv_p(pR27)
    pC27 = comp_p(pL27, pRi27)
    pLR27 = comp_p(pL27, pR27)
    pg27 = comp_p(pLi27, comp_p(pR27, pR27))

    ZZ = sp.ZZ
    # Skew-Hermitian Cayley blocks: build a permutation-coupled block-skew-Hermitian A on C^216!
    # Take 36 disjoint 6-state blocks mixing DIFFERENT base triples and DIFFERENT Weil(3,1) fiber states
    # via a non-factorizable bijection perm_mix on {0..215}, and on each 2-state pair apply exact Cayley unitary
    # U_2(z) = (I_2 - A_2)(I_2 + A_2)^-1 with A_2 = [[0, z], [-conj(z), 0]]:
    # Note (I_2 + A_2)^-1 = (1 / (1 + |z|^2)) * [[1, -z], [conj(z), 1]], so
    # U_2(z) = (1 / (1 + |z|^2)) * [[1 - |z|^2, -2*z], [2*conj(z), 1 - |z|^2]]!
    # Compose TWO non-commuting layers of 108 coupled 2x2 Cayley transforms with z_1 = 1 + 2*omega (|z_1|^2 = 3, denom 4 -> /2!)
    # and z_2 = 2 + omega (|z_2|^2 = 3, denom 4 -> /2!) across non-factorizable stride permutations!
    def build_cayley_layer_216(stride, offset, z_ab):
        # z = a + b*omega => |z|^2 = a^2 - a*b + b^2, conj(z) = (a - b) - b*omega
        za, zb = z_ab
        nsq = za * za - za * zb + zb * zb
        d_diag = 1 - nsq
        # Scale = 1 + nsq; check gcd!
        scale = 1 + nsq
        ra = [[ZZ(0)] * 216 for _ in range(216)]
        rb = [[ZZ(0)] * 216 for _ in range(216)]
        perm = [((offset + stride * t) % 216) for t in range(216)]
        for k_pair in range(108):
            u = perm[2 * k_pair]
            v = perm[2 * k_pair + 1]
            ra[u][u] = ZZ(d_diag)
            ra[v][v] = ZZ(d_diag)
            # -2 * z at (u, v):
            ra[u][v] = ZZ(-2 * za)
            rb[u][v] = ZZ(-2 * zb)
            # +2 * conj(z) at (v, u):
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

    def zpair_eq(X, Y):
        return (X[0] * ZZ(Y[2]) == Y[0] * ZZ(X[2])) and (X[1] * ZZ(Y[2]) == Y[1] * ZZ(X[2]))

    # Build Weil(3, 1) x O_27 directly from Gauss-monomial entries:
    # G_3 = 1 + 2*omega, Rw_{a,c} = ((1 + 2*omega)/3) * omega^{2*(a-c)^2}, C3_{a,c} = ((1 + 2*omega)/3) * omega^{-a*c - 2*c^2}
    wp = [(1, 0), (0, 1), (-1, -1)]
    r3_mat = [[mul_q_omega((1, 2), wp[(2 * (a - c) * (a - c)) % 3]) for c in range(3)] for a in range(3)]
    c3_mat = [[mul_q_omega((1, 2), wp[((-a * c - 2 * c * c) % 3)]) for c in range(3)] for a in range(3)]
    lr3_mat = [[mul_q_omega(wp[(2 * a * a) % 3], r3_mat[a][c]) for c in range(3)] for a in range(3)]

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
    T216 = kron_from_3x3(pLR27, lr3_mat, 3)
    C216 = kron_from_3x3(pC27, c3_mat, 3)
    R216 = kron_from_3x3(pR27, r3_mat, 3)
    L216 = kron_from_3x3(pL27, [[wp[(2 * a * a) % 3] if a == c else (0, 0) for c in range(3)] for a in range(3)], 1)
    Li216 = zpair_dag(L216)
    Ug216 = zpair_mul(Li216, zpair_mul(R216, R216))
    Ugi216 = zpair_dag(Ug216)

    # Anti-unitary J_P on C^216: J_P = (pP27 (x) Sw3) o K
    sw3_mat = [[mul_q_omega((-1, -2), wp[(a * c) % 3]) for c in range(3)] for a in range(3)]
    UP216 = kron_from_3x3(pP27, sw3_mat, 3)
    UPi216 = zpair_dag(UP216)

    def zpair_conj_only(X):
        Ax, Bx, sx = X
        al, bl = Ax.to_list(), Bx.to_list()
        Ac = DomainMatrix([[ZZ(int(al[i][j]) - int(bl[i][j])) for j in range(216)] for i in range(216)], (216, 216), ZZ)
        Bc = DomainMatrix([[ZZ(-int(bl[i][j])) for j in range(216)] for i in range(216)], (216, 216), ZZ)
        return Ac, Bc, sx

    jp216_ok = (
        zpair_eq(zpair_mul(UP216, zpair_conj_only(UP216)), I216)
        and zpair_eq(zpair_mul(zpair_mul(UP216, zpair_conj_only(L216)), UPi216), R216)
        and zpair_eq(zpair_mul(zpair_mul(UP216, zpair_conj_only(C216)), UPi216), zpair_mul(C216, C216))
    )
    ug216_ok = (
        zpair_eq(zpair_mul(Ug216, Ugi216), I216)
        and zpair_eq(zpair_mul(zpair_mul(Ug216, Ug216), zpair_mul(Ug216, Ug216)), I216)
        and zpair_eq(zpair_mul(zpair_mul(Ug216, T216), Ugi216), zpair_dag(T216))
    )

    U_c1 = build_cayley_layer_216(35, 7, (1, 2))    # gcd(35, 216) = 1
    U_c2 = build_cayley_layer_216(53, 19, (2, 1))   # gcd(53, 216) = 1
    U_cay = zpair_mul(U_c1, U_c2)
    U_cay_dag = zpair_dag(U_cay)
    cay_unitary_ok = zpair_eq(zpair_mul(U_cay, U_cay_dag), I216)

    T_cay = zpair_mul(zpair_mul(U_cay, T216), U_cay_dag)
    C_cay = zpair_mul(zpair_mul(U_cay, C216), U_cay_dag)
    C2_cay = zpair_mul(C_cay, C_cay)
    TK_cay = zpair_mul(T_cay, C_cay)
    TK2_cay = zpair_mul(T_cay, C2_cay)

    def tr_zpair(X):
        al, bl = X[0].to_list(), X[1].to_list()
        return (
            sp.Rational(sum(int(al[i][i]) for i in range(216)), X[2]),
            sp.Rational(sum(int(bl[i][i]) for i in range(216)), X[2]),
        )

    ok_cay, x_cay, s3y_cay, s3xy_cay = eval_xy_from_q_omega(
        216, tr_zpair(C_cay), tr_zpair(C2_cay), tr_zpair(T_cay), tr_zpair(TK_cay), tr_zpair(TK2_cay)
    )
    rpf3 = bool(jp216_ok and ug216_ok and cay_unitary_ok and ok_cay and (not zpair_eq(T_cay, T216)) and [int(x_cay), int(s3y_cay), int(s3xy_cay)] == [6, -3, -18])

    # RPF4: Independent Mod-243 Curved Holonomy Cancellation via Pure 9-th Power / Word-Kernel Closure
    tri243, pL5, pR5, _, _, _ = hensel_enumerate_o_mod_3k(5)
    n5 = len(tri243)
    pLi5, pRi5 = inv_p(pL5), inv_p(pR5)
    pC5 = comp_p(pL5, pRi5)
    pCi5 = inv_p(pC5)
    pLRC5 = comp_p(comp_p(pL5, pR5), pC5)

    # Note G_3 = G(O_27) has order 216 = 2^3 * 3^3 and exponent dividing 36 (in fact L^4, R^4 have order 3 in G_3 -> L^12, R^12 in A_243,
    # AND [L^4, R^4] = K_cusp^-3 = id in G_3 so K_cusp^3 in A_243, plus g^12 in A_243!).
    # Generate A_243 directly by closing normal conjugates of {L^12, R^12, (L R^-1 L)^4, (R^-1 L^-1 R L)^3} — check |A_243| == 243!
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
    # Verify every seed is == id mod 27!
    seeds_mod27_ok = all(
        all((tri243[s[i]][c] - tri243[i][c]) % 27 == 0 for i in range(n5) for c in range(3))
        for s in seeds_a
    )
    # Normal-close seeds_a under conjugation by {pL5, pR5, pLi5, pRi5} and group multiplication using 6-pt pivot!
    piv = (0, 81, 162, 243, 324, 405)
    a_dict = {piv: list(range(n5))}
    qa = [list(range(n5))]
    for s in seeds_a:
        pk = tuple(s[p] for p in piv)
        if pk not in a_dict:
            a_dict[pk] = s
            qa.append(s)
    qi = 0
    gens5 = [(pL5, pLi5), (pR5, pRi5), (pLi5, pL5), (pRi5, pR5)]
    while qi < len(qa):
        u = qa[qi]
        qi += 1
        # Conjugate u by generators
        for g, gi in gens5:
            pk = tuple(g[u[gi[p]]] for p in piv)
            if pk not in a_dict:
                conj_u = [g[u[gi[j]]] for j in range(n5)]
                a_dict[pk] = conj_u
                qa.append(conj_u)
        # Multiply u by current basis elements
        for v in list(qa[:20]):
            pk = tuple(u[v[p]] for p in piv)
            if pk not in a_dict:
                uv = [u[v[j]] for j in range(n5)]
                a_dict[pk] = uv
                qa.append(uv)
    # Full closure under multiplication:
    qi2 = 0
    base_elems = list(qa)
    while qi2 < len(qa):
        u = qa[qi2]
        qi2 += 1
        for v in base_elems:
            pk = tuple(u[v[p]] for p in piv)
            if pk not in a_dict:
                uv = [u[v[j]] for j in range(n5)]
                a_dict[pk] = uv
                qa.append(uv)
    ord_a243 = len(qa)

    # K_27 = [C, A_243]: since A_243 is abelian, compute [C, b] on a generating subset and close!
    k_dict = {piv: list(range(n5))}
    qk = [list(range(n5))]
    c_comms = []
    for u in qa[:25]:
        ui = inv_p(u)
        cm = [pC5[u[pCi5[ui[j]]]] for j in range(n5)]
        pk = tuple(cm[p] for p in piv)
        if pk not in k_dict:
            k_dict[pk] = cm
            qk.append(cm)
            c_comms.append(cm)
    qki = 0
    while qki < len(qk):
        u = qk[qki]
        qki += 1
        for cm in c_comms:
            pk = tuple(u[cm[p]] for p in piv)
            if pk not in k_dict:
                uv = [u[cm[j]] for j in range(n5)]
                k_dict[pk] = uv
                qk.append(uv)
    ord_k27 = len(qk)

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
    qC = [r_map[find(pC5[r])] for r in roots]
    qLRC = [r_map[find(pLRC5[r])] for r in roots]

    z3 = None
    for u in qa:
        qu = [r_map[find(u[r])] for r in roots]
        if qu != list(range(n_q)):
            z3 = qu
            break
    z3_2 = comp_p(z3, z3)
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
    tr_c_subs = [(deck_c[0] + deck_c[1] + deck_c[2]) // 3, [(deck_c[0] - deck_c[1]) // 3, (deck_c[2] - deck_c[1]) // 3], [(deck_c[0] - deck_c[2]) // 3, (deck_c[1] - deck_c[2]) // 3]]
    tr_lrc_subs = [(deck_lrc[0] + deck_lrc[1] + deck_lrc[2]) // 3, [(deck_lrc[0] - deck_lrc[1]) // 3, (deck_lrc[2] - deck_lrc[1]) // 3], [(deck_lrc[0] - deck_lrc[2]) // 3, (deck_lrc[1] - deck_lrc[2]) // 3]]
    rpf4 = bool(seeds_mod27_ok and ord_a243 == 243 and ord_k27 == 27 and n_q == 216 and tr_c_subs == [3, [0, 0], [0, 0]] and tr_lrc_subs == [3, [0, 0], [0, 0]])

    # RPF5: Cross-check against sealed c78_out.json AFTER all independent computations complete
    prod_json_path = pathlib.Path(__file__).with_name("c78_out.json")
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
    if [int(x_cay), int(s3y_cay), int(s3xy_cay)] != prod_data["e3_renaming_operators_and_scrambling"]["scrambled_216_X_sqrt3Y_sqrt3XY"]:
        discrepancies.append("e3_216_scrambling_mismatch")
    if tr_c_subs != prod_data["e4_mod243_curved_holonomy_cancellation"]["subbundle_traces_C_B0_B1_B2"]:
        discrepancies.append("e4_subbundle_C_mismatch")
    if tr_lrc_subs != prod_data["e4_mod243_curved_holonomy_cancellation"]["subbundle_traces_LRC_B0_B1_B2"]:
        discrepancies.append("e4_subbundle_LRC_mismatch")

    rpf5 = (len(discrepancies) == 0)
    rpf = {
        "RPF1_gl2_prime_radical_and_crt_weil_28_runs": rpf1,
        "RPF2_hensel_o3k_quadratic_9x_law_and_controls": rpf2,
        "RPF3_cayley_216_unitary_scrambling_and_JP_Ug": rpf3,
        "RPF4_normal_closure_mod243_holonomy_cancellation": rpf4,
        "RPF5_zero_discrepancies_against_c78_out_json": rpf5,
    }
    return {
        "card": "AGY-C78-COUNTERCHECK",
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
            "cayley_216_scrambled_X_sqrt3Y_sqrt3XY": [int(x_cay), int(s3y_cay), int(s3xy_cay)],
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
        f"bun_k3_to_k6={ind['bundle_sqrt3_XY_k3_to_k6_picked']} per_fix={ind['bundle_sqrt3_XY_k3_to_k6_per_fix']} "
        f"cayley216={ind['cayley_216_scrambled_X_sqrt3Y_sqrt3XY']} mod243_C={ind['mod243_subbundle_traces_C_LRC'][0]}"
    )
    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if not out["all_rpf_pass"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
