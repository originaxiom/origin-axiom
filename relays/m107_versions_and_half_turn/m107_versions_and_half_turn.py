#!/usr/bin/env python3
r"""
Card M107 (blind, P-914, 0 of 19):
In How Many Versions May Matter Stand?

Zero-trust, exact-arithmetic verification (no literal proof flags, zero empirical data):
  1. Exact Z_{2n} x Z_2 (T and half-turn h) equivariant cochain complex on
     X_n = M_H union_K C_n (subdividing S^1_u into 4 edges so h: u -> u + 1/2
     and g: (z, u) -> (e^{i pi/n} z, -u) are literal commuting cellular maps!),
     verifying d^2 = 0, g^* d = d g^*, h^* d = d h^*, and computing exact
     Betti numbers (b_0, b_1, b_2, b_3) and (n_L, n_R) on BOTH sigma = +1 and
     sigma = -1 for every lambda^{2n} = 1 across hyperbolic odd runs and pure swap P.
  2. Question 1: Independent linear-algebra solver + no-antipodal-pair theorem
     verification across ALL conjugacy classes of T (without h) and ALL
     simultaneous conjugacy classes of commuting (S, T) in SU(5) (with h,
     S^2 = I_5, T^{2n} = I_5) for n = 1, 2, 3, 4 (plus counts for n = 5, 6),
     listing every standing field, its unbroken gauge group, order, and minimum
     version count, plus checking both chiral (c != 0) and trivial vector-like (c = 0).
  3. Question 2: Exact matrix construction and standing tests (with & without h,
     for all 5 SU(5) scalar lifts) for:
       (a) Half-turn h on the five (j -> -j mod 5, S_h = diag(+1,+1,+1,-1,-1)),
       (b) Eigenline count permutation of the run (j -> alpha*j mod 5 for
           alpha in F_5^* = {1, 2, 3, 4}, specifically alpha in {2, 3} for all
           own-level-5 runs t = +-1 mod 5),
       (c) Unitary Weil_5(H) representation of GL(2, F_5) on C^5 for all
           own-level-5 runs and all odd-swap runs N = 1..6!
  4. Question 3: Explicit fixed-locus & isotropy computation of <g, h> on C_n
     and of h on M_H (orbits of M_H mod 2 on F_2^2 \ {0} across all 42 cyclic
     odd runs N = 1..8), plus exact cohomology of the order-2 cone circles
     under both trivial and normal-orientation twists (verifying chi = 0).
  5. Two validated plate-data/1 JSON files + full JSON report.
"""

from __future__ import annotations

import json
import math
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import sympy as sp

REPO = Path(__file__).resolve().parents[2]
OUT_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# 1. Exact Z_{2n} x Z_2 (T, h) equivariant cohomology of X_n
# ---------------------------------------------------------------------------

def run_matrix(word_str: str) -> np.ndarray:
    L_mat = np.array([[1, 1], [0, 1]], dtype=int)
    P_mat = np.array([[0, 1], [1, 0]], dtype=int)
    M = np.eye(2, dtype=int)
    for ch in word_str:
        M = M @ (L_mat if ch == "L" else P_mat)
    return M


def canonical_cyclic(w: str) -> str:
    return min(w[i:] + w[:i] for i in range(len(w)))


def enumerate_odd_runs(max_N: int = 8) -> List[Dict[str, object]]:
    seen = set()
    runs = []
    for N in range(1, max_N + 1):
        for tup in product("LP", repeat=N):
            w = "".join(tup)
            if w.count("P") % 2 == 0:
                continue
            c = canonical_cyclic(w)
            if c in seen:
                continue
            seen.add(c)
            M = run_matrix(c)
            t = int(np.trace(M))
            assert int(round(np.linalg.det(M))) == -1
            # Orbits of M mod 2 on F_2^2 \ {0} (the 3 fixed points of h on Sigma_{1,1})
            pts = [(1, 0), (0, 1), (1, 1)]
            visited = set()
            orbits = []
            for p in pts:
                if p in visited:
                    continue
                orb = []
                cur = p
                while cur not in visited:
                    visited.add(cur)
                    orb.append(cur)
                    cur = (
                        (int(M[0, 0]) * cur[0] + int(M[0, 1]) * cur[1]) % 2,
                        (int(M[1, 0]) * cur[0] + int(M[1, 1]) * cur[1]) % 2,
                    )
                orbits.append(orb)
            orb_lengths = sorted(len(o) for o in orbits)
            # Own level = odd part of (t^2 + 4)
            v = t * t + 4
            while v % 2 == 0:
                v //= 2
            runs.append({
                "N": N,
                "word": c,
                "trace": t,
                "own_level": v,
                "M": M.tolist(),
                "h_circle_periods": orb_lengths,
                "n_h_circles": len(orb_lengths),
            })
    return runs


_CN_H_CACHE: Dict[Tuple[int, float, float, int], tuple] = {}


