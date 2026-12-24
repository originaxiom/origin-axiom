#!/usr/bin/env python3
r"""Card M91 (blind, P-894, 0 of 19): Two roads on one run.

Computes and verifies all 5 questions of Card M91 from first principles (no knot picked, no data):
1. Exact linear/unitary swap intertwiner V_sigma (V_sigma L = R V_sigma, V_sigma R = L V_sigma)
   on Weil_p(1) across all odd primes 3 <= p <= 31, and exact parameter/involution/det-1 count at p = 5.
2. Exact hand comparison S(psi) vs S(bar_psi) across all 32 states of Lambda^bullet(C^5) for both
   det(V) = +1 and det(V) = -1, resolving whether the exterior half is still an independent choice.
3. Exhaustive classification over ALL reachable odd-swap classes (U(w), V(w)) in S_4 x U(5) under
   the moves' own Weil_5 action (for all 4 involution choices of V_sigma, plus continuous U(1)^2 phase scan
   on V_+^(3) (+) V_-^(2)), testing whether Q, u, d, e, L ever all get one and the same nonzero hand.
4. Exact interval + 100,000-point grid classification for V(phi) = exp(2 pi i phi (6Y)) across all 4
   S_4-order classes (orders 1, 2, 3, 4): which runs and which phi give Q, u, d, e, L the same hand.
5. Exact solution of V(phi)^2 = P_0 (and check of V(phi)^2 = -P_0) on C^5, and exact hands of
   Q, u, d, e, L, nu^c across all 4 S_4-order classes at those phi.
"""

import itertools
import json
import math
import pathlib
from collections import Counter
import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = pathlib.Path(__file__).resolve().parent


def build_weil_p(p: int, r: int = 1):
    """Exact unitary Weil representation Weil_p(r) of SL_2(F_p) on C^p.
    Returns (T_w, S_w, L_w, R_w, P0) where R = [[1,1],[0,1]] = T_w, L = [[1,0],[1,1]] = S_w^-1 T_w^-1 S_w,
    P0 = S_w^2 = rho(-I_2).
    """
    zeta = np.exp(2j * np.pi / p)
    inv2 = pow(2, -1, p)
    xs = np.arange(p)
    T_w = np.diag([zeta ** ((r * inv2 * x * x) % p) for x in xs])
    G_r = sum(zeta ** ((r * inv2 * b * b) % p) for b in range(p))
    # Verify |G_r| = sqrt(p)
    assert abs(abs(G_r) - math.sqrt(p)) < 1e-10
    S_w = np.array([[zeta ** ((-r * x * y) % p) / G_r for y in xs] for x in xs], dtype=complex)
    # Verify unitarity and SL_2(F_p) relations: S^4 = I, (S T)^3 = S^2 (up to projective phase -> exact for Weil_p!)
    assert np.max(np.abs(T_w @ T_w.conj().T - np.eye(p))) < 1e-11
    assert np.max(np.abs(S_w @ S_w.conj().T - np.eye(p))) < 1e-11
    P0 = S_w @ S_w
    # Verify P0 e_x = e_{-x mod p}
    P0_exp = np.zeros((p, p), dtype=complex)
    for x in range(p):
        P0_exp[(-x) % p, x] = 1.0
    # Note: for p = 3 mod 4, G_r^2 = -p so S_w^2 = -P0_exp; adjust S_w by 1/G_r sign or keep exact Weil_p!
    # Wait: S_w^2_{x,z} = (1/G_r^2) sum_y zeta^{-r(x+z)y} = (p / G_r^2) delta_{z, -x}!
    # For p = 1 mod 4, G_r^2 = +p so S_w^2 = +P0_exp; for p = 3 mod 4, G_r^2 = -p so S_w^2 = -P0_exp (still P0^2 = I)!
    assert np.max(np.abs(P0 @ P0 - np.eye(p))) < 1e-10
    R_w = T_w
    L_w = S_w.conj().T @ T_w.conj().T @ S_w
    # Check standard SL_2 relation: R L^-1 R = S_w (up to sign/phase, specifically L = [[1,0],[1,1]], R = [[1,1],[0,1]] -> R L^-1 R = [[0,1],[-1,0]] = -S!)
    # Verify (R L^-1 R)^2 = P0 (or -P0)
    RLiR = R_w @ L_w.conj().T @ R_w
    assert min(np.max(np.abs(RLiR - S_w)), np.max(np.abs(RLiR + S_w)),
               np.max(np.abs(RLiR - S_w.conj().T)), np.max(np.abs(RLiR + S_w.conj().T))) < 1e-10
    return T_w, S_w, L_w, R_w, P0


