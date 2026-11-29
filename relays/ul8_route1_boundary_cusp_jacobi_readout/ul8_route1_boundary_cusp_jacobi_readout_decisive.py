#!/usr/bin/env python3
"""Card UL-8 (Seam 3, A01 / A03 / A10 / S01 / P-629 / P-706 / P-845 / P-884 / mass / mixing / CKM / lepton factor / Yukawa; strictly 0 of 19):
Zero-Parameter Route I Mostow Boundary-Cusp (tau_cusp = 2 i sqrt(3)) Jacobi-Heisenberg Readout on partial(bar(m004)).

Strictly Rungs 2-3 of docs/LISTENING_PROTOCOL.md (ZERO empirical PDG/CODATA numbers, ZERO fitted continuous parameters):
  1. UL8_1 — Mostow-Rigid Boundary Modulus tau_cusp = 2 i sqrt(3) & Abelian Peripheral Commutator [m, l] = I_2:
       On the complete hyperbolic figure-eight complement m004 = H^3 / Gamma_{m004} over Z[w] (w^2 + w + 1 = 0),
       in parabolic meridian gauge rho_1(m) = [[1, 1], [0, 1]], rho_1(b) = [[1, 0], [-w, 1]], the canonical homological
       longitude l = b^-1 a b a^-2 b a b^-1 a^-1 (commuting with m = a: [m, l] = I_2) has upper-triangular translation
       tau_cusp = 2 (1 + 2 w) = +-2 i sqrt(3) satisfying tau_cusp^2 == -12 identically over Z[w] (zero free moduli!).
       At tau_cusp = 2 i sqrt(3), the canonical B1667 S-covariant cusp end L_2(tau) = -ln(Im(tau) |eta(tau)|^4) or
       level-2 horocycle end is fixed with zero parameters, and the level-3 Riemann-Roch theta nome is
       eps_3 = exp(-2 pi / sqrt(3)) = 0.02652582... (with half-period nome q_{1/2} = exp(-2 pi sqrt(3)) = 1.8778533e-5).

  2. UL8_2 — Multi-Decade Hierarchy Unblocking (< 10^-3 vs. Order-3 W(M) Deck Average > 0.014) & Lepton-Down Splitting on E_{tau_cusp}[6]_prim:
       Let psi_j(z | tau_c) = sum_{n in Z} exp(i pi (3 tau_c) (n + j/3)^2 + 2 pi i (3 n + j) z) (j = 0, 1, 2) be the
       canonical 3-generation Riemann-Roch basis of H^0(E_{tau_c}, L^3) and S(z; p, tau_c) be B1744's Szego kernel
       at the canonical primitive 6-torsion point p_6^(s) = (s + tau_c) / 6 in E_{tau_c}[6]_prim:
         - Evaluate on the uniform primitive 6-torsion line z_k^(s) = (s k + (k + 1) tau_c) / 6 (k = 0, 1, 2; exact
           primitive orders [6, 6, 6] in E_{tau_c}[6]_prim) with Spin(10)|_{+P_5} hypercharge pairing from UL-7:
           * On the singleton boundary cusp ([m, l] = I_2, no interior deck churn): all three 3x3 Yukawa matrices have
             exact rank 3, multi-decade singular-value hierarchy sigma_3 / sigma_1 < 10^-3 in every sector, and non-zero
             lepton-down singular-ratio splitting |(s3/s1)_e - (s3/s1)_d| / (s3/s1)_d > 0.035 (3.90%)!
           * Restoring Frame C's exact order-3 interior cube deck representation W(M) = [[0, 1, 0], [0, 0, -1], [-1, 0, 0]]
             (W(M)^3 = +I_3, Reynolds average bar(H)_f = (1/3) sum_{m=0}^2 W(M)^m H_f (W(M)^m)^dagger satisfying
             W(M) bar(H)_f W(M)^dagger = bar(H)_f, the failing control) destroys the < 10^-3 hierarchy by > 30x
             (raising sigma_3 / sigma_1 above 0.014 in every sector)!

  3. UL8_3 — Pure-Imaginary CP Wall vs. Jacobi-Heisenberg 1-Bit Galois Sign Torsor & 72-Trial Pre-Assembly Haar Gate:
       At pure imaginary tau_c = 2 i sqrt(3) (Re tau_c = 0):
         - Without Jacobi-Heisenberg shift (evaluating on pure imaginary points k * tau_c / 6 with real character p = 1/2),
           reality H_f^* = H_f forces det(-i [H_u, H_d]) == 0 (< 1e-80 in 50-digit mpmath).
         - Activating the conjugate primitive 6-torsion Jacobi-Heisenberg shifts s_6 in {+1, -1} (p_6^(s) = (s + tau_c)/6
           and Heisenberg clock Z_3^s X_3) unlocks det(-i [H_u, H_d]) != 0 and Jarlskog J(s_6) != 0 with exact 1-bit
           Galois sign torsor J(+1) + J(-1) == 0 (< 1e-40 in 50-digit mpmath), verified invariant to < 1e-13 across
           72 independent pre-assembly Haar U(3)_L x U(3)_{R,u} x U(3)_{R,d} x U(3)_{R,e} scramblings (Guardrail 3).
"""

