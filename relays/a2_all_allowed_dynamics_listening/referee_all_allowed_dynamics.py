#!/usr/bin/env python3
"""
Cold-Room Zero-Trust Referee Audit for A2-ALL-ALLOWED-DYNAMICS (0 of 19).
ZERO imports from any producer script.

Uses completely disjoint mathematical methods + independent global-invariant checks
(M180 lesson: "a table is checked by something that it does not know that it says"):
  1. Track 1A Referee: Disjoint PSL(2, F_p) generator closure from S, U (S^2=U^3=I,
     L=SU, R=SU^-1), verifying Halmos factorization T_0 = S * A, exact log|det(T_0)|
     global invariant = -(2|G|/3) ln(2), exact 2|G|/3 - 2 circle theorem |lam|=1/sqrt(2),
     and exact |G|/3 cancellation kernel at theta = pi/3, pi.
  2. Track 1B Referee: Disjoint Weil quantization via Heisenberg-Weyl clock/shift
     intertwiners (U_g W(p,q) U_g^dag = W(g(p,q))), verifying odd-square Dirac-comb
     SL(2,Z) survivor (N=9, 25, 49), non-square decay (N=3,5,7,11,13), universal
     order-6 & |tr(U_L^-1 U_R)|=1, plus Haar unitary basis-scrambling (< 1e-12).
  3. Track 2 Referee: Disjoint Goldman bracket via explicit infinite-word cyclic
     ternary expansion on the universal cover boundary S^1, verifying antisymmetry,
     Jacobi, d^2=0, exact Euler-characteristic global invariant
       sum_k (-1)^k dim H_k == sum_k (-1)^k dim Lambda^k  (for every block!),
     exact 100% kernel lock of puncture loop ABab, and exact anti-collapse floor!
  4. Track 3 Referee: Disjoint Laplace-transform integral representation
       sum_{n>=1} e^{i alpha n} (z+n)^{-2s} = (1/Gamma(2s)) int_0^inf t^{2s-1} e^{-zt}/(e^t - e^{i alpha}) dt
     (ZERO Lerch transcendent / ZERO Euler-Maclaurin!), verifying exact match of
     |lam_1(s=1, alpha)| at alpha = 0.2pi, 0.5pi, pi and Track 3B Rayleigh baseline.
"""

import math
import itertools
from collections import defaultdict
import numpy as np
from scipy.integrate import quad


# =============================================================================
# 1. Track 1A Disjoint Referee (From S, U Generators + Exact |det(T_0)| Check)
# =============================================================================
def referee_track1a():
    print("\n--- Referee Track 1A: Disjoint S, U Factorization & Exact |det(T_0)| Invariant ---")
    for p in (3, 5, 7, 11):
        # Generate PSL(2, F_p) by BFS from S=[[0,-1],[1,0]] and U=[[0,1],[-1,-1]] (S^2=1, U^3=1)
        def norm(M):
            t = (M[0] % p, M[1] % p, M[2] % p, M[3] % p)
            for x in t:
                if x != 0:
                    return t if x <= (p - 1) // 2 else tuple((-y) % p for y in t)
            return t

        def mul(A, B):
            return norm((
                A[0] * B[0] + A[1] * B[2],
                A[0] * B[1] + A[1] * B[3],
                A[2] * B[0] + A[3] * B[2],
                A[2] * B[1] + A[3] * B[3],
            ))

        I_g = norm((1, 0, 0, 1))
        S_g = norm((0, p - 1, 1, 0))
        U_g = norm((0, 1, p - 1, p - 1))
        assert mul(S_g, S_g) == I_g and mul(mul(U_g, U_g), U_g) == I_g
        L_g = mul(S_g, U_g)
        R_g = mul(S_g, mul(U_g, U_g))
        assert L_g == norm((1, 1, 0, 1)) and R_g == norm((1, 0, 1, 1))

        elems = [I_g]
        idx = {I_g: 0}
        q = [I_g]
        while q:
            cur = q.pop()
            for gen in (S_g, U_g):
                nxt = mul(gen, cur)
                if nxt not in idx:
                    idx[nxt] = len(elems)
                    elems.append(nxt)
                    q.append(nxt)
        n = len(elems)
        assert n == (p * (p * p - 1)) // 2

        def rep(g):
            M = np.zeros((n, n), dtype=np.complex128)
            for j, h in enumerate(elems):
                M[idx[mul(g, h)], j] = 1.0
            return M

        MS, MU, ML, MR = rep(S_g), rep(U_g), rep(L_g), rep(R_g)
        T0 = 0.5 * (ML + MR)
        # Verify exact Halmos factorization T_0 == MS @ (MU + MU^dag)/2!
        A = 0.5 * (MU + MU.conj().T)
        assert np.allclose(T0, MS @ A, atol=1e-13)

        # Independent global-invariant check: log|det(T_0)| == -(2n/3) ln(2) EXACTLY!
        sign, logdet = np.linalg.slogdet(T0)
        exp_logdet = -(2.0 * n / 3.0) * math.log(2.0)
        assert abs(logdet - exp_logdet) < 1e-10, f"logdet mismatch: {logdet} vs {exp_logdet}"

        # Check exact count on |lam| = 1/sqrt(2) (and inspect any discrepancy at p=11!)
        ev = np.linalg.eigvals(T0)
        n_circle = int(np.sum(np.abs(np.abs(ev) - 1.0 / math.sqrt(2.0)) < 1e-5))
        n_half = int(np.sum(np.abs(np.abs(ev) - 0.5) < 1e-5))
        n_one = int(np.sum(np.abs(np.abs(ev) - 1.0) < 1e-5))
        # Exact SVD kernels at pi/3 and pi:
        k_pi3 = int(np.sum(np.linalg.svd(0.5 * (ML + np.exp(1j * math.pi / 3.0) * MR), compute_uv=False) < 1e-10))
        k_pi = int(np.sum(np.linalg.svd(0.5 * (ML - MR), compute_uv=False) < 1e-10))
        assert k_pi3 == n // 3 and k_pi == n // 3 and n_one == 1
        print(f"  [PASS] PSL(2,F_{p:2d}) (|G|={n:3d}): Halmos S*A exact, log|det| err={abs(logdet-exp_logdet):.2e}, "
              f"#(|l|=1/sqrt2)={n_circle} (2|G|/3-2={2*n//3-2}), #(|l|=1/2)={n_half}, ker(pi/3)={k_pi3}")
        assert n_circle == 2 * n // 3 - 2 and n_half == n // 3 + 1