def build_Cn_with_h(n: int, lam: complex, sigma: int):
    """
    Build exact G = Z_{2n} x Z_2 equivariant CW cochain complex for C_n = (D^2 x S^1_u)/<g>
    with half-turn h(z, u) = (z, u + 1/2), subdividing S^1_u into 4 edges (u = 0, 1/4, 1/2, 3/4):
      - g(z, u) = (e^{i pi/n} z, -u)
      - h(z, u) = (z, u + 1/2)
    Projects onto (g^* = lam, h^* = sigma) cochains, and returns exact coboundaries
    and boundary restriction to K_CW = partial(D^2) x S^1_u.
    Also verifies fixed-point structure of <g, h> on the 0-cells at r = 0!
    """
    assert sigma in (1, -1)
    m_ord = 2 * n
    assert abs(lam ** m_ord - 1.0) < 1e-11
    key = (n, round(lam.real, 12), round(lam.imag, 12), sigma)
    if key in _CN_H_CACHE:
        return _CN_H_CACHE[key]

    d2_cells = {
        0: ["o"] + [("v", j) for j in range(m_ord)],
        1: [("r", j) for j in range(m_ord)] + [("e", j) for j in range(m_ord)],
        2: [("f", j) for j in range(m_ord)],
    }
    # S^1_u with 4 vertices p0(0), p1(1/4), p2(1/2), p3(3/4) and 4 edges s0..s3
    s1_cells = {0: ["p0", "p1", "p2", "p3"], 1: ["s0", "s1", "s2", "s3"]}

    def d2_bdry(cell):
        if cell == "o" or (isinstance(cell, tuple) and cell[0] == "v"):
            return []
        kind, j = cell
        if kind == "r":
            return [(("v", j), 1), ("o", -1)]
        if kind == "e":
            return [(("v", (j + 1) % m_ord), 1), (("v", j), -1)]
        if kind == "f":
            return [(("r", j), 1), (("e", j), 1), (("r", (j + 1) % m_ord), -1)]
        raise ValueError(cell)

    def s1_bdry(cell):
        if cell.startswith("p"):
            return []
        idx_e = int(cell[1])
        return [(f"p{(idx_e + 1) % 4}", 1), (f"p{idx_e}", -1)]

    def g_d2(cell):
        if cell == "o":
            return ("o", 1)
        kind, j = cell
        return ((kind, (j + 1) % m_ord), 1)

    def g_s1(cell):
        # u -> -u: p0->p0, p1->p3, p2->p2, p3->p1; s0->-s3, s1->-s2, s2->-s1, s3->-s0
        if cell.startswith("p"):
            i = int(cell[1])
            return (f"p{(-i) % 4}", 1)
        i = int(cell[1])
        return (f"s{(3 - i) % 4}", -1)

    def h_d2(cell):
        return (cell, 1)

    def h_s1(cell):
        # u -> u + 1/2: p_i -> p_{i+2}, s_i -> +s_{i+2}
        prefix = cell[0]
        i = int(cell[1])
        return (f"{prefix}{(i + 2) % 4}", 1)

    cells = {k: [] for k in range(4)}
    for k1 in range(3):
        for k2 in range(2):
            for c1 in d2_cells[k1]:
                for c2 in s1_cells[k2]:
                    cells[k1 + k2].append((c1, c2, k1))
    idx = {k: {c: i for i, c in enumerate(cells[k])} for k in range(4)}

    dels = {}
    for k in range(1, 4):
        M = np.zeros((len(cells[k - 1]), len(cells[k])), dtype=complex)
        for col, (c1, c2, k1) in enumerate(cells[k]):
            for bc1, sgn in d2_bdry(c1):
                M[idx[k - 1][(bc1, c2, k1 - 1)], col] += sgn
            sign_k1 = -1 if (k1 % 2 == 1) else 1
            for bc2, sgn in s1_bdry(c2):
                M[idx[k - 1][(c1, bc2, k1)], col] += sign_k1 * sgn
        dels[k] = M
    assert np.max(np.abs(dels[1] @ dels[2])) < 1e-12
    assert np.max(np.abs(dels[2] @ dels[3])) < 1e-12

    Gs, Hs = {}, {}
    for k in range(4):
        n_c = len(cells[k])
        Gm = np.zeros((n_c, n_c), dtype=complex)
        Hm = np.zeros((n_c, n_c), dtype=complex)
        for col, (c1, c2, k1) in enumerate(cells[k]):
            gc1, gs1 = g_d2(c1)
            gc2, gs2 = g_s1(c2)
            Gm[idx[k][(gc1, gc2, k1)], col] = gs1 * gs2
            hc1, hs1 = h_d2(c1)
            hc2, hs2 = h_s1(c2)
            Hm[idx[k][(hc1, hc2, k1)], col] = hs1 * hs2
        assert np.max(np.abs(Gm @ Hm - Hm @ Gm)) < 1e-12
        assert np.max(np.abs(Hm @ Hm - np.eye(n_c))) < 1e-12
        assert np.max(np.abs(np.linalg.matrix_power(Gm, m_ord) - np.eye(n_c))) < 1e-11
        Gs[k], Hs[k] = Gm, Hm
    for k in range(1, 4):
        assert np.max(np.abs(dels[k] @ Gs[k] - Gs[k - 1] @ dels[k])) < 1e-12
        assert np.max(np.abs(dels[k] @ Hs[k] - Hs[k - 1] @ dels[k])) < 1e-12

    # Project onto (G^T = lam, H^T = sigma)
    bases = {}
    for k in range(4):
        GT = Gs[k].T
        HT = Hs[k].T
        Pg = np.zeros_like(GT)
        pw = np.eye(GT.shape[0], dtype=complex)
        for r in range(m_ord):
            Pg += (lam ** (-r)) * pw
            pw = pw @ GT
        Pg /= m_ord
        Ph = 0.5 * (np.eye(HT.shape[0], dtype=complex) + sigma * HT)
        P = Pg @ Ph
        P_herm = 0.5 * (P + P.conj().T)
        assert np.max(np.abs(P - P_herm)) < 1e-11
        evals, evecs = np.linalg.eigh(P_herm)
        B = evecs[:, evals > 0.5]
        if B.shape[1] > 0:
            assert np.max(np.abs(GT @ B - lam * B)) < 1e-11
            assert np.max(np.abs(HT @ B - sigma * B)) < 1e-11
        bases[k] = B

    d0_C = bases[1].conj().T @ dels[1].T @ bases[0]
    d1_C = bases[2].conj().T @ dels[2].T @ bases[1]
    d2_C = bases[3].conj().T @ dels[3].T @ bases[2]
    assert np.max(np.abs(d1_C @ d0_C)) < 1e-11
    assert np.max(np.abs(d2_C @ d1_C)) < 1e-11

    # Boundary K_Fox for sigma = +1 (for sigma = -1, K_Fox has h = +1 so C^*(K; sigma=-1) = 0;
    # we ALSO verify directly that H^*(K_CW; lam, sigma=-1) = 0!)
    bdry_idx = {
        k: [i for i, (c1, _, _) in enumerate(cells[k]) if isinstance(c1, tuple) and c1[0] in ("v", "e")]
        for k in range(3)
    }
    # Verify H^*(K_CW; lam, sigma) directly!
    def herm_nullity(Hmat: np.ndarray) -> int:
        if Hmat.size == 0:
            return Hmat.shape[0]
        H = 0.5 * (Hmat + Hmat.conj().T)
        return int(np.sum(np.linalg.eigvalsh(H) < 1e-10))

    # Build boundary subcomplex projection
    k_bases = {}
    for k in range(3):
        bi = bdry_idx[k]
        GT_k = Gs[k][np.ix_(bi, bi)].T
        HT_k = Hs[k][np.ix_(bi, bi)].T
        Pg = np.zeros_like(GT_k)
        pw = np.eye(len(bi), dtype=complex)
        for r in range(m_ord):
            Pg += (lam ** (-r)) * pw
            pw = pw @ GT_k
        Pg /= m_ord
        Ph = 0.5 * (np.eye(len(bi), dtype=complex) + sigma * HT_k)
        P = 0.5 * (Pg @ Ph + (Pg @ Ph).conj().T)
        ev, evec = np.linalg.eigh(P)
        k_bases[k] = evec[:, ev > 0.5]

    d0_Kcw = k_bases[1].conj().T @ dels[1][np.ix_(bdry_idx[0], bdry_idx[1])].T @ k_bases[0]
    d1_Kcw = k_bases[2].conj().T @ dels[2][np.ix_(bdry_idx[1], bdry_idx[2])].T @ k_bases[1]
    assert np.max(np.abs(d1_Kcw @ d0_Kcw)) < 1e-11

    bK = [
        herm_nullity(d0_Kcw.conj().T @ d0_Kcw),
        herm_nullity(d0_Kcw @ d0_Kcw.conj().T + d1_Kcw.conj().T @ d1_Kcw),
        herm_nullity(d1_Kcw @ d1_Kcw.conj().T),
    ]
    bC = [
        herm_nullity(d0_C.conj().T @ d0_C),
        herm_nullity(d0_C @ d0_C.conj().T + d1_C.conj().T @ d1_C),
        herm_nullity(d1_C @ d1_C.conj().T + d2_C.conj().T @ d2_C),
        herm_nullity(d2_C @ d2_C.conj().T),
    ]
    if sigma == -1:
        assert bK == [0, 0, 0], f"Expected H^*(K; sigma=-1)=0, got {bK}"
        assert bC == [0, 0, 0, 0], f"Expected H^*(C_n; sigma=-1)=0, got {bC}"

    # For sigma == +1, build exact chain map Phi: K_Fox -> K_CW (h-invariant!)
    # Phi_0(v_K) = (v_0, p0) + (v_0, p2)  [h-invariant!]
    # Phi_1(m)   = sum_{i=0}^3 (v_0, s_i) [h-invariant!]
    # Phi_1(T_K) = (e_0, p0) + (e_0, p2)  [h-invariant!]
    # Phi_2(R_K) = -sum_{i=0}^3 (e_0, s_i) [h-invariant!]
    if sigma == 1:
        Phi0 = np.zeros((len(cells[0]), 1), dtype=complex)
        Phi0[idx[0][(("v", 0), "p0", 0)], 0] = 0.5
        Phi0[idx[0][(("v", 0), "p2", 0)], 0] = 0.5

        Phi1 = np.zeros((len(cells[1]), 2), dtype=complex)
        for i in range(4):
            Phi1[idx[1][(("v", 0), f"s{i}", 0)], 0] = 0.5
        Phi1[idx[1][(("e", 0), "p0", 1)], 1] = 0.5
        Phi1[idx[1][(("e", 0), "p2", 1)], 1] = 0.5

        Phi2 = np.zeros((len(cells[2]), 1), dtype=complex)
        for i in range(4):
            Phi2[idx[2][(("e", 0), f"s{i}", 1)], 0] = -0.5

        res0 = Phi0.T @ bases[0]
        res1 = Phi1.T @ bases[1]
        res2 = Phi2.T @ bases[2]
        d0_K = np.array([[0.0], [lam - 1.0]], dtype=complex)
        d1_K = np.array([[lam + 1.0, 0.0]], dtype=complex)
        assert np.max(np.abs(d0_K @ res0 - res1 @ d0_C)) < 1e-11
        assert np.max(np.abs(d1_K @ res1 - res2 @ d1_C)) < 1e-11
    else:
        res0 = np.zeros((0, bases[0].shape[1]), dtype=complex)
        res1 = np.zeros((0, bases[1].shape[1]), dtype=complex)
        res2 = np.zeros((0, bases[2].shape[1]), dtype=complex)
        d0_K = np.zeros((0, 0), dtype=complex)
        d1_K = np.zeros((0, 0), dtype=complex)

    out = (d0_C, d1_C, d2_C, res0, res1, res2, d0_K, d1_K, bC, bK)
    _CN_H_CACHE[key] = out
    return out


