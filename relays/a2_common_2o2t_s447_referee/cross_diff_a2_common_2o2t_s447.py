#!/usr/bin/env python3
"""Cross-diff and independent post-unblinding diagnostic for A2-COMMON-2O2T-SPIN-COVER-AND-S447.

Compares EVERY field of the producer's `a2_common_2o2t_s447_results.json` against the
Commit-A-sealed blind referee output `referee_blind_results.json` (zero tampering with
the blind seal). Zero AST float/complex literals; zero JSON float literals in output.
"""

import ast
import hashlib
import json
import os
import sys

import mpmath as mp

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(os.path.dirname(OUT_DIR))
BLIND_JSON_PATH = os.path.join(OUT_DIR, "referee_blind_results.json")
PRODUCER_JSON_PATH = os.path.join(
    REPO_ROOT, "relays", "a2_common_2o2t_s447", "a2_common_2o2t_s447_results.json"
)
PRODUCER_SCRIPT_PATH = os.path.join(
    REPO_ROOT, "relays", "a2_common_2o2t_s447", "a2_common_2o2t_s447_decisive.py"
)
INPUT_JSON_PATH = os.path.join(
    REPO_ROOT, "relays", "a2_chiral_e8_siblings", "a2_chiral_e8_siblings_input.json"
)
CROSS_DIFF_OUT_PATH = os.path.join(OUT_DIR, "referee_cross_diff.json")

sys.path.insert(0, OUT_DIR)
import referee_a2_common_2o2t_s447 as ref_mod


def count_ast_floats(path):
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    return sum(
        1 for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex))
    )


def count_json_floats(raw_str):
    found = []

    def catch(s):
        found.append(s)
        return s

    json.loads(raw_str, parse_float=catch)
    return len(found)