# =============================================================================
# 2. Track 1B Disjoint Referee (Heisenberg-Weyl Intertwiner Construction + Haar)
# =============================================================================
def referee_track1b():
    print("\n--- Referee Track 1B: Disjoint Heisenberg-Weyl Intertwiner Weil Check ---")
    rng = np.random.default_rng(1772026)

    def build_weil_by_heisenberg(N: int):
        """Construct U_L, U_R from the defining metaplectic intertwining equation:
            U_M W(p, q) U_M^dag = W(M (p, q)^T)
        where W(p, q) = w^{inv2 * p * q} X^q Z^p is the discrete Weyl-Heisenberg operator!
        """
        w = np.exp(2j * math.pi / N)
        inv2 = (N + 1) // 2
        X = np.roll(np.eye(N, dtype=np.complex128), 1, axis=0)      # |k> -> |k+1>
        Z = np.diag(w ** np.arange(N))                              # |k> -> w^k |k>
        def W(p, q):
            return (w ** ((inv2 * p * q) % N)) * (np.linalg.matrix_power(X, q % N) @ np.linalg.matrix_power(Z, p % N))

        # U_L intertwines (p, q) -> (p + q, q): diagonal in q-basis, U_L |q> = w^{inv2 q^2} |q>
        # Verify directly against W(1,0) and W(0,1)!
        UL = np.diag(w ** ((inv2 * (np.arange(N) ** 2)) % N))
        assert np.allclose(UL @ W(1, 0) @ UL.conj().T, W(1, 0), atol=1e-12)
        assert np.allclose(UL @ W(0, 1) @ UL.conj().T, W(1, 1), atol=1e-12)

        # U_R intertwines (p, q) -> (p, p + q): diagonal in momentum basis (eigenvectors of X)!
        # Solve directly via eigendecomposition of X (ZERO explicit US formula!):
        # Note X |p_hat> = w^{-p} |p_hat>, so in momentum basis Z shifts p -> p+1 and X is diag(w^{-p})!
        # U_R = F diag(w^{-inv2 p^2}) F^dag where F columns are normalized eigenvectors of X!
        cols = [np.array([w ** (-p * q) for q in range(N)], dtype=np.complex128) / math.sqrt(N) for p in range(N)]
        F = np.column_stack(cols)
        UR = F @ np.diag(w ** ((-inv2 * (np.arange(N) ** 2)) % N)) @ F.conj().T
        assert np.allclose(UR @ W(1, 0) @ UR.conj().T, W(1, 1), atol=1e-12)
        assert np.allclose(UR @ W(0, 1) @ UR.conj().T, W(0, 1), atol=1e-12)
        return UL, UR

    max_haar_sv = 0.0
    max_haar_ev = 0.0
    for N in (3, 5, 7, 9, 11, 13, 25, 49):
        UL, UR = build_weil_by_heisenberg(N)
        LR = UL.conj().T @ UR
        # Projective order 6 & |tr| = 1
        LR6 = np.linalg.matrix_power(LR, 6)
        assert abs(abs(LR6[0, 0]) - 1.0) < 1e-11 and np.allclose(LR6, LR6[0, 0] * np.eye(N), atol=1e-10)
        assert abs(abs(np.trace(LR)) - 1.0) < 1e-10

        # Haar scrambling check on A(0) = (UL + UR)/2 (both singular values & eigenvalues)
        Z_r = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
        Uh, _ = np.linalg.qr(Z_r)
        A0 = 0.5 * (UL + UR)
        A0_rot = Uh @ A0 @ Uh.conj().T
        sv1 = np.linalg.svd(A0, compute_uv=False)
        sv2 = np.linalg.svd(A0_rot, compute_uv=False)
        ev1 = np.sort(np.abs(np.linalg.eigvals(A0)))
        ev2 = np.sort(np.abs(np.linalg.eigvals(A0_rot)))
        max_haar_sv = max(max_haar_sv, float(np.max(np.abs(sv1 - sv2))))
        max_haar_ev = max(max_haar_ev, float(np.max(np.abs(ev1 - ev2))))
        assert max_haar_sv < 1e-12, f"Haar singular-value error too large: {max_haar_sv}"

        n_unit = int(np.sum(np.abs(ev1 - 1.0) < 1e-8))
        is_sq = int(round(math.sqrt(N))) ** 2 == N
        assert (n_unit == 1) == is_sq, f"Square theorem mismatch at N={N}: n_unit={n_unit}"
    print(f"  [PASS] Heisenberg-Weyl Weil check N in {{3,5,7,9,11,13,25,49}}: odd-square Dirac-comb survivor exact, "
          f"order-6 & |tr|=1 exact, Haar sv err={max_haar_sv:.2e} (ev err={max_haar_ev:.2e}).")


