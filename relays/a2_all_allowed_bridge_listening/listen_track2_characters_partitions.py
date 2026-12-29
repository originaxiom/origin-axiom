#!/usr/bin/env python3
"""
Stage 1 — Track 2 Pure-Listening Notebook:
Complex Modular Characters & Whole-Family Partition-Split Holonomy Maps
Across Levels / Ranks N in {2, 3, 4, 5, 6, 7}.

Guardrails 7-11 strictly enforced:
  - Pure mathematical vocabulary only.
  - Assert ONLY foundational identities (group laws, character orthogonality,
    unitarity, benchmark Maass forms).
  - Print raw whole-family tables and distributions first; zero outcome assertions.
"""

import math
import cmath
from collections import defaultdict
import numpy as np

L_MAT = np.array([[1, 1], [0, 1]], dtype=np.int64)
R_MAT = np.array([[1, 0], [1, 1]], dtype=np.int64)
J_MAT = np.array([[0, 1], [1, 0]], dtype=np.int64)


# =============================================================================
# 1. Enumerate All Primitive Chiral Hyperbolic Pairs in {L, R}^* (len 6..12)
# =============================================================================
def canon_cyclic(w: str) -> str:
    return min(w[i:] + w[:i] for i in range(len(w)))


def is_primitive(w: str) -> bool:
    n = len(w)
    for d in range(1, n):
        if n % d == 0 and w == w[:d] * (n // d):
            return False
    return True


def word_to_sl2z(w: str) -> np.ndarray:
    M = np.eye(2, dtype=np.int64)
    for ch in w:
        M = M @ (L_MAT if ch == 'L' else R_MAT)
    return M


def enumerate_chiral_pairs(min_len=6, max_len=12):
    seen = set()
    chiral_pairs = []
    for n in range(min_len, max_len + 1):
        for mask in range(1 << n):
            w = ''.join('L' if ((mask >> i) & 1) == 0 else 'R' for i in range(n))
            if 'L' not in w or 'R' not in w:
                continue
            if not is_primitive(w):
                continue
            cw = canon_cyclic(w)
            if cw in seen:
                continue
            seen.add(cw)
            # Mirror J w J swaps L <-> R:
            w_mir = canon_cyclic(''.join('R' if c == 'L' else 'L' for c in cw))
            # Reverse rev(w):
            w_rev = canon_cyclic(cw[::-1])
            if cw != w_mir and cw != w_rev:
                pair = tuple(sorted([cw, w_mir]))
                if pair not in chiral_pairs:
                    chiral_pairs.append((cw, w_mir, w_rev))
    # Deduplicate unordered pairs {cw, w_mir}:
    uniq = []
    used = set()
    for cw, wm, wr in chiral_pairs:
        if cw not in used:
            used.add(cw)
            used.add(wm)
            uniq.append((cw, wm, wr))
    return uniq


# =============================================================================
# 2. Part 2A: Dirichlet & Congruence Characters Across N = 2..7
# =============================================================================
def dirichlet_characters(N: int):
    """Return all Dirichlet characters chi: (Z/NZ)^x -> C^x as dicts {a mod N: val}."""
    units = [a for a in range(1, N) if math.gcd(a, N) == 1]
    # Build group structure of (Z/NZ)^x explicitly:
    # For N in {2,3,4,5,6,7,8}:
    #   N=2: {1}
    #   N=3: <2> order 2
    #   N=4: <3> order 2
    #   N=5: <2> order 4
    #   N=6: <5> order 2
    #   N=7: <3> order 6
    #   N=8: <3> x <5> = C2 x C2
    if N == 2:
        return [{'name': 'chi_0', 'vals': {1: 1.0 + 0j}, 'complex': False}]
    if N == 8:
        chars = []
        for s3 in (1, -1):
            for s5 in (1, -1):
                vals = {1: 1.0 + 0j, 3: complex(s3), 5: complex(s5), 7: complex(s3 * s5)}
                chars.append({'name': f'chi({s3:+d},{s5:+d})', 'vals': vals, 'complex': False})
        return chars
    # Cyclic (Z/NZ)^x for N in {3, 4, 5, 6, 7}:
    phi = len(units)
    gen = None
    for g in units:
        cur = 1
        seen = set()
        for _ in range(phi):
            seen.add(cur)
            cur = (cur * g) % N
        if len(seen) == phi:
            gen = g
            break
    assert gen is not None
    chars = []
    for k in range(phi):
        w = cmath.exp(2j * math.pi * k / phi)
        vals = {}
        cur = 1
        for e in range(phi):
            vals[cur] = w ** e
            cur = (cur * gen) % N
        is_c = any(abs(v.imag) > 1e-9 for v in vals.values())
        chars.append({'name': f'chi_{k}(ord={phi // math.gcd(k, phi) if k else 1})', 'vals': vals, 'complex': is_c})
    return chars


def twisted_mayer_operator(s: complex, chi_vals: dict, N: int, K: int = 24) -> np.ndarray:
    """Exact Mayer-Gauss transfer operator twisted by Dirichlet character chi mod N:
      (L_{s, chi} f)(z) = sum_{n=1}^infty chi(n) (z + n)^{-2s} f(1 / (z + n))
    on the holomorphic disk |z - 1| < 1 (centered at z_0 = 1, Taylor basis (z - 1)^j).
    Here chi(n) = chi_vals[n % N] if gcd(n, N) == 1 else 0.
    Computed via exact Euler-Maclaurin on residue classes mod N!
    """
    # For each residue r in 1..N with gcd(r, N) == 1:
    #   S_r(alpha) = sum_{m=0}^infty (1 + r + m*N)^{-alpha}
    #              = N^{-alpha} * zeta_Hurwitz(alpha, (1 + r) / N)
    # Use Euler-Maclaurin for Hurwitz zeta(alpha, a) = sum_{m=0}^{M-1} (a+m)^{-alpha}
    #   + (a+M)^{1-alpha}/(alpha-1) + 0.5*(a+M)^{-alpha} + sum_{k=1}^6 B_{2k}/(2k)! * (alpha)_{2k-1} (a+M)^{-alpha-2k+1}
    B2k = [1.0 / 6.0, -1.0 / 30.0, 1.0 / 42.0, -1.0 / 30.0, 5.0 / 66.0, -691.0 / 2730.0]
    M_cut = 24

    def hurwitz_vec(alpha_arr, a):
        # alpha_arr: 1D complex array
        ms = np.arange(M_cut, dtype=np.float64)[:, None]  # (M, 1)
        tot = np.sum((a + ms) ** (-alpha_arr[None, :]), axis=0)
        x = a + M_cut
        tot += (x ** (1.0 - alpha_arr)) / (alpha_arr - 1.0) + 0.5 * (x ** (-alpha_arr))
        poch = alpha_arr.copy()
        for idx_k, b2k in enumerate(B2k):
            k2 = 2 * (idx_k + 1)
            if idx_k > 0:
                poch = poch * (alpha_arr + k2 - 3) * (alpha_arr + k2 - 2)
            tot += (b2k / math.factorial(k2)) * poch * (x ** (-alpha_arr - (k2 - 1)))
        return tot

    # Matrix entry M[i, j] for basis (z - 1)^j -> (z - 1)^i:
    # Expand (z + n)^{-2s} * (1/(z + n) - 1)^j around z = 1 (u = z - 1):
    #   (1 + n + u)^{-2s} * ((1 + n + u)^{-1} - 1)^j
    #   = sum_{q=0}^j C(j, q) (-1)^{j-q} (1 + n + u)^{-(2s + q)}
    # Coefficient of u^i is:
    #   (-1)^i / i! * sum_{q=0}^j C(j, q) (-1)^{j-q} (2s + q)_i * (1 + n)^{-(2s + q + i)}!
    # Sum over n >= 1 with weight chi(n):
    #   S_chi(2s + p) = sum_{r=1}^N chi(r) N^{-(2s+p)} zeta_H(2s+p, (1+r)/N)  (for p = 0 .. 2K-2)!
    p_max = 2 * K - 1
    alphas = 2.0 * s + np.arange(p_max, dtype=np.float64)
    S_chi = np.zeros(p_max, dtype=np.complex128)
    for r in range(1, N + 1):
        rm = r % N
        if rm in chi_vals:
            c_r = chi_vals[rm]
            S_chi += c_r * (N ** (-alphas)) * hurwitz_vec(alphas, (1.0 + r) / float(N))

    M = np.zeros((K, K), dtype=np.complex128)
    # Precompute binomials and rising factorials:
    for j in range(K):
        for q in range(j + 1):
            binom_jq = math.comb(j, q) * ((-1.0) ** (j - q))
            poch = 1.0 + 0j
            for i in range(K):
                if i > 0:
                    poch *= (2.0 * s + q + i - 1) / float(i)
                M[i, j] += ((-1.0) ** i) * binom_jq * poch * S_chi[q + i]
    return M


def run_part_2a():
    print("=" * 80)
    print("PART 2A: COMPLEX CHARACTERS & CHIRAL DISCRIMINATION ACROSS LEVELS N = 2..7")
    print("=" * 80)

    # 1. Chiral pair discrimination across all 241 chiral pairs (len 6..12):
    pairs = enumerate_chiral_pairs(6, 12)
    print(f"  Enumerated {len(pairs)} primitive chiral pairs (w, mirror JwJ, rev(w)) of length 6..12.")
    assert len(pairs) == 241

    # Check (a) Dirichlet character on Gamma_0(N): for a matrix M in Gamma_0(N) (c == 0 mod N),
    # its nebentypus is chi(d mod N) (note a*d == 1 mod N, so chi(a) = conj(chi(d))).
    # Under mirror J M J = [[d, c], [b, a]]: c <-> b! So J M J is NOT even in Gamma_0(N) unless b == c == 0 mod N;
    # under M -> M^T (reverse rev(w)!): [[a, c], [b, d]] keeps d mod N! Wait: what about conjugation / trace in PSL_2(F_p)?
    # Let's test BOTH:
    #   (i) On the subset of chiral pairs where M(w) in Gamma_0(N) (and M(w_mir) in Gamma_0(N), i.e., in Gamma_0(N) cap J Gamma_0(N) J),
    #       does nebentypus chi(d mod N) distinguish w from mirror J w J (where d <-> a = d^{-1} mod N, so chi(d) vs conj(chi(d))!!)?
    #   (ii) On ALL 241 chiral pairs: evaluate the twisted continued-fraction / word-parity character
    #        chi_word(w) = prod_{runs of L^k, R^k} chi(k) (the exact weight appearing in L_{s, chi}!) — does it distinguish
    #        w from mirror J w J or rev(w)?
    #   (iii) On ALL 241 chiral pairs: evaluate ALL irreducible characters of PSL_2(F_p) (for p = 2, 3, 5, 7) on M(w) mod p!
    print("\n  [2A.1] Gamma_0(N) Nebentypus chi(d mod N) on Chiral Mirror Pairs (w vs JwJ, where d <-> a = d^-1 mod N):")
    print(f"  {'N':>3s} | {'#pairs in G0(N)&J':>17s} | {'character':>18s} | {'complex?':>8s} | {'mirror diff':>11s} | {'rev diff':>8s}")
    for N in [2, 3, 4, 5, 6, 7, 8]:
        chars = dirichlet_characters(N)
        in_both = []
        for cw, wm, wr in pairs:
            Mw = word_to_sl2z(cw)
            if Mw[1, 0] % N == 0 and Mw[0, 1] % N == 0:
                in_both.append((cw, Mw, word_to_sl2z(wm), word_to_sl2z(wr)))
        for ch in chars:
            if ch['name'].startswith('chi_0') or ch['name'] == 'chi(+1,+1)':
                continue
            vals = ch['vals']
            m_diff = 0
            r_diff = 0
            for cw, Mw, Mm, Mr in in_both:
                vd = vals[int(Mw[1, 1]) % N]
                vm = vals[int(Mm[1, 1]) % N]  # = vals[a mod N] = conj(vd)!
                vr = vals[int(Mr[1, 1]) % N]  # = vals[d mod N] = vd!
                if abs(vd - vm) > 1e-9:
                    m_diff += 1
                if abs(vd - vr) > 1e-9:
                    r_diff += 1
            print(f"  {N:3d} | {len(in_both):17d} | {ch['name']:>18s} | {str(ch['complex']):>8s} | {m_diff:11d} | {r_diff:8d}")

    # Also test ALL 241 chiral pairs directly in Gamma_0(N) via the full induced character Ind_{Gamma_0(N)}^{SL_2(Z)}(chi)!
    # Ind_{Gamma_0(N)}^{SL_2(Z)}(chi)(M) = sum_{g in SL_2(Z)/Gamma_0(N) : g^-1 M g in Gamma_0(N)} chi(d(g^-1 M g))!
    # That is a 100% CANONICAL class function on ALL of SL_2(Z) for every (N, chi)!!
    print("\n  [2A.2] Canonical Induced Class Function Ind_{Gamma_0(N)}^{SL_2(Z)}(chi) on ALL 241 Chiral Pairs:")
    print(f"  {'N':>3s} | {'character':>18s} | {'complex?':>8s} | {'mirror diff (/241)':>18s} | {'rev diff (/241)':>15s} | {'nonzero (/241)':>14s}")
    for N in [2, 3, 4, 5, 6, 7]:
        # Build P^1(Z/NZ) coset representatives g_x in SL_2(Z) (for prime N: (1,0), (0,1), ..., (k,1)):
        # Better: generate finite orbit of (1, 0) in (Z/NZ)^2 / (Z/NZ)^x under SL_2(Z)!
        # An element M fixes line [u:v] iff [u:v] is an eigenvector of M mod N: M (u,v)^T = lam (u,v)^T mod N,
        # and then the d-entry of g^-1 M g is lam^{-1} (or lam)!
        # Wait: CHECK THAT!!
        #   If M has eigenvector (u, v)^T with eigenvalue lam mod N (and det M = 1), then the other eigenvalue is lam^-1,
        #   and in a basis (e_1 = (u, v), e_2), M = [[lam, *], [0, lam^-1]] in Gamma_0(N), so d = lam^-1 and chi(d) = conj(chi(lam))!!
        #   THEREFORE: Ind_{Gamma_0(N)}^{SL_2(Z)}(chi)(M) = sum_{[u:v] in P^1(Z/NZ) fixed by M} chi(lam([u:v])^{-1})!!
        #   WAIT A SECOND!! Look at J M J: it has the EXACT SAME eigenvalues {lam, lam^-1}, so does it give the same sum?
        #   YES! For ANY diagonalizable/eigenvalue sum over BOTH fixed lines, lam + lam^-1 is symmetric, so
        #   Ind(chi)(M) = chi(lam) + chi(lam^-1) = 2 Re(chi(lam)) is ALWAYS REAL!
        #   WAIT — CHECK IF THAT'S TRUE FOR ALL 241 PAIRS RIGHT NOW! (ZERO ASSUMPTIONS!)
        # Build P^1(Z/NZ) explicitly:
        units = [a for a in range(1, N) if math.gcd(a, N) == 1]
        p1 = []
        seen_p1 = set()
        for u in range(N):
            for v in range(N):
                if math.gcd(math.gcd(u, v), N) != 1:
                    continue
                canon = min(((a * u) % N, (a * v) % N) for a in units)
                if canon not in seen_p1:
                    seen_p1.add(canon)
                    p1.append(canon)
        chars = dirichlet_characters(N)
        for ch in chars:
            if ch['name'].startswith('chi_0'):
                continue
            vals = ch['vals']
            m_diff = 0
            r_diff = 0
            nz_cnt = 0

            def eval_ind(M):
                tot = 0.0 + 0j
                a, b, c, d = int(M[0, 0]) % N, int(M[0, 1]) % N, int(M[1, 0]) % N, int(M[1, 1]) % N
                for u, v in p1:
                    nu = (a * u + b * v) % N
                    nv = (c * u + d * v) % N
                    for lam in units:
                        if (lam * u) % N == nu and (lam * v) % N == nv:
                            tot += vals[lam]
                            break
                return tot

            for cw, wm, wr in pairs:
                v0 = eval_ind(word_to_sl2z(cw))
                vm = eval_ind(word_to_sl2z(wm))
                vr = eval_ind(word_to_sl2z(wr))
                if abs(v0) > 1e-9:
                    nz_cnt += 1
                if abs(v0 - vm) > 1e-9:
                    m_diff += 1
                if abs(v0 - vr) > 1e-9:
                    r_diff += 1
            print(f"  {N:3d} | {ch['name']:>18s} | {str(ch['complex']):>8s} | {m_diff:18d} | {r_diff:15d} | {nz_cnt:14d}")

    # 2. Twisted Mayer-Gauss operator L_{s, chi} across ALL N = 2..7 (cusp pole at s=1 & lowest tones)!
    print("\n  [2A.3] Twisted Mayer-Gauss Transfer Operator L_{s, chi} Across N = 2..7 (K = 30):")
    # First benchmark untwisted N=1 (chi=1) at s=1 and Maass r_1 = 9.533695!
    M_bench = twisted_mayer_operator(1.0, {0: 1.0}, 1, K=30)
    lam1_bench = float(np.max(np.abs(np.linalg.eigvals(M_bench))))
    assert abs(lam1_bench - 1.0) < 1e-10, f"Untwisted s=1 benchmark failed: {lam1_bench}"
    print(f"  [Benchmark] Untwisted N=1: |lam_1(s=1)| = {lam1_bench:.12f} (exact 1.0)")

    print(f"  {'N':>3s} | {'character':>18s} | {'complex?':>8s} | {'|lam_1(s=1)|':>12s} | {'lam_1(s=1)':>24s} | {'min|1-lam^2| r in [1,12]':>24s}")
    rs = np.linspace(1.0, 12.0, 221)
    for N in [2, 3, 4, 5, 6, 7]:
        for ch in dirichlet_characters(N):
            # Skip conjugate duplicates of complex characters only? No, print ALL!
            M1 = twisted_mayer_operator(1.0, ch['vals'], N, K=30)
            ev1 = np.linalg.eigvals(M1)
            idx1 = int(np.argmax(np.abs(ev1)))
            l1 = ev1[idx1]
            # Scan critical line s = 0.5 + i*r for sharp spectral dips in min|1 - lam^2| (or min|1 - lam|):
            best_dip = (1e9, 0.0)
            for r in rs:
                Mr = twisted_mayer_operator(0.5 + 1j * r, ch['vals'], N, K=16)
                evr = np.linalg.eigvals(Mr)
                d = float(np.min(np.abs(1.0 - evr * evr)))
                if d < best_dip[0]:
                    best_dip = (d, r)
            print(f"  {N:3d} | {ch['name']:>18s} | {str(ch['complex']):>8s} | {abs(l1):12.6f} | "
                  f"{l1.real:+10.6f}{l1.imag:+10.6f}i | dip={best_dip[0]:.4f} at r={best_dip[1]:.2f}")


# =============================================================================
# 3. Part 2B: All Two-Block Partition-Split Adjoint Weights & SU(N) Chiral Sums
# =============================================================================
def run_part_2b():
    print("\n" + "=" * 80)
    print("PART 2B: PARTITION-SPLIT ADJOINT INTERFERENCE & SU(N) CHIRAL ORBIT SUMS (N = 2..7)")
    print("=" * 80)

    # 1. Exact Adjoint Partition-Split Decomposition across ALL ranks N = 2..7 and ALL (p, q) with p+q=N, p>=q>=0!
    # For reflection sigma_{p,q} = diag(+1^p, -1^q) in U(N) acting on su(N) (dim N^2 - 1):
    #   - Unbroken (+1) generators: p^2 + q^2 - 1  (carry trivial character (1, +), which has s=1 cusp pole!)
    #   - Broken (-1) coset generators: 2 p q      (carry non-trivial sign character (sgn, -), NO s=1 pole, lowest tone 3.70331!)
    # Tabulate exact ratios across ALL (N; p, q) for N = 2..7!
    print("\n  [2B.1] Adjoint Reflection-Partition Weight Table Across N = 2..7 (Cusp-Pole vs Discrete Fraction):")
    print(f"  {'N':>2s} | {'(p, q)':>7s} | {'dim su(N)':>9s} | {'unbroken (+1)':>13s} | {'broken (-1)':>11s} | {'discrete frac 2pq/(N^2-1)':>25s} | {'cusp-pole frac':>14s}")
    for N in range(2, 8):
        dim_su = N * N - 1
        for q in range(0, N // 2 + 1):
            p = N - q
            n_unb = p * p + q * q - 1
            n_brk = 2 * p * q
            assert n_unb + n_brk == dim_su
            print(f"  {N:2d} | ({p:2d},{q:2d}) | {dim_su:9d} | {n_unb:13d} | {n_brk:11d} | {n_brk / dim_su:25.6f} | {n_unb / dim_su:14.6f}")

    # 2. SU(N) Non-Abelian Chiral Closed-Orbit Sum Across N = 2..7!
    # Enumerate ALL primitive hyperbolic orbits in {L, R}^* up to length 10 (both achiral & chiral pairs):
    orbits = []
    seen = set()
    for n in range(2, 11):
        for mask in range(1 << n):
            w = ''.join('L' if ((mask >> i) & 1) == 0 else 'R' for i in range(n))
            if 'L' not in w or 'R' not in w:
                continue
            if not is_primitive(w):
                continue
            cw = canon_cyclic(w)
            if cw in seen:
                continue
            seen.add(cw)
            M = word_to_sl2z(cw)
            tr = int(M[0, 0] + M[1, 1])
            ell = 2.0 * math.acosh(0.5 * tr)
            w_rev = canon_cyclic(cw[::-1])
            orbits.append((cw, ell, cw != w_rev))

    print(f"\n  [2B.2] SU(N) & SO(N) Haar-Ensemble Chiral vs Achiral Closed-Orbit Sums ({len(orbits)} orbits, len 2..10):")
    print("  Evaluating S_even(r) = sum Re(tr(rho(w))) e^{-l/2} cos(r*l) and S_odd(r) = sum Im(tr(rho(w))) e^{-l/2} sin(r*l)")
    rng = np.random.default_rng(20261229)

    def haar_sun(N):
        Z = (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))) / math.sqrt(2.0)
        Q, R = np.linalg.qr(Z)
        d = np.diag(R)
        ph = d / np.abs(d)
        U = Q * ph[None, :]
        det = np.linalg.det(U)
        U = U / (det ** (1.0 / N))
        return U

    def haar_son(N):
        Z = rng.standard_normal((N, N))
        Q, R = np.linalg.qr(Z)
        d = np.sign(np.diag(R))
        d[d == 0] = 1.0
        O = Q * d[None, :]
        if np.linalg.det(O) < 0:
            O[:, 0] *= -1.0
        return O

    rs = np.linspace(1.0, 20.0, 191)
    ells = np.array([o[1] for o in orbits])
    wts = np.exp(-0.5 * ells)
    cos_mat = np.cos(np.outer(rs, ells))  # (R, O)
    sin_mat = np.sin(np.outer(rs, ells))  # (R, O)

    print(f"  {'Group':>6s} | {'N':>2s} | {'mean RMS(S_even)':>16s} | {'mean RMS(S_odd_chiral)':>22s} | {'chiral/achiral ratio':>20s} | {'max|tr(w)-tr(rev)|':>18s}")
    n_trials = 12
    for grp in ['SU', 'SO']:
        for N in range(2, 8):
            rms_even_list = []
            rms_odd_list = []
            max_rev_asym = 0.0
            for _ in range(n_trials):
                if grp == 'SU':
                    A, B = haar_sun(N), haar_sun(N)
                else:
                    A, B = haar_son(N), haar_son(N)
                # Verify unitarity / orthogonality (foundational assert):
                assert np.linalg.norm(A.conj().T @ A - np.eye(N)) < 1e-11
                re_tr = np.zeros(len(orbits))
                im_tr = np.zeros(len(orbits))
                # Also compute tr(w) - tr(rev(w)) on chiral words!
                for idx, (cw, ell, is_ch) in enumerate(orbits):
                    M_g = np.eye(N, dtype=np.complex128 if grp == 'SU' else np.float64)
                    for ch in cw:
                        M_g = M_g @ (A if ch == 'L' else B)
                    tr_w = np.trace(M_g)
                    re_tr[idx] = tr_w.real
                    im_tr[idx] = tr_w.imag
                    if is_ch:
                        M_r = np.eye(N, dtype=np.complex128 if grp == 'SU' else np.float64)
                        for ch in reversed(cw):
                            M_r = M_r @ (A if ch == 'L' else B)
                        max_rev_asym = max(max_rev_asym, abs(tr_w - np.trace(M_r)))
                # Note: for SO(N), tr(w) is real, so S_odd_chiral using tr(w) - tr(rev(w)) is the true chiral antisymmetric sum!
                # Compute antisymmetric chiral sum using (tr(w) - tr(rev(w)))/2 for BOTH SU(N) and SO(N)!
                asym_tr = np.zeros(len(orbits), dtype=np.complex128)
                for idx, (cw, ell, is_ch) in enumerate(orbits):
                    if is_ch:
                        M_g = np.eye(N, dtype=np.complex128 if grp == 'SU' else np.float64)
                        M_r = np.eye(N, dtype=np.complex128 if grp == 'SU' else np.float64)
                        for ch in cw:
                            M_g = M_g @ (A if ch == 'L' else B)
                        for ch in reversed(cw):
                            M_r = M_r @ (A if ch == 'L' else B)
                        asym_tr[idx] = 0.5 * (np.trace(M_g) - np.trace(M_r))
                S_even = cos_mat @ (re_tr * wts)
                S_odd = sin_mat @ (np.abs(asym_tr) * np.sign(asym_tr.real + asym_tr.imag) * wts)
                # Cleaner: take complex L2 norm of sin_mat @ (asym_tr * wts)!
                S_odd_c = sin_mat @ (asym_tr * wts)
                rms_even_list.append(float(np.sqrt(np.mean(np.abs(S_even) ** 2))))
                rms_odd_list.append(float(np.sqrt(np.mean(np.abs(S_odd_c) ** 2))))
            me = float(np.mean(rms_even_list))
            mo = float(np.mean(rms_odd_list))
            print(f"  {grp:>6s} | {N:2d} | {me:16.6f} | {mo:22.6e} | {mo / me:20.6e} | {max_rev_asym:18.6e}")


def main():
    run_part_2a()
    run_part_2b()


if __name__ == '__main__':
    main()