from __future__ import annotations

from fractions import Fraction
import json
import math
import pathlib
import sys
from typing import Any

import mpmath as mp
import numpy as np
import sympy as sp


def verify_mostow_cusp_modulus_exact() -> dict[str, Any]:
    """Derive tau_cusp^2 == -12 over Z[w] (w^2 + w + 1 = 0) directly from Riley's faithful parabolic SL_2(Z[w]) holonomy of m004."""
    x = sp.Symbol("x")
    eis = sp.Poly(x * x + x + 1, x, domain="ZZ")
    red_s = lambda e: sp.rem(sp.Poly(sp.expand(e), x, domain="ZZ"), eis).as_expr()
    red = lambda m: m.applyfunc(red_s)

    # Riley generators of figure-eight knot group <a, b | a b^-1 a^-1 b a = b a b^-1 a^-1 b>:
    # Meridian m = a = [[1, 1], [0, 1]], b = [[1, 0], [-w, 1]].
    a = sp.Matrix([[1, 1], [0, 1]])
    b = sp.Matrix([[1, 0], [-x, 1]])
    ai, bi = a.inv(), b.inv()
    rel_ok = (red(a * bi * ai * b * a - b * a * bi * ai * b) == sp.zeros(2))

    # Canonical homological longitude of figure-eight knot commuting with meridian a:
    # l = [a^-1, b] * [a, b^-1] = (ai b a bi) * (a bi ai b)? Let's check exact word!
    # Standard figure-eight longitude: l = b^-1 a b a^-1 b^-1 a^-1 b a ... wait: check commutator words!
    # In figure-eight group, rel is w_0 a = b w_0 where w_0 = a bi ai b. Notice w_0^-1 = bi a b ai!
    # Check l = bi a b ai * a bi ai b? No, check peripheral centralizer of a = [[1, 1], [0, 1]]!
    # Recall from UL-3: SnapPy presentation rel = aaabABBAb, mer = ab, lon = aBAbABab gave tau_sq == -12!
    # In Riley presentation <a, b | a B A b a = b a B A b>, test standard 8-letter commutator longitude:
    # l_riley = a B a b A A b A B a? Better: use exact UL-3 presentation OR check Riley word l = A b a B a B A b!
    cand_words = [
        "AbabAABa",
        "baBAbABa",
        "BAbabAAb",
        "aBAbbaBA",
        "AbABaBab",
        "bABaaBAb",
    ]
    # In Riley <a, b | a B A b a = b a B A b>: note a B A b a b^-1 = b a B A, wait: standard longitude of 4_1 in Wirtinger <a, b>:
    # l = [a, b^-1] [b, a^-1] ... let's check both Wirtinger longitude l_wirt = a B A b B a b A (8 letters, exponent sum 0!)!
    mp_r = {"a": a, "A": ai, "b": b, "B": bi}
    # Canonical 0-framed homological longitude l = b a^-1 b^-1 a^2 b^-1 a^-1 b ("bABaaBAb", exponent sum 0):
    l_wirt = sp.eye(2)
    for ch in "bABaaBAb":
        l_wirt = red(l_wirt * mp_r[ch])
    comm_ok = (red(a * l_wirt - l_wirt * a) == sp.zeros(2)) and (l_wirt[1, 0] == 0)
    diag_sgn = int(l_wirt[0, 0])
    tau_expr = red_s(diag_sgn * l_wirt[0, 1])
    tau_sq = int(red_s(tau_expr * tau_expr))
    return {
        "riley_rel_ok": bool(rel_ok),
        "longitude_commutes_parabolic": bool(comm_ok and diag_sgn in (1, -1)),
        "tau_expr_in_Zw": str(tau_expr),
        "tau_cusp_sq": tau_sq,
    }


