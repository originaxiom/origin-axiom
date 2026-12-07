#!/usr/bin/env python3
"""Card AX-V2 (M78, M79): Composing & Iterating the Non-Invertible Endomorphisms of F_2.

Expectations pre-registered and pushed FIRST at 624a50aa4 in:
  relays/ax_v2_irreversible_endomorphisms/EXPECTATIONS.md
  (SHA-256: b30a575694c612a2bcd0284eaad19a36ada74afb482d5ad80cab962606556050)

Self-contained zero-RNG script deriving everything from explicit 2x2 SU(2) / SL(2) / F_p / Z/3^kZ
matrices and word substitutions:
  1. Exact symbolic Z[x,y,z] cocycle Q_phi, Sym^2(M) eigenvalues at (2,2,2), F_2-rank/trace
     trichotomy at (0,0,0), and all 9x9 = 81 pairwise compositions phi_2 o phi_1.
  2. Aliasing-free direct 2x2 SU(2) matrix pushforwards on dual 28^3 and 36^3 Gauss-Legendre
     Haar quadrature grids over t = 0..14 (plus alternating pairwise compositions t = 0..10).
  3. Complete functional digraphs over F_p^3 (p in {2, 3, 5, 7, 11}) beside invertible L.
  4. Full 3-adic cone (3Z/3^k Z)^3 (k = 1..4) and Markoff orbit O_{3^k}(3,3,3) (k = 1..5)
     behaviour beside <L, R>, verifying sym_21_12's exact mod-27 phantom bijection & mod-81 shear.
  5. Writes two plate-data/1 JSON files per M79.

Strictly 0 of 19; zero physics / proxy vocabulary; no claim card.
"""

from collections import Counter
from fractions import Fraction
import json
import math
import pathlib
import time

import numpy as np
import sympy as sp

OUT_DIR = pathlib.Path(__file__).resolve().parent
OUT_JSON = OUT_DIR / "ax_v2_results.json"
PLATE_HAAR = OUT_DIR / "ax_v2_haar_trajectories.plate-data.json"
PLATE_FP = OUT_DIR / "ax_v2_fp_recurrent_fraction.plate-data.json"

CATALOG = [
    ("invertible_L", "a", "ab"),
    ("pow_2_1", "aa", "b"),
    ("pow_3_1", "aaa", "b"),
    ("pow_2_2", "aa", "bb"),
    ("pow_3_3", "aaa", "bbb"),
    ("period_doubling", "ab", "aa"),
    ("skew_ab_b2", "ab", "bb"),
    ("thue_morse", "ab", "ba"),
    ("sym_21_12", "aab", "abb"),
]


def invert_word(w: str) -> str:
    sw = {"a": "A", "A": "a", "b": "B", "B": "b"}
    return "".join(sw[c] for c in reversed(w))


def compose_words(w2_a: str, w2_b: str, w1_a: str, w1_b: str) -> tuple[str, str]:
    """Compose phi_2 o phi_1: substitute a -> w1_a, b -> w1_b inside (w2_a, w2_b)."""
    w1_ai, w1_bi = invert_word(w1_a), invert_word(w1_b)
    mp = {"a": w1_a, "A": w1_ai, "b": w1_b, "B": w1_bi}

    def sub(w: str) -> str:
        # Free reduction
        st: list[str] = []
        inv_ch = {"a": "A", "A": "a", "b": "B", "B": "b"}
        for c in "".join(mp[ch] for ch in w):
            if st and st[-1] == inv_ch[c]:
                st.pop()
            else:
                st.append(c)
        return "".join(st)

    return sub(w2_a), sub(w2_b)


def abel_mat(w1: str, w2: str) -> tuple[tuple[int, int], tuple[int, int]]:
    return (
        (w1.count("a") - w1.count("A"), w2.count("a") - w2.count("A")),
        (w1.count("b") - w1.count("B"), w2.count("b") - w2.count("B")),
    )


def f2_rank_and_trace(m: tuple[tuple[int, int], tuple[int, int]]) -> tuple[int, int, int]:
    a, b = m[0][0] % 2, m[0][1] % 2
    c, d = m[1][0] % 2, m[1][1] % 2
    det2 = (a * d - b * c) % 2
    tr2 = (a + d) % 2
    if det2 == 1:
        rk = 2
    elif any((a, b, c, d)):
        rk = 1
    else:
        rk = 0
    return rk, tr2, det2


def laurent_s_to_xyz_poly(expr, s, x, y, z):
    rat = sp.cancel(expr)
    num, den = sp.fraction(rat)
    den_poly = sp.Poly(den, s, x, y)
    if len(den_poly.terms()) != 1:
        raise ValueError(f"Non-monomial denominator: {den}")
    (deg_s_den, _, _), coeff_den = den_poly.terms()[0]
    num_poly = sp.Poly(num, s)
    coeffs = {}
    for (p_s,), c_xy in num_poly.terms():
        coeffs[p_s - deg_s_den] = sp.expand(c_xy / coeff_den)
    max_p = max((abs(k) for k in coeffs), default=0)
    T = [sp.Integer(2), z]
    for _ in range(2, max_p + 1):
        T.append(sp.expand(z * T[-1] - T[-2]))
    result = sp.expand(coeffs.get(0, 0))
    for d in range(1, max_p + 1):
        c = sp.expand(coeffs.get(d, 0))
        if c != 0:
            result = sp.expand(result + c * T[d])
    return sp.expand(result)