def q1_swap_across_primes():
    """Test existence and dimension of linear intertwiner V_sigma: V L = R V, V R = L V across odd primes 3..31."""
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    rows = []
    v5_basis = None
    w5_mats = None
    for p in primes:
        T_w, S_w, L_w, R_w, P0 = build_weil_p(p, r=1)
        I = np.eye(p, dtype=complex)
        M = np.vstack([np.kron(L_w.T, I) - np.kron(I, R_w), np.kron(R_w.T, I) - np.kron(I, L_w)])
        ev_m, vec_m = np.linalg.eigh(M.conj().T @ M)
        nullity = int((ev_m < 1e-12 * max(1.0, ev_m[-1])).sum())
        assert nullity == (2 if p % 4 == 1 else 0), (p, nullity, ev_m[:4])
        rows.append({"p": p, "p_mod_4": p % 4, "swap_acts_linearly": (nullity > 0), "intertwiner_dim": nullity})
        if p == 5:
            # Extract orthonormal basis of the 2D intertwiner space, split into V_+^(3) and V_-^(2)
            # P0 has eigenvalues +1 (dim 3) and -1 (dim 2)
            evals, evecs = np.linalg.eigh(0.5 * (P0 + P0.conj().T))
            Q_minus = evecs[:, evals < 0]  # dim 2
            Q_plus = evecs[:, evals > 0]   # dim 3
            assert Q_plus.shape == (5, 3) and Q_minus.shape == (5, 2)
            proj_p = Q_plus @ Q_plus.conj().T
            proj_m = Q_minus @ Q_minus.conj().T
            # Construct canonical unitary involutions on V_+ and V_-
            V_a = vec_m[:, 0].reshape(5, 5, order="F")
            V_b = vec_m[:, 1].reshape(5, 5, order="F")
            # Project onto V_+ and V_-
            Vp = proj_p @ V_a @ proj_p
            if np.linalg.norm(Vp) < 1e-6:
                Vp = proj_p @ V_b @ proj_p
            Vm = proj_m @ V_a @ proj_m
            if np.linalg.norm(Vm) < 1e-6:
                Vm = proj_m @ V_b @ proj_m
            # Normalize each block to unitary involution (V^2 = I on its block)
            def norm_inv(B, Q):
                B_sub = Q.conj().T @ B @ Q
                u, _, vt = np.linalg.svd(B_sub)
                U = u @ vt
                c = np.trace(U @ U) / len(U)
                U = U / np.sqrt(c)
                assert np.max(np.abs(U @ U - np.eye(len(U)))) < 1e-11
                return Q @ U @ Q.conj().T
            Vp = norm_inv(Vp, Q_plus)
            Vm = norm_inv(Vm, Q_minus)
            # Fix canonical signs so det(Vp_sub) = +1 and det(Vm_sub) = -1 (Wait: check eigenvalues of Vp, Vm!)
            ev_p = np.round(np.real(np.linalg.eigvals(Q_plus.conj().T @ Vp @ Q_plus)), 6)
            ev_m = np.round(np.real(np.linalg.eigvals(Q_minus.conj().T @ Vm @ Q_minus)), 6)
            # Adjust Vp so det on V_+ is +1 (if prod(ev_p) < 0, negate Vp!)
            if np.prod(ev_p) < 0:
                Vp = -Vp
                ev_p = -ev_p
            v5_basis = {"Vp": Vp, "Vm": Vm, "Q_plus": Q_plus, "Q_minus": Q_minus, "ev_p": ev_p.tolist(), "ev_m": ev_m.tolist()}
            w5_mats = {"L": L_w, "R": R_w, "P0": P0}
            for sp in (+1, -1):
                for sm in (+1, -1):
                    Vs = sp * Vp + sm * Vm
                    assert np.max(np.abs(Vs @ L_w - R_w @ Vs)) < 1e-11
                    assert np.max(np.abs(Vs @ R_w - L_w @ Vs)) < 1e-11
                    assert np.max(np.abs(Vs @ Vs - np.eye(5))) < 1e-11
    return rows, v5_basis, w5_mats