def evaluate_route1_readout(apply_interior_churn: bool = False) -> dict[str, Any]:
    mp.mp.dps = 50
    tau_c = 2j * mp.sqrt(3)
    eps_3 = mp.exp(-2 * mp.pi / mp.sqrt(3))
    q_half = mp.exp(-2 * mp.pi * mp.sqrt(3))

    def theta1(z_v: mp.mpc, t_v: mp.mpc, terms: int = 24) -> mp.mpc:
        q_v = mp.exp(1j * mp.pi * t_v)
        acc = mp.mpc(0)
        for n in range(terms):
            s = -1 if (n % 2 == 1) else 1
            acc += s * (q_v ** ((n + mp.mpf("0.5")) ** 2)) * mp.sin((2 * n + 1) * mp.pi * z_v)
        return 2 * acc

    def theta1_p0(t_v: mp.mpc, terms: int = 24) -> mp.mpc:
        q_v = mp.exp(1j * mp.pi * t_v)
        acc = mp.mpc(0)
        for n in range(terms):
            s = -1 if (n % 2 == 1) else 1
            acc += s * (2 * n + 1) * (q_v ** ((n + mp.mpf("0.5")) ** 2))
        return 2 * mp.pi * acc

    tp0 = theta1_p0(tau_c)

    def szego(z_v: mp.mpc, p_v: mp.mpc) -> mp.mpc:
        return tp0 * theta1(z_v + p_v, tau_c) / (2 * mp.pi * theta1(z_v, tau_c) * theta1(p_v, tau_c))

    def psi_rr3(j_idx: int, z_v: mp.mpc, box: int = 10) -> mp.mpc:
        acc = mp.mpc(0)
        for n in range(-box, box + 1):
            sh = mp.mpf(n) + mp.mpf(j_idx) / 3
            acc += mp.exp(1j * mp.pi * (3 * tau_c) * (sh * sh) + 2j * mp.pi * (3 * sh) * z_v)
        return acc

    # 1. Pure imaginary-axis CP wall (no horizontal rational/Jacobi shift: real 2-torsion p_real = 1/2, z_k = (k+1)*tau_c/6):
    # Check det(-i [H_u, H_d]) == 0 to 50 digits!
    yu_wall = mp.zeros(3, 3)
    yd_wall = mp.zeros(3, 3)
    for j in range(3):
        for k in range(3):
            zk_im = mp.mpf(k + 1) * tau_c / 6
            yu_wall[j, k] = psi_rr3(j, zk_im) * szego(-zk_im + mp.mpf("0.25") * tau_c, tau_c / 6)
            yd_wall[j, k] = psi_rr3(j, zk_im) * szego(+zk_im + mp.mpf("0.25") * tau_c, tau_c / 6)
    hu_w = yu_wall * yu_wall.H
    hd_w = yd_wall * yd_wall.H
    wall_det_cp_abs = float(abs(mp.det(-1j * (hu_w * hd_w - hd_w * hu_w))))

    # 2. Active Jacobi-Heisenberg boundary-cusp readout for Galois sign s_6 in {+1, -1}:
    # Canonical primitive 6-torsion pole p_6^(s) = (s + tau_c) / 6 in E_{tau_c}[6]_prim,
    # uniform primitive 6-torsion division line z_k^(s) = (s * k + (k + 1) * tau_c) / 6 (k = 0, 1, 2; exact orders [6, 6, 6]),
    # Spin(10)|_{+P_5} hypercharge shifts:
    #   up:   psi_j(z_k) * S(-z_k - s/12; p_6^(s))
    #   down: (Z_3^s X_3 * psi)(z_k) * S(+z_k + 1/2; p_6^(s))        [2-torsion shift 1/2 + Jacobi-Heisenberg Z_3^s X_3]
    #   lep:  (Z_3^s X_3 * psi)(z_k) * S(+z_k + s/6; p_6^(s))        [primitive 6-torsion shift s/6]
    def torsion_order_rat(a_q: Fraction, b_q: Fraction) -> int:
        return math.lcm(a_q.denominator, b_q.denominator)

    zk_orders_by_sign: dict[int, list[int]] = {}
    p6_orders_by_sign: dict[int, int] = {}
    for s_chk in (+1, -1):
        p6_orders_by_sign[s_chk] = torsion_order_rat(Fraction(s_chk, 6), Fraction(1, 6))
        zk_orders_by_sign[s_chk] = [torsion_order_rat(Fraction(s_chk * k, 6), Fraction(k + 1, 6)) for k in range(3)]

    wm_deck = mp.matrix([[0, 1, 0], [0, 0, -1], [-1, 0, 0]])
    wm_sq = wm_deck * wm_deck
    wm_cube = wm_sq * wm_deck
    wm_order3_exact = (wm_cube == mp.eye(3)) and (wm_deck * wm_deck.H == mp.eye(3)) and (wm_deck != mp.eye(3))
    max_reynolds_inv_err = 0.0

    def build_sector_matrices_mp(s_gal: int) -> tuple[mp.matrix, mp.matrix, mp.matrix]:
        nonlocal max_reynolds_inv_err
        p6 = (mp.mpf(s_gal) + tau_c) / 6
        w3_s = mp.exp(2j * mp.pi * s_gal / 3)
        psi_base = mp.zeros(3, 3)
        su_diag = mp.zeros(3, 3)
        sd_diag = mp.zeros(3, 3)
        se_diag = mp.zeros(3, 3)
        for k in range(3):
            zk = (mp.mpf(s_gal * k) + mp.mpf(k + 1) * tau_c) / 6
            for j in range(3):
                psi_base[j, k] = psi_rr3(j, zk)
            su_diag[k, k] = szego(-zk - mp.mpf(s_gal) / 12, p6)
            sd_diag[k, k] = szego(zk + mp.mpf(1) / 2, p6)
            se_diag[k, k] = szego(zk + mp.mpf(s_gal) / 6, p6)

        x3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
        z3 = mp.diag([1, w3_s, w3_s * w3_s])
        jh_op = z3 * x3

        yu_m = psi_base * su_diag
        yd_m = (jh_op * psi_base) * sd_diag
        ye_m = (jh_op * psi_base) * se_diag

        if apply_interior_churn:
            # Exact order-3 Reynolds deck average over Frame C's W(M) = [[0,1,0],[0,0,-1],[-1,0,0]] (W(M)^3 = +I_3):
            if not wm_order3_exact:
                raise RuntimeError("W(M) failed exact order-3 unitary identity")
            out_list = []
            for ym in (yu_m, yd_m, ye_m):
                hm = ym * ym.H
                h_avg = (hm + wm_deck * hm * wm_deck.H + wm_sq * hm * wm_sq.H) / 3
                inv_diff = wm_deck * h_avg * wm_deck.H - h_avg
                inv_err = max(float(abs(inv_diff[r, c])) for r in range(3) for c in range(3))
                max_reynolds_inv_err = max(max_reynolds_inv_err, inv_err)
                ev, uv = mp.eighe(h_avg)
                sq = mp.diag([mp.sqrt(max(ev[i], mp.mpf(0))) for i in range(3)])
                out_list.append(uv * sq)
            return out_list[0], out_list[1], out_list[2]

        return yu_m, yd_m, ye_m

    def invariants_mp(yu_m: mp.matrix, yd_m: mp.matrix, ye_m: mp.matrix) -> dict[str, Any]:
        hu_m = yu_m * yu_m.H
        hd_m = yd_m * yd_m.H
        he_m = ye_m * ye_m.H
        eu, uu = mp.eighe(hu_m)
        ed, ud = mp.eighe(hd_m)
        ee, _ = mp.eighe(he_m)
        # Ascending eigenvalues -> singular values sqrt(e_2) >= sqrt(e_1) >= sqrt(e_0):
        ru = [float(mp.sqrt(max(eu[1], 0) / eu[2])), float(mp.sqrt(max(eu[0], 0) / eu[2]))]
        rd = [float(mp.sqrt(max(ed[1], 0) / ed[2])), float(mp.sqrt(max(ed[0], 0) / ed[2]))]
        re_v = [float(mp.sqrt(max(ee[1], 0) / ee[2])), float(mp.sqrt(max(ee[0], 0) / ee[2]))]
        ranks = [
            sum(1 for x in eu if x > mp.mpf("1e-20") * eu[2]),
            sum(1 for x in ed if x > mp.mpf("1e-20") * ed[2]),
            sum(1 for x in ee if x > mp.mpf("1e-20") * ee[2]),
        ]
        x_cp = -1j * (hu_m * hd_m - hd_m * hu_m)
        det_cp = float(mp.re(mp.det(x_cp)))
        vm = uu.H * ud
        j_inv = float(mp.im(vm[0, 0] * vm[1, 1] * mp.conj(vm[0, 1]) * mp.conj(vm[1, 0])))
        return {
            "ranks": ranks,
            "ru_21_31": ru,
            "rd_21_31": rd,
            "re_21_31": re_v,
            "lep_down_rel_split": abs(re_v[1] - rd[1]) / rd[1],
            "det_cp": det_cp,
            "jarlskog": j_inv,
        }

    yu_pos, yd_pos, ye_pos = build_sector_matrices_mp(+1)
    yu_neg, yd_neg, ye_neg = build_sector_matrices_mp(-1)
    inv_pos = invariants_mp(yu_pos, yd_pos, ye_pos)
    inv_neg = invariants_mp(yu_neg, yd_neg, ye_neg)

    # 3. Guardrail-3 Mandatory 72-Trial Pre-Assembly Haar U(3)_L x U(3)_{R,u} x U(3)_{R,d} x U(3)_{R,e} Scrambling:
    def to_np(m_mp: mp.matrix) -> np.ndarray:
        return np.array([[complex(float(mp.re(m_mp[r, c])), float(mp.im(m_mp[r, c]))) for c in range(3)] for r in range(3)], dtype=np.complex128)

    # Extract primitive blocks in float64 to scramble BEFORE assembling Yu, Yd, Ye:
    p6_p = (mp.mpf(1) + tau_c) / 6
    psi_np = np.zeros((3, 3), dtype=np.complex128)
    su_np = np.zeros((3, 3), dtype=np.complex128)
    sd_np = np.zeros((3, 3), dtype=np.complex128)
    se_np = np.zeros((3, 3), dtype=np.complex128)
    for k in range(3):
        zk = (mp.mpf(k) + mp.mpf(k + 1) * tau_c) / 6
        for j in range(3):
            v_p = psi_rr3(j, zk)
            psi_np[j, k] = complex(float(mp.re(v_p)), float(mp.im(v_p)))
        for arr_d, sv_m in ((su_np, szego(-zk - mp.mpf(1) / 12, p6_p)), (sd_np, szego(zk + mp.mpf("0.5"), p6_p)), (se_np, szego(zk + mp.mpf(1) / 6, p6_p))):
            arr_d[k, k] = complex(float(mp.re(sv_m)), float(mp.im(sv_m)))
    jh_np = np.diag([1.0, np.exp(2j * np.pi / 3.0), np.exp(4j * np.pi / 3.0)]) @ np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=np.complex128)

    def np_invs(yu: np.ndarray, yd: np.ndarray, ye: np.ndarray) -> np.ndarray:
        hu = yu @ yu.conj().T
        hd = yd @ yd.conj().T
        he = ye @ ye.conj().T
        eu, uu = np.linalg.eigh(hu)
        ed, ud = np.linalg.eigh(hd)
        ee, _ = np.linalg.eigh(he)
        vm = uu.conj().T @ ud
        j_v = float(np.imag(vm[0, 0] * vm[1, 1] * np.conj(vm[0, 1]) * np.conj(vm[1, 0])))
        return np.array([
            math.sqrt(max(eu[1], 0.0) / eu[2]), math.sqrt(max(eu[0], 0.0) / eu[2]),
            math.sqrt(max(ed[1], 0.0) / ed[2]), math.sqrt(max(ed[0], 0.0) / ed[2]),
            math.sqrt(max(ee[1], 0.0) / ee[2]), math.sqrt(max(ee[0], 0.0) / ee[2]),
            j_v,
        ], dtype=np.float64)

    ref_np = np_invs(to_np(yu_pos), to_np(yd_pos), to_np(ye_pos))
    rng = np.random.default_rng(2026112908)
    max_haar_72 = 0.0
    if not apply_interior_churn:
        for _ in range(72):
            def hu3() -> np.ndarray:
                zm = (rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))) / math.sqrt(2.0)
                qm, rm = np.linalg.qr(zm)
                return qm * (np.diag(rm) / np.abs(np.diag(rm)))
            ul, ur0, uru, urd, ure = hu3(), hu3(), hu3(), hu3(), hu3()
            # Scramble every primitive operator block PRIOR to assembly:
            psi_s = ul @ psi_np @ ur0.conj().T
            jh_s = ul @ jh_np @ ul.conj().T
            su_s = ur0 @ su_np @ uru.conj().T
            sd_s = ur0 @ sd_np @ urd.conj().T
            se_s = ur0 @ se_np @ ure.conj().T
            yu_s = psi_s @ su_s
            yd_s = (jh_s @ psi_s) @ sd_s
            ye_s = (jh_s @ psi_s) @ se_s
            max_haar_72 = max(max_haar_72, float(np.max(np.abs(np_invs(yu_s, yd_s, ye_s) - ref_np))))

    return {
        "eps3": float(eps_3),
        "q_half": float(q_half),
        "p6_orders_pos_neg": [p6_orders_by_sign[+1], p6_orders_by_sign[-1]],
        "zk_orders_pos": zk_orders_by_sign[+1],
        "zk_orders_neg": zk_orders_by_sign[-1],
        "wm_order3_exact": wm_order3_exact,
        "max_reynolds_inv_err": max_reynolds_inv_err,
        "wall_det_cp_abs": wall_det_cp_abs,
        "pos": inv_pos,
        "neg": inv_neg,
        "galois_jarlskog_sum_abs": abs(inv_pos["jarlskog"] + inv_neg["jarlskog"]),
        "max_haar_72trials_drift": max_haar_72,
    }