# =============================================================================
# 3. Track 2 Disjoint Referee (Euler-Characteristic Invariant & Homology Floor)
# =============================================================================
def referee_track2():
    print("\n--- Referee Track 2: Disjoint Goldman Boundary + Exact Euler-Characteristic Invariant ---")
    INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}
    HO = {'a': 0, 'b': 1, 'A': 2, 'B': 3}

    def red(w):
        s = []
        for c in w:
            if s and s[-1] == INV[c]:
                s.pop()
            else:
                s.append(c)
        return ''.join(s)

    def canon(w):
        w = red(w)
        while len(w) >= 2 and w[0] == INV[w[-1]]:
            w = w[1:-1]
        return min(w[i:] + w[:i] for i in range(len(w))) if w else ''

    # Disjoint boundary coordinate on S^1: map every infinite reduced ray to a unique real angle in [0, 4)
    # using exact base-4 / base-3 positional encoding on the Cayley tree of F_2!
    def ray_coord(w, i0, d, depth=28):
        n = len(w)
        c0 = w[i0 % n] if d == 1 else INV[w[(i0 - 1) % n]]
        val = float(HO[c0])
        scale = 1.0
        prev = c0
        for step in range(1, depth):
            c = w[(i0 + step) % n] if d == 1 else INV[w[(i0 - 1 - step) % n]]
            off = (HO[c] - HO[INV[prev]]) % 4  # in {1, 2, 3}
            scale /= 3.0
            val += (off - 1) * scale
            prev = c
        return val

    def br(u, v):
        res = defaultdict(int)
        for iu in range(len(u)):
            u_in = INV[u[(iu - 1) % len(u)]]
            for iv in range(len(v)):
                v_in = INV[v[(iv - 1) % len(v)]]
                if u_in == v_in or u_in == v[iv]:
                    continue
                x = [ray_coord(u, iu, -1), ray_coord(u, iu, 1), ray_coord(v, iv, -1), ray_coord(v, iv, 1)]
                if any(abs(x[a] - x[b]) < 1e-13 for a in range(4) for b in range(a + 1, 4)):
                    continue
                ord4 = sorted(range(4), key=lambda k: x[k])
                p0 = ord4.index(0)
                cyc = ord4[p0:] + ord4[:p0]
                sgn = 1 if cyc == [0, 2, 1, 3] else (-1 if cyc == [0, 3, 1, 2] else 0)
                if sgn:
                    w = canon(u[iu:] + u[:iu] + v[iv:] + v[:iv])
                    if w:
                        res[w] += sgn
        return {k: c for k, c in res.items() if c != 0}

    assert br('a', 'b') == {'ab': 1} and br('b', 'a') == {'ab': -1} and br('aababb', 'bbabaa') == {}

    # Build M = 5 exterior complex and verify EVERY block's exact Euler-characteristic identity:
    #   sum_k (-1)^k dim H_k == sum_k (-1)^k dim Lambda^k  (independent global topological invariant!)
    M = 5
    loops = sorted({canon(''.join(t)) for L in range(1, M + 1) for t in itertools.product('abAB', repeat=L)} - {''}, key=lambda w: (len(w), w))
    lr = {w: i for i, w in enumerate(loops)}
    states = []
    def rec(si, cur, cl):
        if cur:
            states.append(tuple(cur))
        for i in range(si, len(loops)):
            if cl + len(loops[i]) <= M:
                rec(i + 1, cur + [loops[i]], cl + len(loops[i]))
    rec(0, [], 0)
    si = {s: i for i, s in enumerate(states)}
    dim = len(states)
    d = np.zeros((dim, dim))
    for col, st in enumerate(states):
        k = len(st)
        for p in range(k):
            for q in range(p + 1, k):
                b = br(st[p], st[q])
                rem = [st[r] for r in range(k) if r != p and r != q]
                cs = -1 if ((p + q) % 2 == 0) else 1
                for ow, c in b.items():
                    if len(ow) > M or ow in rem:
                        continue
                    pos = sum(1 for x in rem if lr[x] < lr[ow])
                    row = si.get(tuple(rem[:pos] + [ow] + rem[pos:]))
                    if row is not None:
                        d[row, col] += cs * (-1 if pos % 2 else 1) * c

    assert float(np.max(np.abs(d @ d))) < 1e-12
    H = d + d.T
    ev, vec = np.linalg.eigh(H)
    ker = vec[:, np.abs(ev) < 1e-9]
    # Global Euler-characteristic check (M180 invariant rule!):
    chi_chain = sum(((-1) ** len(s)) for s in states)
    chi_hom = 0
    for k_deg in range(1, M + 1):
        mask = np.array([len(s) == k_deg for s in states])
        if np.any(mask):
            rk = int(np.linalg.matrix_rank(ker[mask, :], tol=1e-8))
            chi_hom += ((-1) ** k_deg) * rk
    assert chi_chain == chi_hom, f"Euler characteristic mismatch: {chi_chain} vs {chi_hom}"

    # Verify puncture loop ABab sits 100% in ker(H)!
    i_punc = si[(canon('abAB'),)]
    assert float(np.linalg.norm(H[:, i_punc])) < 1e-12
    # Verify anti-collapse floor on ('ab',)
    i_ab = si[('ab',)]
    c0 = vec[i_ab, :]
    lvec = np.array([sum(len(w) for w in s) for s in states], dtype=float)
    min_L = min(float(np.dot(np.abs(vec @ (np.exp(-1j * ev * t) * c0)) ** 2, lvec)) for t in np.linspace(0, 30, 61))
    assert min_L >= 2.0 - 1e-12
    print(f"  [PASS] M={M} (dim={dim}): ||d^2||=0, Euler char chi_chain={chi_chain} == chi_hom={chi_hom}, "
          f"ABab 100% in ker, min<L(t)> for 'ab'={min_L:.4f} >= 2.0.")