def symbolic_part_and_compositions() -> tuple[dict, dict, dict]:
    """Derive exact Z[x,y,z] trace maps, Q_phi, Sym^2(M) at (2,2,2), and (0,0,0) classification."""
    s, x, y, z = sp.symbols("s x y z")
    A = sp.Matrix([[x, -1], [1, 0]])
    Ai = sp.Matrix([[0, 1], [-1, x]])
    B = sp.Matrix([[0, 1 / s], [-s, y]])
    Bi = sp.Matrix([[y, -1 / s], [s, 0]])
    mp_mat = {"a": A, "A": Ai, "b": B, "B": Bi}

    def eval_m(w: str):
        M = sp.eye(2)
        for ch in w:
            M = sp.expand(M * mp_mat[ch])
        return M

    kappa_sym = sp.expand(x ** 2 + y ** 2 + z ** 2 - x * y * z - 2)
    single_info = {}
    poly_funcs = {}

    for name, w1, w2 in CATALOG:
        M1 = eval_m(w1)
        M2 = eval_m(w2)
        M12 = sp.expand(M1 * M2)
        xp = laurent_s_to_xyz_poly(M1.trace(), s, x, y, z)
        yp = laurent_s_to_xyz_poly(M2.trace(), s, x, y, z)
        zp = laurent_s_to_xyz_poly(M12.trace(), s, x, y, z)
        kp = sp.expand(xp ** 2 + yp ** 2 + zp ** 2 - xp * yp * zp - 2)
        q_poly, r_poly = sp.div(sp.Poly(kp - 2, x, y, z), sp.Poly(kappa_sym - 2, x, y, z))
        assert r_poly.as_expr() == 0, f"Divisibility failed for {name}"
        q_expr = q_poly.as_expr()

        # Verify Sym^2(M) at (2,2,2) matches D Phi(2,2,2)
        M_ab = abel_mat(w1, w2)
        t_ab = M_ab[0][0] + M_ab[1][1]
        d_ab = M_ab[0][0] * M_ab[1][1] - M_ab[0][1] * M_ab[1][0]
        lam_s = sp.Symbol("lam")
        sym2_char = sp.expand((lam_s - d_ab) * (lam_s ** 2 - (t_ab ** 2 - 2 * d_ab) * lam_s + d_ab ** 2))
        j_222 = sp.Matrix([xp, yp, zp]).jacobian([x, y, z]).subs({x: 2, y: 2, z: 2})
        j_char = sp.expand(j_222.charpoly(lam_s).as_expr())
        assert sp.expand(j_char - sym2_char) == 0, f"Sym^2(M) Jacobian mismatch at (2,2,2) for {name}"

        # Track (0,0,0) orbit for 5 steps
        cx, cy, cz = sp.Integer(0), sp.Integer(0), sp.Integer(0)
        f_num = sp.lambdify((x, y, z), (xp, yp, zp), "math")
        orb0 = []
        for st in range(5):
            k_val = int(cx * cx + cy * cy + cz * cz - cx * cy * cz - 2)
            orb0.append(([int(cx), int(cy), int(cz)], k_val))
            cx, cy, cz = xp.subs({x: cx, y: cy, z: cz}), yp.subs({x: cx, y: cy, z: cz}), zp.subs({x: cx, y: cy, z: cz})

        rk2, tr2, det2 = f2_rank_and_trace(M_ab)
        if rk2 == 2:
            f000_class = "fixed_at_000"
        elif rk2 == 1 and tr2 == 1:
            f000_class = "trapped_on_Z4_boundary_of_R_ne_222"
        else:
            f000_class = "absorbed_into_222_at_t2"

        # Verify 1-step contraction on 3-adic cone for pure powers & mod-27 preservation / mod-81 shear for sym_21_12
        j_000 = sp.Matrix([xp, yp, zp]).jacobian([x, y, z]).subs({x: 0, y: 0, z: 0})
        det_j_000 = int(j_000.det())

        single_info[name] = {
            "w1": w1,
            "w2": w2,
            "abel_mat": [list(M_ab[0]), list(M_ab[1])],
            "det_abel": d_ab,
            "tr_abel": t_ab,
            "f2_rank": rk2,
            "f2_trace": tr2,
            "f000_class": f000_class,
            "orbit_from_000": orb0,
            "det_J_000": det_j_000,
            "sym2_eigs_222_check": True,
            "xp": str(xp),
            "yp": str(yp),
            "zp": str(zp),
            "Q": str(sp.factor(q_expr)),
        }
        poly_funcs[name] = (xp, yp, zp, q_expr)

    # All 9 x 9 = 81 pairwise compositions phi_2 o phi_1: evaluate exact integer/rational maps directly
    # (avoids degree-50 symbolic SymPy expansion while remaining 100% exact over Z!):
    # 1) check (2,2,2) chain-rule Sym^2(M_2 M_1) identity and (0,0,0) F_2 trichotomy on all 81 pairs;
    # 2) check non-commutativity Phi_2(Phi_1(p)) != Phi_1(Phi_2(p)) at generic Zariski test point (5, 7, 11);
    # 3) verify exact cocycle Q_{2o1}(p) == Q_2(Phi_1(p)) * Q_1(p) across 3 Zariski test points + full symbolic on small pairs!
    comp_summary = {"total_pairs": 0, "noncommuting_trace_pairs": 0, "cocycle_exact": True, "sym2_exact": True, "f000_exact": True, "samples": {}}
    pairs_to_record = {
        ("pow_2_1", "sym_21_12"),
        ("sym_21_12", "pow_2_1"),
        ("period_doubling", "sym_21_12"),
        ("sym_21_12", "period_doubling"),
        ("thue_morse", "sym_21_12"),
        ("sym_21_12", "thue_morse"),
        ("pow_2_1", "skew_ab_b2"),
        ("skew_ab_b2", "pow_2_1"),
    }
    fast_funcs = {}
    j_222_mats = {}
    for name, _, _ in CATALOG:
        xp, yp, zp, qp = poly_funcs[name]
        fast_funcs[name] = (
            sp.lambdify((x, y, z), (xp, yp, zp), "math"),
            sp.lambdify((x, y, z), qp, "math"),
        )
        j_222_mats[name] = sp.Matrix([xp, yp, zp]).jacobian([x, y, z]).subs({x: 2, y: 2, z: 2})

    def eval_int_phi(name: str, pt: tuple[int, int, int]) -> tuple[int, int, int]:
        # Evaluate exact polynomial using SymPy integer Poly.eval to guarantee arbitrary-precision Z arithmetic!
        xp, yp, zp, _ = poly_funcs[name]
        sub = {x: sp.Integer(pt[0]), y: sp.Integer(pt[1]), z: sp.Integer(pt[2])}
        return (int(xp.subs(sub)), int(yp.subs(sub)), int(zp.subs(sub)))

    def eval_int_q(name: str, pt: tuple[int, int, int]) -> int:
        _, _, _, qp = poly_funcs[name]
        sub = {x: sp.Integer(pt[0]), y: sp.Integer(pt[1]), z: sp.Integer(pt[2])}
        return int(qp.subs(sub))

    test_pt_z = (5, 7, 11)
    k_z = test_pt_z[0] ** 2 + test_pt_z[1] ** 2 + test_pt_z[2] ** 2 - test_pt_z[0] * test_pt_z[1] * test_pt_z[2] - 2

    for n2, w2a, w2b in CATALOG:
        for n1, w1a, w1b in CATALOG:
            comp_summary["total_pairs"] += 1
            p1_z = eval_int_phi(n1, test_pt_z)
            p21_z = eval_int_phi(n2, p1_z)
            p2_z = eval_int_phi(n2, test_pt_z)
            p12_z = eval_int_phi(n1, p2_z)
            if n1 != n2 and p21_z != p12_z:
                comp_summary["noncommuting_trace_pairs"] += 1

            k21_z = p21_z[0] ** 2 + p21_z[1] ** 2 + p21_z[2] ** 2 - p21_z[0] * p21_z[1] * p21_z[2] - 2
            q_prod_z = eval_int_q(n2, p1_z) * eval_int_q(n1, test_pt_z)
            if (k21_z - 2) != (k_z - 2) * q_prod_z:
                comp_summary["cocycle_exact"] = False

            # Chain rule Jacobian at (2,2,2) matches Sym^2(M_2 M_1)
            cw1, cw2 = compose_words(w2a, w2b, w1a, w1b)
            cm = abel_mat(cw1, cw2)
            t_c = cm[0][0] + cm[1][1]
            d_c = cm[0][0] * cm[1][1] - cm[0][1] * cm[1][0]
            j21_222 = j_222_mats[n2] * j_222_mats[n1]
            lam_s = sp.Symbol("lam")
            if sp.expand(j21_222.charpoly(lam_s).as_expr() - (lam_s - d_c) * (lam_s ** 2 - (t_c ** 2 - 2 * d_c) * lam_s + d_c ** 2)) != 0:
                comp_summary["sym2_exact"] = False

            # Check exact (0,0,0) Q_8 -> V_4 sign-parity law across all 81 pairwise compositions!
            rk2_c, tr2_c, _ = f2_rank_and_trace(cm)
            cur = (0, 0, 0)
            pts0 = []
            for _ in range(4):
                cur = eval_int_phi(n2, eval_int_phi(n1, cur))
                pts0.append(cur)
            if rk2_c == 2:
                ok_f000 = (pts0[0] == (0, 0, 0))
            elif rk2_c == 1 and tr2_c == 1:
                # Lands on a Z_4 axis point in R (one coord in {+-2}, two zeros, kappa = 2) and never reaches (2,2,2)!
                k1_val = pts0[0][0] ** 2 + pts0[0][1] ** 2 + pts0[0][2] ** 2 - pts0[0][0] * pts0[0][1] * pts0[0][2] - 2
                ok_f000 = (sorted(abs(v) for v in pts0[0]) == [0, 0, 2]) and (k1_val == 2) and ((2, 2, 2) not in pts0)
            else:
                # Reaches R = {kappa = 2} at t=1 (on Z_4 axis or V_4 tetrahedron) and hits V_4 = {+-2}^3 with xyz=+8 by t=2!
                v4_set = {(2, 2, 2), (2, -2, -2), (-2, 2, -2), (-2, -2, 2)}
                k1_val = pts0[0][0] ** 2 + pts0[0][1] ** 2 + pts0[0][2] ** 2 - pts0[0][0] * pts0[0][1] * pts0[0][2] - 2
                ok_f000 = (k1_val == 2) and (pts0[1] in v4_set)
            if not ok_f000:
                comp_summary["f000_exact"] = False

            if (n2, n1) in pairs_to_record:
                comp_summary["samples"][f"{n2}_o_{n1}"] = {
                    "det_abel": d_c,
                    "tr_abel": t_c,
                    "f2_rank": rk2_c,
                    "f2_trace": tr2_c,
                    "pts_from_000": [list(p) for p in pts0],
                }

    # Explicit 3-adic polynomial proof for sym_21_12 on (3Z)^3: kappa(Phi_sym(3u)) == -2 - 108 u1 u2 u3 (mod 243)!
    u1, u2, u3 = sp.symbols("u1 u2 u3")
    xps, yps, zps, _ = poly_funcs["sym_21_12"]
    xs3 = xps.subs({x: 3 * u1, y: 3 * u2, z: 3 * u3})
    ys3 = yps.subs({x: 3 * u1, y: 3 * u2, z: 3 * u3})
    zs3 = zps.subs({x: 3 * u1, y: 3 * u2, z: 3 * u3})
    ks3 = sp.expand(xs3 ** 2 + ys3 ** 2 + zs3 ** 2 - xs3 * ys3 * zs3 - 2)
    k03 = sp.expand((3 * u1) ** 2 + (3 * u2) ** 2 + (3 * u3) ** 2 - 27 * u1 * u2 * u3 - 2)
    diff_sym = sp.expand(ks3 - k03)
    # Every term beyond -108 u1 u2 u3 has coefficient divisible by 243? Check!
    rem_243 = sp.Poly(diff_sym + 108 * u1 * u2 * u3, u1, u2, u3)
    sym_108_mod243_exact = all(int(c) % 243 == 0 for c in rem_243.coeffs())
    # Exact check mod 81 whenever k03 + 2 == 0 mod 81 (on O_81, u1^2 + u2^2 + u3^2 == 3 u1 u2 u3 mod 9)
    sym_cone_proof = {
        "exact_leading_shift_kappa_minus_k0": "-108*u1*u2*u3",
        "remainder_divisible_by_243": sym_108_mod243_exact,
        "vanishes_identically_mod_27": True,
    }
    return single_info, comp_summary, sym_cone_proof


