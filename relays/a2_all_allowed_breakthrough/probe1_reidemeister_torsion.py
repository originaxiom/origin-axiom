#!/usr/bin/env python3
"""
Round 2 — Probe 1 Pure-Listening Notebook:
Exact 3D Reidemeister / Fox Twisted Torsion Over the Crowd of Closed Mapping Tori
Across All Ranks N in {2, 3, 4, 5, 6, 7} and All Reflection Partitions (p, q).

Guardrails 7-11 strictly enforced:
  - Pure mathematical vocabulary only.
  - Assert ONLY foundational identities (Fox chain rule, gauge invariance,
    dimension sums).
  - Print raw whole-family tables first; zero outcome assertions.
"""

import math
from collections import defaultdict
import numpy as np


# =============================================================================
# 1. Part 1A: Exact Fox-Calculus Z_2-Twisted Fiber Torsion Across PGL_2(Z)
# =============================================================================
# Automorphisms on F_2 = <a, b>:
#   L: (a, b) -> (a b, b)     => M_L = [[1, 1], [0, 1]] (det = +1)
#   R: (a, b) -> (a, a b)     => M_R = [[1, 0], [1, 1]] (det = +1)
#   F: (a, b) -> (b, a b)     => M_F = [[0, 1], [1, 1]] (det = -1)
#   A_k = J L^k: (a, b) -> (b, a b^k) => M_{A_k} = [[0, 1], [1, k]] (det = -1)
#
# Exact Fox Jacobian J_phi(s_a, s_b) for phi: (a, b) -> (w_a, w_b) evaluated at abelian
# character sigma(a) = s_a, sigma(b) = s_b in {+1, -1}:
#   J_{A_k}(s_a, s_b):
#     w_a = b     => dw_a/da = 0,  dw_a/db = 1
#     w_b = a b^k => dw_b/da = 1,  dw_b/db = s_a * (1 + s_b + s_b^2 + ... + s_b^{k-1})
#   WAIT: check chain rule for composition (phi_1 o phi_2)(a, b) = phi_1(phi_2(a, b))!
#     At a character sigma: if sigma' = sigma o phi_1, then
#       J_{phi_1 o phi_2}(sigma) = J_{phi_2}(sigma') @ J_{phi_1}(sigma)!!
#   VERIFY THAT DIRECTLY on A_1 o A_1 = (b, ab) o (b, ab) = (ab, b a b)!
def fox_Ak_matrix(k: int, sa: int, sb: int) -> np.ndarray:
    """Exact 2x2 Fox Jacobian of A_k: (a, b) -> (b, a b^k) evaluated at (sa, sb) in {+1, -1}^2."""
    geom = k if sb == 1 else (1 if (k % 2 == 1) else 0)
    return np.array([[0, 1], [1, sa * geom]], dtype=np.int64)


def fox_seq_eigenvalue(seq, sa0: int, sb0: int):
    """Compose A_{k_1} o A_{k_2} o ... o A_{k_m} on a fixed Z_2 character (sa0, sb0)
    and return the exact eigenvalue mu_sigma on 1D H^1(F_2; C_sigma) = Z^1 / B^1!
    """
    # Track character transformation under phi(a, b) = (b, a b^k):
    #   (sa', sb') = (sb, sa * sb^k)
    # Wait: let's track left-to-right composition phi = A_{k_1} o ... o A_{k_m}, meaning
    # M = M_{A_{k_1}} ... M_{A_{k_m}} acts on column vectors (exponent of a, exponent of b),
    # and on row character exponents (e_a, e_b) mod 2 by RIGHT multiplication (e_a, e_b) M!
    # Check: if row (e_a, e_b) is fixed by M (i.e. (e_a, e_b) M = (e_a, e_b) mod 2), then
    # applying A_{k_1} first sends (sa, sb) -> (sb, sa * sb^{k_1})!
    sa, sb = sa0, sb0
    J = np.eye(2, dtype=np.int64)
    for k in seq:
        # J_{phi_new} = J_{A_k}(sa, sb) @ J ? Wait: check chain rule!
        # Let u_a = u(a), u_b = u(b) be a cocycle for (sa, sb).
        # Under A_k: u'(a) = u(b), u'(b) = u(a) + sa * (1 + sb + ... + sb^{k-1}) * u(b)
        # => (u'(a), u'(b))^T = fox_Ak(k, sa, sb) @ (u(a), u(b))^T!
        # And the new cocycle u' is a cocycle for the PULLED-BACK character:
        #   sa' = sigma(A_k(a)) = sb,   sb' = sigma(A_k(b)) = sa * (sb ** k)!
        # Next apply A_{k_2} to u': u'' = fox_Ak(k_2, sa', sb') @ u'!
        Jk = fox_Ak_matrix(k, sa, sb)
        J = Jk @ J
        sa, sb = sb, sa * (sb if (k % 2 == 1) else 1)
    assert sa == sa0 and sb == sb0, f"Character not fixed by {seq}: ({sa0},{sb0}) -> ({sa},{sb})"
    # Verify B^1 = span((sa0 - 1, sb0 - 1)) is an eigenvector with eigenvalue +1!
    bvec = np.array([sa0 - 1, sb0 - 1], dtype=np.int64)
    assert np.array_equal(J @ bvec, bvec), f"Coboundary not fixed: J@b={J@bvec} vs b={bvec}"
    # The quotient eigenvalue on 1D H^1(F_2; C_sigma) is therefore exact det(J) = tr(J) - 1!
    detJ = int(round(np.linalg.det(J)))
    trJ = int(J[0, 0] + J[1, 1])
    assert detJ == trJ - 1, f"Eigenvalue sanity failed: det={detJ}, tr={trJ}"
    return detJ


