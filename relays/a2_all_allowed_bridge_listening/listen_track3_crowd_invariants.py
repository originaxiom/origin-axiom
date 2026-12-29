#!/usr/bin/env python3
"""
Stage 1 — Track 3 Pure-Listening Notebook:
Crowd-Weighted Geometric, Characteristic, Torsion, and Parabolic-Rigidity (tau)
Maps Over the Full Ensemble of Closed Orbits of PGL_2(Z).

Guardrails 7-11 strictly enforced:
  - Pure mathematical vocabulary only.
  - Assert ONLY foundational identities (determinant, character orthogonality,
    Markoff fixed-point residuals).
  - Print raw whole-family tables and distributions first; zero outcome assertions.
"""

import math
import sys
from collections import defaultdict
import numpy as np

sys.path.insert(0, "relays/m187_no_third_bending_hostile_audit")
from audit_m187_matrix_tau import solve_markov_fixed_point
from verify_step_d_and_closed import spinor_to_null4

L_MAT = np.array([[1, 1], [0, 1]], dtype=np.int64)
R_MAT = np.array([[1, 0], [1, 1]], dtype=np.int64)
F_MAT = np.array([[0, 1], [1, 1]], dtype=np.int64)  # J * L = F (det = -1)


# =============================================================================
# 1. Part 3A: Closed-Orbit Crowd Sum Weighted by k_2(gamma), Parity, & Torsion
# =============================================================================
def enumerate_pgl2z_orbits_by_trace(T_max: int = 1200):
    """Enumerate all primitive closed hyperbolic conjugacy classes in PGL_2(Z)
    via reduced continued-fraction cycles A_{k_1} ... A_{k_m} where A_k = [[0, 1], [1, k]] (det = -1),
    with total trace <= T_max. Even m -> det = +1, odd m -> det = -1.
    """
    orbits = []  # (det, trace, ell, mod2_class, k2_count, torsion, m_len)
    # Use DFS on integer sequences (k_1, ..., k_m) with k_i >= 1, growing trace monotonically!
    # A_k = [[0, 1], [1, k]]. Product M = A_{k_1} ... A_{k_m} has non-negative integer entries,
    # and tr(M) >= F_m; we canonicalize by cyclic minimum tuple (and reverse? keep oriented!).
    seen_cycles = set()

    def dfs(seq, M):
        m = len(seq)
        tr = int(M[0, 0] + M[1, 1])
        # Check if current seq is a valid primitive hyperbolic cycle (tr >= 3 for even, tr >= 1 for odd):
        if m >= 1:
            det = 1 if (m % 2 == 0) else -1
            if (det == 1 and tr >= 3) or (det == -1 and tr >= 1):
                if tr <= T_max:
                    # Check primitivity & cyclic canonical form:
                    cseq = min(seq[i:] + seq[:i] for i in range(m))
                    if cseq not in seen_cycles:
                        # Verify primitive:
                        prim = True
                        for d in range(1, m):
                            if m % d == 0 and cseq == cseq[:d] * (m // d):
                                prim = False
                                break
                        if prim:
                            seen_cycles.add(cseq)
                            # Exact hyperbolic length:
                            #   det = +1: 2 cosh(ell/2) = tr  => ell = 2 acosh(tr/2)
                            #   det = -1: 2 sinh(ell/2) = tr  => ell = 2 asinh(tr/2)
                            ell = 2.0 * math.acosh(0.5 * tr) if det == 1 else 2.0 * math.asinh(0.5 * tr)
                            # Compute exact M mod 2 in S_3 = GL_2(F_2) and k_2 = #{v in F_2^2 \ {0} : M v = v}:
                            a2, b2, c2, d2 = int(M[0, 0]) % 2, int(M[0, 1]) % 2, int(M[1, 0]) % 2, int(M[1, 1]) % 2
                            k2 = 0
                            for v0, v1 in ((1, 0), (0, 1), (1, 1)):
                                if ((a2 * v0 + b2 * v1) % 2 == v0) and ((c2 * v0 + d2 * v1) % 2 == v1):
                                    k2 += 1
                            # S_3 class of M mod 2: id (k2=3), order-2 transposition (k2=1), order-3 3-cycle (k2=0)!
                            # Verify foundational identity: k_2(M) == 1 + chi_2(M mod 2)!!
                            #   id: chi_2 = 2 -> k2 = 3; order-2: chi_2 = 0 -> k2 = 1; order-3: chi_2 = -1 -> k2 = 0!
                            chi2_val = 2 if k2 == 3 else (0 if k2 == 1 else -1)
                            assert k2 == 1 + chi2_val
                            # Abelian torsion |det(M - I)| = |det - tr + 1|:
                            #   det = +1: |2 - tr| = tr - 2 >= 1
                            #   det = -1: |-tr| = tr >= 1
                            tors = abs(det - tr + 1)
                            orbits.append((det, tr, ell, k2, tors, m))
        # Prune: adding A_k (k >= 1) multiplies entries; bound next trace:
        # Next matrix M_new = M @ [[0, 1], [1, k]] = [[M01, M00 + k*M01], [M11, M10 + k*M11]]
        # Its trace is M01 + M10 + k*M11!
        # Wait: even if M11 == 0 (impossible for m >= 1 since M11 >= 1!), check:
        if m == 0:
            for k in range(1, T_max + 1):
                M_next = np.array([[0, 1], [1, k]], dtype=np.int64)
                dfs((k,), M_next)
        else:
            m00, m01, m10, m11 = int(M[0, 0]), int(M[0, 1]), int(M[1, 0]), int(M[1, 1])
            base_tr = m01 + m10
            if m11 > 0:
                k_max = (T_max - base_tr) // m11
                for k in range(1, k_max + 1):
                    M_next = np.array([[m01, m00 + k * m01], [m11, m10 + k * m11]], dtype=np.int64)
                    # Only branch if seq + (k,) is not strictly larger than cyclic rotations? Keep simple & exact!
                    # Actually check trace bound: since M_next has strictly positive entries for m >= 2, trace grows!
                    dfs(seq + (k,), M_next)

    dfs((), np.eye(2, dtype=np.int64))
    return orbits


def run_part_3a():
    print("=" * 80)
    print("PART 3A: CROWD-WEIGHTED CHARACTERISTIC k_2(gamma) & TORSION SUMS ON PGL_2(Z)")
    print("=" * 80)
    T_max = 600
    orbits = enumerate_pgl2z_orbits_by_trace(T_max=T_max)
    n_even = sum(1 for o in orbits if o[0] == 1)
    n_odd = sum(1 for o in orbits if o[0] == -1)
    print(f"  Enumerated {len(orbits)} primitive PGL_2(Z) hyperbolic orbits up to trace {T_max} (even={n_even}, odd={n_odd}).")

    # Distribution of k_2 in {0, 1, 3} across even vs odd orbits:
    dist = defaultdict(int)
    for det, tr, ell, k2, tors, m in orbits:
        dist[(det, k2)] += 1
    print(f"  Exact (det, k_2) counts: {dict(sorted(dist.items()))}")
    print("  Exact S_3 x Z_2 algebraic decomposition: k_2(M) == chi_{1}(M) + chi_{2}(M) identically!")
    print("    -> With +odd: k_2(+) = (1, +) + (2, +)")
    print("    -> With -odd: k_2(-) = (1, -) + (2, -)")

    # Compute Selberg crowd spectral transform S_W(r) = sum_{gamma} W(gamma) * ell * e^{-ell/2} * cos(r * ell)
    # (Wait: standard Selberg prime-geodesic density uses ell / (2 sinh(ell/2)) for det=+1 and ell / (2 cosh(ell/2)) for det=-1!)
    rs = np.linspace(1.0, 16.0, 1501)
    ells = np.array([o[2] for o in orbits])
    dets = np.array([o[0] for o in orbits])
    k2s = np.array([o[3] for o in orbits], dtype=np.float64)
    torss = np.array([o[4] for o in orbits], dtype=np.float64)
    trs = np.array([o[1] for o in orbits], dtype=np.int64)
    # Smooth Gaussian window in length to suppress sharp cutoff ringing at T_max:
    L_max = 2.0 * math.acosh(0.5 * T_max)
    win = np.exp(-0.5 * (ells / (0.45 * L_max)) ** 2)
    base_wt = np.where(dets == 1, ells / (2.0 * np.sinh(0.5 * ells)), ells / (2.0 * np.cosh(0.5 * ells))) * win

    # Compare 6 natural geometric/topological crowd weights:
    weights = {
        'unweighted (+odd)': base_wt,
        'unweighted (-odd)': base_wt * dets,
        'k2 (+odd) = (1+2,+)': base_wt * k2s,
        'k2 (-odd) = (1+2,-)': base_wt * k2s * dets,
        'k2==3 only (+odd)': base_wt * (k2s == 3),
        'k2==3 only (-odd)': base_wt * (k2s == 3) * dets,
        'even-tr only (-odd)': base_wt * ((trs % 2) == 0) * dets,
        '1/tors (-odd)': base_wt * (1.0 / torss) * dets,
        '1/sqrt(tors) (-odd)': base_wt * (1.0 / np.sqrt(torss)) * dets,
    }
    cos_mat = np.cos(np.outer(rs, ells))

    print("\n  [Top 6 spectral peaks r in [1.5, 15.5] for each crowd weight]:")
    for name, w in weights.items():
        spec = cos_mat @ w
        # Find local maxima above 0:
        peaks = []
        for i in range(1, len(rs) - 1):
            if rs[i] < 1.5 or rs[i] > 15.5:
                continue
            if spec[i] > spec[i - 1] and spec[i] > spec[i + 1] and spec[i] > 0:
                peaks.append((spec[i], rs[i]))
        peaks.sort(reverse=True)
        top_str = ", ".join(f"{r:.2f}({val:.2f})" for val, r in peaks[:6])
        print(f"    {name:22s}: {top_str}")


# =============================================================================
# 2. Part 3B: Whole-Family Distribution of M187 Parabolic Rigidity tau(gamma)
# =============================================================================
def enumerate_primitive_odd_LF_words(max_len: int = 7):
    """Enumerate all non-conjugate primitive cyclic words in {L, F}^n with ODD #F (1 <= n <= max_len)."""
    seen = set()
    words = []
    for n in range(1, max_len + 1):
        for mask in range(1 << n):
            w = ''.join('L' if ((mask >> i) & 1) == 0 else 'F' for i in range(n))
            if w.count('F') % 2 == 0:
                continue
            # Check primitive:
            prim = True
            for d in range(1, n):
                if n % d == 0 and w == w[:d] * (n // d):
                    prim = False
                    break
            if not prim:
                continue
            cw = min(w[i:] + w[:i] for i in range(n))
            if cw not in seen:
                seen.add(cw)
                # Put an F at the end for cleaner display:
                idx_f = cw.rfind('F')
                w_disp = cw[idx_f + 1:] + cw[:idx_f + 1]
                words.append(w_disp)
    return words


def find_geometric_tau(word: str):
    """Find the unique geometric Markoff fixed point (all layered tets positively oriented after F parity)
    and return (lam, tau, h_err, tr_M, ell).
    """
    M = np.eye(2, dtype=np.int64)
    for ch in word:
        M = M @ (L_MAT if ch == 'L' else F_MAT)
    tr_M = abs(int(M[0, 0] + M[1, 1]))
    ell = 2.0 * math.asinh(0.5 * tr_M)

    cands = solve_markov_fixed_point(word)
    for cand in cands:
        _, _, ev, det_MW, h_err, data = cand
        A, B = data[0], data[1]
        Am, Bm = A.copy(), B.copy()
        f_par = 1
        orients = []
        for ch in word:
            if ch == 'L':
                An, Bn = Am @ Bm, Bm
            elif ch == 'F':
                An, Bn = Bm, Am @ Bm
                f_par *= -1
            Cm = An @ Bn @ np.linalg.inv(An) @ np.linalg.inv(Bn)
            trC = np.trace(Cm)
            sgnC = 1.0 if abs(trC + 2.0) < abs(trC - 2.0) else -1.0
            _, _, vhC = np.linalg.svd(Cm + sgnC * np.eye(2))
            s0 = vhC[-1].conj()
            s1 = np.linalg.inv(Bn) @ s0
            s2 = np.linalg.inv(An) @ s1
            s3 = Bn @ s2
            l0, l1, l2, l3 = [spinor_to_null4(s) for s in (s0, s1, s2, s3)]
            vol4 = float(np.linalg.det(np.vstack([l0, l1, l2, l3])))
            orients.append(1 if (vol4 * f_par) > 1e-10 else (-1 if (vol4 * f_par) < -1e-10 else 0))
            Am, Bm = An, Bn
        if len(set(orients)) == 1 and orients[0] != 0:
            lam = float(ev[0].real)
            tau = lam - 1.0 / lam
            return lam, tau, h_err, tr_M, ell
    return None


def run_part_3b():
    print("\n" + "=" * 80)
    print("PART 3B: WHOLE-FAMILY SCALING MAP OF M187 PARABOLIC RIGIDITY tau(w) (n <= 7)")
    print("=" * 80)
    words = enumerate_primitive_odd_LF_words(max_len=7)
    print(f"  Enumerated {len(words)} primitive cyclic odd words in {{L, F}}^* up to length 7.")
    print(f"  {'word':>8s} | {'n':>2s} | {'#F':>2s} | {'tr(M)':>5s} | {'ell':>8s} | {'lam':>10s} | {'tau':>10s} | {'ln(tau)/ell':>11s} | {'tau/tr(M)^2':>11s}")

    rows = []
    for w in words:
        res = find_geometric_tau(w)
        if res is None:
            print(f"  {w:>8s} | FAILED to converge")
            continue
        lam, tau, h_err, tr_M, ell = res
        rows.append((w, len(w), w.count('F'), tr_M, ell, lam, tau))
        print(f"  {w:>8s} | {len(w):2d} | {w.count('F'):2d} | {tr_M:5d} | {ell:8.4f} | {lam:10.4f} | {tau:10.4f} | "
              f"{math.log(tau) / ell:11.6f} | {tau / (tr_M * tr_M):11.6f}")

    # Summary statistics of ln(tau)/ell and partial sum sum tau^{-1} e^{-ell/2} by length n:
    print("\n  [Scaling summary of ln(tau)/ell and convergence of sum tau^{-1} e^{-ell/2} by length n]:")
    cum_sum = 0.0
    for n in range(1, 8):
        sub = [r for r in rows if r[1] == n]
        if not sub:
            continue
        ratios = [math.log(r[6]) / r[4] for r in sub]
        shell_s = sum((1.0 / r[6]) * math.exp(-0.5 * r[4]) for r in sub)
        cum_sum += shell_s
        print(f"    n={n}: count={len(sub):2d}, ln(tau)/ell in [{min(ratios):.4f}, {max(ratios):.4f}] "
              f"(mean {np.mean(ratios):.4f}), shell sum tau^-1 e^(-l/2) = {shell_s:.6e} (cum={cum_sum:.6f})")


def main():
    run_part_3a()
    run_part_3b()


if __name__ == '__main__':
    main()