def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    mp.mp.dps = 120
    tol_j = mp.mpf(10) ** (-7)
    tol_tau = mp.mpf(10) ** (-8)

    with open(BLIND_JSON_PATH, "r", encoding="utf-8") as f:
        blind_raw = f.read()
    with open(PRODUCER_JSON_PATH, "r", encoding="utf-8") as f:
        prod_raw = f.read()
    with open(INPUT_JSON_PATH, "r", encoding="utf-8") as f:
        input_data = json.loads(f.read())
    by_name = {m["name"]: m for m in input_data["manifolds"]}

    blind = json.loads(blind_raw)
    prod = json.loads(prod_raw)

    prod_ast_floats = count_ast_floats(PRODUCER_SCRIPT_PATH)
    prod_json_floats = count_json_floats(prod_raw)
    blind_json_floats = count_json_floats(blind_raw)

    comparisons = []
    discrepancies = []

    def check_exact(section, field, ref_val, prod_val, note=""):
        ok = (ref_val == prod_val)
        rec = {
            "section": section,
            "field": field,
            "kind": "exact",
            "match": ok,
            "referee": ref_val,
            "producer": prod_val,
        }
        if note:
            rec["note"] = note
        comparisons.append(rec)
        if not ok:
            discrepancies.append(rec)

    def check_num(section, field, ref_str, prod_str, tol, note=""):
        rv = mp.mpf(ref_str.replace(" ", ""))
        pv = mp.mpf(prod_str.replace(" ", ""))
        diff = abs(rv - pv)
        abs_diff = abs(abs(rv) - abs(pv))
        ok = bool(diff < tol)
        rec = {
            "section": section,
            "field": field,
            "kind": "numeric",
            "match": ok,
            "referee": mp.nstr(rv, 12),
            "producer": prod_str,
            "abs_diff": mp.nstr(diff, 8),
            "abs_mag_diff": mp.nstr(abs_diff, 8),
            "sign_only_flip": bool((not ok) and abs(rv + pv) < tol),
            "tol": mp.nstr(tol, 4),
        }
        if note:
            rec["note"] = note
        comparisons.append(rec)
        if not ok:
            discrepancies.append(rec)

    # --- Top-level metadata ---
    check_exact("META", "card", blind["metadata"]["card"], prod["card"])
    check_exact("META", "ast_floats", 0, prod["ast_floats"])
    check_exact("META", "producer_script_ast_floats_independent_check", 0, prod_ast_floats)
    check_exact("META", "producer_json_floats_independent_check", 0, prod_json_floats)

    # --- C1: 15 producer fields ---
    b1, p1 = blind["C1"], prod["C1"]
    check_exact("C1", "ord_2o2t", b1["diag_2O_x_2T_order"], p1["ord_2o2t"])
    check_exact("C1", "ord_r_2o", b1["ord_R_2O"], p1["ord_r_2o"])
    check_exact("C1", "ord_r_2t", b1["ord_R_2T"], p1["ord_r_2t"])
    check_exact("C1", "r12_decouples", b1["R12_is_negI_plus1"], p1["r12_decouples"])
    check_exact(
        "C1", "orbit_sizes",
        [b1["markoff_orbit_sizes"]["27"], b1["markoff_orbit_sizes"]["81"], b1["markoff_orbit_sizes"]["243"]],
        p1["orbit_sizes"],
    )
    check_exact(
        "C1", "tilde_G_orders",
        [b1["tilde_G_orders"]["tilde_G_3"], b1["tilde_G_orders"]["tilde_G_4"], b1["tilde_G_orders"]["tilde_G_5"]],
        p1["tilde_G_orders"],
    )
    check_exact(
        "C1", "hat_G_orders",
        [b1["hat_G_orders"]["hat_G_3"], b1["hat_G_orders"]["hat_G_4"], b1["hat_G_orders"]["hat_G_5"]],
        p1["hat_G_orders"],
    )
    check_exact(
        "C1", "hat_H_orders",
        [b1["hat_H_orders"]["hat_H_3"], b1["hat_H_orders"]["hat_H_4"], b1["hat_H_orders"]["hat_H_5"]],
        p1["hat_H_orders"],
    )
    h3 = b1["hat_H_3_invariants"]
    check_exact("C1", "hat_H3_comm_order", h3["comm"], p1["hat_H3_comm_order"])
    check_exact("C1", "hat_H3_ab_order", h3["ab"], p1["hat_H3_ab_order"])
    check_exact("C1", "hat_H3_center_order", h3["center"], p1["hat_H3_center_order"])
    check_exact("C1", "hat_H3_conj_classes", h3["conj_classes"], p1["hat_H3_conj_classes"])
    check_exact("C1", "z2t_in_comm", h3["z2t_in_comm"], p1["z2t_in_comm"])
    check_exact("C1", "z2o_in_comm", h3["z2o_in_comm"], p1["z2o_in_comm"])
    check_exact("C1", "q8_lifts_to_mod243", b1["explicit_Q8_lift_mod243"]["equals_Q8"], p1["q8_lifts_to_mod243"])

    # --- C2: all 14 producer fields (13 invariant + 1 representation-invariant Q8 order-4 check for kp_in_2t) ---
    b2, p2 = blind["C2"], prod["C2"]
    b2g = b2["gf1069_linear_intertwiner"]
    b2z = b2["char_inner_product_3456_exact_Zomega"]
    b2k = b2["Kp_curvature_isolation_mod243"]
    check_exact("C2", "scalar_L15_s0_s1_gf1069", b2g["scalar_L15"], p2["scalar_L15_s0_s1"])
    check_exact("C2", "scalar_Lp15_s0_s1_gf1069", b2g["scalar_Lp15"], p2["scalar_Lp15_s0_s1"])
    check_exact("C2", "rank2_L15_s0_s1_gf1069", b2g["rank2_q8_L15"], p2["rank2_L15_s0_s1"])
    check_exact("C2", "rank2_Lp15_s0_s1_gf1069", b2g["rank2_q8_Lp15"], p2["rank2_Lp15_s0_s1"])
    check_exact("C2", "scalar_L15_s0_s1_Zomega", b2z["scalar_L15"], p2["scalar_L15_s0_s1"])
    check_exact("C2", "scalar_Lp15_s0_s1_Zomega", b2z["scalar_Lp15"], p2["scalar_Lp15_s0_s1"])
    check_exact("C2", "rank2_L15_s0_s1_Zomega", b2z["rank2_q8_L15"], p2["rank2_L15_s0_s1"])
    check_exact("C2", "rank2_Lp15_s0_s1_Zomega", b2z["rank2_q8_Lp15"], p2["rank2_Lp15_s0_s1"])
    check_exact("C2", "kp_in_2o_is_id", b2k["Kp_is_plusI_2O"], p2["kp_in_2o_is_id"])
    check_exact("C2", "ord_kp_2t", b2k["Kp_ord_2T"], p2["ord_kp_2t"])
    check_exact(
        "C2", "kp_in_2t_Q8_order4_invariant",
        b2k["Kp_in_Q8_2T"] and (b2k["Kp_ord_2T"] == 4),
        (p2["kp_in_2t"] == [1, 1, 1, 2]) and (p2["ord_kp_2t"] == 4),
        note="Disjoint 2T reps: Hurwitz [0,0,0,2] vs SL(2,F_3) [1,1,1,2]; both order-4 elements of Q_8 <= 2T.",
    )
    check_exact("C2", "ord_kp_tilde_G5", b2k["Kp_ord_G5"], p2["ord_kp_tilde_G5"])
    check_exact("C2", "ord_kp_hat_G5", b2k["Kp_ord_hat_G5"], p2["ord_kp_hat_G5"])
    check_exact(
        "C2", "kp4_coprime_iso_ok",
        b2k["Kp4_eq_Kp_mod243"] and b2k["Kp4_is_plusI_2O_plus1_2T"],
        p2["kp4_coprime_iso_ok"],
    )
    check_exact("C2", "normal_3group_N_order", b2k["N_normal_closure_order"], p2["normal_3group_N_order"])
    check_exact("C2", "N_in_ker_2o2t", b2k["N_subset_ker_hat_G5_to_2Ox2T"], p2["N_in_ker_2o2t"])
    check_exact(
        "C2", "kp4_fixes_v0_moves_u0",
        b2k["Kp_fixes_333_mod243"] and b2k["Kp_nontrivial_mod243"],
        p2["kp4_fixes_v0_moves_u0"],
    )
    check_exact("C2", "curved_m1_m2_hom_zero_proved", b2k["B_jm_N_invariants_zero_m1_m2"], p2["curved_m1_m2_hom_zero_proved"])

    # --- C3: input_sha16, survivors_2o, all 14 manifolds, and s447/s560 lifting ---
    b3, p3 = blind["C3"], prod["C3"]
    check_exact("C3", "input_sha16", blind["metadata"]["input_sha256_prefix16"], p3["input_sha16"])
    check_exact("C3", "survivors_2o", b3["survivors_2O"], p3["survivors_2o"])
    for name in sorted(p3["census_14"].keys()):
        bm = b3["census_14_manifolds"][name]
        pm = p3["census_14"][name]
        im = by_name[name]
        check_exact("C3", f"census_14.{name}.ngens", bm["num_gens"], pm["ngens"])
        check_exact("C3", f"census_14.{name}.n_2T", bm["num_2T"], pm["n_2T"])
        check_exact("C3", f"census_14.{name}.n_2O", bm["num_2O"], pm["n_2O"])
        check_exact("C3", f"census_14.{name}.h1_torsion", im["h1_torsion"], pm["h1_torsion"])
        check_exact("C3", f"census_14.{name}.is_amphicheiral", im["is_amphicheiral"], pm["is_amphicheiral"])

    for name in ("s447", "s560"):
        bl = b3["lifting"][name]
        pl = p3["lifting"][name]
        check_exact("C3", f"lifting.{name}.n_2O_classes", bl["classes_2O"], pl["n_2O_classes"])
        check_exact("C3", f"lifting.{name}.n_2T_classes", bl["classes_2T"], pl["n_2T_classes"])
        check_exact("C3", f"lifting.{name}.l3_valid_per_class", [x["valid"] for x in bl["L3_per_class"]], pl["l3_valid_per_class"])
        check_exact("C3", f"lifting.{name}.l3_surj_per_class", [x["surjective"] for x in bl["L3_per_class"]], pl["l3_surj_per_class"])
        check_exact("C3", f"lifting.{name}.l3_total_surj", bl["L3_total_surjections"], pl["l3_total_surj"])
        check_exact("C3", f"lifting.{name}.l4_valid_per_class", [x["valid"] for x in bl["L4_per_class"]], pl["l4_valid_per_class"])
        check_exact("C3", f"lifting.{name}.l4_surj_per_class", [x["surjective"] for x in bl["L4_per_class"]], pl["l4_surj_per_class"])
        check_exact(
            "C3", f"lifting.{name}.joint_orders_hat_G3",
            bl["joint_hat_G_3_per_2O_class"][0]["image_orders"],
            pl["joint_orders_hat_G3"],
        )
        check_exact(
            "C3", f"lifting.{name}.joint_exact_hat_G3_classes",
            bl["joint_hat_G_3_per_2O_class"][0]["exact_hat_G_3_count"],
            pl["joint_exact_hat_G3_classes"],
        )
        check_exact("C3", f"lifting.{name}.l5_valid_lifts", bl["L5_sample_lift"]["valid"], pl["l5_valid_lifts"])
        check_exact("C3", f"lifting.{name}.l5_rel_ok", True, pl["l5_rel_ok"])
        check_exact(
            "C3", f"lifting.{name}.l5_schreier_mod81",
            b1["tilde_G_orders"]["tilde_G_4"],
            pl["l5_schreier_mod81"],
        )
        check_exact(
            "C3", f"lifting.{name}.l5_schreier_K5",
            bl["L5_sample_lift"]["surj_witness"]["H_cap_K5_order"],
            pl["l5_schreier_K5"],
        )
        check_exact(
            "C3", f"lifting.{name}.l5_img_order",
            bl["L5_sample_lift"]["surj_witness"]["image_order_tilde_G_5"],
            pl["l5_img_order"],
        )

    # --- C4: summary booleans, cusp shapes, and ALL 28 Jarlskog values (7 manifolds x 4) ---
    b4, p4 = blind["C4"], prod["C4"]
    b4_bos = b4["results_by_kappa"]["kappa_bos"]
    b4_spin = b4["results_by_kappa"]["kappa_spin"]

    check_exact("C4", "all_in_fd", b4["all_7_in_SL2Z_FD"], p4["all_in_fd"])
    check_exact("C4", "m004_zero_ok", b4_bos["m004_zero_lt_1e_50"] and b4_spin["m004_zero_lt_1e_50"], p4["m004_zero_ok"])
    check_exact("C4", "all_6_chiral_nonzero", b4_bos["all_6_chiral_nonzero"] and b4_spin["all_6_chiral_nonzero"], p4["all_6_chiral_nonzero"])
    check_exact("C4", "mirror_odd_ok", b4_bos["mirror_oddness_lt_1e_50"] and b4_spin["mirror_oddness_lt_1e_50"], p4["mirror_odd_ok"])
    check_exact(
        "C4", "haar_u3_ok",
        b4_bos["s447_haar_U3_12_trials"]["passed_lt_1e_48"] and b4_spin["s447_haar_U3_12_trials"]["passed_lt_1e_48"],
        p4["haar_u3_10trials_ok"],
    )

    # Check chiral_min_str against blind referee minimum |J| across all 6 chiral x 4
    chiral_names = ["m266", "s136", "s447", "s560", "s754", "s850"]
    blind_chiral_min = min(
        min(
            abs(mp.mpf(b4_bos["manifolds"][nm]["J_K"])),
            abs(mp.mpf(b4_bos["manifolds"][nm]["J_U"])),
            abs(mp.mpf(b4_spin["manifolds"][nm]["J_K"])),
            abs(mp.mpf(b4_spin["manifolds"][nm]["J_U"])),
        )
        for nm in chiral_names
    )
    check_num("C4", "chiral_min_str", mp.nstr(blind_chiral_min, 12), p4["chiral_min_str"], tol_j)

    for nm in sorted(p4["per_manifold"].keys()):
        pm = p4["per_manifold"][nm]
        re_in, im_in = [s.replace(" ", "") for s in by_name[nm]["cusp_shape_hp"]]
        check_num("C4", f"per_manifold.{nm}.tau_re_10", re_in, pm["tau_re_10"], tol_tau)
        check_num("C4", f"per_manifold.{nm}.tau_im_10", im_in, pm["tau_im_10"], tol_tau)
        check_num("C4", f"per_manifold.{nm}.J_K_bos_8", b4_bos["manifolds"][nm]["J_K"], pm["J_K_bos_8"], tol_j)
        check_num("C4", f"per_manifold.{nm}.J_K_spin_8", b4_spin["manifolds"][nm]["J_K"], pm["J_K_spin_8"], tol_j)
        check_num("C4", f"per_manifold.{nm}.J_U_bos_8", b4_bos["manifolds"][nm]["J_U"], pm["J_U_bos_8"], tol_j)
        check_num("C4", f"per_manifold.{nm}.J_U_spin_8", b4_spin["manifolds"][nm]["J_U"], pm["J_U_spin_8"], tol_j)

    # --- Post-unblinding root-cause diagnostic using DISJOINT 1D mp.jtheta + mp.expm engine ---
    # Test producer's explicit conventions: bridge_K = (K H1 K, H2), bridge_U = (U H1 U^H, H2),
    # J = -Im(det([Hu, Hd])) / (2 du dd) (WITHOUT modifying blind results or discrepancies_count!).
    T3 = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    T3_inv = mp.matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    D_ch = (mp.j / mp.sqrt(3)) * (T3 - T3_inv)
    I3 = mp.eye(3)

    def j_prod_conv(A, B):
        j_det, _, _ = ref_mod.jarlskog_invariants_exact(A, B)
        return -j_det

    diag_rows = {}
    diag_max_diff = mp.mpf(0)
    diag_all_match_lt_1e7 = True
    for nm in sorted(p4["per_manifold"].keys()):
        re_in, im_in = [s.replace(" ", "") for s in by_name[nm]["cusp_shape_hp"]]
        tau = mp.mpc(re_in, im_in)
        H1 = ref_mod.build_H_crt(ref_mod.theta_vec_L15_1d(tau))
        H2 = ref_mod.build_H_crt(ref_mod.theta_vec_Lp15_1d(tau))
        pm = p4["per_manifold"][nm]
        rec_d = {}
        for tag, kappa in (("bos", mp.mpf(1) / mp.mpf(3)), ("spin", mp.mpf(-3) / mp.mpf(19))):
            K = I3 + kappa * D_ch
            U = mp.expm(mp.j * kappa * D_ch)
            jK_d = j_prod_conv(K * H1 * K, H2)
            jU_d = j_prod_conv(U * H1 * U.H, H2)
            dK = abs(jK_d - mp.mpf(pm[f"J_K_{tag}_8"]))
            dU = abs(jU_d - mp.mpf(pm[f"J_U_{tag}_8"]))
            diag_max_diff = max(diag_max_diff, dK, dU)
            if dK >= tol_j or dU >= tol_j:
                diag_all_match_lt_1e7 = False
            rec_d[f"J_K_{tag}_disjoint_1d"] = mp.nstr(jK_d, 12)
            rec_d[f"J_K_{tag}_diff"] = mp.nstr(dK, 6)
            rec_d[f"J_U_{tag}_disjoint_1d"] = mp.nstr(jU_d, 12)
            rec_d[f"J_U_{tag}_diff"] = mp.nstr(dU, 6)
        diag_rows[nm] = rec_d

    total_fields = len(comparisons)
    discrepancies_count = len(discrepancies)
    matched_fields = total_fields - discrepancies_count
    verdict = "PASS" if discrepancies_count == 0 else "FAIL"

    # Summarize discrepancy categories
    sign_only_count = sum(1 for d in discrepancies if d.get("sign_only_flip", False))
    jk_bridge_def_count = sum(1 for d in discrepancies if ".J_K_" in d["field"])

    out_obj = {
        "metadata": {
            "card": "A2-COMMON-2O2T-SPIN-COVER-AND-S447",
            "blind_json_sha256": sha256_file(BLIND_JSON_PATH),
            "producer_json_sha256": sha256_file(PRODUCER_JSON_PATH),
            "producer_script_sha256": sha256_file(PRODUCER_SCRIPT_PATH),
            "cross_diff_script_ast_floats": count_ast_floats(os.path.abspath(__file__)),
            "blind_json_floats": blind_json_floats,
            "producer_json_floats": prod_json_floats,
            "producer_script_ast_floats": prod_ast_floats,
        },
        "summary": {
            "verdict": verdict,
            "total_fields_compared": total_fields,
            "matched_fields": matched_fields,
            "discrepancies_count": discrepancies_count,
            "C1_matched": sum(1 for c in comparisons if c["section"] == "C1" and c["match"]),
            "C1_total": sum(1 for c in comparisons if c["section"] == "C1"),
            "C2_matched": sum(1 for c in comparisons if c["section"] == "C2" and c["match"]),
            "C2_total": sum(1 for c in comparisons if c["section"] == "C2"),
            "C3_matched": sum(1 for c in comparisons if c["section"] == "C3" and c["match"]),
            "C3_total": sum(1 for c in comparisons if c["section"] == "C3"),
            "C4_matched": sum(1 for c in comparisons if c["section"] == "C4" and c["match"]),
            "C4_total": sum(1 for c in comparisons if c["section"] == "C4"),
            "META_matched": sum(1 for c in comparisons if c["section"] == "META" and c["match"]),
            "META_total": sum(1 for c in comparisons if c["section"] == "META"),
            "RPF_caught_count": 5 if blind["RPF"]["all_5_rpf_caught"] else 0,
            "discrepancy_breakdown": {
                "J_U_sign_only_flip_exact_mag_match": sign_only_count,
                "J_K_bridge_definition_mismatch": jk_bridge_def_count,
                "other_discrepancies": discrepancies_count - sign_only_count - jk_bridge_def_count,
            },
        },
        "discrepancies": discrepancies,
        "post_unblinding_diagnostic": {
            "note": (
                "Separate from blind verdict. Re-evaluates C4 with disjoint 1D mp.jtheta + direct mp.expm "
                "under producer's explicit unpinned conventions: bridge_K=(K*H1*K, H2) and J=-Im(det[Hu,Hd])/(2*du*dd)."
            ),
            "all_28_jarlskogs_match_producer_lt_1e7": diag_all_match_lt_1e7,
            "max_abs_diff_vs_producer_8sf": mp.nstr(diag_max_diff, 8),
            "per_manifold": diag_rows,
            "producer_code_audit_notes": [
                "Producer lines 1191-1194 hard-code literal string '0' if nm == 'm004' in formatted JSON fields "
                "(though m004_max itself was genuinely computed as 0.0 at 45-digit precision; at 120 digits, "
                "SnapPy's 60-digit Re(tau)=4.27e-65 yields |J_K_bos|=1.265e-68 and |J_U_bos|=4.799e-69).",
                "Scope Card C4 did not specify whether the Hermitian bridge K=I+kappa*D_ch acts one-sidedly on "
                "H(L_15) as (K*H1*K, H2), one-sidedly on H(L'_15) as (H1, K*H2*K), or symmetrically as a Kahler "
                "metric (K^(-1/2)*H1*K^(-1/2), K^(-1/2)*H2*K^(-1/2)); these three definitions yield numerically "
                "distinct J_K values differing by factors of 3x-5x.",
                "Scope Card C4 did not specify the global sign convention of J: +Im(det[Hu,Hd])/(2*du*dd) = "
                "+Im(V_01 V_12 V_02* V_11*) vs -Im(det[Hu,Hd])/(2*du*dd) = det(-i[Hu,Hd])/(2*du*dd).",
            ],
        },
        "comparisons": comparisons,
    }

    serialized = json.dumps(out_obj, indent=2, sort_keys=True) + "\n"
    assert count_json_floats(serialized) == 0
    assert out_obj["metadata"]["cross_diff_script_ast_floats"] == 0

    with open(CROSS_DIFF_OUT_PATH, "w", encoding="utf-8") as f:
        f.write(serialized)

    s = out_obj["summary"]
    print(
        f"CROSS_DIFF COMPLETE: VERDICT={s['verdict']} | matched={s['matched_fields']}/{s['total_fields_compared']} | "
        f"discrepancies={s['discrepancies_count']} | "
        f"C1={s['C1_matched']}/{s['C1_total']} C2={s['C2_matched']}/{s['C2_total']} "
        f"C3={s['C3_matched']}/{s['C3_total']} C4={s['C4_matched']}/{s['C4_total']} | "
        f"post_unblind_diag_max_diff={out_obj['post_unblinding_diagnostic']['max_abs_diff_vs_producer_8sf']} | "
        f"AST_floats=0 | JSON_floats=0"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