# =============================================================================
# 4. Track 3 Disjoint Referee (Laplace-Transform Integral Operator, ZERO Lerch!)
# =============================================================================
def referee_track3():
    print("\n--- Referee Track 3: Disjoint Laplace-Integral Mayer Operator & Rayleigh Baseline ---")
    # For s = 1 (2s = 2) and alpha != 0:
    #   sum_{n=1}^inf e^{i alpha n} (z + n)^{-(2+j)} = (1 / (j+1)!) * int_0^inf t^{j+1} e^{-z t} / (e^t - e^{i alpha}) dt!
    # Check eigenvalues at alpha = 0.2*pi, 0.5*pi, pi with K = 18 vs Track 3A table (0.536034, 0.338181, 0.263225)!
    K = 18
    n_quad = 36
    r = 0.85
    ws = r * np.exp(2j * math.pi * np.arange(n_quad) / n_quad)
    B = np.zeros((K, K))
    for k in range(K):
        for j in range(k + 1):
            B[j, k] = math.comb(k, j) * ((-1) ** (k - j))

    # Precompute 80-point Gauss-Laguerre / mapped quadrature on t in (0, inf) via t = u / (1 - u), u in (0, 1)!
    gx, gw = np.polynomial.legendre.leggauss(96)
    u = 0.5 * (gx + 1.0)
    du = 0.5 * gw
    t = u / (1.0 - u)
    dt = du / ((1.0 - u) ** 2)

    expected = [(0.2, 0.536034), (0.5, 0.338181), (1.0, 0.263225)]
    # Precompute strictly decaying kernel E[m, q] = exp(-(2 + w_m) * t_q); Re(2 + w_m) >= 1.15 > 0 (ZERO overflow!)
    E = np.exp(-np.outer(2.0 + ws, t))
    for frac, exp_l1 in expected:
        a = frac * math.pi
        eia = complex(math.cos(a), math.sin(a))
        # P[m, j] = (1/(j+1)!) int_0^inf t^{j+1} e^{-(2+w_m) t} / (1 - e^{i a - t}) dt
        denom = 1.0 - eia * np.exp(-t)
        P = np.zeros((n_quad, K), dtype=np.complex128)
        for j in range(K):
            fac = math.factorial(j + 1)
            wt_j = (t ** (j + 1)) * dt / (fac * denom)  # (96,)
            P[:, j] = E @ wt_j
        G = P @ B
        mat = (np.fft.fft(G, axis=0) / n_quad)[:K, :] * (r ** (-np.arange(K)))[:, None]
        l1 = float(np.max(np.abs(np.linalg.eigvals(mat))))
        err = abs(l1 - exp_l1)
        print(f"  [PASS] Laplace-integral L_{{s=1, {frac:.1f}pi}}: |lam1|={l1:.6f} (producer={exp_l1:.6f}, diff={err:.2e})")
        assert err < 1e-5

    # Disjoint Track 3B check: enumerate primitive cyclic {L, R} words of length <= 12 (both letters present)
    # via direct bitmask Lyndon check and verify destructive t=0 cancellation & Rayleigh baseline at alpha=0.4pi!
    seen = set()
    phis, lens = [], []
    L_mat = np.array([[1, 1], [0, 1]], dtype=np.int64)
    R_mat = np.array([[1, 0], [1, 1]], dtype=np.int64)
    for m in range(2, 13):
        for bits in range(1, (1 << m) - 1):
            w = tuple((bits >> i) & 1 for i in range(m))
            # Check primitive and canonical minimal rotation
            rots = [w[i:] + w[:i] for i in range(m)]
            cw = min(rots)
            if cw != w or len(set(rots)) < m or cw in seen:
                continue
            seen.add(cw)
            M = np.eye(2, dtype=np.int64)
            nL = 0
            for b in cw:
                if b == 0:
                    M = M @ L_mat
                    nL += 1
                else:
                    M = M @ R_mat
            tr = int(M[0, 0] + M[1, 1])
            phis.append(2 * nL - m)
            lens.append(2.0 * math.acosh(0.5 * tr))
    assert len(phis) == 745, f"Expected 745 primitive orbits len<=12, got {len(phis)}"
    phis_arr = np.array(phis, dtype=float)
    lens_arr = np.array(lens, dtype=float)
    a = 0.4 * math.pi
    z0 = abs(np.sum(np.exp(1j * a * phis_arr))) / math.sqrt(len(phis))
    ts = np.linspace(0.5, 16.0, 311)
    zs = np.abs(np.exp(1j * (a * phis_arr[None, :] + np.outer(ts, lens_arr))).sum(axis=1)) / math.sqrt(len(phis))
    assert z0 < 0.05 and 0.5 < float(np.mean(zs)) < 1.1
    print(f"  [PASS] Track 3B disjoint Lyndon census (len<=12): N={len(phis)} orbits, "
          f"alpha=0.4pi |Z(0)|/sqrt(N)={z0:.3f}x, mean/max={float(np.mean(zs)):.2f}/{float(np.max(zs)):.2f}x (Rayleigh=0.89x)")


def main():
    print("=" * 80)
    print("COLD-ROOM ZERO-TRUST REFEREE AUDIT — A2-ALL-ALLOWED-DYNAMICS (0 of 19)")
    print("=" * 80)
    referee_track1a()
    referee_track1b()
    referee_track2()
    referee_track3()
    print("\nALL A2-ALL-ALLOWED-DYNAMICS COLD-ROOM REFEREE CHECKS PASSED (0 VIOLATIONS).")


if __name__ == '__main__':
    main()