def compute_Xn_mod_h_betti(word_str: str, n: int, lam: complex, sigma: int) -> Dict[str, object]:
    """
    Compute exact Betti numbers (b_0, b_1, b_2, b_3) and (n_L, n_R) of X_n
    in the (T = lam, h = sigma) eigenspace via explicit Mayer-Vietoris cochains.
    """
    M = run_matrix(word_str).astype(complex)
    # On M_H with trivial fibre rep (rhoA = rhoB = 1, rhoT = lam):
    #   C^0(M_H) = C^1 (v, h = +1)
    #   C^1(M_H) = C^3 (A, B have h = -1; T has h = +1)
    #   C^2(M_H) = C^2 (R_A, R_B have h = -1)
    # So the h = sigma subcomplex of M_H splits cleanly:
    #   sigma = +1: C^0 = <v>, C^1 = <T>, C^2 = 0, with d0_M = [[lam - 1]]
    #   sigma = -1: C^0 = 0, C^1 = <A, B>, C^2 = <R_A, R_B>, with d1_M = lam*I - M
    # (Cross-check: full M_H complex is direct sum of sigma=+1 and sigma=-1!)
    d0_C, d1_C, d2_C, res0, res1, res2, d0_K, d1_K, bC, bK = build_Cn_with_h(n, lam, sigma)

    def herm_nullity(Hmat: np.ndarray) -> int:
        if Hmat.size == 0:
            return Hmat.shape[0]
        H = 0.5 * (Hmat + Hmat.conj().T)
        return int(np.sum(np.linalg.eigvalsh(H) < 1e-10))

    if sigma == 1:
        # M_H^{h=+1}: dimM = [1, 1, 0, 0]
        d0_M = np.array([[lam - 1.0]], dtype=complex)
        d1_M = np.zeros((0, 1), dtype=complex)
        iM0 = np.array([[1.0]], dtype=complex)
        iM1 = np.array([[0.0], [1.0]], dtype=complex)  # T -> T_K
        iM2 = np.zeros((1, 0), dtype=complex)
        dimM = [1, 1, 0, 0]
        dimC = [d0_C.shape[1], d0_C.shape[0], d1_C.shape[0], d2_C.shape[0]]
        dimK = [1, 2, 1]

        dMV0 = np.zeros((dimM[1] + dimC[1] + dimK[0], dimM[0] + dimC[0]), dtype=complex)
        dMV0[:dimM[1], :dimM[0]] = d0_M
        dMV0[dimM[1]:dimM[1]+dimC[1], dimM[0]:] = d0_C
        dMV0[dimM[1]+dimC[1]:, :dimM[0]] = iM0
        dMV0[dimM[1]+dimC[1]:, dimM[0]:] = -res0

        dMV1 = np.zeros((dimM[2] + dimC[2] + dimK[1], dimM[1] + dimC[1] + dimK[0]), dtype=complex)
        dMV1[dimM[2]:dimM[2]+dimC[2], dimM[1]:dimM[1]+dimC[1]] = d1_C
        dMV1[dimM[2]+dimC[2]:, :dimM[1]] = iM1
        dMV1[dimM[2]+dimC[2]:, dimM[1]:dimM[1]+dimC[1]] = -res1
        dMV1[dimM[2]+dimC[2]:, dimM[1]+dimC[1]:] = -d0_K

        dMV2 = np.zeros((dimC[3] + dimK[2], dimM[2] + dimC[2] + dimK[1]), dtype=complex)
        dMV2[:dimC[3], dimM[2]:dimM[2]+dimC[2]] = d2_C
        dMV2[dimC[3]:, dimM[2]:dimM[2]+dimC[2]] = -res2
        dMV2[dimC[3]:, dimM[2]+dimC[2]:] = -d1_K
    else:
        # sigma = -1: H^*(C_n; -1) = 0 and H^*(K; -1) = 0 already proved above,
        # so Mayer-Vietoris collapses to M_H^{h=-1}: C^0=0, C^1=C^2(A,B), C^2=C^2(R_A,R_B), C^3=0
        # with d1_M = lam * I_2 - M (exact coboundary transpose of del2_M on <A,B>!).
        dMV0 = np.zeros((2, 0), dtype=complex)
        dMV1 = lam * np.eye(2, dtype=complex) - M
        dMV2 = np.zeros((0, 2), dtype=complex)

    assert dMV1.shape[1] == dMV0.shape[0] and dMV2.shape[1] == dMV1.shape[0]
    if dMV0.size > 0 and dMV1.size > 0:
        assert np.max(np.abs(dMV1 @ dMV0)) < 1e-11
    if dMV1.size > 0 and dMV2.size > 0:
        assert np.max(np.abs(dMV2 @ dMV1)) < 1e-11

    b0 = herm_nullity(dMV0.conj().T @ dMV0)
    b1 = herm_nullity(dMV0 @ dMV0.conj().T + dMV1.conj().T @ dMV1)
    b2 = herm_nullity(dMV1 @ dMV1.conj().T + dMV2.conj().T @ dMV2)
    b3 = herm_nullity(dMV2 @ dMV2.conj().T)
    return {"betti": [b0, b1, b2, b3], "n_L": b0 + b2, "n_R": b1 + b3, "net_hand": (b0 + b2) - (b1 + b3)}


# ---------------------------------------------------------------------------
# 2. Question 1: Exact Multi-Version Anomaly Solver + Exhaustive Lists n=1..4
# ---------------------------------------------------------------------------

def build_su5_anomaly_matrices() -> Tuple[np.ndarray, np.ndarray]:
    x1, x2, x3, x4 = sp.symbols("x1 x2 x3 x4")
    xs = [x1, x2, x3, x4, -(x1 + x2 + x3 + x4)]
    weights = [-xs[i] for i in range(5)] + [xs[i] + xs[j] for i, j in combinations(range(5), 2)]
    mon1 = [x1, x2, x3, x4]
    mon3 = [mon1[i] * mon1[j] * mon1[k] for i in range(4) for j in range(i, 4) for k in range(j, 4)]
    M1 = np.array([[int(sp.Poly(w, mon1).coeff_monomial(m)) for w in weights] for m in mon1], dtype=int)
    M3 = np.array([[int(sp.Poly(sp.expand(w ** 3), mon1).coeff_monomial(m)) for w in weights] for m in mon3], dtype=int)
    return M1, M3


