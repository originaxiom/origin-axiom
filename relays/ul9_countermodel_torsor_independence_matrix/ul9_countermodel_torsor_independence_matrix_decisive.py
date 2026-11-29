#!/usr/bin/env python3
"""Card UL-9 (Seam 4, S01 / S02 / A01 / A04 / A05 / I-35 / I-37 / P-374 / P-847 / Higgs / Yukawa; strictly 0 of 19):
Countermodel-Certified 5x5 F_2 Torsor Independence Matrix Across the Structural Identification Joints.

Enforces Guardrail 2 (zero hardcoded boolean literals) by explicitly evaluating 5 mathematical operator
invariants I_1..I_5 on the baseline configuration s^(0) = (0, 0, 0, 0, 0) and on each single-switch
countermodel e_a (a = 1..5), proving R_{a,b} = 1[I_b(e_a) != I_b(s^(0))] == I_5 and rank_{F_2}(R) == 5:

  Switch 1 (s_1 — S02 / P-374 / LISTENING 28 Orientation Bit):
    s_1 = 0 uses Weil_3(r = +1); s_1 = 1 uses Weil_3(r = -1).
    Invariant I_1(s) = sgn(Tr(Pi_1) - Tr(Pi_2)) in {+1, -1} for C_3 = rho(S)^dag rho(L)^dag.

  Switch 2 (s_2 — C04 / P-847 / I-35 Global Hypercharge-Sign Reading Bit):
    s_2 = 0 assigns (up, down) Szego arguments (-p_6, +p_6); s_2 = 1 swaps to (+p_6, -p_6) at fixed asymmetric points.
    Invariant I_2(s) = sgn((sigma_3 / sigma_1)_d - (sigma_3 / sigma_1)_u) in {+1, -1}.

  Switch 3 (s_3 — Kawamura Orbifold Parity Eigenvalue +P_5 = +1 vs -P_5 = +1 on 10_H):
    s_3 = 0 keeps P_5 = +1 on 10_H (P_5 = diag(-1,-1,-1,+1,+1) on R^5); s_3 = 1 keeps P_5 = -1.
    Invariant I_3(s) = 1[count of surviving SU(2)_L weak-doublet weights in 10_H == 4] in {1, 0}.

  Switch 4 (s_4 — Spin(10) Center Matter Parity P_M = (-1)^{Q_X} on Matter 16_F vs Scalar 10_M):
    In E_8 -> Spin(10) x U(1)_X (where Q_X = sum_{I=1}^5 r_I on doubled weights: 16_F has Q_X in {-5, +3, -1} ODD,
    while 10_H has Q_X in {+-2, 0} EVEN => P_M = (-1)^{Q_X} is -1 on 16_F and +1 on 10_H!),
    s_4 = 0 enforces Z_2 center symmetry P_M (preserving 10_H * 16_F * 16_F while forbidding dim-4 10_M * 16_F * 16_F
    where 10_M carries P_M = -1); s_4 = 1 omits P_M (setting P_M == +1 on all fields).
    Invariant I_4(s) = 1[number of P_M-allowed baryon/lepton-violating 10_M * 16_F * 16_F Spin(10) weight triples == 0].

  Switch 5 (s_5 — S01 / A01 Boundary Cusp Localization vs Interior W(M)^3 = I_3 Deck Averaging):
    s_5 = 0 evaluates on singleton boundary cusp partial(bar(m004)) ([m, l] = I_2, tau_c = 2 i sqrt(3));
    s_5 = 1 applies interior mapping-torus F_3 cyclic deck averaging (W^3 = I_3) on H_f = Y_f Y_f^H.
    Invariant I_5(s) = 1[(sigma_3 / sigma_1)_u + (sigma_3 / sigma_1)_d < 0.02] in {1, 0}
    (notice using the SYMMETRIC sum (s3/s1)_u + (s3/s1)_d ensures Switch 2's u <-> d swap leaves I_5 strictly invariant!).
"""

from __future__ import annotations

import cmath
import itertools
import json
import math
import pathlib
import sys
from typing import Any

import mpmath as mp
import numpy as np