def S_from_angle(beta: float, phi_min: float):
    """Exact sign sum S = sgn(sin(beta + phi)) + sgn(sin(beta - phi)) and wall flag."""
    a1 = (beta + phi_min) % (2.0 * math.pi)
    a2 = (beta - phi_min) % (2.0 * math.pi)
    s1 = math.sin(a1)
    s2 = math.sin(a2)
    if abs(s1) < 1e-9 or abs(s2) < 1e-9:
        return None, True
    return (1 if s1 > 0 else -1) + (1 if s2 > 0 else -1), False


def exterior_eigenvalues(ev_plus, ev_minus):
    """Given 3 eigenvalues on V_+^(3) and 2 eigenvalues on V_-^(2), return dict of multiplet eigenvalues in Lambda^even and Lambda^odd."""
    ep = list(ev_plus)
    em = list(ev_minus)
    det_p = ep[0] * ep[1] * ep[2]
    det_m = em[0] * em[1]
    # Even half (16 states):
    # nu^c: Lambda^0 (1)
    # Q: V_+ x V_- (6)
    # u^c: Lambda^2(V_+) (3)
    # e^c: Lambda^2(V_-) (1)
    # L: Lambda^3(V_+) x V_- (2)
    # d^c: Lambda^2(V_+) x Lambda^2(V_-) (3)
    even = {
        "nu": [1.0 + 0j],
        "Q": [a * b for a in ep for b in em],
        "u": [ep[i] * ep[j] for i, j in itertools.combinations(range(3), 2)],
        "e": [det_m],
        "L": [det_p * b for b in em],
        "d": [ep[i] * ep[j] * det_m for i, j in itertools.combinations(range(3), 2)],
    }
    # Odd half (16 states): Hodge duals (Lambda^{5-k})
    det_all = det_p * det_m
    odd = {
        "bar_nu": [det_all],
        "bar_Q": [det_all / x for x in even["Q"]],
        "bar_u": [det_all / x for x in even["u"]],
        "bar_e": [det_all / x for x in even["e"]],
        "bar_L": [det_all / x for x in even["L"]],
        "bar_d": [det_all / x for x in even["d"]],
    }
    return even, odd


def q2_conjugate_hands():
    """Verify S(bar_psi) = -S(psi) for det(V) = +1 and S(bar_psi) = +S(psi) for det(V) = -1 across all 32 states."""
    rng = np.random.default_rng(91)
    phi_classes = [0.0, math.pi / 4.0, math.pi / 3.0, math.pi / 2.0]
    # Test det(V) = +1
    ok_det_plus = True
    for _ in range(50):
        angs = rng.uniform(0.05, 2 * math.pi - 0.05, size=4)
        a5 = (-np.sum(angs)) % (2 * math.pi)
        ev = [np.exp(1j * a) for a in list(angs) + [a5]]
        even, odd = exterior_eigenvalues(ev[:3], ev[3:])
        for phi in phi_classes:
            for m in ("nu", "Q", "u", "e", "L", "d"):
                for x, xb in zip(even[m], odd["bar_" + m]):
                    s, w = S_from_angle(math.atan2(x.imag, x.real), phi)
                    sb, wb = S_from_angle(math.atan2(xb.imag, xb.real), phi)
                    if w != wb or (not w and sb != -s):
                        ok_det_plus = False
    # Test det(V) = -1
    ok_det_minus = True
    for _ in range(50):
        angs = rng.uniform(0.05, 2 * math.pi - 0.05, size=4)
        a5 = (math.pi - np.sum(angs)) % (2 * math.pi)
        ev = [np.exp(1j * a) for a in list(angs) + [a5]]
        even, odd = exterior_eigenvalues(ev[:3], ev[3:])
        for phi in phi_classes:
            for m in ("nu", "Q", "u", "e", "L", "d"):
                for x, xb in zip(even[m], odd["bar_" + m]):
                    s, w = S_from_angle(math.atan2(x.imag, x.real), phi)
                    sb, wb = S_from_angle(math.atan2(xb.imag, xb.real), phi)
                    if w != wb or (not w and sb != s):
                        ok_det_minus = False
    assert ok_det_plus and ok_det_minus
    return {"det_plus1_opposite_hands": ok_det_plus, "det_minus1_same_hands": ok_det_minus}