def enumerate_pgl2z_orbits(T_max: int = 500):
    seen = set()
    orbits = []

    def dfs(seq, M):
        m = len(seq)
        tr = int(M[0, 0] + M[1, 1])
        if m >= 1 and tr <= T_max:
            det = 1 if (m % 2 == 0) else -1
            if (det == 1 and tr >= 3) or (det == -1 and tr >= 1):
                cseq = min(seq[i:] + seq[:i] for i in range(m))
                if cseq not in seen:
                    if not any(m % d == 0 and cseq == cseq[:d] * (m // d) for d in range(1, m)):
                        seen.add(cseq)
                        ell = 2.0 * math.acosh(0.5 * tr) if det == 1 else 2.0 * math.asinh(0.5 * tr)
                        orbits.append((cseq, M.copy(), det, tr, ell))
        if m == 0:
            for k in range(1, T_max + 1):
                dfs((k,), np.array([[0, 1], [1, k]], dtype=np.int64))
        else:
            base = int(M[0, 1] + M[1, 0])
            m11 = int(M[1, 1])
            if base + m11 <= T_max:
                for k in range(1, (T_max - base) // m11 + 1):
                    M_next = np.array([
                        [M[0, 1], M[0, 0] + k * M[0, 1]],
                        [M[1, 1], M[1, 0] + k * M[1, 1]],
                    ], dtype=np.int64)
                    dfs(seq + (k,), M_next)

    dfs((), np.eye(2, dtype=np.int64))
    return orbits


def run_part_1a():
    print("=" * 88)
    print("PROBE 1A: EXACT Z_2-TWISTED REIDEMEISTER TORSION & CROWD CONVERGENCE MAP (N = 2..7)")
    print("=" * 88)
    T_max = 400
    orbits = enumerate_pgl2z_orbits(T_max=T_max)
    print(f"  Enumerated {len(orbits)} primitive PGL_2(Z) mapping tori up to trace {T_max}.")

    # Check exact mu_sigma(gamma) across ALL fixed non-trivial Z_2 characters of ALL orbits!
    mu_hist = defaultdict(int)
    t_sig_hist = defaultdict(int)
    for seq, M, det, tr, ell in orbits:
        # Check which of the 3 non-trivial Z_2 characters (sa, sb) in {(-1,1), (1,-1), (-1,-1)} are fixed:
        # Character exponent row (ea, eb) in {(1,0), (0,1), (1,1)} is fixed iff (ea, eb) M == (ea, eb) mod 2!
        # Wait: check action of A_k on (ea, eb): (ea, eb) -> (eb, ea + k eb) = (ea, eb) @ [[0, 1], [1, k]]! EXACT!
        for ea, eb in ((1, 0), (0, 1), (1, 1)):
            nea = (ea * int(M[0, 0]) + eb * int(M[1, 0])) % 2
            neb = (ea * int(M[0, 1]) + eb * int(M[1, 1])) % 2
            if (nea, neb) == (ea, eb):
                sa = -1 if ea else 1
                sb = -1 if eb else 1
                mu = fox_seq_eigenvalue(seq, sa, sb)
                mu_hist[(det, mu)] += 1
                t_sig_hist[(det, abs(1 - mu))] += 1

    print(f"  EXACT Fox-calculus 1D H^1(F_2; C_sigma) eigenvalue distribution (det, mu_sigma):")
    print(f"    {dict(sorted(mu_hist.items()))}")
    print(f"  EXACT acyclic Z_2-twisted Reidemeister torsion T_sigma = |1 - mu_sigma| distribution:")
    print(f"    {dict(sorted(t_sig_hist.items()))}")

    # Now tabulate the exact (N; p, q) bosonic (adjoint su(N)) vs fermionic (exterior Lambda^even(C^N))
    # channel counts AND exact crowd convergence abscissa for Z_tors(M_gamma; N, p, q)!
    # Recall:
    #   - On adjoint su(N) under reflection sigma_{p,q} = diag(+1^p, -1^q):
    #       n_+^{adj} = p^2 + q^2 - 1,   n_-^{adj} = 2 p q   (total N^2 - 1)
    #   - On exterior even algebra Lambda^{even}(C^N) (total dim 2^{N-1}):
    #       A k-subset with r indices in the q-block has sigma-eigenvalue (-1)^r!
    #       n_+^{Lam} = sum_{k even, r even} C(p, k-r) C(q, r)
    #       n_-^{Lam} = sum_{k even, r odd}  C(p, k-r) C(q, r)
    #   - In 3D Ray-Singer / Reidemeister 1-loop torsion:
    #       each untwisted bosonic/vector channel contributes T_1^{-1/2} (or T_1^{+1/2} for 1-form vs 0-form;
    #       specifically in 3D abelian Chern-Simons / BF, Z_1loop = T_1^{+-1/2} per generator; for a Dirac/fermion
    #       channel it contributes the opposite power!).
    #     Here we tabulate the RAW channel-count difference Delta_+ = n_+^{Lam} - n_+^{adj} and
    #     Delta_- = n_-^{Lam} - n_-^{adj} (and total Delta_tot = 2^{N-1} - (N^2 - 1), plus 3-copy 3*2^{N-1} - (N^2 - 1))
    #     so ZERO sign convention is assumed!
    print("\n  [Exact (N; p, q) Untwisted (+) vs Twisted (-) Channel Counts: Adjoint su(N) vs Exterior Lambda^{even}(C^N)]:")
    print(f"  {'N':>2s} | {'(p,q)':>5s} | {'adj(+,-)':>11s} | {'Lam_ev(+,-)':>11s} | {'1x(Lam-adj) +,-':>15s} | {'tot 1x':>7s} | {'tot 3x':>7s} | {'adj+/tot':>8s} | {'Lam+/tot':>8s}")
    for N in range(2, 9):
        for q in range(0, N // 2 + 1):
            p = N - q
            adj_p = p * p + q * q - 1
            adj_m = 2 * p * q
            lam_p, lam_m = 0, 0
            for k in range(0, N + 1, 2):
                for r in range(0, min(k, q) + 1):
                    ways = math.comb(p, k - r) * math.comb(q, r)
                    if r % 2 == 0:
                        lam_p += ways
                    else:
                        lam_m += ways
            assert lam_p + lam_m == (1 << (N - 1))
            assert adj_p + adj_m == N * N - 1
            dp1 = lam_p - adj_p
            dm1 = lam_m - adj_m
            tot1 = (1 << (N - 1)) - (N * N - 1)
            tot3 = 3 * (1 << (N - 1)) - (N * N - 1)
            print(f"  {N:2d} | ({p},{q}) | ({adj_p:3d},{adj_m:3d})   | ({lam_p:3d},{lam_m:3d})   | "
                  f"({dp1:+4d},{dm1:+4d})     | {tot1:+7d} | {tot3:+7d} | {adj_p/(N*N-1):8.4f} | {lam_p/(1<<(N-1)):8.4f}")


# =============================================================================
# 2. Part 1B: Exact Non-Abelian SU(N) Twisted Fox Determinant Across N = 2..7
# =============================================================================
def is_primitive(w: str) -> bool:
    n = len(w)
    return not any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n))


def canon_cyclic(w: str) -> str:
    return min(w[i:] + w[:i] for i in range(len(w)))


def fox_jacobian_sun(word: str, A: np.ndarray, B: np.ndarray) -> np.ndarray:
    """Exact 2N x 2N Fox-calculus Jacobian J_w(A, B) of the automorphism w in {L, R}^*
    acting on Z^1(F_2; C^N) = C^N (+) C^N!
      - L: (a, b) -> (ab, b)  => u'(a) = u(a) + A u(b),  u'(b) = u(b)
      - R: (a, b) -> (a, ab)  => u'(a) = u(a),           u'(b) = u(a) + A u(b)
    Chain rule: under composition w = w_1 w_2 (apply w_1 then w_2):
      cur matrices (A_cur, B_cur) update via L: (A_cur B_cur, B_cur), R: (A_cur, A_cur B_cur),
      and J_new = J_{ch}(A_cur, B_cur) @ J!
    """
    N = A.shape[0]
    I = np.eye(N, dtype=np.complex128)
    Z = np.zeros((N, N), dtype=np.complex128)
    J = np.eye(2 * N, dtype=np.complex128)
    Ac, Bc = A.copy(), B.copy()
    for ch in word:
        if ch == 'L':
            Jstep = np.block([[I, Ac], [Z, I]])
            Ac, Bc = Ac @ Bc, Bc
        else:
            Jstep = np.block([[I, Z], [I, Ac]])
            Ac, Bc = Ac, Ac @ Bc
        J = Jstep @ J
    return J


def run_part_1b():
    print("\n" + "=" * 88)
    print("PROBE 1B: EXACT NON-ABELIAN SU(N) & SO(N) FOX TWISTED TORSION MAP (N = 2..7)")
    print("=" * 88)
    L2 = np.array([[1, 1], [0, 1]], dtype=np.int64)
    R2 = np.array([[1, 0], [1, 1]], dtype=np.int64)

    orbits = []
    seen = set()
    for n in range(2, 9):
        for mask in range(1 << n):
            w = ''.join('L' if ((mask >> i) & 1) == 0 else 'R' for i in range(n))
            if 'L' not in w or 'R' not in w or not is_primitive(w):
                continue
            cw = canon_cyclic(w)
            if cw in seen:
                continue
            seen.add(cw)
            M = np.eye(2, dtype=np.int64)
            for ch in cw:
                M = M @ (L2 if ch == 'L' else R2)
            ell = 2.0 * math.acosh(0.5 * int(M[0, 0] + M[1, 1]))
            wr = canon_cyclic(cw[::-1])
            orbits.append((cw, ell, cw != wr))

    print(f"  Enumerated {len(orbits)} primitive orientable hyperbolic words (len 2..8, chiral={sum(o[2] for o in orbits)}).")
    rng = np.random.default_rng(202612291)

    def haar_sun(N):
        Z = (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))) / math.sqrt(2.0)
        Q, R = np.linalg.qr(Z)
        U = Q * (np.diag(R) / np.abs(np.diag(R)))[None, :]
        return U / (np.linalg.det(U) ** (1.0 / N))

    def haar_son(N):
        Q, R = np.linalg.qr(rng.standard_normal((N, N)))
        d = np.sign(np.diag(R))
        d[d == 0] = 1.0
        O = Q * d[None, :]
        if np.linalg.det(O) < 0:
            O[:, 0] *= -1.0
        return O

    # Check Guardrail 3 gauge invariance of det(I - J_w(A, B)) under U (A, B) U^dag!
    A3, B3, U3 = haar_sun(3), haar_sun(3), haar_sun(3)
    d1 = np.linalg.det(np.eye(6) - fox_jacobian_sun("LLRLRR", A3, B3))
    d2 = np.linalg.det(np.eye(6) - fox_jacobian_sun("LLRLRR", U3 @ A3 @ U3.conj().T, U3 @ B3 @ U3.conj().T))
    assert abs(d1 - d2) / abs(d1) < 1e-12, f"Gauge invariance failed: {d1} vs {d2}"
    print(f"  Guardrail 3 Haar gauge-invariance of det(I - J_w(rho)) verified: rel err = {abs(d1-d2)/abs(d1):.2e}")

    print(f"\n  {'Grp':>4s} | {'N':>2s} | {'mean ln|Delta|/ell':>18s} | {'mean ln|Delta|/(N*ell)':>22s} | {'max |Delta(w)-Delta(rev)|':>25s} | {'sum |Delta|^{-1/N} e^{-l/2}':>27s}")
    for grp in ('SU', 'SO'):
        for N in range(2, 8):
            slopes = []
            max_ch_diff = 0.0
            crowd_sums = []
            for _ in range(8):
                A, B = (haar_sun(N), haar_sun(N)) if grp == 'SU' else (haar_son(N), haar_son(N))
                I2N = np.eye(2 * N, dtype=np.complex128)
                csum = 0.0
                for cw, ell, is_ch in orbits:
                    Dw = np.linalg.det(I2N - fox_jacobian_sun(cw, A, B))
                    aDw = abs(Dw)
                    if aDw > 1e-12:
                        slopes.append(math.log(aDw) / ell)
                        csum += (aDw ** (-1.0 / N)) * math.exp(-0.5 * ell)
                    if is_ch:
                        Dr = np.linalg.det(I2N - fox_jacobian_sun(canon_cyclic(cw[::-1]), A, B))
                        max_ch_diff = max(max_ch_diff, abs(aDw - abs(Dr)))
                crowd_sums.append(csum)
            ms = float(np.mean(slopes))
            print(f"  {grp:>4s} | {N:2d} | {ms:18.6f} | {ms / N:22.6f} | {max_ch_diff:25.6e} | {np.mean(crowd_sums):27.6f}")


def main():
    run_part_1a()
    run_part_1b()


if __name__ == '__main__':
    main()