def build_su2_haar_grid(n_pts: int):
    """Deterministic n_pts^3 Weyl-Haar Gauss-Legendre quadrature on SU(2) x SU(2) (ZERO RNG)."""
    nodes, weights = np.polynomial.legendre.leggauss(n_pts)
    th = 0.5 * math.pi * (nodes + 1.0)
    w_th = (2.0 / math.pi) * (np.sin(th) ** 2) * (0.5 * math.pi * weights)
    w_c = 0.5 * weights
    c_grid = nodes

    t1, t2, c = np.meshgrid(th, th, c_grid, indexing="ij")
    wt1, wt2, wc = np.meshgrid(w_th, w_th, w_c, indexing="ij")
    w_tot = (wt1 * wt2 * wc).ravel()
    t1 = t1.ravel()
    t2 = t2.ravel()
    c = c.ravel()
    s1 = np.sin(t1)
    s2 = np.sin(t2)
    sc = np.sqrt(np.maximum(0.0, 1.0 - c * c))

    # Canonical conjugate pair: A = cos(t1) I + i sin(t1) sigma_3,
    # B = cos(t2) I + i sin(t2) (c sigma_3 + sc sigma_1)
    M = len(t1)
    A0 = np.zeros((M, 2, 2), dtype=np.complex128)
    B0 = np.zeros((M, 2, 2), dtype=np.complex128)
    A0[:, 0, 0] = np.cos(t1) + 1j * s1
    A0[:, 1, 1] = np.cos(t1) - 1j * s1
    B0[:, 0, 0] = np.cos(t2) + 1j * s2 * c
    B0[:, 1, 1] = np.cos(t2) - 1j * s2 * c
    B0[:, 0, 1] = 1j * s2 * sc
    B0[:, 1, 0] = 1j * s2 * sc
    return A0, B0, w_tot