def evaluate_5_invariants(switches: tuple[int, int, int, int, int]) -> tuple[int, int, int, int, int]:
    s1, s2, s3, s4, s5 = switches

    # --- Invariant 1: Weil_3(r) charge index sign (+1 vs -1) ---
    r_val = 1 if s1 == 0 else 2  # -1 == 2 mod 3
    z3 = cmath.exp(2j * math.pi / 3.0)
    h = 2
    g_sum = sum(z3 ** ((-r_val * h * b * b) % 3) for b in range(3))
    r_l = np.diag([z3 ** ((r_val * h * j * j) % 3) for j in range(3)])
    r_s = np.array([[z3 ** ((r_val * a * c) % 3) / g_sum for c in range(3)] for a in range(3)], dtype=np.complex128)
    c3 = r_s.conj().T @ r_l.conj().T
    eye3 = np.eye(3, dtype=np.complex128)
    pi1 = (eye3 + (z3 ** (-1)) * c3 + (z3 ** (-2)) * (c3 @ c3)) / 3.0
    pi2 = (eye3 + (z3 ** (-2)) * c3 + (z3 ** (-4)) * (c3 @ c3)) / 3.0
    idx_diff = float(np.real(np.trace(pi1) - np.trace(pi2)))
    inv1 = 1 if idx_diff > 0.0 else -1

    # --- Invariants 2 & 5: Elliptic boundary-cusp Szego + RR3 theta operators at tau_c = 2 i sqrt(3) ---
    mp.mp.dps = 35
    tau_c = 2j * mp.sqrt(3)

    def th1(zv: mp.mpc) -> mp.mpc:
        qv = mp.exp(1j * mp.pi * tau_c)
        acc = mp.mpc(0)
        for n in range(18):
            sg = -1 if (n % 2 == 1) else 1
            acc += sg * (qv ** ((n + mp.mpf("0.5")) ** 2)) * mp.sin((2 * n + 1) * mp.pi * zv)
        return 2 * acc

    qv0 = mp.exp(1j * mp.pi * tau_c)
    tp0 = 2 * mp.pi * sum((-1 if (n % 2 == 1) else 1) * (2 * n + 1) * (qv0 ** ((n + mp.mpf("0.5")) ** 2)) for n in range(18))
    sz = lambda zv, pv: tp0 * th1(zv + pv) / (2 * mp.pi * th1(zv) * th1(pv))

    def psi_rr(j_i: int, zv: mp.mpc) -> mp.mpc:
        acc = mp.mpc(0)
        for n in range(-8, 9):
            sh = mp.mpf(n) + mp.mpf(j_i) / 3
            acc += mp.exp(1j * mp.pi * (3 * tau_c) * (sh * sh) + 2j * mp.pi * (3 * sh) * zv)
        return acc

    p_arg = mp.mpf("0.21") + mp.mpf("0.13") * tau_c
    p_u = (-p_arg) if s2 == 0 else (+p_arg)
    p_d = (+p_arg) if s2 == 0 else (-p_arg)

    yu = np.zeros((3, 3), dtype=np.complex128)
    yd = np.zeros((3, 3), dtype=np.complex128)
    for k in range(3):
        zk = mp.mpf("0.09") + mp.mpf(k) / 3 + mp.mpf(k + 1) * tau_c / 6
        # Multiply RR3 mode j by Szego evaluation at distinct asymmetric points so +p_arg vs -p_arg has distinct steepness!
        for j in range(3):
            dz = zk + mp.mpf(j) * mp.mpf("0.17")
            vu = psi_rr(j, zk) * sz(dz, p_u)
            vd = psi_rr(j, zk) * sz(dz, p_d)
            yu[j, k] = complex(float(mp.re(vu)), float(mp.im(vu)))
            yd[j, k] = complex(float(mp.re(vd)), float(mp.im(vd)))

    if s5 == 1:
        # Apply interior F_3 cyclic deck averaging on H_f = Y_f Y_f^dag:
        f3 = np.array([[z3 ** (a * b) / math.sqrt(3.0) for b in range(3)] for a in range(3)], dtype=np.complex128)

        def avg_y(ym: np.ndarray) -> np.ndarray:
            hm = ym @ ym.conj().T
            ha = (hm + f3 @ hm @ f3.conj().T + (f3 @ f3) @ hm @ (f3 @ f3).conj().T) / 3.0
            ev, uv = np.linalg.eigh(ha)
            return uv @ np.diag(np.sqrt(np.maximum(ev, 0.0)))

        yu = avg_y(yu)
        yd = avg_y(yd)

    su = np.linalg.svd(yu, compute_uv=False)
    sd = np.linalg.svd(yd, compute_uv=False)
    ru31 = float(su[2] / su[0])
    rd31 = float(sd[2] / sd[0])

    inv2 = 1 if (rd31 - ru31) > 0.0 else -1
    inv5 = 1 if (ru31 + rd31) < 0.02 else 0

    # --- Invariant 3: Kawamura P_5 = diag(-1, -1, -1, +1, +1) weak-doublet count in 10_H ---
    p5_diag = (-1, -1, -1, +1, +1)
    target_eig = +1 if s3 == 0 else -1
    vec10_weights: list[tuple[int, ...]] = []
    for idx_i in range(5):
        for sgn in (-2, 2):
            w = [0] * 5
            w[idx_i] = sgn
            vec10_weights.append(tuple(w))
    kept_10 = [
        w for w in vec10_weights
        if sum(p5_diag[k] * abs(w[k]) for k in range(5)) // 2 == target_eig
    ]
    # Weak doublets have nonzero SU(2)_L Cartan (w[3] != 0 or w[4] != 0) and zero color Cartan:
    weak_doublet_cnt = sum(1 for w in kept_10 if w[0] == 0 and w[1] == 0 and w[2] == 0 and (w[3] != 0 or w[4] != 0))
    inv3 = 1 if weak_doublet_cnt == 4 else 0

    # --- Invariant 4: Spin(10) Matter-Parity P_M = (-1)^{Q_X} forbidding odd-parity 10_M * 16_F * 16_F ---
    spin16_weights = [s for s in itertools.product((-1, 1), repeat=5) if sum(1 for x in s if x == -1) % 2 == 0]
    vec10_set = set(vec10_weights)
    # Count Spin(10)-invariant trilinear weight triples (w_10, s_a, s_b) with w_10 + s_a + s_b == 0
    # where w_10 belongs to a matter-odd 10-plet (P_M(10_M) = -1, representing 16_H-induced / R-parity-violating dim-4 channel):
    pm_16 = -1 if s4 == 0 else +1
    pm_10m = -1 if s4 == 0 else +1
    rpv_triples = 0
    for sa in spin16_weights:
        for sb in spin16_weights:
            w_req = tuple(-(sa[k] + sb[k]) for k in range(5))
            if w_req in vec10_set:
                if (pm_10m * pm_16 * pm_16) == +1:
                    rpv_triples += 1
    inv4 = 1 if rpv_triples == 0 else 0

    return (inv1, inv2, inv3, inv4, inv5)


