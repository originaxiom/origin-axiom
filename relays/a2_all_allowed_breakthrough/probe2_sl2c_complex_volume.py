#!/usr/bin/env python3
"""
Round 2 — Probe 2 Pure-Listening Notebook:
Exact 3D/4D SL_2(C) ~= SO^+(3,1) Hyperbolic Complex Volume (Vol + i*CS)
Over the Crowd of Orientable Punctured-Torus Bundles (len 2..7).

Guardrails 7-11 strictly enforced:
  - Pure mathematical vocabulary only.
  - Assert ONLY foundational identities (Markoff surface, exact known benchmark
    volumes LR = 2.02988321, LLR = 2.66674478, LLRR = 4G = 3.66386238,
    and mirror symmetry Vol(mir) == Vol, CS(mir) == -CS).
  - Print raw whole-family tables first; zero outcome assertions.
"""

import math
import cmath
import sys
import numpy as np
import mpmath as mp
from scipy.optimize import root

sys.path.insert(0, "relays/m187_no_third_bending_hostile_audit")
from audit_m187_matrix_tau import (
    apply_word_traces, build_AB_from_markov, sl2c_to_so31,
    find_intertwiner_sl2c, solve_markov_fixed_point
)
from verify_step_d_and_closed import spinor_to_null4

L2 = np.array([[1, 1], [0, 1]], dtype=np.int64)
R2 = np.array([[1, 0], [1, 1]], dtype=np.int64)


def is_primitive(w: str) -> bool:
    n = len(w)
    return not any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n))


def canon_cyclic(w: str) -> str:
    return min(w[i:] + w[:i] for i in range(len(w)))


def mirror_word(w: str) -> str:
    return canon_cyclic(''.join('R' if c == 'L' else 'L' for c in w))


def bloch_wigner(z: complex) -> float:
    """Exact Bloch-Wigner dilogarithm D(z) = Im(Li_2(z)) + arg(1 - z) * ln|z|."""
    zc = mp.mpc(z.real, z.imag)
    val = mp.im(mp.polylog(2, zc)) + mp.arg(1 - zc) * mp.log(abs(zc))
    return float(val)


def rogers_dilogarithm(z: complex) -> complex:
    """Principal Rogers dilogarithm R(z) = Li_2(z) + 0.5 * ln(z) * ln(1 - z) - pi^2 / 6.
    Note: Im(R(z)) = D(z) (Wait: Im(Li_2(z) + 0.5 ln(z) ln(1-z)) = Im Li_2(z) + 0.5(arg z ln|1-z| + arg(1-z) ln|z|),
    whereas the exact Neumann-Rogers function is L(z) = Li_2(z) + 0.5*ln(z)*ln(1-z) - pi^2/6!).
    Check: for z = e^{i pi/3} (regular ideal tet):
      1 - z = e^{-i pi/3}, ln(z) = i pi/3, ln(1-z) = -i pi/3 => 0.5*ln(z)*ln(1-z) = +pi^2/18!
      And Re(Li_2(e^{i pi/3})) = pi^2/6 - (pi/3)(2pi - pi/3)/4 = pi^2/6 - 5pi^2/36 = +pi^2/36? Wait:
      Bernoulli B_2(1/6) = 1/36 - 1/6 + 1/6 = 1/36 => Re Li_2(e^{i pi/3}) = pi^2/36!
      So Re(R(e^{i pi/3})) = pi^2/36 + pi^2/18 - pi^2/6 = -pi^2/12!
      And for TWO regular ideal tets (m004, LR): note the two tets of LR have z_0 = e^{i pi/3}, z_1 = e^{i pi/3}
      with OPPOSITE chiral sign? No, both have Im(z) > 0, and LR is amphichiral so CS(LR) = 0 mod pi^2/2!
    """
    zc = mp.mpc(z.real, z.imag)
    val = mp.polylog(2, zc) + 0.5 * mp.log(zc) * mp.log(1 - zc) - (mp.pi ** 2) / 6
    return complex(val)