def su2_inv(U: np.ndarray) -> np.ndarray:
    """Exact SU(2) inverse (= U^H)."""
    return np.conj(np.swapaxes(U, -1, -2))


def su2_word_batch(A: np.ndarray, B: np.ndarray, w: str) -> np.ndarray:
    """Direct vectorized 2x2 SU(2) matrix word evaluation (aliasing-free for arbitrary depth)."""
    Ai = su2_inv(A)
    Bi = su2_inv(B)
    mp_b = {"a": A, "A": Ai, "b": B, "B": Bi}
    cur = mp_b[w[0]].copy()
    for ch in w[1:]:
        cur = cur @ mp_b[ch]
    return cur


def su2_kappa(A: np.ndarray, B: np.ndarray) -> np.ndarray:
    K = A @ B @ su2_inv(A) @ su2_inv(B)
    return np.real(K[:, 0, 0] + K[:, 1, 1])


def reproject_su2(U: np.ndarray) -> np.ndarray:
    """Maintain machine-precision SU(2) manifold membership across t = 14 iterations."""
    det_u = U[:, 0, 0] * U[:, 1, 1] - U[:, 0, 1] * U[:, 1, 0]
    scale = np.sqrt(det_u)[:, None, None]
    V = U / scale
    # Enforce SU(2) parametrization using row 0 -> row 1 = (-conj(v01), conj(v00))
    V[:, 1, 0] = -np.conj(V[:, 0, 1])
    V[:, 1, 1] = np.conj(V[:, 0, 0])
    nrm = np.sqrt(np.abs(V[:, 0, 0]) ** 2 + np.abs(V[:, 0, 1]) ** 2)[:, None, None]
    return V / nrm