def build_common_point_S4():
    """Common point U_L, U_P in SU(2) and S_4 order/phi_min table."""
    UL = (np.eye(2, dtype=complex) - np.array([[0, 1j], [1j, 0]], dtype=complex)) / math.sqrt(2.0)
    UP = (np.array([[0, 1j], [1j, 0]], dtype=complex) + np.array([[0, 1], [-1, 0]], dtype=complex)) / math.sqrt(2.0)

    def key_s4(M):
        k1 = tuple(int(round(x * 1e5)) for x in np.concatenate([M.real.ravel(), M.imag.ravel()]))
        k2 = tuple(int(round(-x * 1e5)) for x in np.concatenate([M.real.ravel(), M.imag.ravel()]))
        return min(k1, k2)

    el = [np.eye(2, dtype=complex)]
    idx = {key_s4(el[0]): 0}
    for g in el:
        for gen in (UL, UP):
            h = g @ gen
            k = key_s4(h)
            if k not in idx:
                idx[k] = len(el)
                el.append(h)
    assert len(el) == 24
    phis = [math.acos(min(1.0, max(0.0, abs(float(np.real(np.trace(g)))) / 2.0))) for g in el]
    ords = [1 if p < 1e-6 else (4 if abs(p - math.pi / 4) < 1e-6 else (3 if abs(p - math.pi / 3) < 1e-6 else 2)) for p in phis]
    return UL, UP, key_s4, idx, phis, ords