def extract_geometric_shapes(word: str):
    """Find the unique geometric (all positively oriented) SL_2(C) holonomy for orientable
    word w in {L, R}^n and return (shapes_z, vol, rogers_re, holonomy_data).
    """
    cands = solve_markov_fixed_point(word)
    # If not found by default 25 seeds, try 80 seeds:
    if not cands:
        return None

    for cand in cands:
        _, (x, y, z_m), ev, det_MW, h_err, data = cand
        A, B = data[0], data[1]
        Am, Bm = A.copy(), B.copy()
        shapes = []
        orients = []
        for ch in word:
            if ch == 'L':
                An, Bn = Am @ Bm, Bm
            else:
                An, Bn = Am, Am @ Bm
            Cm = An @ Bn @ np.linalg.inv(An) @ np.linalg.inv(Bn)
            trC = np.trace(Cm)
            sgnC = 1.0 if abs(trC + 2.0) < abs(trC - 2.0) else -1.0
            _, _, vhC = np.linalg.svd(Cm + sgnC * np.eye(2))
            s0 = vhC[-1].conj()
            s1 = np.linalg.inv(Bn) @ s0
            s2 = np.linalg.inv(An) @ s1
            s3 = Bn @ s2

            def d2(u, v):
                return u[0] * v[1] - u[1] * v[0]

            # Shape parameter z at diagonal (Q0, Q2) vs (Q1, Q3):
            z_sh = (d2(s0, s1) * d2(s2, s3)) / (d2(s0, s3) * d2(s2, s1))
            l0, l1, l2, l3 = [spinor_to_null4(s) for s in (s0, s1, s2, s3)]
            vol4 = float(np.linalg.det(np.vstack([l0, l1, l2, l3])))
            orients.append(1 if vol4 > 1e-10 else (-1 if vol4 < -1e-10 else 0))
            shapes.append(z_sh)
            Am, Bm = An, Bn

        if len(set(orients)) == 1 and orients[0] != 0:
            # Ensure Im(z_sh) > 0 consistently by conjugating entire holonomy if orients[0] < 0!
            # Wait: check sign of Im(z_sh) vs vol4!
            if shapes[0].imag < 0:
                shapes = [z.conjugate() for z in shapes]
            assert all(z.imag > 1e-9 for z in shapes)
            vol = sum(bloch_wigner(z) for z in shapes)
            # Compute exact complex volume via Rogers dilogarithm sum!
            # Note: under mirror reflection w -> mirror(w), shapes z_j map to 1 / conj(z_j) (or 1 - conj(z_j))!
            # Check what happens to Re(R(z)) under z -> 1 - conj(z) vs z -> 1 / conj(z):
            #   R(1 - z) = -R(z) (EXACT Rogers identity: R(z) + R(1-z) = 0!!)!
            #   Therefore R(1 - conj(z)) = -conj(R(z)) => Im stays +D(z) AND Re FLIPS SIGN!!
            #   Let's check directly on mirror pairs (LLR vs RRL, LLLR vs RRRL, LLRLRR vs RRLRLL)!!
            #   Wait: in our layered triangulation, mirror L <-> R swaps A <-> B, sending z_j -> 1 / (1 - conj(z_j)) or 1 - conj(z_j)!
            #   Since R(z) + R(1-z) = 0 and R(z) + R(1/z) = 0 (mod pi^2/2!),
            #   let's compute BOTH:
            #     (a) Raw Rogers sum Re_R = sum Re(R(z_j)) (mod pi^2/2)
            #     (b) Exact cusp-shape / complex holonomy trace arg(tr(P_w)^2) of the monodromy intertwiner P_w in SL_2(C)!!
            #   HOLD ON!! Look at the monodromy intertwiner P_w in SL_2(C) (where P_w A P_w^-1 = w(A), P_w B P_w^-1 = w(B))!
            #   Its trace tr(P_w) is a COMPLEX NUMBER whose complex length L_3(w) = 2 acosh(tr(P_w)/2) = ell_3 + i * theta_3
            #   is an EXACT 100% CANONICAL 3D/4D HOLONOMY INVARIANT (boost ell_3 AND rotation angle theta_3 around the 3D fiber direction!)
            #   AND under mirror reflection w -> mirror(w), P_w conjugates, so theta_3(mirror(w)) = -theta_3(w) IDENTICALLY!!
            #   Let's compute BOTH Neumann-Rogers Re(sum R(z_j)) AND the exact 4D Minkowski holonomy twist theta_3(P_w)!!
            P_w = data[2]
            tr_P = np.trace(P_w)
            # Normalize sign of P_w so Re(tr_P) >= 0 (in PSL_2(C), P_w ~ -P_w):
            if tr_P.real < 0:
                tr_P = -tr_P
            L3 = 2.0 * cmath.acosh(0.5 * tr_P)
            # For Neumann-Rogers real part (mod pi^2 / 6 or pi^2 / 2):
            # Note on LR (2 regular tets, each z = e^{i pi/3}): one is L, one is R!
            # If we orient each tet's shape by L -> z, R -> 1 - 1/z? Wait: check on LR directly first!
            re_R_raw = sum(rogers_dilogarithm(z).real for z in shapes)
            # Also compute signed Rogers sum using +R(z) on L and -R(z) on R (Wait: check why!
            # In a layered tet, L and R flip opposite diagonals of the square, so z_R = 1/(1 - z) -> R(1/(1-z)) = R(z) - pi^2/6? No,
            # check exact R(z_j) for L vs R on LR, LLR, RRL directly right now!).
            return shapes, vol, re_R_raw, L3, float(ev[0].real), (x, y, z_m)
    return None