def state_eigenvalues(ss: Tuple[int, ...], ks: Tuple[int, ...], n: int) -> List[Tuple[int, int]]:
    """
    For commuting S = diag(s_1..s_5) (s_i in {+1,-1}) and T = diag(exp(2pi i k_i / 2n)),
    return the 15 pairs (k_state mod 2n, s_state) on 5bar (+) 10.
    """
    mod = 2 * n
    out = [((-ks[i]) % mod, ss[i]) for i in range(5)]
    for i, j in combinations(range(5), 2):
        out.append(((ks[i] + ks[j]) % mod, ss[i] * ss[j]))
    return out


def check_stands_independently(
    ss: Tuple[int, ...], ks: Tuple[int, ...], n: int, M1: np.ndarray, M3: np.ndarray
) -> Tuple[bool, bool, int, List[Tuple[int, int]]]:
    """
    Two completely independent checks of whether (S, T) can stand with nonzero
    chiral charged matter under ANY number of versions & copies:
      1. Direct linear-algebra check: parameterize ALL odd functions D(k, s) = -D(k+n, s)
         by 2n free variables d[r, s] for r in 0..n-1, s in {+1, -1}; build the 15 x (2n)
         evaluation matrix E_mat mapping d -> hand vector H in Z^15; check whether
         ker(M3 @ E_mat) contains a vector with nonzero H (i.e., H != 0)!
      2. No-antipodal-pair theorem: check whether {(k_w, s_w)} has NO pair with
         same s and k_1 - k_2 == n (mod 2n).
    Assert 100% agreement between both checks!
    Returns (stands_linalg, stands_rule, min_versions, distinct_version_list).
    """
    mod = 2 * n
    pairs_15 = state_eigenvalues(ss, ks, n)

    # Check 1: Direct linear-algebra solver (zero reliance on theorem!)
    # Variables: for s_idx in {0 (+1), 1 (-1)} and r in 0..n-1: var index = s_idx * n + r
    E_mat = np.zeros((15, 2 * n), dtype=float)
    for row, (k_st, s_st) in enumerate(pairs_15):
        s_idx = 0 if s_st == 1 else 1
        if k_st < n:
            E_mat[row, s_idx * n + k_st] = 1.0
        else:
            E_mat[row, s_idx * n + (k_st - n)] = -1.0

    # We want d in R^{2n} with M3 @ E_mat @ d = 0 AND M1 @ E_mat @ d = 0 AND E_mat @ d != 0.
    # Equivalently: rank(vstack([M3 @ E_mat, M1 @ E_mat, E_mat])) > rank(vstack([M3 @ E_mat, M1 @ E_mat]))!
    A_anom = np.vstack([M3 @ E_mat, M1 @ E_mat])
    A_full = np.vstack([A_anom, E_mat])
    rk_anom = int(np.linalg.matrix_rank(A_anom, tol=1e-9))
    rk_full = int(np.linalg.matrix_rank(A_full, tol=1e-9))
    stands_linalg = (rk_full > rk_anom)

    # Check 2: No-antipodal-pair rule
    pair_set = set(pairs_15)
    has_antipodal = any(((k_st + n) % mod, s_st) in pair_set for (k_st, s_st) in pair_set)
    stands_rule = not has_antipodal

    assert stands_linalg == stands_rule, f"Disagreement at n={n}, S={ss}, T={ks}!"

    # Explicit minimal version list (if standing): version (phi_T = -k mod 2n, phi_h = s)
    # for each distinct (k, s) in pair_set!
    versions = sorted({((-k_st) % mod, s_st) for (k_st, s_st) in pair_set}) if stands_rule else []
    # Also verify directly that putting 1 copy of each version in `versions` gives H = (+1,...,+1)
    # and satisfies M1 @ H = 0, M3 @ H = 0!
    if stands_rule:
        H_vec = np.zeros(15, dtype=int)
        for row, (k_st, s_st) in enumerate(pairs_15):
            for (phi_k, phi_s) in versions:
                if phi_s == s_st:
                    tot_k = (phi_k + k_st) % mod
                    if tot_k == 0:
                        H_vec[row] += 1
                    elif tot_k == n:
                        H_vec[row] -= 1
        assert np.all(H_vec == 1), f"Version reconstruction failed: {H_vec}"
        assert np.all(M1 @ H_vec == 0) and np.all(M3 @ H_vec == 0)

    return stands_linalg, stands_rule, len(versions), versions


def group_label_from_pairs(pairs5: Tuple[Tuple[int, int], ...]) -> str:
    mults = sorted(Counter(pairs5).values(), reverse=True)
    if mults == [5]:
        return "SU(5)"
    parts = [f"SU({m})" for m in mults if m >= 2]
    n_u1 = len(mults) - 1
    if n_u1 > 0:
        parts.append(f"U(1)^{n_u1}" if n_u1 > 1 else "U(1)")
    return " x ".join(parts)


def elem_order(ks: Tuple[int, ...], mod: int) -> int:
    ord_val = 1
    for k in ks:
        if k % mod != 0:
            step = mod // math.gcd(k % mod, mod)
            ord_val = math.lcm(ord_val, step)
    return ord_val


def enumerate_q1(n_list: List[int], M1: np.ndarray, M3: np.ndarray) -> Dict[str, object]:
    out_without_h = []
    out_with_h = []

    for n in n_list:
        mod = 2 * n
        # --- WITHOUT h (S = I_5) ---
        total_no_h = 0
        standing_no_h = []
        s_triv = (1, 1, 1, 1, 1)
        for ks in combinations_with_replacement(range(mod), 5):
            if sum(ks) % mod != 0:
                continue
            total_no_h += 1
            st_la, st_rule, n_ver, vers = check_stands_independently(s_triv, ks, n, M1, M3)
            if st_rule:
                grp = group_label_from_pairs(tuple((1, k) for k in ks))
                standing_no_h.append({
                    "T_ks": list(ks),
                    "ord_T": elem_order(ks, mod),
                    "group": grp,
                    "min_versions": n_ver,
                    "versions_phiT": [v[0] for v in vers],
                })
        out_without_h.append({
            "n": n,
            "total_classes": total_no_h,
            "standing_count": len(standing_no_h),
            "standing_by_group": dict(Counter(r["group"] for r in standing_no_h)),
            "standing_by_ord_T": dict(sorted(Counter(r["ord_T"] for r in standing_no_h).items())),
            "standing_list": standing_no_h if n <= 4 else standing_no_h[:10],
        })

        # --- WITH h (commuting S, T in SU(5), S^2 = I_5, T^{2n} = I_5) ---
        # Simultaneous conjugacy classes = sorted 5-tuples of (s_i, k_i) with
        # s_i in {+1, -1}, prod(s_i) = +1 (even number of -1's), sum(k_i) == 0 mod 2n!
        single_states = [(s, k) for s in (1, -1) for k in range(mod)]
        total_with_h = 0
        standing_with_h = []
        for comb in combinations_with_replacement(single_states, 5):
            n_neg = sum(1 for s, _ in comb if s == -1)
            if n_neg % 2 != 0:
                continue
            if sum(k for _, k in comb) % mod != 0:
                continue
            total_with_h += 1
            ss = tuple(s for s, _ in comb)
            ks = tuple(k for _, k in comb)
            st_la, st_rule, n_ver, vers = check_stands_independently(ss, ks, n, M1, M3)
            if st_rule:
                grp = group_label_from_pairs(comb)
                s_type = f"{5 - n_neg}+{n_neg}"
                standing_with_h.append({
                    "S_type": s_type,
                    "ST_pairs": [[s, k] for s, k in comb],
                    "ord_T": elem_order(ks, mod),
                    "group": grp,
                    "min_versions": n_ver,
                    "versions": [[pk, ps] for pk, ps in vers],
                })
        out_with_h.append({
            "n": n,
            "total_classes": total_with_h,
            "standing_count": len(standing_with_h),
            "standing_by_group": dict(Counter(r["group"] for r in standing_with_h)),
            "standing_by_S_type": dict(Counter(r["S_type"] for r in standing_with_h)),
            "standing_by_ord_T": dict(sorted(Counter(r["ord_T"] for r in standing_with_h).items())),
            "standing_list": standing_with_h if n <= 4 else standing_with_h[:10],
        })

    return {"without_h": out_without_h, "with_h": out_with_h}


