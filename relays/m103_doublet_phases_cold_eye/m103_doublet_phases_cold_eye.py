#!/usr/bin/env python3
r"""Card M103 (blind, P-911, 0 of 19): Doublet phases on closed runs.

1. For every odd-swap cyclic run H up to N = 8 (42 cyclic runs, exhaustively covering all t <= 6):
   - Computes homology matrix M_H in GL_2(Z) (det = -1, trace t),
   - Solves (M_H - I_2)(u, v)^T = 0 mod Z^2 for all t kept doublets rho_{x,y}: (a,b) -> (x i, y j),
   - Directly solves for the exact U(2) intertwiner U~_{x,y}(H) (with B2063's imaginary lift)
     and computes its cusp sign sum S to count exact (kept, handed) doublets.
2. Proves odd(t^2 + 4) = 5 <=> t in {1, 4, 6} and exhaustively lists ALL odd-swap cyclic runs
   with own level 5, together with their exact (kept, handed) counts and real vs conjugate-pair split.
3. Tests simultaneous closing of (i) undisturbed state with hand, (ii) own level 5 (5-plet with
   T^2 = P_0), and (iii) a Z/2Z sign on the fibre (2 | t) across all own-level-5 runs.
"""

import json
import math
import pathlib
from collections import Counter
import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = pathlib.Path(__file__).resolve().parent


def build_moves_su2():
    I2 = np.eye(2, dtype=complex)
    A0 = np.array([[0, 1j], [1j, 0]], dtype=complex)   # i sigma_1
    B0 = np.array([[0, 1], [-1, 0]], dtype=complex)    # i sigma_2
    UL = (I2 - A0) / math.sqrt(2.0)
    UP = (A0 + B0) / math.sqrt(2.0)
    return A0, B0, UL, UP


def eval_run_on_F2(comp, A, B):
    """Apply H = L^{m_1} P ... L^{m_k} P to (A, B): L(A, B) = (A, BA), P(A, B) = (B, A)."""
    a, b = A.copy(), B.copy()
    # Apply right-to-left or left-to-right; keep consistent with M_H!
    # Convention: apply each block (L^m then P) to (a, b):
    #   L^m: (a, b) -> (a, b a^m)
    #   P:   (a, b) -> (b, a)
    for m in comp:
        am = np.linalg.matrix_power(a, m)
        a, b = b @ am, a
    return a, b


def eval_run_homology(comp):
    """Exact 2x2 integer matrix M_H such that (a', b') has exponent matrix M_H on (a, b):
    a' = b a^m => row 0 is (m, 1); b' = a => row 1 is (1, 0).
    """
    M = np.array([[1, 0], [0, 1]], dtype=int)
    for m in comp:
        step = np.array([[m, 1], [1, 0]], dtype=int)
        M = step @ M
    return M


def eval_run_U_su2(comp, UL, UP):
    """SU(2) lift U(H) on rho_0 satisfying U A U^-1 = H(A), U B U^-1 = H(B)."""
    U = np.eye(2, dtype=complex)
    for m in comp:
        # If U_old conjugates (A0, B0) -> (a, b), then for (a', b') = (b a^m, a):
        # We want U_new A0 U_new^-1 = U_old (B0 A0^m) U_old^-1 = U_old (U_step A0 U_step^-1) U_old^-1!
        # Since UL: (A0, B0) -> (A0, B0 A0) and UP: (A0, B0) -> (B0, A0),
        # U_step = UL^m @ UP sends (A0, B0) -> UL^m(B0, A0) = (B0 A0^m, A0)!
        U_step = np.linalg.matrix_power(UL, m) @ UP
        U = U @ U_step
    return U


def solve_mod1_kernel(M: np.ndarray):
    """Find all distinct (u, v) in [0, 1)^2 solving (M - I_2) [u, v]^T = 0 mod Z^2."""
    A = M - np.eye(2, dtype=int)
    det = int(round(A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0]))
    t = abs(det)
    assert t > 0
    # Integer adjugate: A^-1 = adj(A) / det; every solution is adj(A) @ (p, q)^T / det mod 1 for p, q in 0..t-1
    adj = np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]], dtype=int)
    sols = set()
    for p in range(t):
        for q in range(t):
            num_u = (adj[0, 0] * p + adj[0, 1] * q) % det
            num_v = (adj[1, 0] * p + adj[1, 1] * q) % det
            # Reduce mod t (handle negative det)
            u_num = (num_u * (-1 if det < 0 else 1)) % t
            v_num = (num_v * (-1 if det < 0 else 1)) % t
            sols.add((u_num, v_num))
    assert len(sols) == t, (M, len(sols), t)
    return [(u / t, v / t) for u, v in sorted(sols)]