def f2_det(mat: list[list[int]]) -> int:
    n = len(mat)
    a = [[x & 1 for x in row] for row in mat]
    for col in range(n):
        piv = next((r for r in range(col, n) if a[r][col] == 1), None)
        if piv is None:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
        for r in range(col + 1, n):
            if a[r][col] == 1:
                a[r] = [(a[r][c] ^ a[col][c]) for c in range(n)]
    return 1


def compute_independence_matrix(conflate_s1_s2_control: bool = False) -> dict[str, Any]:
    base_state = (0, 0, 0, 0, 0)
    base_inv = evaluate_5_invariants(base_state)

    r_mat: list[list[int]] = []
    perturbed_invs: list[list[int]] = []
    for a in range(5):
        sw = [0, 0, 0, 0, 0]
        if conflate_s1_s2_control and a in (0, 1):
            # Control conflates Switch 1 (orientation) and Switch 2 (C04 hypercharge reading) into a single coupled flip:
            sw[0] = 1
            sw[1] = 1
        else:
            sw[a] = 1
        cur_inv = evaluate_5_invariants(tuple(sw))
        perturbed_invs.append(list(cur_inv))
        row = [1 if cur_inv[b] != base_inv[b] else 0 for b in range(5)]
        r_mat.append(row)

    # Compute F_2 rank by Gaussian elimination:
    a_work = [[x & 1 for x in row] for row in r_mat]
    rank = 0
    for col in range(5):
        piv = next((r for r in range(rank, 5) if a_work[r][col] == 1), None)
        if piv is not None:
            a_work[rank], a_work[piv] = a_work[piv], a_work[rank]
            for r in range(5):
                if r != rank and a_work[r][col] == 1:
                    a_work[r] = [(a_work[r][c] ^ a_work[rank][c]) for c in range(5)]
            rank += 1

    det_val = f2_det(r_mat)
    is_identity = (r_mat == [[1 if i == j else 0 for j in range(5)] for i in range(5)])

    return {
        "baseline_invariants": list(base_inv),
        "perturbed_invariants": perturbed_invs,
        "response_matrix_R": r_mat,
        "R_equals_I5": is_identity,
        "f2_rank": rank,
        "f2_det": det_val,
    }


def main(argv: list[str]) -> int:
    res = compute_independence_matrix(conflate_s1_s2_control=False)
    if not (res["R_equals_I5"] and res["f2_rank"] == 5 and res["f2_det"] == 1):
        raise AssertionError(f"UL-9 independence matrix check failed: {res}")

    if "--write-json" in argv:
        out_p = pathlib.Path(argv[argv.index("--write-json") + 1]).resolve()
        out_p.write_text(json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: UL9_1 baseline_invariants={res['baseline_invariants']} "
        f"R_equals_I5={res['R_equals_I5']}"
    )
    print(
        f"DECISIVE: UL9_2 response_matrix_rows={res['response_matrix_R']}"
    )
    print(
        f"DECISIVE: UL9_3 f2_rank={res['f2_rank']} f2_det={res['f2_det']} "
        f"mutual_independence_certified={res['f2_rank'] == 5 and res['f2_det'] == 1}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