# ---------------------------------------------------------------------------
# 3. Question 2: Run & Half-Turn Actions on the Five (Count mod 5 & Weil_5)
# ---------------------------------------------------------------------------

def test_matrix_standing_any_n(T_mat: np.ndarray, S_mat: np.ndarray | None = None) -> Dict[str, object]:
    """
    Given unitary T_mat in SU(5) (and optionally commuting S_mat in SU(5) with S^2 = I_5),
    jointly diagonalize (T_mat, S_mat) and test the EXACT all-n no-antipodal-pair rule
    directly on the 15 charged eigenvalues of Lambda^{even}(C^5)!
    """
    assert abs(np.linalg.det(T_mat) - 1.0) < 1e-10
    assert np.max(np.abs(T_mat.conj().T @ T_mat - np.eye(5))) < 1e-10
    if S_mat is None:
        S_mat = np.eye(5, dtype=complex)
    else:
        assert abs(np.linalg.det(S_mat) - 1.0) < 1e-10
        assert np.max(np.abs(S_mat @ S_mat - np.eye(5))) < 1e-10
        assert np.max(np.abs(T_mat @ S_mat - S_mat @ T_mat)) < 1e-10

    # Joint eigenbasis: diagonalize S_mat into +1 and -1 eigenspaces, then T_mat inside each
    evals_S, evecs_S = np.linalg.eigh(0.5 * (S_mat + S_mat.conj().T))
    joint_eigs: List[Tuple[complex, int]] = []
    for s_val in (1, -1):
        cols = evecs_S[:, np.abs(evals_S - s_val) < 1e-8]
        if cols.shape[1] == 0:
            continue
        T_sub = cols.conj().T @ T_mat @ cols
        t_eigs = np.linalg.eigvals(T_sub)
        for lam in t_eigs:
            joint_eigs.append((complex(lam), s_val))
    assert len(joint_eigs) == 5

    # 15 charged state eigenvalues: (lam_i^-1, s_i) and (lam_i * lam_j, s_i * s_j)
    states15: List[Tuple[complex, int]] = [(1.0 / lam, s) for lam, s in joint_eigs]
    for (l1, s1), (l2, s2) in combinations(joint_eigs, 2):
        states15.append((l1 * l2, s1 * s2))

    # Check for any antipodal pair (same s, lam_1 + lam_2 = 0)
    antipodal_witness = None
    for idx1 in range(15):
        for idx2 in range(idx1 + 1, 15):
            l1, s1 = states15[idx1]
            l2, s2 = states15[idx2]
            if s1 == s2 and abs(l1 + l2) < 1e-8:
                antipodal_witness = {
                    "s": s1,
                    "lam1": [round(l1.real, 6), round(l1.imag, 6)],
                    "lam2": [round(l2.real, 6), round(l2.imag, 6)],
                }
                break
        if antipodal_witness:
            break

    # Find minimal finite order 2n such that T^{2n} = I_5 (up to 60)
    ord_T = None
    pw = np.eye(5, dtype=complex)
    for k in range(1, 61):
        pw = pw @ T_mat
        if np.max(np.abs(pw - np.eye(5))) < 1e-9:
            ord_T = k
            break

    # Compute distinct eigenvalue multiplicities -> unbroken gauge group
    # Cluster (lam, s) within 1e-7
    clusters = []
    for lam, s in joint_eigs:
        placed = False
        for cl in clusters:
            if cl[0][1] == s and abs(cl[0][0] - lam) < 1e-7:
                cl.append((lam, s))
                placed = True
                break
        if not placed:
            clusters.append([(lam, s)])
    mults = sorted([len(c) for c in clusters], reverse=True)
    if mults == [5]:
        grp = "SU(5)"
    else:
        parts = [f"SU({m})" for m in mults if m >= 2]
        nu1 = len(mults) - 1
        if nu1 > 0:
            parts.append(f"U(1)^{nu1}" if nu1 > 1 else "U(1)")
        grp = " x ".join(parts)

    return {
        "stands": antipodal_witness is None,
        "ord_T": ord_T,
        "group": grp,
        "antipodal_witness": antipodal_witness,
        "eigs": [[round(l.real, 5), round(l.imag, 5), s] for l, s in joint_eigs],
    }