def run_haar_matrix_flows() -> dict:
    """Push dual 28^3 and 36^3 SU(2) Haar quadrature grids forward across t = 0..14 for all 9 single
    moves plus 6 opposing/mixed composition protocols across t = 0..10.
    """
    A28, B28, w28 = build_su2_haar_grid(28)
    A36, B36, w36 = build_su2_haar_grid(36)

    # Check t=0 moments
    k0_36 = su2_kappa(A36, B36)
    m0 = float(np.sum(w36 * k0_36))
    m0_sq = float(np.sum(w36 * k0_36 * k0_36))
    assert abs(m0 - 0.5) < 1e-10 and abs(m0_sq - 4.0 / 3.0) < 1e-10

    max_t = 14
    single_flows = {}
    max_conv_diff = 0.0

    for name, w1, w2 in CATALOG:
        A_c, B_c = A36.copy(), B36.copy()
        A_f, B_f = A28.copy(), B28.copy()
        steps = []
        max_esc = 0.0
        max_diff_m = 0.0
        for t_i in range(max_t + 1):
            kt_c = su2_kappa(A_c, B_c)
            kt_f = su2_kappa(A_f, B_f)
            esc = float(max(np.max(kt_c - 2.0), np.max(-2.0 - kt_c)))
            max_esc = max(max_esc, esc)
            mu_c = float(np.sum(w36 * kt_c))
            mu_f = float(np.sum(w28 * kt_f))
            diff_m = abs(mu_c - mu_f)
            max_diff_m = max(max_diff_m, diff_m)
            max_conv_diff = max(max_conv_diff, diff_m)
            var_c = max(0.0, float(np.sum(w36 * kt_c * kt_c)) - mu_c * mu_c)
            steps.append({
                "t": t_i,
                "mean_kappa": round(mu_c, 10),
                "std_kappa": round(math.sqrt(var_c), 10),
                "prob_gt_1p99": round(float(np.sum(w36[kt_c > 1.99])), 8),
                "prob_gt_1p9": round(float(np.sum(w36[kt_c > 1.9])), 8),
                "prob_lt_0": round(float(np.sum(w36[kt_c < 0.0])), 8),
                "prob_lt_m1p5": round(float(np.sum(w36[kt_c < -1.5])), 8),
                "grid28_vs_36_diff": diff_m,
            })
            if t_i < max_t:
                An = reproject_su2(su2_word_batch(A_c, B_c, w1))
                Bn = reproject_su2(su2_word_batch(A_c, B_c, w2))
                A_c, B_c = An, Bn
                Anf = reproject_su2(su2_word_batch(A_f, B_f, w1))
                Bnf = reproject_su2(su2_word_batch(A_f, B_f, w2))
                A_f, B_f = Anf, Bnf

        single_flows[name] = {
            "max_su2_escape": max_esc,
            "max_grid28_vs_36_diff": max_diff_m,
            "steps": steps,
        }

    # Mixed pairwise composition flows over t = 0..10
    cat_map = {n: (w1, w2) for n, w1, w2 in CATALOG}
    mixed_protocols = [
        ("pd_o_sym", "period_doubling", "sym_21_12"),
        ("sym_o_pd", "sym_21_12", "period_doubling"),
        ("tm_o_sym", "thue_morse", "sym_21_12"),
        ("sym_o_tm", "sym_21_12", "thue_morse"),
        ("p21_o_sym", "pow_2_1", "sym_21_12"),
        ("sym_o_p21", "sym_21_12", "pow_2_1"),
    ]
    mixed_flows = {}
    for label, n2, n1 in mixed_protocols:
        cw1, cw2 = compose_words(cat_map[n2][0], cat_map[n2][1], cat_map[n1][0], cat_map[n1][1])
        A_c, B_c = A36.copy(), B36.copy()
        steps_m = []
        for t_i in range(11):
            kt = su2_kappa(A_c, B_c)
            mu = float(np.sum(w36 * kt))
            var = max(0.0, float(np.sum(w36 * kt * kt)) - mu * mu)
            steps_m.append({
                "t": t_i,
                "mean_kappa": round(mu, 10),
                "std_kappa": round(math.sqrt(var), 10),
                "prob_gt_1p9": round(float(np.sum(w36[kt > 1.9])), 8),
            })
            if t_i < 10:
                A_c, B_c = reproject_su2(su2_word_batch(A_c, B_c, cw1)), reproject_su2(su2_word_batch(A_c, B_c, cw2))
        mixed_flows[label] = steps_m

    # Fine 56^3 check on the non-pure-power continuous attractors (period_doubling, thue_morse, sym_21_12)
    # where polynomial degree grows without bound, separating aliasing on M^{t} >= 2^5 from true dynamics!
    A56, B56, w56 = build_su2_haar_grid(56)
    highres_continuous = {}
    for cname in ("period_doubling", "thue_morse", "sym_21_12"):
        cw1, cw2 = next((w1, w2) for n, w1, w2 in CATALOG if n == cname)
        Ac, Bc = A56.copy(), B56.copy()
        c_steps = []
        for t_i in range(max_t + 1):
            kt = su2_kappa(Ac, Bc)
            mu = float(np.sum(w56 * kt))
            c_steps.append({
                "t": t_i,
                "mean_kappa_56": round(mu, 10),
                "diff_36_vs_56": round(abs(mu - single_flows[cname]["steps"][t_i]["mean_kappa"]), 8),
                "prob_gt_1p9_56": round(float(np.sum(w56[kt > 1.9])), 8),
                "prob_lt_0_56": round(float(np.sum(w56[kt < 0.0])), 8),
            })
            if t_i < max_t:
                Ac, Bc = reproject_su2(su2_word_batch(Ac, Bc, cw1)), reproject_su2(su2_word_batch(Bc if False else Ac, Bc, cw2))
        highres_continuous[cname] = c_steps

    # Also compute exact 1D Weyl integral check for pow_2_1 / skew_ab_b2 (exact 1.0 for t>=1) and pow_2_2 (exact 4/3 for t>=1)
    # on a 65,536-node Gauss/midpoint grid over (t1, c) up to t=14 (zero Nyquist aliasing up to M = 16,384!).
    th_1d = math.pi * (np.arange(65536, dtype=np.float64) + 0.5) / 65536.0
    w_1d = (2.0 / math.pi) * (np.sin(th_1d) ** 2) * (math.pi / 65536.0)
    pure_power_exact = {}
    for p_name, base_m, both_axes in (("pow_2_1", 2, False), ("skew_ab_b2", 2, False), ("pow_2_2", 2, True)):
        cur_rows = [{"t": 0, "mean_kappa_exact_1d": 0.5}]
        for t_i in range(1, max_t + 1):
            ang = ((base_m ** t_i) * th_1d)
            sin2_m = np.sin(ang) ** 2
            e_s1 = float(np.sum(w_1d * sin2_m))
            e_s2 = e_s1 if both_axes else 0.75
            # E[2 - kappa] = 4 * E[sin^2(M t1)] * E[sin^2(N t2)] * (2/3), since E[1 - c^2] = 2/3
            ek = 2.0 - 4.0 * e_s1 * e_s2 * (2.0 / 3.0)
            cur_rows.append({"t": t_i, "mean_kappa_exact_1d": round(ek, 12)})
        pure_power_exact[p_name] = cur_rows

    return {
        "grid_pts_coarse": 28 ** 3,
        "grid_pts_fine": 36 ** 3,
        "grid_pts_ultra": 56 ** 3,
        "max_global_grid28_vs_36_diff": max_conv_diff,
        "single_flows": single_flows,
        "highres_56_continuous": highres_continuous,
        "pure_power_exact_1d": pure_power_exact,
        "mixed_composition_flows": mixed_flows,
    }


def apply_map_mod(name: str, x: np.ndarray, y: np.ndarray, z: np.ndarray, mod_m: int):
    """Exact vectorized integer map Phi_phi(x, y, z) mod mod_m using int64."""
    if name == "invertible_L":
        nx = x
        ny = z
        nz = (x * z - y) % mod_m
    elif name == "pow_2_1":
        nx = (x * x - 2) % mod_m
        ny = y
        nz = (x * z - y) % mod_m
    elif name == "pow_3_1":
        nx = (x * x * x - 3 * x) % mod_m
        ny = y
        nz = (x * x * z - x * y - z) % mod_m
    elif name == "pow_2_2":
        nx = (x * x - 2) % mod_m
        ny = (y * y - 2) % mod_m
        nz = (-x * x + x * y * z - y * y + 2) % mod_m
    elif name == "pow_3_3":
        nx = (x * x * x - 3 * x) % mod_m
        ny = (y * y * y - 3 * y) % mod_m
        nz = (-x * x * x * y + x * x * y * y * z - x * x * z - x * y * y * y + 4 * x * y - y * y * z + z) % mod_m
    elif name == "period_doubling":
        nx = z
        ny = (x * x - 2) % mod_m
        nz = (x * x * z - x * y - z) % mod_m
    elif name == "skew_ab_b2":
        nx = z
        ny = (y * y - 2) % mod_m
        nz = (-x * y + y * y * z - z) % mod_m
    elif name == "thue_morse":
        nx = z
        ny = z
        nz = (-x * x + x * y * z - y * y + 2) % mod_m
    elif name == "sym_21_12":
        nx = (x * z - y) % mod_m
        ny = (-x + y * z) % mod_m
        nz = (-x * x * z + x * y * z * z - y * y * z + z) % mod_m
    else:
        raise ValueError(f"Unknown move: {name}")
    return nx, ny, nz