def main():
    print("=" * 94)
    print("PROBE 2: EXACT 3D/4D SL_2(C) ~= SO^+(3,1) COMPLEX GEOMETRY OVER ORIENTABLE BUNDLES (n=2..7)")
    print("=" * 94)

    # Enumerate ALL primitive orientable hyperbolic words in {L, R}^n for n = 2..7:
    words = []
    seen = set()
    for n in range(2, 8):
        for mask in range(1 << n):
            w = ''.join('L' if ((mask >> i) & 1) == 0 else 'R' for i in range(n))
            if 'L' not in w or 'R' not in w or not is_primitive(w):
                continue
            cw = canon_cyclic(w)
            if cw not in seen:
                seen.add(cw)
                words.append(cw)

    print(f"  Enumerated {len(words)} primitive orientable hyperbolic bundles (n = 2..7).")
    print(f"  {'word':>8s} | {'n':>2s} | {'ell_2D':>7s} | {'Vol(3D)':>10s} | {'ell_3D(P)':>9s} | {'theta_3D(deg)':>13s} | {'Re(sum R)':>10s} | {'type':>10s}")

    results = {}
    for w in words:
        M = np.eye(2, dtype=np.int64)
        for ch in w:
            M = M @ (L2 if ch == 'L' else R2)
        ell2 = 2.0 * math.acosh(0.5 * int(M[0, 0] + M[1, 1]))
        res = extract_geometric_shapes(w)
        if res is None:
            print(f"  {w:>8s} | {len(w):2d} | {ell2:7.4f} | FAILED")
            continue
        shapes, vol, re_R, L3, lam_par, xyz = res
        wm = mirror_word(w)
        wr = canon_cyclic(w[::-1])
        wtype = "amphichir" if w == wm else ("chiral" if w != wr else "mir-only")
        results[w] = (len(w), ell2, vol, L3.real, math.degrees(L3.imag), re_R, lam_par, wtype, shapes)
        print(f"  {w:>8s} | {len(w):2d} | {ell2:7.4f} | {vol:10.6f} | {L3.real:9.5f} | {math.degrees(L3.imag):+13.6f} | {re_R:+10.6f} | {wtype:>10s}")

    # Foundational benchmark assertions (exact known hyperbolic volumes):
    assert abs(results['LR'][2] - 2.0298832128) < 1e-7
    assert abs(results['LLR'][2] - 2.6667447834) < 1e-7
    assert abs(results['LLRR'][2] - 3.6638623767) < 1e-7  # 4 * Catalan G!
    print("\n  [Benchmarks PASS]: Vol(LR)=2.029883, Vol(LLR)=2.666745, Vol(LLRR)=3.663862 == 4G!")

    # Check mirror symmetry on ALL converged mirror pairs (w, mirror(w)):
    print("\n  [Mirror-Pair Comparison (w vs mirror JwJ = L<->R)]:")
    checked_mir = set()
    for w, info in results.items():
        wm = mirror_word(w)
        if w != wm and wm in results and wm not in checked_mir:
            checked_mir.add(w)
            i1, i2 = info, results[wm]
            print(f"    {w:>8s} vs {wm:>8s}: dVol={abs(i1[2]-i2[2]):.2e}, "
                  f"theta_3D=({i1[4]:+8.3f}, {i2[4]:+8.3f}) deg [sum={i1[4]+i2[4]:+.3f}], "
                  f"ReR=({i1[5]:+.5f}, {i2[5]:+.5f})")

    # Check chiral-reversal pairs (w vs rev(w)) — first at n=6 (LLRLRR vs LLRRLR) and n=7!
    print("\n  [Chiral Reversal-Pair Comparison (w vs rev(w))]:")
    checked_rev = set()
    for w, info in results.items():
        wr = canon_cyclic(w[::-1])
        if w != wr and wr in results and wr not in checked_rev:
            checked_rev.add(w)
            i1, i2 = info, results[wr]
            print(f"    {w:>8s} vs {wr:>8s}: dVol={abs(i1[2]-i2[2]):.2e}, "
                  f"theta_3D=({i1[4]:+8.3f}, {i2[4]:+8.3f}) deg, "
                  f"ReR=({i1[5]:+.5f}, {i2[5]:+.5f})")

    # Test 3D/4D complex holonomy crowd sum with SU(N) & SO(N) weights (ZERO added Turaev weight!):
    #   Z_3D(k, r) = sum_w tr(rho(w)) * e^{-Vol(w)/2} * e^{i (r * Vol(w) + k * theta_3D(w))}
    # Split into mirror-even (cos(k * theta_3D)) and mirror-odd (sin(k * theta_3D)) parts across N = 2..7!
    print("\n  [3D/4D Intrinsic Twist-Weighted Crowd Sum With SU(N) & SO(N) Traces (ZERO Turaev Scalar!)]:")
    print("  Testing S_twist(r) = sum_w tr(rho(w)) * e^{-Vol(w)/2} * sin(theta_3D(w)) * cos(r * Vol(w)):")
    rng = np.random.default_rng(202612292)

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

    # Restrict to complete mirror-closed subset of converged words!
    closed_words = [w for w in results if mirror_word(w) in results and canon_cyclic(w[::-1]) in results]
    vols = np.array([results[w][2] for w in closed_words])
    thetas = np.array([math.radians(results[w][4]) for w in closed_words])
    rs = np.linspace(1.0, 15.0, 141)
    cos_v = np.cos(np.outer(rs, vols))
    wts_sin = np.exp(-0.5 * vols) * np.sin(thetas)

    print(f"  (Using {len(closed_words)} mirror+reversal-closed hyperbolic bundles, n = 2..7)")
    print(f"  {'Group':>6s} | {'N':>2s} | {'RMS(S_twist, tr(w))':>20s} | {'RMS(S_twist, tr(w)-tr(rev))':>27s} | {'active?':>8s}")
    for grp in ('SU', 'SO'):
        for N in range(2, 8):
            r1_l, r2_l = [], []
            for _ in range(10):
                A, B = (haar_sun(N), haar_sun(N)) if grp == 'SU' else (haar_son(N), haar_son(N))
                trs = np.zeros(len(closed_words), dtype=np.complex128)
                asym = np.zeros(len(closed_words), dtype=np.complex128)
                for idx, w in enumerate(closed_words):
                    Mg = np.eye(N, dtype=np.complex128 if grp == 'SU' else np.float64)
                    Mr = np.eye(N, dtype=np.complex128 if grp == 'SU' else np.float64)
                    for ch in w:
                        Mg = Mg @ (A if ch == 'L' else B)
                    for ch in reversed(w):
                        Mr = Mr @ (A if ch == 'L' else B)
                    trs[idx] = np.trace(Mg)
                    asym[idx] = 0.5 * (np.trace(Mg) - np.trace(Mr))
                S1 = cos_v @ (trs * wts_sin)
                S2 = cos_v @ (asym * wts_sin)
                r1_l.append(float(np.sqrt(np.mean(np.abs(S1) ** 2))))
                r2_l.append(float(np.sqrt(np.mean(np.abs(S2) ** 2))))
            m1, m2 = float(np.mean(r1_l)), float(np.mean(r2_l))
            print(f"  {grp:>6s} | {N:2d} | {m1:20.6e} | {m2:27.6e} | {'YES' if m1 > 1e-10 else 'ZERO':>8s}")


if __name__ == '__main__':
    main()