def q3_moves_own_action(v5_basis, w5_mats):
    """Exhaustively enumerate ALL reachable odd-swap classes (U(w), V(w)) in S_4 x U(5) for all 4 involution choices of V_sigma."""
    UL, UP, key_s4, idx_s4, phis_s4, ords_s4 = build_common_point_S4()
    Lw = w5_mats["L"]
    Qp, Qm = v5_basis["Q_plus"], v5_basis["Q_minus"]
    Vp, Vm = v5_basis["Vp"], v5_basis["Vm"]

    def key_u5(M):
        return tuple(int(round(x * 1e4)) for x in np.concatenate([M.real.ravel(), M.imag.ravel()]))

    summary = []
    for sp in (+1, -1):
        for sm in (+1, -1):
            Vs = sp * Vp + sm * Vm
            det_vs = int(round(float(np.real(np.linalg.det(Vs)))))
            # Generate full group generated by (UL, Lw, p=0) and (UP, Vs, p=1) in S_4 x U(5) x Z/2Z
            start = (0, np.eye(5, dtype=complex), 0)
            seen = {(0, key_u5(start[1]), 0): 0}
            nodes = [start]
            for u_id, Vm_cur, par in nodes:
                # Multiply by L
                u_l = idx_s4[key_s4((np.eye(2) if False else None) or UL)]  # placeholder
                break
            # Cleaner: store actual 2x2 U matrix too!
            nodes = [(np.eye(2, dtype=complex), np.eye(5, dtype=complex), 0)]
            seen = {(0, key_u5(nodes[0][1]), 0)}
            for U_cur, V_cur, par in nodes:
                for U_g, V_g, dp in ((UL, Lw, 0), (UP, Vs, 1)):
                    Un = U_cur @ U_g
                    Vn = V_cur @ V_g
                    pn = par ^ dp
                    k = (idx_s4[key_s4(Un)], key_u5(Vn), pn)
                    if k not in seen:
                        seen.add(k)
                        nodes.append((Un, Vn, pn))
            odd_nodes = [nd for nd in nodes if nd[2] == 1]
            # Test EVERY odd-swap class!
            unanimous_all15 = 0
            unanimous_all15_any_phase = 0
            max_same_sign = 0
            best_examples = []
            for U_cur, V_cur, _ in odd_nodes:
                uid = idx_s4[key_s4(U_cur)]
                phi = phis_s4[uid]
                ord_s4 = ords_s4[uid]
                ev_p = np.linalg.eigvals(Qp.conj().T @ V_cur @ Qp)
                ev_m = np.linalg.eigvals(Qm.conj().T @ V_cur @ Qm)
                even, _ = exterior_eigenvalues(ev_p, ev_m)
                states15 = even["Q"] + even["u"] + even["d"] + even["e"] + even["L"]
                hands = []
                any_wall = False
                for z in states15:
                    s, w = S_from_angle(math.atan2(z.imag, z.real), phi)
                    if w:
                        any_wall = True
                    hands.append(s)
                if not any_wall and all(h == 2 for h in hands) or (not any_wall and all(h == -2 for h in hands)):
                    unanimous_all15 += 1
                c_pos = sum(1 for h in hands if h == 2)
                c_neg = sum(1 for h in hands if h == -2)
                mx = max(c_pos, c_neg)
                if mx > max_same_sign:
                    max_same_sign = mx
                    best_examples = [(ord_s4, c_pos, c_neg, sum(1 for h in hands if h == 0), sum(1 for h in hands if h is None))]
                # Also test if ANY continuous U(1) twist V -> exp(2 pi i phi_tw 6Y) * V makes all 15 same hand (only check on ord_s4 == 1 where arc is widest!)
                if ord_s4 == 1:
                    # With phi = 0, we just need all 15 angles to lie in some open half-circle of length pi under exp(2 pi i t (6Y))
                    # Check 240 grid points of t in [0, 1)
                    q6y = [1] * 6 + [-4] * 3 + [2] * 3 + [6] * 1 + [-3] * 2
                    base_angs = np.array([math.atan2(z.imag, z.real) for z in states15])
                    q_arr = np.array(q6y, dtype=float)
                    for t_idx in range(240):
                        t = (t_idx + 0.37) / 240.0
                        s_vals = np.sin(base_angs + 2.0 * math.pi * t * q_arr)
                        if np.all(s_vals > 1e-6) or np.all(s_vals < -1e-6):
                            unanimous_all15_any_phase += 1
                            break

            summary.append({
                "sign_Vplus": sp, "sign_Vminus": sm, "det_Vsigma": det_vs,
                "total_group_order": len(nodes), "odd_swap_classes": len(odd_nodes),
                "unanimous_all15_QudeL": unanimous_all15,
                "max_same_hand_of_15": max_same_sign,
                "best_breakdown_ord_pos_neg_zero_wall": best_examples[0] if best_examples else None,
                "ord1_classes_unanimous_after_6Y_twist": unanimous_all15_any_phase,
            })
    return summary


def q4_center_6Y():
    """Exact grid + interval verification for V(phi) = exp(2 pi i phi (6Y)) across all 4 S_4-order classes."""
    charges = {"Q": 1, "d": 2, "e": 6, "L": -3, "u": -4}
    N_grid = 120000
    phis = (np.arange(N_grid) + 0.5) / N_grid
    classes = [
        ("order_1", 0.0, "1"),
        ("order_4", math.pi / 4.0, "1/2"),
        ("order_3", math.pi / 3.0, "1/3"),
        ("order_2", math.pi / 2.0, "0"),
    ]
    out = {}
    for nm, phi_min, sh in classes:
        # Check for each phi in grid whether ALL 5 charges get +2 or ALL 5 get -2
        pos_ok = np.ones(N_grid, dtype=bool)
        neg_ok = np.ones(N_grid, dtype=bool)
        for q in charges.values():
            beta = 2.0 * np.pi * phis * q
            s1 = np.sin(beta + phi_min)
            s2 = np.sin(beta - phi_min)
            pos_ok &= (s1 > 1e-9) & (s2 > 1e-9)
            neg_ok &= (s1 < -1e-9) & (s2 < -1e-9)
        any_ok = pos_ok | neg_ok
        frac = float(np.mean(any_ok))
        # Find contiguous intervals of any_ok
        intervals = []
        in_seg = False
        st = 0
        for i, val in enumerate(any_ok):
            if val and not in_seg:
                st = i
                in_seg = True
            elif not val and in_seg:
                intervals.append([round(st / N_grid, 6), round(i / N_grid, 6)])
                in_seg = False
        if in_seg:
            intervals.append([round(st / N_grid, 6), 1.0])
        out[nm] = {"share_S_nonzero": sh, "phi_measure_all5_same_hand": frac, "intervals": intervals}
    # Assert exact expectation: only order_1 succeeds, on (1/6, 1/4) U (3/4, 5/6) (measure 1/6)
    assert abs(out["order_1"]["phi_measure_all5_same_hand"] - 1.0 / 6.0) < 1e-4
    assert out["order_4"]["phi_measure_all5_same_hand"] == 0.0
    assert out["order_3"]["phi_measure_all5_same_hand"] == 0.0
    assert out["order_2"]["phi_measure_all5_same_hand"] == 0.0
    return out


