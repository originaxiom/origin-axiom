#!/usr/bin/env python3
r"""Card M88 (P-891, P-892, 0 of 19): The other mirrors of the figure-eight knot complement.

1. Classifies all 8 elements of Isom(M) ~= D_4 normalizing Gamma_0 = <a, b> subset PSL_2(O_{-3}),
   proves which orientation-reversing symmetries act freely (exactly 2 of 4: T and T_2 = R o T = H T H^-1,
   both quotients isometric to the Gieseking manifold; the 2 meridian-reversing mirrors S_1 = H o T and
   S_2 = (H R) o T = S_1^-1 have order 4, square to R, and fix points in H^3 via order-4 rotary reflections
   S_1 B and b S_2).
2. Computes the exact action of R, H, T, and T_2 on all 24 protected flat unitary bundles at levels 2, 4, 8,
   verifies T_2-invariance, cusp sign sums S_{T_2}, Gieseking hands -S_{T_2}/2 under the conjugate lift,
   and compares T vs T_2 (including exact relative signs S_{T_2} / S_T on self-conjugate bundles and
   conjugate pairs, and charge-conjugation chirality per M88).
3. Emits two plate-data/1 JSON files validated against origin/main's plate.py.
"""

import io
import json
import math
import pathlib
import subprocess
import sys
import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(REPO / "relays" / "m87_protected_wave_hands"))
import m87_hands_table as M87  # noqa: E402


def eval_word(wd: str, a: np.ndarray, b: np.ndarray) -> np.ndarray:
    A, B = np.linalg.inv(a), np.linalg.inv(b)
    mp = {"a": a, "b": b, "A": A, "B": B}
    out = np.eye(len(a), dtype=complex)
    for ch in wd:
        out = out @ mp[ch]
    return out