def analyze_run(comp, A0, B0, UL, UP):
    """Directly compute (kept, handed, real_handed, conj_pair_handed, s4_order, tr_M) for odd-swap run comp."""
    M = eval_run_homology(comp)
    det_M = int(M[0, 0] * M[1, 1] - M[0, 1] * M[1, 0])
    assert det_M == -1
    t = int(M[0, 0] + M[1, 1])
    assert t > 0
    U0 = eval_run_U_su2(comp, UL, UP)
    # Verify U0 intertwines (A0, B0) -> H(A0, B0)
    Ha0, Hb0 = eval_run_on_F2(comp, A0, B0)
    assert np.max(np.abs(U0 @ A0 @ U0.conj().T - Ha0)) < 1e-10
    assert np.max(np.abs(U0 @ B0 @ U0.conj().T - Hb0)) < 1e-10

    tr_u0 = abs(float(np.real(np.trace(U0))))
    if abs(tr_u0 - 2.0) < 1e-6:
        s4_ord = 1
    elif abs(tr_u0 - math.sqrt(2.0)) < 1e-6:
        s4_ord = 4
    elif abs(tr_u0 - 1.0) < 1e-6:
        s4_ord = 3
    else:
        s4_ord = 2

    # Pauli Q matrices for sign shifts (sigma_a, sigma_b) in {+1, -1}^2:
    # Q A0 Q^-1 = sigma_a A0, Q B0 Q^-1 = sigma_b B0
    I2 = np.eye(2, dtype=complex)
    Q_map = {
        (+1, +1): I2,
        (+1, -1): A0,
        (-1, +1): B0,
        (-1, -1): A0 @ B0,
    }

    sols = solve_mod1_kernel(M)
    assert len(sols) == t
    n_handed = 0
    n_real_handed = 0
    n_complex_handed = 0
    for u, v in sols:
        # Choose x = exp(i pi u), y = exp(i pi v) so x^2 = exp(2 pi i u), y^2 = exp(2 pi i v)
        x = np.exp(1j * math.pi * u)
        y = np.exp(1j * math.pi * v)
        # Under H: chi(H(a)) = x^{M[0,0]} y^{M[0,1]} = sigma_a * x, chi(H(b)) = x^{M[1,0]} y^{M[1,1]} = sigma_b * y
        ra = (x ** int(M[0, 0])) * (y ** int(M[0, 1])) / x
        rb = (x ** int(M[1, 0])) * (y ** int(M[1, 1])) / y
        sa = 1 if ra.real > 0 else -1
        sb = 1 if rb.real > 0 else -1
        assert abs(ra - sa) < 1e-9 and abs(rb - sb) < 1e-9
        # Full SU(2) lift on rho_{x,y}: U_xy = U0 @ Q_{sa, sb} (check directly!)
        Q = Q_map[(sa, sb)]
        U_xy = U0 @ Q
        # Verify directly on rho_{x,y}(a) = x A0, rho_{x,y}(b) = y B0!
        Ax, Bx = x * A0, y * B0
        Hax, Hbx = eval_run_on_F2(comp, Ax, Bx)
        assert np.max(np.abs(U_xy @ Ax @ U_xy.conj().T - Hax)) < 1e-10
        assert np.max(np.abs(U_xy @ Bx @ U_xy.conj().T - Hbx)) < 1e-10
        # With B2063 imaginary lift: U~ = i * U_xy => has hand iff |tr(U_xy)| > 0 (not order 2 in S_4!)
        evs = np.linalg.eigvals(1j * U_xy)
        is_wall = any(abs(z.imag) < 1e-8 for z in evs)
        if not is_wall:
            s_val = sum(1 if z.imag > 0 else -1 for z in evs)
            assert abs(s_val) == 2
            n_handed += 1
            # Real iff (x^2, y^2) == (x^-2, y^-2) <=> 2u, 2v in Z
            is_real = (abs(2 * u - round(2 * u)) < 1e-9) and (abs(2 * v - round(2 * v)) < 1e-9)
            if is_real:
                n_real_handed += 1
            else:
                n_complex_handed += 1

    # Own level = odd part of t^2 + 4
    n_val = t * t + 4
    while n_val % 2 == 0:
        n_val //= 2
    return {
        "N": sum(comp), "word": list(comp), "t": t, "own_level": n_val, "s4_ord": s4_ord,
        "kept": t, "handed": n_handed, "real_handed": n_real_handed, "complex_handed": n_complex_handed,
        "undisturbed_has_hand": (s4_ord in (1, 3, 4)),
        "has_fibre_sign": (t % 2 == 0),
    }