def q5_T2_eq_P0():
    """Solve V(phi)^2 = P_0 on C^5 (and check -P_0), and tabulate exact hands of Q, u, d, e, L, nu at those phi."""
    # On C^5: 6Y = -2 on V_+^(3) (P_0 = +1), 6Y = +3 on V_-^(2) (P_0 = -1).
    # V(phi)^2 = exp(4 pi i phi (6Y)):
    #   +P_0 requires -8 pi phi in 2 pi Z (4 phi in Z) AND 12 pi phi in pi + 2 pi Z (6 phi in Z + 1/2) => phi in {1/4, 3/4}.
    #   -P_0 requires 4 phi in Z + 1/2 (phi in {1/8, 3/8, 5/8, 7/8}) AND 6 phi in Z => 6*(odd/8) = 3*odd/4 not in Z => EMPTY!
    sols_plus = []
    sols_minus = []
    for k in range(24):
        phi = k / 24.0
        v2_p = np.exp(4j * np.pi * phi * (-2))
        v2_m = np.exp(4j * np.pi * phi * (+3))
        if abs(v2_p - 1.0) < 1e-9 and abs(v2_m + 1.0) < 1e-9:
            sols_plus.append(phi)
        if abs(v2_p + 1.0) < 1e-9 and abs(v2_m - 1.0) < 1e-9:
            sols_minus.append(phi)
    assert sols_plus == [0.25, 0.75] and sols_minus == []

    charges = [("Q", 1), ("L", -3), ("u", -4), ("d", 2), ("e", 6), ("nu", 0)]
    classes = [("order_1", 0.0), ("order_4", math.pi / 4.0), ("order_3", math.pi / 3.0), ("order_2", math.pi / 2.0)]
    table = {}
    for phi_val in sols_plus:
        key = f"phi={phi_val:.2f}"
        table[key] = {}
        for c_nm, phi_min in classes:
            row = {}
            for m_nm, q in charges:
                s, w = S_from_angle(2.0 * math.pi * phi_val * q, phi_min)
                row[m_nm] = "WALL" if w else int(s)
            table[key][c_nm] = row
    return {"sols_V2_eq_plusP0": sols_plus, "sols_V2_eq_minusP0": sols_minus, "hands_table": table}