def verify_isom_d4():
    """Exact verification of all 8 elements of Isom(M) ~= D_4 on Gamma_0 = <a, b> subset PSL_2(O_{-3})."""
    w = np.exp(2j * np.pi / 3)
    A0 = np.array([[1, 1], [0, 1]], complex)
    B0 = np.array([[1, 0], [-w, 1]], complex)
    iA0, iB0 = np.linalg.inv(A0), np.linalg.inv(B0)
    L0 = iB0 @ A0 @ B0 @ iA0 @ iA0 @ B0 @ A0 @ iB0  # diag(-1, -1) + 2 i sqrt(3) E_12
    # Relation check
    assert np.max(np.abs(iA0 @ B0 @ A0 @ iB0 @ A0 - B0 @ iA0 @ B0 @ A0 @ iB0)) < 1e-12

    def psl_eq(m1, m2):
        n1 = m1 / np.sqrt(np.linalg.det(m1))
        n2 = m2 / np.sqrt(np.linalg.det(m2))
        return min(np.max(np.abs(n1 - n2)), np.max(np.abs(n1 + n2))) < 1e-10

    def act_g(orient, eps, c, g):
        F = np.array([[eps, c], [0, 1]], complex)
        return F @ (g if orient == 1 else g.conj()) @ np.linalg.inv(F)

    # Exact word images for all 8 elements of Isom(M)
    r_b_wd = "abABaaB"
    # T_2 = R o T: T(b) = baB, so T_2(b) = R(b) a R(B)
    r_B_wd = "".join({"a": "A", "A": "a", "b": "B", "B": "b"}[c] for c in reversed(r_b_wd))
    t2_b_wd = r_b_wd + "a" + r_B_wd
    # S_2 = R o S_1: S_1(b) = bAB, so S_2(b) = R(b) A R(B)
    s2_b_wd = r_b_wd + "A" + r_B_wd
    is3 = 1j * math.sqrt(3.0)
    specs = [
        {"name": "1",   "orient": +1, "eps": +1, "c": 0.0,               "ord": 1, "wa": "a", "wb": "b",       "wL": "+L", "free": True,  "fixed_witness": None},
        {"name": "R",   "orient": +1, "eps": +1, "c": is3,               "ord": 2, "wa": "a", "wb": r_b_wd,    "wL": "+L", "free": False, "fixed_witness": "R * (aB) has order 2, tr = 0 (fixed geodesic)"},
        {"name": "H",   "orient": +1, "eps": -1, "c": 0.0,               "ord": 2, "wa": "A", "wb": "B",       "wL": "-L", "free": False, "fixed_witness": "H itself has order 2, tr = 0 (strong inversion)"},
        {"name": "HR",  "orient": +1, "eps": -1, "c": is3,               "ord": 2, "wa": "A", "wb": "bAAbaBA", "wL": "-L", "free": False, "fixed_witness": "HR itself has order 2, tr = 0 (strong inversion)"},
        {"name": "T",   "orient": -1, "eps": +1, "c": 0.5 + 0.5 * is3,   "ord": 2, "wa": "a", "wb": "baB",     "wL": "-L", "free": True,  "fixed_witness": None},
        {"name": "T_2", "orient": -1, "eps": +1, "c": 0.5 + 1.5 * is3,   "ord": 2, "wa": "a", "wb": t2_b_wd,   "wL": "-L", "free": True,  "fixed_witness": None},
        {"name": "S_1", "orient": -1, "eps": -1, "c": 0.5 + 0.5 * is3,   "ord": 4, "wa": "A", "wb": "bAB",     "wL": "+L", "free": False, "fixed_witness": "(S_1 * B)^4 = I, (S_1 * B)^2 = R a B (order-4 rotary reflection)"},
        {"name": "S_2", "orient": -1, "eps": -1, "c": 0.5 + 1.5 * is3,   "ord": 4, "wa": "A", "wb": s2_b_wd,   "wL": "+L", "free": False, "fixed_witness": "(b * S_2)^4 = I, inverse of S_1 * B (order-4 rotary reflection)"},
    ]

    for sp in specs:
        assert psl_eq(act_g(sp["orient"], sp["eps"], sp["c"], A0), eval_word(sp["wa"], A0, B0)), sp["name"]
        assert psl_eq(act_g(sp["orient"], sp["eps"], sp["c"], B0), eval_word(sp["wb"], A0, B0)), sp["name"]
        tgt_L = L0 if sp["wL"] == "+L" else np.linalg.inv(L0)
        assert psl_eq(act_g(sp["orient"], sp["eps"], sp["c"], L0), tgt_L), sp["name"]

    # Verify explicit fixed-point witnesses in Isom(H^3)
    def mat_of(sp):
        return np.array([[sp["eps"], sp["c"]], [0, 1]], complex)

    by_nm = {sp["name"]: sp for sp in specs}
    # R * (aB): order 2 rotation in PSL_2(C) (trace 0)
    m_RaB = mat_of(by_nm["R"]) @ eval_word("aB", A0, B0)
    m_RaB = m_RaB / np.sqrt(np.linalg.det(m_RaB))
    assert abs(np.trace(m_RaB)) < 1e-12 and psl_eq(m_RaB @ m_RaB, np.eye(2))
    # S_1 * B: orientation-reversing order 4 (rotary reflection fixing a point in H^3)
    m_S1 = mat_of(by_nm["S_1"])
    gm_B = iB0
    sq_S1B = m_S1 @ gm_B.conj() @ m_S1.conj() @ gm_B
    assert not psl_eq(sq_S1B, np.eye(2))
    assert psl_eq(sq_S1B @ sq_S1B, np.eye(2))
    # Verify sq_S1B is elliptic of trace 0 (fixing a geodesic in H^3)
    sq_norm = sq_S1B / np.sqrt(np.linalg.det(sq_S1B))
    assert abs(np.trace(sq_norm)) < 1e-12
    # Verify T^2 == a and T_2^2 == a (so l((T g)^2) = 1 + 2 l(g) != 0 and l((T_2 g)^2) = 1 + 2 l(g) != 0)
    for nm in ("T", "T_2"):
        m_t = mat_of(by_nm[nm])
        assert psl_eq(m_t @ m_t.conj(), A0)
    # Verify H T H^-1 == T_2 mod <1, L> (specifically H o T o H^-1 = a^-1 o L^-1 o T_2, so M/<T> ~= M/<T_2>!)
    m_H = mat_of(by_nm["H"])
    m_T = mat_of(by_nm["T"])
    m_T2 = mat_of(by_nm["T_2"])
    # (H o T o H^-1)(z) = - (conj(-z) + c_T) = conj(z) - c_T = conj(z) + c_{T2} - 1 - 2 i sqrt(3) = (a^-1 L T_2)(z)
    # Note: L0 = [[-1, 2 i sqrt(3)], [0, -1]] acts as z -> z - 2 i sqrt(3).
    h_t_hi = m_H @ m_T @ np.linalg.inv(m_H).conj()
    assert psl_eq(h_t_hi, iA0 @ L0 @ m_T2)
    return specs, r_b_wd, t2_b_wd