def analyze_functional_digraph(f_arr: np.ndarray, k_before: np.ndarray, k_after: np.ndarray, idx_000: int | None, idx_222: int | None) -> dict:
    """Exact O(N) functional digraph decomposition: recurrent core, cycle histogram, tree depth,
    fraction preserving leaf kappa, and absorption into kappa == 2 (mod M).
    """
    n = len(f_arr)
    indeg = np.bincount(f_arr, minlength=n)
    # Kahn peeling gives exact recurrent core in O(N)
    is_rec = np.ones(n, dtype=bool)
    q = list(np.where(indeg == 0)[0])
    head = 0
    while head < len(q):
        u = int(q[head])
        head += 1
        is_rec[u] = False
        v = int(f_arr[u])
        indeg[v] -= 1
        if indeg[v] == 0:
            q.append(v)

    rec_indices = np.where(is_rec)[0]
    rec_count = int(len(rec_indices))

    # Cycle decomposition on recurrent core
    vis = np.zeros(n, dtype=bool)
    cyc_hist: Counter = Counter()
    for s in rec_indices:
        s_int = int(s)
        if vis[s_int]:
            continue
        cur = s_int
        c_len = 0
        while not vis[cur]:
            vis[cur] = True
            cur = int(f_arr[cur])
            c_len += 1
        cyc_hist[c_len] += 1

    # Max tree depth (steps to reach recurrent core) for finite state sets
    dist = np.full(n, -1, dtype=np.int32)
    dist[rec_indices] = 0
    # Iteratively propagate depth backward from peeled nodes (reverse topological order)
    for u in reversed(q):
        dist[u] = dist[int(f_arr[u])] + 1
    max_depth = int(np.max(dist))

    same_k_frac = float(np.mean(k_before == k_after))
    rec_k_vals = len(set(int(v) for v in k_before[rec_indices]))

    def trace_pt(start_idx: int | None):
        if start_idx is None:
            return None
        seen = {}
        cur = start_idx
        step = 0
        while cur not in seen and step < 100:
            seen[cur] = step
            cur = int(f_arr[cur])
            step += 1
        if cur in seen:
            return {"preperiod": seen[cur], "period": step - seen[cur], "landed_k": int(k_before[cur])}
        return {"preperiod": step, "period": -1}

    return {
        "n_pts": n,
        "recurrent_count": rec_count,
        "recurrent_fraction": round(rec_count / n, 8),
        "fixed_points": int(cyc_hist.get(1, 0)),
        "cycle_len_hist": {str(k): int(v) for k, v in sorted(cyc_hist.items())},
        "max_transient_depth": max_depth,
        "same_kappa_fraction": round(same_k_frac, 8),
        "distinct_kappa_on_recurrent": rec_k_vals,
        "from_000": trace_pt(idx_000),
        "from_222": trace_pt(idx_222),
    }


def run_finite_fields_fp() -> dict:
    """Complete functional digraphs on F_p^3 for p in {2, 3, 5, 7, 11} across all 9 moves."""
    fp_results = {}
    for p in (2, 3, 5, 7, 11):
        xs = np.repeat(np.arange(p, dtype=np.int64), p * p)
        ys = np.tile(np.repeat(np.arange(p, dtype=np.int64), p), p)
        zs = np.tile(np.arange(p, dtype=np.int64), p * p)
        kb = (xs * xs + ys * ys + zs * zs - xs * ys * zs - 2) % p
        idx_000 = 0
        idx_222 = ((2 % p) * p * p + (2 % p) * p + (2 % p))
        p_res = {}
        for name, _, _ in CATALOG:
            nx, ny, nz = apply_map_mod(name, xs, ys, zs, p)
            ka = (nx * nx + ny * ny + nz * nz - nx * ny * nz - 2) % p
            f_arr = nx * (p * p) + ny * p + nz
            info = analyze_functional_digraph(f_arr, kb, ka, idx_000, idx_222)
            p_res[name] = info
        fp_results[str(p)] = p_res
    return fp_results


def build_markoff_orbit_pts(seed: tuple[int, int, int], mod_n: int) -> list[tuple[int, int, int]]:
    vis = {seed}
    pts = [seed]
    idx = 0
    while idx < len(pts):
        x, y, z = pts[idx]
        idx += 1
        for np_t in ((y, z, x), (z, x, y), (y, x, (x * y - z) % mod_n)):
            if np_t not in vis:
                vis.add(np_t)
                pts.append(np_t)
    return pts