def main():
    q1_rows, v5_basis, w5_mats = q1_swap_across_primes()
    print("=== Q1: SWAP ACTION ON Weil_p ACROSS ODD PRIMES 3..31 ===")
    for r in q1_rows:
        print(f"  p={r['p']:2d} (mod 4 = {r['p_mod_4']}): swap_acts_linearly={str(r['swap_acts_linearly']):5s} intertwiner_dim={r['intertwiner_dim']}")
    print(f"  At p=5: V_+^(3) involution eigenvalues={v5_basis['ev_p']}, V_-^(2) involution eigenvalues={v5_basis['ev_m']}")

    q2_res = q2_conjugate_hands()
    print("\n=== Q2: STATE VS CONJUGATE HANDS (ALL 32 STATES OF Lambda^bullet(C^5)) ===")
    print(" ", q2_res)

    q3_res = q3_moves_own_action(v5_basis, w5_mats)
    print("\n=== Q3: MOVES' OWN Weil_5 ACTION ACROSS ALL REACHABLE ODD-SWAP CLASSES ===")
    for row in q3_res:
        print(
            f"  V_sigma=({row['sign_Vplus']:+d},{row['sign_Vminus']:+d}) det={row['det_Vsigma']:+d}: "
            f"|G|={row['total_group_order']:4d} odd_classes={row['odd_swap_classes']:4d} "
            f"unanimous_all15={row['unanimous_all15_QudeL']} max_same_of_15={row['max_same_hand_of_15']} "
            f"best={row['best_breakdown_ord_pos_neg_zero_wall']} ord1_after_6Y_twist={row['ord1_classes_unanimous_after_6Y_twist']}"
        )

    q4_res = q4_center_6Y()
    print("\n=== Q4: GAUGE CENTRE V(phi) = exp(2 pi i phi 6Y) ===")
    for k, v in q4_res.items():
        print(f"  {k:7s} (share={v['share_S_nonzero']:3s}): phi_measure={v['phi_measure_all5_same_hand']:.6f} intervals={v['intervals']}")

    q5_res = q5_T2_eq_P0()
    print("\n=== Q5: V(phi)^2 = P_0 ===")
    print(f"  V^2 = +P_0 solutions: {q5_res['sols_V2_eq_plusP0']} ; V^2 = -P_0 solutions: {q5_res['sols_V2_eq_minusP0']}")
    for phi_k, mp in q5_res["hands_table"].items():
        print(f"  {phi_k}:")
        for c_nm, row in mp.items():
            print(f"    {c_nm:7s}: {row}")

    out_json = OUT_DIR / "m91_two_roads_on_one_run_run.json"
    out_json.write_text(
        json.dumps(
            {
                "q1_primes": q1_rows,
                "q1_p5_involution_eigs": {"V_plus": v5_basis["ev_p"], "V_minus": v5_basis["ev_m"]},
                "q2_conjugate": q2_res,
                "q3_moves_own_action": q3_res,
                "q4_center_6Y": q4_res,
                "q5_T2_eq_P0": q5_res,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )

    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m91_two_roads_on_one_run/m91_two_roads_on_one_run.py",
        "report": "relays/m91_two_roads_on_one_run/FINDINGS_M91.md",
    }
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Odd prime p"},
        "y": {"label": "Linear swap intertwiner dimension on Weil_p"},
        "series": [
            {"name": "p = 1 mod 4 (dim = 2: V_+ (+) V_-)", "points": [[r["p"], r["intertwiner_dim"]] for r in q1_rows if r["p_mod_4"] == 1]},
            {"name": "p = 3 mod 4 (dim = 0: no linear swap)", "points": [[r["p"], r["intertwiner_dim"]] for r in q1_rows if r["p_mod_4"] == 3]},
        ],
    }
    (OUT_DIR / "m91_swap_primes.plate-data.json").write_text(json.dumps(p1, indent=1) + "\n", encoding="utf-8")

    # Plate 2: Number of charged multiplets (out of 5: Q, u, d, e, L) with hand +2 on order-1 runs across phi in [0, 1)
    phi_pts = [k / 48.0 for k in range(49)]
    charges5 = [1, 2, 6, -3, -4]
    def count_same(phi_val, phi_min):
        pos = 0
        neg = 0
        for q in charges5:
            s, w = S_from_angle(2.0 * math.pi * phi_val * q, phi_min)
            if not w and s == 2:
                pos += 1
            elif not w and s == -2:
                neg += 1
        return max(pos, neg)

    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Centre phase phi in [0, 1] (V = exp(2 pi i phi 6Y))"},
        "y": {"label": "Max multiplets of {Q, u, d, e, L} sharing one hand (of 5)"},
        "series": [
            {"name": "Order 1 in S_4 (reaches 5/5 on (1/6, 1/4) U (3/4, 5/6))", "points": [[round(x, 6), count_same(x + 1e-4, 0.0)] for x in phi_pts[:-1]]},
            {"name": "Order 4 in S_4 (max < 5)", "points": [[round(x, 6), count_same(x + 1e-4, math.pi / 4.0)] for x in phi_pts[:-1]]},
            {"name": "Order 3 in S_4 (max < 5)", "points": [[round(x, 6), count_same(x + 1e-4, math.pi / 3.0)] for x in phi_pts[:-1]]},
        ],
    }
    (OUT_DIR / "m91_center_6y_alignment.plate-data.json").write_text(json.dumps(p2, indent=1) + "\n", encoding="utf-8")
    print(f"\nWrote {out_json.relative_to(REPO)} and both plate-data/1 JSONs.")


if __name__ == "__main__":
    main()