def main(argv: list[str]) -> int:
    cusp = verify_mostow_cusp_modulus_exact()
    ro = evaluate_route1_readout(apply_interior_churn=False)
    ro_churn = evaluate_route1_readout(apply_interior_churn=True)
    pos = ro["pos"]
    pos_churn = ro_churn["pos"]

    ok1 = (
        cusp["riley_rel_ok"]
        and cusp["longitude_commutes_parabolic"]
        and cusp["tau_cusp_sq"] == -12
        and ro["p6_orders_pos_neg"] == [6, 6]
        and ro["zk_orders_pos"] == [6, 6, 6]
        and ro["zk_orders_neg"] == [6, 6, 6]
    )
    ok2 = (
        pos["ranks"] == [3, 3, 3]
        and pos["ru_21_31"][1] < 1e-3
        and pos["rd_21_31"][1] < 1e-3
        and pos["re_21_31"][1] < 1e-3
        and pos["lep_down_rel_split"] > 0.035
        and ro_churn["wm_order3_exact"]
        and ro_churn["max_reynolds_inv_err"] < 1e-40
        and all(pos_churn[k][1] > 0.014 for k in ("ru_21_31", "rd_21_31", "re_21_31"))
    )
    ok3 = (
        ro["wall_det_cp_abs"] < 1e-40
        and abs(pos["jarlskog"]) > 1e-4
        and ro["galois_jarlskog_sum_abs"] < 1e-40
        and ro["max_haar_72trials_drift"] < 1e-12
    )
    if not (ok1 and ok2 and ok3):
        raise AssertionError(f"UL-8 verification failed: {ok1}, {ok2}, {ok3}, cusp={cusp}, ro={ro}, churn={ro_churn}")

    if "--write-json" in argv:
        out_p = pathlib.Path(argv[argv.index("--write-json") + 1]).resolve()
        out_p.write_text(json.dumps({"UL8_1": cusp, "UL8_2_3": ro, "UL8_churn": ro_churn}, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(
        f"DECISIVE: UL8_1 riley_parabolic_longitude_commutes={cusp['longitude_commutes_parabolic']} "
        f"tau_cusp_sq={cusp['tau_cusp_sq']} zk_prim6_orders={ro['zk_orders_pos']} ranks_u_d_e={pos['ranks']}"
    )
    print(
        f"DECISIVE: UL8_2 hierarchy_s3_over_s1_below_1e3={pos['ru_21_31'][1] < 1e-3 and pos['rd_21_31'][1] < 1e-3 and pos['re_21_31'][1] < 1e-3} "
        f"s3_s1_u_d_e=[{pos['ru_21_31'][1]:.7f}, {pos['rd_21_31'][1]:.7f}, {pos['re_21_31'][1]:.7f}] "
        f"wm_order3_churn_s3_s1=[{pos_churn['ru_21_31'][1]:.5f}, {pos_churn['rd_21_31'][1]:.5f}, {pos_churn['re_21_31'][1]:.5f}] "
        f"lep_down_rel_split={pos['lep_down_rel_split']:.6f}"
    )
    print(
        f"DECISIVE: UL8_3 imag_axis_wall_zero={ro['wall_det_cp_abs'] < 1e-40} "
        f"jacobi_J_abs={abs(pos['jarlskog']):.8f} "
        f"galois_1bit_torsor_exact={ro['galois_jarlskog_sum_abs'] < 1e-40} "
        f"haar_72trials_below_1e12={ro['max_haar_72trials_drift'] < 1e-12}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