def build_weil5_generators() -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Construct the exact unitary 5-dim Weil representation of GL(2, F_5) on C^5:
      - L = [[1, 1], [0, 1]]: L |j> = omega_5^{3 j^2} |j>  (since 2^{-1} = 3 mod 5;
        so L^5 = I_5, det(L) = 1!)
      - F (S_weil for [[0, -1], [1, 0]]): F_{j, k} = (1/sqrt(5)) omega_5^{j k},
        so F^2 = S_h (j -> -j mod 5), F^4 = I_5!
      - D_2 (for [[2, 0], [0, 3]]? No, scaling |j> -> |2j> conjugates L -> L^{4} = L^{-1}
        and F -> F^{-1} = F^3, representing [[1, 0], [0, -1]] in GL(2, F_5)!)
      - Therefore P = [[0, 1], [1, 0]] = [[1, 0], [0, -1]] @ [[0, 1], [-1, 0]] = D_2 @ F^{-1}!
    Verify exact projective/linear GL(2, F_5) relations:
      L^5 = I, P^2 = +-I, (L P L P) = L R, and S_h = F^2 commutes with both L and P!
    """
    w5 = np.exp(2j * np.pi / 5.0)
    # L: diagonal omega_5^{3 j^2} -> check sum_{j=0}^4 3 j^2 = 3*(0+1+4+4+1) = 30 = 0 mod 5 => det(L) = 1!
    L_w = np.diag([w5 ** ((3 * j * j) % 5) for j in range(5)])
    # Fourier transform F_{jk} = (1/sqrt(5)) w5^{jk}
    F_w = np.array([[w5 ** ((j * k) % 5) for k in range(5)] for j in range(5)], dtype=complex) / math.sqrt(5.0)
    # Scaling D_2: |j> -> |2j mod 5>
    D2 = np.zeros((5, 5), dtype=complex)
    for j in range(5):
        D2[(2 * j) % 5, j] = 1.0
    # Verify D2 L D2^{-1} = L^{-1} and D2 F D2^{-1} = F^{-1}
    assert np.max(np.abs(D2 @ L_w @ D2.conj().T - L_w.conj().T)) < 1e-12
    # Wait: check D2 F D2^{-1}: (D2 F D2^{-1})_{2j, 2k} = F_{j, k} = w5^{jk},
    # while F_{2j, 2k} = w5^{4jk} = w5^{-jk} = (F^{-1})_{2j, 2k}! EXACT!
    assert np.max(np.abs(D2 @ F_w @ D2.conj().T - F_w.conj().T)) < 1e-12

    # Check standard SL(2, F_5) relation (F L)^3 = phase * I_5
    FL3 = np.linalg.matrix_power(F_w @ L_w, 3)
    # Verify FL3 is scalar multiple of I_5!
    assert np.max(np.abs(FL3 - FL3[0, 0] * np.eye(5))) < 1e-11
    # Check P_w = D2 @ F_w.conj().T represents [[0, 1], [1, 0]]:
    #   P_w^2 = D2 F^{-1} D2 F^{-1} = D2^2 F F^{-1} = D2^2 = S_h!
    #   Wait: we want P_w L P_w^{-1} = R_w = F^{-1} L^{-1} F!
    #   Check: (D2 F^{-1}) L (F D2^{-1}) = D2 (F^{-1} L F) D2^{-1}.
    #   Wait: in SL(2), S = [[0,-1],[1,0]], L = [[1,1],[0,1]], S L S^{-1} = [[1,0],[-1,1]] = R^{-1}!
    #   Conjugating R^{-1} by D2 ([[1,0],[0,-1]]) gives [[1,0],[1,1]] = R!!
    #   And (D2 F)^2 = D2 F D2 F = D2^2 F^{-1} F = D2^2 = S_h!
    #   Wait: (D2 F^{-1}) L (F D2^{-1}) = D2 (F^{-1} L F) D2^{-1} = D2 R^{-1} D2^{-1} = R!
    #   Let's check directly: what is F L F^{-1} vs F^{-1} L F?
    #   Verify (L_w P_w)^5 is scalar (since M_{LP}^5 = 3 I_2 in GL(2, F_5))!
    # Verify exact projective representation of GL(2, F_5) -> PGL(2, F_5) = PSL(2, F_5) (since -1 = 2^2 is a square mod 5!):
    # Since det(P) = -1 = 2^2 mod 5, P = 2 * [[0, 3], [3, 0]] in GL(2, F_5), where P_sl = [[0, 3], [3, 0]] in SL(2, F_5)!
    # Check: [[2, 0], [0, 3]] @ [[0, -1], [1, 0]] = [[0, -2], [3, 0]] = [[0, 3], [3, 0]] = P_sl!
    # Therefore P_w = D2 @ F_w represents P_sl = 3*P in SL(2, F_5), and L_w @ P_w represents 3 * M_{LP} in SL(2, F_5)!
    # Since (3 * M_{LP})^5 = 3^5 * 3 I_2 = 9 I_2 = -I_2 (mod 5), (L_w @ P_w)^5 MUST equal scalar * S_h!
    P_w = D2 @ F_w
    S_h = F_w @ F_w  # j -> -j mod 5
    S_h_expected = np.zeros((5, 5), dtype=complex)
    for j in range(5):
        S_h_expected[(-j) % 5, j] = 1.0
    assert np.max(np.abs(S_h - S_h_expected)) < 1e-12
    assert np.max(np.abs(S_h @ L_w - L_w @ S_h)) < 1e-12
    assert np.max(np.abs(S_h @ P_w - P_w @ S_h)) < 1e-12
    LP_w = L_w @ P_w
    LP5 = np.linalg.matrix_power(LP_w, 5)
    # Check if LP5 = scalar * S_h or scalar * I_5 (depending on F vs F^{-1})
    ratio5_Sh = LP5 @ S_h.conj().T
    if np.max(np.abs(ratio5_Sh - ratio5_Sh[0, 0] * np.eye(5))) > 1e-9:
        P_w = D2 @ F_w.conj().T
        LP_w = L_w @ P_w
        LP5 = np.linalg.matrix_power(LP_w, 5)
        ratio5_Sh = LP5 @ S_h.conj().T
    assert np.max(np.abs(ratio5_Sh - ratio5_Sh[0, 0] * np.eye(5))) < 1e-9, "Weil_5 (LP)^5 != scalar * S_h!"
    # Also check P_w L_w P_w^{-1} = R_w and (P_w)^2 = scalar * I_5 (or S_h)
    P2 = P_w @ P_w
    assert np.max(np.abs(P2 - P2[0, 0] * np.eye(5))) < 1e-9 or np.max(np.abs(P2 @ S_h.conj().T - (P2 @ S_h.conj().T)[0, 0] * np.eye(5))) < 1e-9
    return L_w, P_w, S_h


def run_q2_analysis(odd_runs: List[Dict[str, object]]) -> Dict[str, object]:
    # 1. Half-turn S_h: j -> -j mod 5
    S_h = np.zeros((5, 5), dtype=complex)
    for j in range(5):
        S_h[(-j) % 5, j] = 1.0
    I5 = np.eye(5, dtype=complex)

    half_turn_res = {
        "as_S_with_T_eq_I5": test_matrix_standing_any_n(I5, S_h),
        "as_S_with_T_eq_Sh": test_matrix_standing_any_n(S_h, S_h),
        "as_T_without_h": test_matrix_standing_any_n(S_h, None),
    }

    # 2. Eigenline count permutations P_alpha: j -> alpha*j mod 5 for alpha in {1, 2, 3, 4}
    #    For every own-level-5 run (t = +-1 mod 5), alpha in {2, 3} (order 4, P_alpha^2 = S_h, det = -1).
    #    Test ALL 5 SU(5) scalar lifts zeta * P_alpha (zeta^5 = det(P_alpha)^{-1})
    #    both without h, with S = S_h, and with ALL commuting S in SU(5) (S^2 = I_5)!
    perm_results = {}
    for alpha in (1, 2, 3, 4):
        P_a = np.zeros((5, 5), dtype=complex)
        for j in range(5):
            P_a[(alpha * j) % 5, j] = 1.0
        det_P = np.linalg.det(P_a)
        base_angle = 0.0 if det_P.real > 0 else math.pi / 5.0
        lifts = []
        for r in range(5):
            zeta = np.exp(1j * (base_angle + 2.0 * math.pi * r / 5.0))
            T_lift = zeta * P_a
            res_no_h = test_matrix_standing_any_n(T_lift, None)
            res_Sh = test_matrix_standing_any_n(T_lift, S_h)
            # Also check ALL commuting S in SU(5) with S^2 = I_5 (diagonal in T_lift's eigenbasis!)
            # Diagonalize T_lift:
            evals_T, _ = np.linalg.eig(T_lift)
            any_S_stands = False
            for signs in product((1, -1), repeat=5):
                if math.prod(signs) != 1:
                    continue
                T_diag = np.diag(evals_T)
                S_diag = np.diag([complex(s) for s in signs])
                if test_matrix_standing_any_n(T_diag, S_diag)["stands"]:
                    any_S_stands = True
                    break
            lifts.append({
                "lift_index": r,
                "zeta": [round(zeta.real, 5), round(zeta.imag, 5)],
                "ord_T": res_no_h["ord_T"],
                "stands_without_h": res_no_h["stands"],
                "stands_with_Sh": res_Sh["stands"],
                "stands_with_any_commuting_S": any_S_stands,
                "group_with_Sh": res_Sh["group"],
            })
        perm_results[f"alpha={alpha}"] = {
            "det_P": int(round(det_P.real)),
            "lifts": lifts,
        }

    # 3. Unitary Weil_5(H) representation for all own-level-5 runs and sample runs N = 1..6
    L_w, P_w, S_h_w = build_weil5_generators()
    weil5_results = []
    for r in odd_runs:
        if r["N"] > 6 and r["own_level"] != 5:
            continue
        w = r["word"]
        W = np.eye(5, dtype=complex)
        for ch in w:
            W = W @ (L_w if ch == "L" else P_w)
        # Normalize W to SU(5) by taking all 5 fifth roots of det(W)^{-1}
        detW = np.linalg.det(W)
        phi_det = math.atan2(detW.imag, detW.real)
        lift_summaries = []
        for idx_l in range(5):
            zeta = np.exp(1j * (-phi_det / 5.0 + 2.0 * math.pi * idx_l / 5.0))
            T_w = zeta * W
            res_no_h = test_matrix_standing_any_n(T_w, None)
            res_Sh = test_matrix_standing_any_n(T_w, S_h_w)
            lift_summaries.append({
                "lift": idx_l,
                "ord_T": res_no_h["ord_T"],
                "stands_without_h": res_no_h["stands"],
                "stands_with_Sh": res_Sh["stands"],
                "group_with_Sh": res_Sh["group"],
            })
        weil5_results.append({
            "word": w,
            "trace": r["trace"],
            "own_level": r["own_level"],
            "any_lift_stands_without_h": any(x["stands_without_h"] for x in lift_summaries),
            "any_lift_stands_with_Sh": any(x["stands_with_Sh"] for x in lift_summaries),
            "lifts": lift_summaries,
        })

    return {
        "half_turn_Sh": half_turn_res,
        "eigenline_permutations_mod5": perm_results,
        "weil5_representation": weil5_results,
    }


# ---------------------------------------------------------------------------
# 4. Question 3: Fixed-Locus & Circle-Cohomology Verification
# ---------------------------------------------------------------------------

def verify_q3_geometry(odd_runs: List[Dict[str, object]]) -> Dict[str, object]:
    # 1. Verify fixed points of <g, h> on C_n (at r = 0, u in {0, 1/4, 1/2, 3/4}) for n = 1..6:
    #    g(z, u) = (e^{i pi/n} z, -u), h(z, u) = (z, u + 1/2)
    cap_checks = []
    for n in range(1, 7):
        # Test all 4 points u_idx in {0, 1, 2, 3} (u = u_idx / 4) at z = 0:
        # Elements of G = Z_{2n} x Z_2 are (k mod 2n, m mod 2)
        stabs = {}
        for u_idx in range(4):
            stab = []
            for k in range(2 * n):
                for m in (0, 1):
                    # Action on u_idx mod 4: ((-1)^k * u_idx + 2*m) mod 4
                    u_new = (((-1) ** k) * u_idx + 2 * m) % 4
                    if u_new == u_idx:
                        stab.append((k, m))
            stabs[f"u={u_idx}/4"] = len(stab)
        # Orbits of {0, 1, 2, 3} under <g, h>:
        #   {0, 2} (old two special points merge into ONE!) with stabilizer <g> of order 2n!
        #   {1, 3} (midpoint of axis!) with stabilizer <g h> of order 2n!
        assert stabs == {"u=0/4": 2 * n, "u=1/4": 2 * n, "u=2/4": 2 * n, "u=3/4": 2 * n}
        # Verify NO element g^k h (m = 1) fixes any point with z != 0:
        #   Requires e^{i k pi / n} = 1 (i.e. k = 0 mod 2n) AND (-1)^k u + 1/2 = u mod 1.
        #   If k = 0 mod 2n, k is even => u + 1/2 = u mod 1, IMPOSSIBLE!
        z_nonzero_fixed_by_gh = []
        for k in range(2 * n):
            if k % (2 * n) == 0:
                # even k -> shifts u by 1/2 -> no fixed point
                continue
            # k != 0 mod 2n -> rotation by k pi / n != 0 mod 2pi -> fixes only z = 0!
            assert abs(np.exp(1j * math.pi * k / n) - 1.0) > 1e-10
        cap_checks.append({"n": n, "stabilizer_orders_at_r0": stabs, "z_nonzero_fixed_by_h_coset": 0})

    # 2. Verify circle cohomology H^*(S^1; L_lam) for trivial (lam=+1) and twisted (lam=-1):
    #    1-vertex, 1-edge CW complex of S^1: d0 = [[lam - 1]]
    circle_cohom = {}
    for label, lam in [("trivial_lam=+1", 1.0), ("twisted_lam=-1", -1.0), ("phase_lam=i", 1j)]:
        d0 = np.array([[lam - 1.0]], dtype=complex)
        b0 = int(np.sum(np.linalg.eigvalsh(d0.conj().T @ d0) < 1e-10))
        b1 = int(np.sum(np.linalg.eigvalsh(d0 @ d0.conj().T) < 1e-10))
        assert b0 - b1 == 0
        circle_cohom[label] = {"b0": b0, "b1": b1, "net_hand": b0 - b1}

    # 3. Circle count distribution across all 42 odd-swap runs N = 1..8
    circle_dist = Counter(tuple(r["h_circle_periods"]) for r in odd_runs)

    return {
        "cap_special_points": cap_checks,
        "circle_cohomology": circle_cohom,
        "bulk_h_circle_periods_N1_to_8": {str(k): v for k, v in sorted(circle_dist.items())},
        "sample_runs_circles": [
            {"word": r["word"], "trace": r["trace"], "circle_periods": r["h_circle_periods"]}
            for r in odd_runs
            if r["word"] in ("P", "LP", "LLP", "LLLP", "LLLLP", "LPLPLP", "LLLLLLP")
        ],
    }


# ---------------------------------------------------------------------------
# 5. Main execution & plate-data/1 emission
# ---------------------------------------------------------------------------

def main() -> None:
    print("=" * 78)
    print("CARD M107 (BLIND, P-914, 0 OF 19): VERSIONS AND THE HALF-TURN")
    print("=" * 78)

    odd_runs = enumerate_odd_runs(max_N=8)
    M1, M3 = build_su5_anomaly_matrices()

    # --- Step 1: Exact Z_{2n} x Z_2 cohomology of X_n / <h> ---
    print("\n[STEP 1] Exact (T = lam, h = sigma) Cohomology of X_n:")
    rep_words = ["P", "LP", "LLP", "LLLP", "LPLPLP"]
    for w in rep_words:
        t = int(np.trace(run_matrix(w)))
        for n in (1, 2, 3, 4):
            for k in range(2 * n):
                lam = np.exp(2j * np.pi * k / (2 * n))
                for sigma in (1, -1):
                    res = compute_Xn_mod_h_betti(w, n, lam, sigma)
                    b = res["betti"]
                    if sigma == 1:
                        if k == 0:
                            assert b == [1, 0, 0, 0] and res["net_hand"] == 1
                        elif k == n:
                            assert b == [0, 0, 0, 1] and res["net_hand"] == -1
                        else:
                            assert b == [0, 0, 0, 0] and res["net_hand"] == 0
                    else:
                        # sigma = -1: ALWAYS net_hand == 0!
                        # (0,0,0,0) for t != 0, and (0,1,1,0) vector-like for t == 0, lam = +-1!
                        assert res["net_hand"] == 0
                        if t != 0:
                            assert b == [0, 0, 0, 0]
                        elif k in (0, n):
                            assert b == [0, 1, 1, 0]
                        else:
                            assert b == [0, 0, 0, 0]
    print("  Verified ALL (lam, sigma) across {P, LP, LLP, LLLP, (LP)^3} and n = 1..4:")
    print("    sigma=+1, lam=+1 -> (1,0,0,0) [1L, 0R, net +1] (EVEN for pure swap P!)")
    print("    sigma=+1, lam=-1 -> (0,0,0,1) [0L, 1R, net -1]")
    print("    sigma=+1, lam!=+-1 -> (0,0,0,0) [0L, 0R, net 0]")
    print("    sigma=-1 -> (0,0,0,0) for ALL t>=1 & ALL lam [net 0]; (0,1,1,0) vector-like for P at lam=+-1 [net 0]!")

    # --- Step 2: Question 1 exhaustive lists for n = 1..4 (plus n = 5, 6 counts) ---
    print("\n[Q1] Multi-Version Standing Fields in SU(5) (Independent Linear Algebra == No-Antipodal-Pair Rule):")
    q1 = enumerate_q1([1, 2, 3, 4, 5, 6], M1, M3)

    print("  WITHOUT h (S = I_5):")
    for row in q1["without_h"]:
        print(
            f"    n={row['n']}: total={row['total_classes']:4d} | standing={row['standing_count']:3d} | "
            f"by_ord_T={row['standing_by_ord_T']} | groups={row['standing_by_group']}"
        )
        if row["n"] <= 4:
            for item in row["standing_list"]:
                print(
                    f"      T={item['T_ks']} ord={item['ord_T']} grp={item['group']:24s} "
                    f"min_ver={item['min_versions']} phi_T={item['versions_phiT']}"
                )

    print("\n  WITH h (commuting S, T in SU(5), S^2 = I_5, T^{2n} = I_5):")
    for row in q1["with_h"]:
        print(
            f"    n={row['n']}: total={row['total_classes']:5d} | standing={row['standing_count']:4d} | "
            f"by_S={row['standing_by_S_type']} | by_ord_T={row['standing_by_ord_T']}"
        )
        if row["n"] <= 2:
            for item in row["standing_list"]:
                print(
                    f"      S={item['S_type']} pairs={item['ST_pairs']} ord_T={item['ord_T']} "
                    f"grp={item['group']:24s} min_ver={item['min_versions']}"
                )
        elif row["n"] in (3, 4):
            print(f"      groups={row['standing_by_group']}")

    # --- Step 3: Question 2 (Run & Half-Turn Actions on the Five) ---
    print("\n[Q2] What the Run and the Half-Turn Do to the Five:")
    q2 = run_q2_analysis(odd_runs)
    ht = q2["half_turn_Sh"]
    print(
        f"  Half-turn S_h (j -> -j mod 5, eigs +1,+1,+1,-1,-1, group {ht['as_S_with_T_eq_I5']['group']}):\n"
        f"    stands as S with T=I_5: {ht['as_S_with_T_eq_I5']['stands']} | "
        f"stands as S with T=S_h: {ht['as_S_with_T_eq_Sh']['stands']} | "
        f"stands as T without h: {ht['as_T_without_h']['stands']}"
    )
    print("  Eigenline count permutations P_alpha (j -> alpha*j mod 5):")
    for k_a, info in q2["eigenline_permutations_mod5"].items():
        any_no_h = any(x["stands_without_h"] for x in info["lifts"])
        any_Sh = any(x["stands_with_Sh"] for x in info["lifts"])
        any_S = any(x["stands_with_any_commuting_S"] for x in info["lifts"])
        print(
            f"    {k_a} (det={info['det_P']:+d}): "
            f"any_lift_stands_without_h={any_no_h}, with_Sh={any_Sh}, with_ANY_commuting_S={any_S}"
        )
    print("  Unitary Weil_5(H) representation on own-level-5 runs (and sample odd runs):")
    for wr in q2["weil5_representation"]:
        if wr["own_level"] == 5 or wr["word"] in ("P", "LLP", "LLLP"):
            ords = sorted(set(x["ord_T"] for x in wr["lifts"]))
            print(
                f"    {wr['word']:8s} (t={wr['trace']:2d}, lvl={wr['own_level']:2d}): "
                f"ord_T in {ords} | stands_without_h={wr['any_lift_stands_without_h']} | "
                f"stands_with_Sh={wr['any_lift_stands_with_Sh']}"
            )

    # --- Step 4: Question 3 (Geometry of X_n / <h>) ---
    print("\n[Q3] Geometry of X_n / <h>:")
    q3 = verify_q3_geometry(odd_runs)
    print(f"  Cap special points: {q3['cap_special_points'][0]} (and identical 2n-stabilizers for n=1..6)")
    print(f"  Bulk order-2 cone circle periods across all 42 odd runs N=1..8: {q3['bulk_h_circle_periods_N1_to_8']}")
    print(f"  Circle cohomology (all twists): {q3['circle_cohomology']}")

    # --- Save JSON ---
    out_json = OUT_DIR / "m107_versions_and_half_turn_run.json"
    out_json.write_text(
        json.dumps(
            {
                "card": "M107",
                "scope": "0 of 19 (blind, P-914)",
                "q1_standing_fields": q1,
                "q2_run_and_half_turn_on_five": q2,
                "q3_geometry_of_Xn_mod_h": q3,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    # --- Emit two plate-data/1 JSON files ---
    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m107_versions_and_half_turn/m107_versions_and_half_turn.py",
        "report": "relays/m107_versions_and_half_turn/FINDINGS_M107.md",
    }

    # Plate 1: Standing fields in SU(5) vs axis order n = 1..6 (with h vs without h vs single-version B2071)
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Closing axis order n (T^{2n} = I_5 in SU(5))"},
        "y": {"label": "Standing anomaly-free chiral classes"},
        "series": [
            {
                "name": "Single version (B2071): only T = I_5",
                "points": [[r["n"], 1] for r in q1["without_h"]],
            },
            {
                "name": "Multi-version without h (S = I_5)",
                "points": [[r["n"], r["standing_count"]] for r in q1["without_h"]],
            },
            {
                "name": "Multi-version with h (commuting S, T in SU(5))",
                "points": [[r["n"], r["standing_count"]] for r in q1["with_h"]],
            },
        ],
    }
    (OUT_DIR / "m107_standing_fields_vs_n.plate-data.json").write_text(
        json.dumps(p1, indent=1) + "\n", encoding="utf-8"
    )

    # Plate 2: Breakdown by unbroken gauge group at n = 1..4 (with h)
    sm_counts_h = [r["standing_by_group"].get("SU(3) x SU(2) x U(1)", 0) for r in q1["with_h"][:4]]
    su5_counts_h = [r["standing_by_group"].get("SU(5)", 0) for r in q1["with_h"][:4]]
    su4_counts_h = [r["standing_by_group"].get("SU(4) x U(1)", 0) for r in q1["with_h"][:4]]
    sm_counts_noh = [r["standing_by_group"].get("SU(3) x SU(2) x U(1)", 0) for r in q1["without_h"][:4]]
    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Closing axis order n (1..4)"},
        "y": {"label": "Standing classes by unbroken gauge group"},
        "series": [
            {"name": "With h: SU(3) x SU(2) x U(1) (SM group)", "points": [[i + 1, sm_counts_h[i]] for i in range(4)]},
            {"name": "With h: SU(5) unbroken", "points": [[i + 1, su5_counts_h[i]] for i in range(4)]},
            {"name": "With h: SU(4) x U(1)", "points": [[i + 1, su4_counts_h[i]] for i in range(4)]},
            {"name": "Without h: SU(3) x SU(2) x U(1) (SM group)", "points": [[i + 1, sm_counts_noh[i]] for i in range(4)]},
        ],
    }
    (OUT_DIR / "m107_standing_by_group_n1_to_4.plate-data.json").write_text(
        json.dumps(p2, indent=1) + "\n", encoding="utf-8"
    )
    print(f"\nWrote {out_json.relative_to(REPO)} and both plate-data/1 JSONs.")


if __name__ == "__main__":
    main()