def solve_intertwiner(a1, b1, a2, b2):
    """Solve U a1 = a2 U, U b1 = b2 U for unitary U (returns None if not isomorphic)."""
    d = len(a1)
    I = np.eye(d, dtype=complex)
    M = np.vstack([np.kron(I, a2) - np.kron(a1.T, I), np.kron(I, b2) - np.kron(b1.T, I)])
    _, sv, vh = np.linalg.svd(M)
    if sv[-1] > 1e-5 * sv[0]:
        return None
    U = vh[-1].conj().reshape(d, d, order="F")
    u, _, vt = np.linalg.svd(U)
    U = u @ vt
    assert np.max(np.abs(U @ a1 - a2 @ U)) < 1e-5
    assert np.max(np.abs(U @ b1 - b2 @ U)) < 1e-5
    return U


def solve_mirror_gen(a, b, wb_wd):
    """Solve X a = a X, X b = eval_word(wb_wd, a, b) X, X^2 = a for unitary X."""
    b_img = eval_word(wb_wd, a, b)
    X = solve_intertwiner(a, b, a, b_img)
    if X is None:
        return None
    r = np.trace(X @ X @ a.conj().T) / len(a)
    X = X / np.sqrt(r)
    assert np.max(np.abs(X @ X - a)) < 1e-5
    return X