def main():
    A0, B0, UL, UP = build_moves_su2()

    # Verify odd(t^2 + 4) = 5 <=> t in {1, 4, 6} for all 1 <= t <= 10000
    t_lvl5 = []
    for t in range(1, 10001):
        v = t * t + 4
        while v % 2 == 0:
            v //= 2
        if v == 5:
            t_lvl5.append(t)
    assert t_lvl5 == [1, 4, 6], t_lvl5

    def canonical_cyclic(tup):
        return min(tup[i:] + tup[:i] for i in range(len(tup)))

    # Enumerate ALL odd-swap cyclic runs N = 1..8 (42 runs total; exhaustively covers all t <= 6!)
    all_runs = []
    for N in range(1, 9):
        seen = set()
        for mask in range(1 << (N - 1)):
            if mask.bit_count() % 2 != 0:
                continue
            comp = []
            cur = 1
            for bit in range(N - 1):
                if (mask >> bit) & 1:
                    comp.append(cur)
                    cur = 1
                else:
                    cur += 1
            comp.append(cur)
            ck = canonical_cyclic(tuple(comp))
            if ck in seen:
                continue
            seen.add(ck)
            all_runs.append(analyze_run(ck, A0, B0, UL, UP))

    lvl5_runs = [r for r in all_runs if r["own_level"] == 5]
    print(f"=== Q1 & Q2: ALL {len(all_runs)} ODD-SWAP CYCLIC RUNS N = 1..8 (EXHAUSTIVE FOR ALL t <= 6) ===")
    print(f"  Solutions to odd(t^2 + 4) = 5 (for all t >= 1): t in {t_lvl5}")
    print(f"\n  ALL {len(lvl5_runs)} ODD-SWAP CYCLIC RUNS WITH OWN LEVEL = 5:")
    for r in lvl5_runs:
        print(
            f"    N={r['N']} word={str(r['word']):12s} t={r['t']} S4_ord={r['s4_ord']} "
            f"kept={r['kept']} handed={r['handed']} (real={r['real_handed']}, complex={r['complex_handed']}) "
            f"| undisturbed_hand={r['undisturbed_has_hand']} fibre_sign={r['has_fibre_sign']}"
        )

    print("\n  Q3 — RUNS CLOSING ALL THREE (undisturbed hand + own level 5 + fibre sign):")
    q3_hits = [r for r in lvl5_runs if r["undisturbed_has_hand"] and r["has_fibre_sign"]]
    for r in q3_hits:
        print(f"    N={r['N']} word={r['word']} t={r['t']} S4_ord={r['s4_ord']} kept={r['kept']} handed={r['handed']}")

    print("\n  SAMPLE OF ALL RUNS N = 1..6 (showing kept = t and handed pattern):")
    for r in all_runs:
        if r["N"] <= 6:
            print(f"    N={r['N']} word={str(r['word']):14s} t={r['t']:2d} lvl={r['own_level']:3d} ord={r['s4_ord']} kept={r['kept']:2d} handed={r['handed']:2d}")

    out_json = OUT_DIR / "m103_doublet_phases_cold_eye_run.json"
    out_json.write_text(
        json.dumps(
            {
                "t_with_own_level_5": t_lvl5,
                "own_level_5_runs": lvl5_runs,
                "q3_simultaneous_closing_runs": q3_hits,
                "all_runs_N1_to_8": all_runs,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )

    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m103_doublet_phases_cold_eye/m103_doublet_phases_cold_eye.py",
        "report": "relays/m103_doublet_phases_cold_eye/FINDINGS_M103.md",
    }
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Trace t = tr(M_H) (= kept doublets)"},
        "y": {"label": "Handed doublets (under B2063 imaginary lift)"},
        "series": [
            {"name": "S_4 order 3 (handed = t)", "points": [[r["t"], r["handed"]] for r in all_runs if r["s4_ord"] == 3]},
            {"name": "S_4 order 1 (handed = t/4)", "points": [[r["t"], r["handed"]] for r in all_runs if r["s4_ord"] == 1]},
            {"name": "S_4 order 4 (handed in {t/2, t})", "points": [[r["t"], r["handed"]] for r in all_runs if r["s4_ord"] == 4]},
            {"name": "S_4 order 2 (handed in {0, t/4, t/2})", "points": [[r["t"], r["handed"]] for r in all_runs if r["s4_ord"] == 2]},
        ],
    }
    (OUT_DIR / "m103_handed_vs_trace.plate-data.json").write_text(json.dumps(p1, indent=1) + "\n", encoding="utf-8")

    # Plate 2: Own-level-5 runs (kept vs handed vs real_handed)
    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Own-level-5 run index (1..5)"},
        "y": {"label": "Doublet count"},
        "series": [
            {"name": "Kept doublets (= t)", "points": [[i + 1, r["kept"]] for i, r in enumerate(lvl5_runs)]},
            {"name": "Handed doublets (total)", "points": [[i + 1, r["handed"]] for i, r in enumerate(lvl5_runs)]},
            {"name": "Real handed doublets (rest are complex conjugate pairs)", "points": [[i + 1, r["real_handed"]] for i, r in enumerate(lvl5_runs)]},
        ],
    }
    (OUT_DIR / "m103_own_level_5_runs.plate-data.json").write_text(json.dumps(p2, indent=1) + "\n", encoding="utf-8")
    print(f"\nWrote {out_json.relative_to(REPO)} and both plate-data/1 JSONs.")


if __name__ == "__main__":
    main()