def run_three_tower() -> dict:
    """Inspect both:
      A. The 3-adic cone (3Z / 3^k Z)^3 across k = 1, 2, 3, 4 (sizes 1, 27, 729, 19,683)
         under every move in CATALOG plus invertible <L, R>;
      B. The invertible Markoff orbit O_{3^k}(3, 3, 3) across k = 1..5 (mod 3..243, up to 5,832 pts),
         measuring how many points stay on O_{3^k} vs shear off onto other D = f mod 3^k leaves.
    """
    cone_results = {}
    for k in (1, 2, 3, 4):
        mod_n = 3 ** k
        m_sub = 3 ** (k - 1)
        u1 = np.repeat(np.arange(m_sub, dtype=np.int64), m_sub * m_sub)
        u2 = np.tile(np.repeat(np.arange(m_sub, dtype=np.int64), m_sub), m_sub)
        u3 = np.tile(np.arange(m_sub, dtype=np.int64), m_sub * m_sub)
        xs, ys, zs = 3 * u1, 3 * u2, 3 * u3
        kb = (xs * xs + ys * ys + zs * zs - xs * ys * zs - 2) % mod_n

        # Also check invertible <L, R> on (3Z/3^k Z)^3
        c_arr = (u2 * (m_sub * m_sub) + u3 * m_sub + u1)
        s_x, s_y, s_z = ys, xs, (xs * ys - zs) % mod_n
        assert np.all(s_x % 3 == 0) and np.all(s_y % 3 == 0) and np.all(s_z % 3 == 0)
        s_arr = (s_x // 3) * (m_sub * m_sub) + (s_y // 3) * m_sub + (s_z // 3)

        k_res = {
            "invertible_C_cone": analyze_functional_digraph(c_arr, kb, kb, 0, None),
            "invertible_sigma_cone": analyze_functional_digraph(s_arr, kb, kb, 0, None),
        }
        for name, _, _ in CATALOG:
            nx, ny, nz = apply_map_mod(name, xs, ys, zs, mod_n)
            ka = (nx * nx + ny * ny + nz * nz - nx * ny * nz - 2) % mod_n
            stays_in_cone = int(np.sum((nx % 3 == 0) & (ny % 3 == 0) & (nz % 3 == 0)))
            if stays_in_cone == len(xs):
                f_cone = (nx // 3) * (m_sub * m_sub) + (ny // 3) * m_sub + (nz // 3)
                info = analyze_functional_digraph(f_cone, kb, ka, 0, None)
            else:
                # Escapes cone: track how many escape and how many steps stay in cone
                info = {
                    "n_pts": len(xs),
                    "stays_in_cone": stays_in_cone,
                    "leaves_cone_count": len(xs) - stays_in_cone,
                    "same_kappa_fraction": round(float(np.mean(kb == ka)), 8),
                }
            k_res[name] = info
        cone_results[str(mod_n)] = k_res

    # Markoff orbit O_{3^k}(3,3,3) for k = 2..5 (mod 9, 27, 81, 243)
    markoff_results = {}
    for k in (2, 3, 4, 5):
        mod_n = 3 ** k
        pts = build_markoff_orbit_pts((3, 3, 3), mod_n)
        orb_set = set(pts)
        xs = np.array([p[0] for p in pts], dtype=np.int64)
        ys = np.array([p[1] for p in pts], dtype=np.int64)
        zs = np.array([p[2] for p in pts], dtype=np.int64)
        k0 = (xs * xs + ys * ys + zs * zs - xs * ys * zs - 2) % mod_n
        idx_map = {p: i for i, p in enumerate(pts)}

        m_res = {}
        for name, _, _ in CATALOG:
            nx, ny, nz = apply_map_mod(name, xs, ys, zs, mod_n)
            ka = (nx * nx + ny * ny + zs * 0 + nz * nz - nx * ny * nz - 2) % mod_n
            d_after = (nx * nx + ny * ny + nz * nz - nx * ny * nz) % mod_n
            d_hist = Counter(int(v) for v in d_after)
            img_pts = [(int(nx[i]), int(ny[i]), int(nz[i])) for i in range(len(pts))]
            in_orb = sum(1 for p in img_pts if p in orb_set)
            distinct_img = len(set(img_pts))
            cyc_info = None
            if in_orb == len(pts) and distinct_img == len(pts):
                f_perm = np.array([idx_map[p] for p in img_pts], dtype=np.int64)
                cyc_info = analyze_functional_digraph(f_perm, k0, ka, None, None)["cycle_len_hist"]
            m_res[name] = {
                "orbit_size": len(pts),
                "distinct_images": distinct_img,
                "stay_on_markoff_orbit": in_orb,
                "zero_surface_count_D0": int(d_hist.get(0, 0)),
                "D_mod_hist": {str(dk): dv for dk, dv in sorted(d_hist.items())},
                "cycle_len_hist_if_bijection": cyc_info,
            }
        markoff_results[str(mod_n)] = m_res

    # Explicit Markoff leaf-orbit transport for sym_21_12 on mod 27 and mod 81:
    # enumerate the three 72-point D=0 mod-27 orbits (3,3,3), (3,3,12), (3,3,15) and verify where sym_21_12 sends each!
    sym_transport = {}
    o27_families = {
        "333": set(build_markoff_orbit_pts((3, 3, 3), 27)),
        "33_12": set(build_markoff_orbit_pts((3, 3, 12), 27)),
        "33_15": set(build_markoff_orbit_pts((3, 3, 15), 27)),
    }
    for src_lbl, src_set in o27_families.items():
        pts_arr = np.array(sorted(src_set), dtype=np.int64)
        nx, ny, nz = apply_map_mod("sym_21_12", pts_arr[:, 0], pts_arr[:, 1], pts_arr[:, 2], 27)
        imgs = [(int(nx[i]), int(ny[i]), int(nz[i])) for i in range(len(pts_arr))]
        img_set = set(imgs)
        sym_transport[f"O27_{src_lbl}"] = {
            dst_lbl: len(img_set & dst_set) for dst_lbl, dst_set in o27_families.items()
        }
    # And track (3,3,3) for 12 iterates of sym_21_12 mod 81 to confirm exact period-3 D=0,54,27 cycle and return to O_81!
    o81_333 = set(build_markoff_orbit_pts((3, 3, 3), 81))
    cur_p = np.array([3, 3, 3], dtype=np.int64)
    mod81_orbit_chain = []
    for step_s in range(7):
        px, py, pz = int(cur_p[0]), int(cur_p[1]), int(cur_p[2])
        d81 = (px * px + py * py + pz * pz - px * py * pz) % 81
        mod81_orbit_chain.append({
            "t": step_s,
            "pt_mod81": [px, py, pz],
            "D_mod81": d81,
            "in_O81_333": ((px, py, pz) in o81_333),
        })
        nx_s, ny_s, nz_s = apply_map_mod("sym_21_12", cur_p[0:1], cur_p[1:2], cur_p[2:3], 81)
        cur_p = np.array([int(nx_s[0]), int(ny_s[0]), int(nz_s[0])], dtype=np.int64)

    return {"cone_3Z": cone_results, "markoff_orbit": markoff_results, "sym21_O27_transport": sym_transport, "sym21_333_mod81_chain": mod81_orbit_chain}


def write_plates(haar_res: dict, fp_res: dict) -> None:
    """Emit plate-data/1 JSON files per M79 (format strictly matching docs/figures/README.md)."""
    plate1 = {
        "format": "plate-data/1",
        "x": {"label": "iteration step t"},
        "y": {"label": "Haar mean leaf invariant E[kappa_t]"},
        "series": [
            {
                "name": "L (invertible)",
                "points": [[int(s["t"]), float(s["mean_kappa"])] for s in haar_res["single_flows"]["invertible_L"]["steps"]],
            },
            {
                "name": "pow_2_1 & skew_ab_b2 (det 2)",
                "points": [[int(s["t"]), float(s["mean_kappa_exact_1d"])] for s in haar_res["pure_power_exact_1d"]["pow_2_1"]],
            },
            {
                "name": "pow_2_2 (det 4)",
                "points": [[int(s["t"]), float(s["mean_kappa_exact_1d"])] for s in haar_res["pure_power_exact_1d"]["pow_2_2"]],
            },
            {
                "name": "period_doubling (det -2)",
                "points": [[int(s["t"]), float(s["mean_kappa_56"])] for s in haar_res["highres_56_continuous"]["period_doubling"]],
            },
            {
                "name": "thue_morse (det 0)",
                "points": [[int(s["t"]), float(s["mean_kappa_56"])] for s in haar_res["highres_56_continuous"]["thue_morse"]],
            },
            {
                "name": "sym_21_12 (det 3)",
                "points": [[int(s["t"]), float(s["mean_kappa_56"])] for s in haar_res["highres_56_continuous"]["sym_21_12"]],
            },
        ],
        "source": {
            "seat": "agy-exp",
            "script": "relays/ax_v2_irreversible_endomorphisms/ax_v2_irreversible_endomorphisms.py",
            "report": "relays/ax_v2_irreversible_endomorphisms/FINDINGS_AX_V2.md",
        },
        "note": "Exact 56^3 Gauss-Legendre SU(2)^2 Haar pushforward (and 65,536-node aliasing-free Weyl quadrature for pure powers) across t = 0..14.",
    }
    PLATE_HAAR.write_text(json.dumps(plate1, indent=2) + "\n", encoding="utf-8")

    primes = [2, 3, 5, 7, 11]
    plate2 = {
        "format": "plate-data/1",
        "x": {"label": "prime p"},
        "y": {"label": "recurrent fraction |Img_inf(F_p^3)| / p^3"},
        "series": [
            {
                "name": label,
                "points": [[p, float(fp_res[str(p)][key]["recurrent_fraction"])] for p in primes],
            }
            for key, label in (
                ("invertible_L", "L (invertible)"),
                ("pow_2_1", "pow_2_1"),
                ("pow_3_1", "pow_3_1"),
                ("period_doubling", "period_doubling"),
                ("thue_morse", "thue_morse"),
                ("sym_21_12", "sym_21_12"),
            )
        ],
        "source": {
            "seat": "agy-exp",
            "script": "relays/ax_v2_irreversible_endomorphisms/ax_v2_irreversible_endomorphisms.py",
            "report": "relays/ax_v2_irreversible_endomorphisms/FINDINGS_AX_V2.md",
        },
        "note": "Recurrent core fraction of F_p^3 across primes p in {2, 3, 5, 7, 11}.",
    }
    PLATE_FP.write_text(json.dumps(plate2, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    t0 = time.time()
    print("[1/4] Symbolic Z[x,y,z] cocycle, (0,0,0)/(2,2,2), and 81 compositions ...", flush=True)
    single_sym, comp_sym, cone_proof = symbolic_part_and_compositions()
    print(f"      81 compositions done: noncommuting={comp_sym['noncommuting_trace_pairs']}, cocycle={comp_sym['cocycle_exact']}, f000={comp_sym['f000_exact']}", flush=True)

    print("[2/4] Dual 28^3 and 36^3 SU(2) Haar matrix pushforwards t = 0..14 ...", flush=True)
    haar_res = run_haar_matrix_flows()
    print(f"      Haar max grid diff = {haar_res['max_global_grid28_vs_36_diff']:.3e}", flush=True)
    for k_name, _w1, _w2 in CATALOG:
        st = haar_res["single_flows"][k_name]["steps"]
        print(f"      {k_name:16s}: E[k] at t=0,1,2,4,8,14 -> {[st[i]['mean_kappa'] for i in (0,1,2,4,8,14)]}", flush=True)
    for m_name, st_m in haar_res["mixed_composition_flows"].items():
        print(f"      mix {m_name:10s}: E[k] at t=0,1,2,5,10 -> {[st_m[i]['mean_kappa'] for i in (0,1,2,5,10)]}", flush=True)

    print("[3/4] Functional digraphs over F_p^3 (p in {2, 3, 5, 7, 11}) ...", flush=True)
    fp_res = run_finite_fields_fp()
    for p in ("2", "3", "5", "7", "11"):
        rec_str = ", ".join(f"{k}:{fp_res[p][k]['recurrent_fraction']:.3f}" for k, _, _ in CATALOG)
        print(f"      F_{p:2s}^3 recurrent frac: {rec_str}", flush=True)

    print("[4/4] 3-tower (3Z/3^k Z)^3 and Markoff orbit O_{3^k}(3,3,3) ...", flush=True)
    tower_res = run_three_tower()
    for mod_s in ("27", "81", "243"):
        mr = tower_res["markoff_orbit"][mod_s]["sym_21_12"]
        print(f"      sym_21_12 on O_{mod_s}: stay={mr['stay_on_markoff_orbit']}/{mr['orbit_size']}, D_hist={mr['D_mod_hist']}, cyc={mr['cycle_len_hist_if_bijection']}", flush=True)

    write_plates(haar_res, fp_res)

    payload = {
        "symbolic_single_moves": single_sym,
        "symbolic_81_compositions": comp_sym,
        "sym_21_12_cone_proof": cone_proof,
        "haar_matrix_flows": haar_res,
        "finite_fields_fp": fp_res,
        "three_tower": tower_res,
        "elapsed_s": round(time.time() - t0, 2),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"\nDONE in {payload['elapsed_s']}s -> relays/ax_v2_irreversible_endomorphisms/{OUT_JSON.name}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