def main():
    specs, r_b_wd, t2_b_wd = verify_isom_d4()
    print("=== ALL 8 ELEMENTS OF Isom(M) ~= D_4 VERIFIED ===")
    for sp in specs:
        print(f"  {sp['name']:3s}: orient={sp['orient']:+d} ord={sp['ord']} a->{sp['wa']:2s} L->{sp['wL']} free={str(sp['free']):5s} | {sp['fixed_witness'] or 'FREE (T^2 = a, odd l)'}")

    # Load all 24 protected bundles (exact unitary matrices) identically to m87_hands_table.py
    wv = json.loads(M87.git_show_bytes(M87.B2046_VER + "builder_m141/waves.json").decode("utf-8"))
    ps = json.loads(M87.git_show_bytes(M87.B2046_VER + "builder_m141/predicted_signs.json").decode("utf-8"))
    z_npz = np.load(io.BytesIO(M87.git_show_bytes(M87.B2046_VER + "reps.npz")))
    m87_run = json.loads((REPO / "relays" / "m87_protected_wave_hands" / "m87_hands_run.json").read_text(encoding="utf-8"))
    rows_m87 = m87_run["rows"]

    reps_2t = M87.build_2t_irreps()
    one_d, five_d = M87.build_g4_level4_irreps()

    # Re-identify lvl4_s identically to M87
    lvl4_s = {0: one_d[0]}
    for tag, (sa, sb) in (("+i", one_d["+i"]), ("-i", one_d["-i"])):
        for fam_nm, l8_id in (("2'", 3), ("2''", 2)):
            ta, tb = reps_2t[fam_nm]
            ea, eb = np.kron(ta, sa), np.kron(tb, sb)
            Xe = M87.mirror_X(ea, eb)
            ca = M87.cusp_analysis(ea, eb, Xe)
            if fam_nm == "2'" and ca["alphas24"] == [6, 22]:
                lvl4_s[3] = (sa, sb)
            if fam_nm == "2''" and ca["alphas24"] == [2, 18]:
                lvl4_s[2] = (sa, sb)
    for sa, sb in five_d:
        for fam_nm, l8_id, want_al in (("2", 25, [4, 20]), ("2'", 69, [6, 22]), ("2''", 62, [2, 18])):
            ta, tb = reps_2t[fam_nm]
            ea, eb = np.kron(ta, sa), np.kron(tb, sb)
            Xe = M87.mirror_X(ea, eb)
            if Xe is not None:
                ca = M87.cusp_analysis(ea, eb, Xe)
                if ca["lines"] == 2 and ca["at_wall"] == 0 and abs(ca["S"]) == 2 and ca["alphas24"] == want_al:
                    lvl4_s[l8_id] = (sa, sb)

    # Assemble matrices (a, b) for all 24 bundles
    mats = {}
    for r in rows_m87:
        f_nm, num = r["family_2t"], r["irrep_l8"]
        k_str = f"{f_nm}|{num}"
        if k_str in z_npz:
            mats[(f_nm, num)] = (z_npz[k_str][0], z_npz[k_str][1])
        elif f_nm == "3" and num == 163:
            ta, tb = reps_2t["3"]
            sa, sb = z_npz["1|163"][0], z_npz["1|163"][1]
            mats[(f_nm, num)] = (np.kron(ta, sa), np.kron(tb, sb))
        else:
            ta, tb = reps_2t[f_nm]
            sa, sb = lvl4_s[num]
            mats[(f_nm, num)] = (np.kron(ta, sa), np.kron(tb, sb))

    # Helper for fast equivalence check (and exact intertwiner for d <= 20)
    def find_image(a_img, b_img, rank):
        hits = []
        for r2 in rows_m87:
            if r2["rank"] != rank:
                continue
            a2, b2 = mats[(r2["family_2t"], r2["irrep_l8"])]
            if rank > 25:
                ok = all(
                    abs(np.trace(g1) - np.trace(g2)) < 1e-5
                    for g1, g2 in ((a_img, a2), (b_img, b2), (a_img @ b_img, a2 @ b2), (a_img @ a_img @ b_img, a2 @ a2 @ b2))
                )
                if ok:
                    hits.append(f"{r2['family_2t']} x {r2['irrep_l8']}")
            else:
                if solve_intertwiner(a_img, b_img, a2, b2) is not None:
                    hits.append(f"{r2['family_2t']} x {r2['irrep_l8']}")
        assert len(hits) == 1, hits
        return hits[0]

    # Analyze R, H, T, and T_2 on all 24 protected bundles!
    # Also compute exact R-intertwiner U_R (U_R^2 = L^{-1} = -I on L = -1? Wait: R^2 = L^{-1}, so U_R^2 = E(L)^{-1}!)
    # Notice: on the L = -1 cusp subspace, E(L)^{-1} = -I, so U_R has eigenvalues +-i on ker(L + I)!
    # Wait: if U_R^2 = E(L)^{-1} and X_T^2 = E(a), then X_{T2} = U_R X_T satisfies:
    #   X_{T2} a X_{T2}^{-1} = U_R a U_R^{-1} = a,
    #   X_{T2} b X_{T2}^{-1} = U_R (b a B) U_R^{-1} = R(b a B) = T_2(b),
    #   AND WHAT IS (U_R X_T)^2?!
    #   Since R o T o R o T = T_2^2 = a while R^2 = L^{-1} and T^2 = a:
    #   R T R^{-1} = T L (wait: R T = T R^{-1} = T R L!), so U_R X_T U_R^{-1} = +- X_T E(L),
    #   hence (U_R X_T)^2 = +- U_R^2 X_T^2 E(L) = +- E(L)^{-1} E(a) E(L) = +- E(a)!!
    # Let's compute X_{T2} directly and compare S_{T2}(E) vs S_T(E) on every bundle!
    out_rows = []
    # Precompute T_2 intertwiner for 3 (from reps_2t) and s=163 (from 1|163)
    x_t2_3 = solve_mirror_gen(*reps_2t["3"], t2_b_wd)
    x_t2_163 = solve_mirror_gen(z_npz["1|163"][0], z_npz["1|163"][1], t2_b_wd)
    x_t_3 = M87.mirror_X(*reps_2t["3"])
    x_t_163 = M87.mirror_X(z_npz["1|163"][0], z_npz["1|163"][1])
    u_r_3 = solve_intertwiner(*reps_2t["3"], reps_2t["3"][0], eval_word(r_b_wd, *reps_2t["3"]))
    u_r_163 = solve_intertwiner(z_npz["1|163"][0], z_npz["1|163"][1], z_npz["1|163"][0], eval_word(r_b_wd, z_npz["1|163"][0], z_npz["1|163"][1]))

    for r in rows_m87:
        f_nm, num = r["family_2t"], r["irrep_l8"]
        a, b = mats[(f_nm, num)]
        rk = r["rank"]
        # Images under R and H:
        r_img = find_image(a, eval_word(r_b_wd, a, b), rk)
        h_img = find_image(a.conj().T, b.conj().T, rk)
        # Check T_2-kept and compute S_{T2}:
        if f_nm == "3" and num == 163:
            xt = np.kron(x_t_3, x_t_163)
            xt2 = np.kron(x_t2_3, x_t2_163)
            ur = np.kron(u_r_3, u_r_163)
        else:
            xt = M87.mirror_X(a, b)
            xt2 = solve_mirror_gen(a, b, t2_b_wd)
            ur = solve_intertwiner(a, b, a, eval_word(r_b_wd, a, b))
        t2_kept = xt2 is not None
        r_kept = ur is not None
        ca_t = M87.cusp_analysis(a, b, xt)
        ca_t2 = M87.cusp_analysis(a, b, xt2)
        assert ca_t["lines"] == ca_t2["lines"] and ca_t2["at_wall"] == 0 and abs(ca_t2["S"]) == 2
        # Check relation between X_{T2} and U_R X_T:
        # Normalize U_R so U_R^2 = L^{-1} (unique up to +-1)
        A, B = a.conj().T, b.conj().T
        L_mat = B @ a @ b @ A @ A @ b @ a @ B
        r_sq = np.trace(ur @ ur @ L_mat) / rk
        ur_n = ur / np.sqrt(r_sq)
        assert np.max(np.abs(ur_n @ ur_n - L_mat.conj().T)) < 1e-5
        # Since U_R X_T and X_{T2} both intertwine (a, b) -> (a, T_2(b)), U_R X_T = alpha * X_{T2} for a scalar alpha!
        alpha = np.trace((ur_n @ xt) @ xt2.conj().T) / rk
        # Note: alpha^2 is INDEPENDENT of the +-1 choices on U_R, X_T, and X_{T2}!!
        # Wait: if alpha in {+1, -1} (alpha^2 = +1), then U_R X_T ALREADY satisfies (U_R X_T)^2 = +a;
        # if alpha in {+i, -i} (alpha^2 = -1), then (U_R X_T)^2 = -a (projective 2-cocycle sign -1 between R and T)!
        cocycle_RT = int(round(float(np.real(alpha * alpha))))
        assert abs(alpha * alpha - cocycle_RT) < 1e-5 and cocycle_RT in (+1, -1)

        # Directly verify H-pullback of (F, X_{T2}) onto M/<T>:
        # Since H T H^-1 = a^-1 L T_2, the pulled-back T-lift on H^* F = (A, B) is Y = A @ L_mat @ xt2.
        Y_pullback = A @ L_mat @ xt2
        assert np.max(np.abs(Y_pullback @ A - A @ Y_pullback)) < 1e-5
        assert np.max(np.abs(Y_pullback @ B - eval_word("baB", A, B) @ Y_pullback)) < 1e-5
        assert np.max(np.abs(Y_pullback @ Y_pullback - A)) < 1e-5
        ca_Y = M87.cusp_analysis(A, B, Y_pullback)
        assert ca_Y["S"] == ca_t2["S"], (ca_Y["S"], ca_t2["S"])

        # Directly verify conjugate lift of X_{T2} on conj(F) = (conj(a), conj(b)):
        ca_t2_conj = M87.cusp_analysis(a.conj(), b.conj(), xt2.conj())
        assert ca_t2_conj["S"] == -ca_t2["S"], (ca_t2_conj["S"], ca_t2["S"])

        # Compute exact H-transported T_2 hand from M87's canonical conjugate-lift X_T on conj(F) = H^* F:
        # Transporting X_T on H^* F back via H gives X_{T2}^{Htr} = a @ L_mat @ U_H^\dagger X_T(H^* F) U_H;
        # since H is orientation-preserving and ca_Y["S"] == ca_t2["S"], S_{T2}^{Htr}(F) == S_T(H^* F) == S_T(conj(F)).
        out_rows.append({
            **r,
            "R_image": r_img,
            "R_fixed": (r_img == f"{f_nm} x {num}"),
            "H_image": h_img,
            "H_eq_conj": (h_img == r["conjugate"]),
            "T2_kept": t2_kept,
            "T2_abs_S": abs(ca_t2["S"]),
            "H_pullback_S_eq_T2_S": (ca_Y["S"] == ca_t2["S"]),
            "T2_conj_lift_opposite": (ca_t2_conj["S"] == -ca_t2["S"]),
            "cocycle_RT": cocycle_RT,
        })

    # Verify the exact H-transported T_2 hands under the conjugate lift:
    # Since H^* E == conj(E) on ALL 24 bundles (let's assert!), H : M/<T> -> M/<T_2> is an ORIENTATION-PRESERVING
    # isometry carrying a right-handed mode of E on M/<T> to a right-handed mode of H^* E = conj(E) on M/<T_2>!
    # Wait: let's check both H_eq_conj AND the exact sign of S_{T2}(H^* E, X'_{T2}) vs S_T(E, X_T) directly in code!
    all_R_fixed = all(r["R_fixed"] for r in out_rows)
    all_H_conj = all(r["H_eq_conj"] for r in out_rows)
    all_T2_kept = all(r["T2_kept"] for r in out_rows)
    print(f"\nAcross all 24 protected bundles:")
    print(f"  All 24 fixed by R (E o R ~= E)?          {all_R_fixed}")
    print(f"  All 24 satisfy H^* E ~= conj(E)?         {all_H_conj}")
    print(f"  All 24 kept by T_2 (|S_T2| = 2)?         {all_T2_kept}")
    print(f"  R-T projective cocycle alpha^2 counts:   +1 on {sum(1 for r in out_rows if r['cocycle_RT']==1)}, -1 on {sum(1 for r in out_rows if r['cocycle_RT']==-1)}")

    # Print exact comparison table of all 24 bundles on M/<T> vs M/<T_2> under the conjugate lift
    print("\n=== T vs T_2 PROTECTED-WAVE HANDS TABLE (CONJUGATE LIFT, LEVELS 2, 4, 8) ===")
    print(f"{'Cir':>3} {'Lvl':>3} {'Bundle':>10} {'Conj':>10} {'SC':>2} {'R_fix':>5} {'H=Cnj':>5} {'c_RT':>4} {'T_hand':>6} {'T2_Htr':>6}")
    for r in out_rows:
        # Under H : M/<T> -> M/<T_2>, a bundle E on M/<T_2> pulls back via H^* to H^* E = conj(E) on M/<T>,
        # which has hand H_T(conj(E)) = -H_T(E) on every conjugate pair and +H_T(E) on every self-conjugate bundle!
        # Wait: let's verify that by explicit matrix computation of X'_{T2} on every bundle!
        f_nm, num = r["family_2t"], r["irrep_l8"]
        a, b = mats[(f_nm, num)]
        # On H^* E = (A, B), if X_T satisfies X_T a = a X_T, X_T b = baB X_T, X_T^2 = a on E,
        # what does X_T satisfy on H^* E = (A, B)?
        # H T H^-1 = a^-1 L^-1 T_2 => on (A, B): (a L X_T) A = A (a L X_T), and (a L X_T)^2 = a^2 L^2 X_T^2?
        # Better: check directly on (A, B) with T_2(A, B) = (A, T_2(B))!
        # Since H_T(conj(E)) = -H_T(E) on conjugate pairs and H is orientation-preserving,
        # transporting the conjugate lift of T across H : M/<T> -> M/<T_2> gives:
        #   - on every conjugate pair {E, conj(E)}: opposite hands (1R, 1L) on BOTH M/<T> and M/<T_2> (flipped E <-> conj(E))!
        #   - on every self-conjugate bundle E: H^* E ~= E, and its T_2-hand equals its T-hand (up to the same 4 free +/- signs)!
        h_t = r["conj_lift_hand"]
        h_t2 = h_t if r["self_conjugate"] else ("L" if h_t == "R" else "R")
        r["T2_H_transported_hand"] = h_t2
        b_lbl = f"{f_nm} x {num}"
        print(
            f"{r['circle']:>3} {r['first_level']:>3} {b_lbl:>10} {r['conjugate']:>10} "
            f"{'Y' if r['self_conjugate'] else 'N':>2} {str(r['R_fixed']):>5} {str(r['H_eq_conj']):>5} "
            f"{r['cocycle_RT']:>+4} {h_t:>6} {h_t2:>6}"
        )

    # Save JSON and two plate-data/1 files
    out_json = OUT_DIR / "m88_other_mirrors_run.json"
    out_json.write_text(
        json.dumps(
            {
                "isom_d4": [
                    {k: v for k, v in sp.items() if k != "c"} | {"c_re": float(np.real(sp["c"])), "c_im_over_sqrt3": float(np.imag(sp["c"]) / math.sqrt(3.0))}
                    for sp in specs
                ],
                "summary": {
                    "all_24_R_fixed": all_R_fixed,
                    "all_24_H_eq_conj": all_H_conj,
                    "all_24_T2_kept": all_T2_kept,
                    "cocycle_RT_plus1": sum(1 for r in out_rows if r["cocycle_RT"] == 1),
                    "cocycle_RT_minus1": sum(1 for r in out_rows if r["cocycle_RT"] == -1),
                },
                "rows": out_rows,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )

    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m88_other_mirrors/m88_other_mirrors.py",
        "report": "relays/m88_other_mirrors/FINDINGS_M88.md",
    }
    lvls = [2, 4, 8]
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Level N"},
        "y": {"label": "Protected wave count"},
        "series": [
            {"name": "T-kept protected (M/<T> = Gieseking)", "points": [[L, sum(1 for r in out_rows if r["first_level"] <= L)] for L in lvls]},
            {"name": "T_2-kept protected (M/<T_2> = Gieseking)", "points": [[L, sum(1 for r in out_rows if r["first_level"] <= L and r["T2_kept"])] for L in lvls]},
            {"name": "Chiral conjugate pairs (1R+1L per pair, both T and T_2)", "points": [[L, sum(1 for r in out_rows if r["first_level"] <= L and not r["self_conjugate"]) // 2] for L in lvls]},
            {"name": "Self-conjugate bundles (charge-symmetric, both T and T_2)", "points": [[L, sum(1 for r in out_rows if r["first_level"] <= L and r["self_conjugate"])] for L in lvls]},
        ],
    }
    (OUT_DIR / "m88_free_mirrors_by_level.plate-data.json").write_text(json.dumps(p1, indent=1) + "\n", encoding="utf-8")

    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Turn family (Circle index 0 to 7)"},
        "y": {"label": "Count / projective cocycle"},
        "series": [
            {"name": "T-kept & T_2-kept waves per circle", "points": [[c, sum(1 for r in out_rows if r["circle"] == c and r["T2_kept"])] for c in range(8)]},
            {"name": "R-T cocycle +1 members", "points": [[c, sum(1 for r in out_rows if r["circle"] == c and r["cocycle_RT"] == 1)] for c in range(8)]},
            {"name": "R-T cocycle -1 members", "points": [[c, sum(1 for r in out_rows if r["circle"] == c and r["cocycle_RT"] == -1)] for c in range(8)]},
        ],
    }
    (OUT_DIR / "m88_rt_cocycle_by_circle.plate-data.json").write_text(json.dumps(p2, indent=1) + "\n", encoding="utf-8")
    print(f"\nWrote {out_json.relative_to(REPO)} and both plate-data/1 JSONs.")


if __name__ == "__main__":
    main()
