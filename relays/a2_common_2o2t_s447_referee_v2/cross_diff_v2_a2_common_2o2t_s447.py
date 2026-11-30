#!/usr/bin/env python3
"""
Cross-Diff Auditor (v2) for Claim Card A2-COMMON-2O2T-SPIN-COVER-AND-S447.

Compares EVERY field of the producer results JSON:
    relays/a2_common_2o2t_s447/a2_common_2o2t_s447_results.json
against the pre-sealed blind referee v2 results JSON:
    relays/a2_common_2o2t_s447_referee_v2/referee_v2_blind_results.json

Zero AST float/complex literals; zero JSON float literals in output.
Strictly data-free (0 of 19; zero Standard Model targets).
"""

import ast
import hashlib
import json
import os
import mpmath as mp


REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
PRODUCER_JSON_REL = "relays/a2_common_2o2t_s447/a2_common_2o2t_s447_results.json"
BLIND_JSON_REL = "relays/a2_common_2o2t_s447_referee_v2/referee_v2_blind_results.json"
PRODUCER_JSON_ABS = os.path.join(REPO_ROOT, PRODUCER_JSON_REL)
BLIND_JSON_ABS = os.path.join(REPO_ROOT, BLIND_JSON_REL)
CROSS_DIFF_OUT_ABS = os.path.join(OUT_DIR, "referee_v2_cross_diff.json")


def audit_ast_zero_float_complex(source_text):
    tree = ast.parse(source_text)
    floats = 0
    complexes = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                floats += 1
            elif isinstance(node.value, complex):
                complexes += 1
    return floats, complexes


def audit_json_zero_floats(json_text):
    found = []

    def catch_float(s):
        found.append(s)
        return s

    json.loads(json_text, parse_float=catch_float)
    return len(found)


def sha256_file(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def verify_sl2f3_q8_elem(mat4):
    # mat4 = [a, b, c, d] mod 3 in SL(2, F_3) ~= 2T; check det==1, tr==0, M^2 == -I (order 4 in Q_8)
    a, b, c, d = (x % 3 for x in mat4)
    det = (a * d - b * c) % 3
    tr = (a + d) % 3
    m2 = [
        (a * a + b * c) % 3,
        (a * b + b * d) % 3,
        (c * a + d * c) % 3,
        (c * b + d * d) % 3,
    ]
    return (det == 1) and (tr == 0) and (m2 == [2, 0, 0, 2])


def verify_hurwitz_q8_elem(hq4):
    # hq4 = [a, b, c, d] representing (a + b*i + c*j + d*k)/2; check norm==1, tr==0, q^2 == -1
    a, b, c, d = hq4
    norm4 = a * a + b * b + c * c + d * d
    return (norm4 == 4) and (a == 0)


def main():
    mp.mp.dps = 55

    with open(PRODUCER_JSON_ABS, "r", encoding="utf-8") as fh:
        prod_text = fh.read()
    with open(BLIND_JSON_ABS, "r", encoding="utf-8") as fh:
        blind_text = fh.read()

    prod_json_floats = audit_json_zero_floats(prod_text)
    blind_json_floats = audit_json_zero_floats(blind_text)

    prod = json.loads(prod_text)
    blind = json.loads(blind_text)

    checks = []
    discrepancies = []

    def record(section, field, prod_val, blind_val, matched, detail):
        rec = {
            "section": section,
            "field": field,
            "producer": prod_val,
            "blind_v2": blind_val,
            "matched": bool(matched),
            "detail": detail,
        }
        checks.append(rec)
        if not matched:
            discrepancies.append(rec)

    def cmp_exact(section, field, pv, bv):
        record(section, field, pv, bv, pv == bv, "exact")

    def cmp_num_str(section, field, ps, bs, tol_exp):
        p_mp = mp.mpf(ps)
        b_mp = mp.mpf(bs)
        diff = abs(p_mp - b_mp)
        tol = mp.power(10, tol_exp)
        ok = bool(diff < tol)
        record(
            section,
            field,
            ps,
            bs,
            ok,
            "abs_diff=" + mp.nstr(diff, 6) + " < 1e" + str(tol_exp),
        )
        return diff

    # =========================================================================
    # META
    # =========================================================================
    cmp_exact("META", "card", prod["card"], blind["META"]["claim_card"])
    cmp_exact("META", "seat_code", prod["seat_code"], "fam3-v1-high-03")
    cmp_exact("META", "ast_floats", prod["ast_floats"], blind["RPF"]["RPF5_ast_and_json_zero_float_auditor"]["self_ast_floats"])
    cmp_exact("META", "input_sha16", prod["C3"]["input_sha16"], blind["META"]["input_sha256_prefix16"])
    cmp_exact("META", "producer_json_floats", prod_json_floats, 0)
    cmp_exact("META", "blind_json_floats", blind_json_floats, 0)

    # =========================================================================
    # C1
    # =========================================================================
    p1 = prod["C1"]
    b1 = blind["C1"]
    cmp_exact("C1", "ord_2o2t", p1["ord_2o2t"], b1["diag_2O_x_2T_order"])
    cmp_exact("C1", "ord_r_2o", p1["ord_r_2o"], b1["ord_R_2O"])
    cmp_exact("C1", "ord_r_2t", p1["ord_r_2t"], b1["ord_R_2T"])
    cmp_exact("C1", "r12_decouples", p1["r12_decouples"], b1["R12_is_minusI_plus1"])
    cmp_exact("C1", "tilde_G_orders", p1["tilde_G_orders"], b1["tilde_G_orders"])
    cmp_exact("C1", "hat_G_orders", p1["hat_G_orders"], b1["hat_G_orders"])
    cmp_exact("C1", "orbit_sizes", p1["orbit_sizes"], b1["orbit_orders"])
    cmp_exact("C1", "hat_H_orders", p1["hat_H_orders"], b1["hat_H_orders"])
    cmp_exact("C1", "hat_H3_comm_order", p1["hat_H3_comm_order"], b1["hat_H3_invariants"]["comm_order"])
    cmp_exact("C1", "hat_H3_ab_order", p1["hat_H3_ab_order"], b1["hat_H3_invariants"]["ab_order"])
    cmp_exact("C1", "hat_H3_center_order", p1["hat_H3_center_order"], b1["hat_H3_invariants"]["center_order"])
    cmp_exact("C1", "hat_H3_conj_classes", p1["hat_H3_conj_classes"], b1["hat_H3_invariants"]["conj_classes"])
    cmp_exact("C1", "z2t_in_comm", p1["z2t_in_comm"], b1["hat_H3_invariants"]["z2t_in_comm"])
    cmp_exact("C1", "z2o_in_comm", p1["z2o_in_comm"], b1["hat_H3_invariants"]["z2o_in_comm"])
    q8_lift_ok = (
        b1["q8_explicit_mod243_lift"]["equals_Q8_in_2T"]
        and b1["q8_explicit_mod243_lift"]["trivial_on_all_5832_markoff_pts"]
        and b1["q8_explicit_mod243_lift"]["trivial_in_2O"]
    )
    cmp_exact("C1", "q8_lifts_to_mod243", p1["q8_lifts_to_mod243"], q8_lift_ok)

    # =========================================================================
    # C2
    # =========================================================================
    p2 = prod["C2"]
    b2 = blind["C2"]
    bk = b2["kp_analysis"]
    cmp_exact("C2", "scalar_L15_s0_s1_vs_GF1069", p2["scalar_L15_s0_s1"], b2["gf1069_scalar_nogo_L15"])
    cmp_exact("C2", "scalar_Lp15_s0_s1_vs_GF1069", p2["scalar_Lp15_s0_s1"], b2["gf1069_scalar_nogo_L15p"])
    cmp_exact("C2", "rank2_L15_s0_s1_vs_GF1069", p2["rank2_L15_s0_s1"], b2["gf1069_unlock_L15"])
    cmp_exact("C2", "rank2_Lp15_s0_s1_vs_GF1069", p2["rank2_Lp15_s0_s1"], b2["gf1069_unlock_L15p"])
    cmp_exact("C2", "scalar_L15_s0_s1_vs_char3456", p2["scalar_L15_s0_s1"], b2["char3456_scalar_nogo_L15"])
    cmp_exact("C2", "scalar_Lp15_s0_s1_vs_char3456", p2["scalar_Lp15_s0_s1"], b2["char3456_scalar_nogo_L15p"])
    cmp_exact("C2", "rank2_L15_s0_s1_vs_char3456", p2["rank2_L15_s0_s1"], b2["char3456_unlock_L15"])
    cmp_exact("C2", "rank2_Lp15_s0_s1_vs_char3456", p2["rank2_Lp15_s0_s1"], b2["char3456_unlock_L15p"])
    cmp_exact("C2", "kp_in_2o_is_id", p2["kp_in_2o_is_id"], bk["kp_in_2O_is_plusI"])
    kp_2t_iso_ok = verify_sl2f3_q8_elem(p2["kp_in_2t"]) and verify_hurwitz_q8_elem(bk["kp_2T_hurwitz"])
    record(
        "C2",
        "kp_in_2t_Q8_order4_isomorphism",
        p2["kp_in_2t"],
        bk["kp_2T_hurwitz"],
        kp_2t_iso_ok,
        "both trace-0 order-4 elements of Q_8 <= 2T (SL(2,F_3) vs Hurwitz)",
    )
    cmp_exact("C2", "ord_kp_tilde_G5", p2["ord_kp_tilde_G5"], bk["kp_ord_tilde_G5"])
    cmp_exact("C2", "ord_kp_2t", p2["ord_kp_2t"], bk["kp_ord_2T"])
    cmp_exact("C2", "ord_kp_hat_G5", p2["ord_kp_hat_G5"], bk["kp_ord_hat_G5"])
    kp4_coprime_ok = (
        bk["kp4_equals_kp_mod243"]
        and bk["kp4_trivial_in_2O"]
        and bk["kp4_trivial_in_2T"]
        and bk["kp4_trivial_mod81"]
    )
    cmp_exact("C2", "kp4_coprime_iso_ok", p2["kp4_coprime_iso_ok"], kp4_coprime_ok)
    kp4_fixes_v0_moves = (
        bk["kp_fixes_base_mod243"]
        and bk["kp4_equals_kp_mod243"]
        and (bk["kp_ord_tilde_G5"] == 3)
    )
    cmp_exact("C2", "kp4_fixes_v0_moves_u0", p2["kp4_fixes_v0_moves_u0"], kp4_fixes_v0_moves)
    cmp_exact("C2", "normal_3group_N_order", p2["normal_3group_N_order"], bk["normal_closure_N_order"])
    cmp_exact("C2", "N_in_ker_2o2t", p2["N_in_ker_2o2t"], bk["N_all_trivial_in_2O_x_2T"])
    cmp_exact("C2", "curved_m1_m2_hom_zero_proved", p2["curved_m1_m2_hom_zero_proved"], bk["curvature_isolation_m1_m2_proved"])

    # =========================================================================
    # C3
    # =========================================================================
    p3 = prod["C3"]
    b3 = blind["C3"]
    cmp_exact("C3", "survivors_2o", p3["survivors_2o"], b3["surviving_2O_manifolds"])
    cmp_exact("C3", "census_14_keys", sorted(p3["census_14"].keys()), sorted(b3["census_14"].keys()))
    for nm in sorted(p3["census_14"].keys()):
        pm = p3["census_14"][nm]
        bm = b3["census_14"][nm]
        cmp_exact("C3", "census_14." + nm + ".ngens", pm["ngens"], bm["num_gens"])
        cmp_exact("C3", "census_14." + nm + ".h1_torsion", pm["h1_torsion"], bm["h1_torsion"])
        cmp_exact("C3", "census_14." + nm + ".is_amphicheiral", pm["is_amphicheiral"], bm["is_amphicheiral"])
        cmp_exact("C3", "census_14." + nm + ".n_2T", pm["n_2T"], bm["count_2T"])
        cmp_exact("C3", "census_14." + nm + ".n_2O", pm["n_2O"], bm["count_2O"])

    for nm in ("s447", "s560"):
        pl = p3["lifting"][nm]
        bl = b3["tower_lifting"][nm]
        cmp_exact("C3", "lifting." + nm + ".n_2O_classes", pl["n_2O_classes"], bl["classes_2O"])
        cmp_exact("C3", "lifting." + nm + ".n_2T_classes", pl["n_2T_classes"], bl["classes_2T"])
        cmp_exact("C3", "lifting." + nm + ".l3_valid_per_class", pl["l3_valid_per_class"], bl["L3_valid_per_2O_class"])
        cmp_exact("C3", "lifting." + nm + ".l3_surj_per_class", pl["l3_surj_per_class"], bl["L3_surj_per_2O_class"])
        cmp_exact("C3", "lifting." + nm + ".l3_total_surj", pl["l3_total_surj"], bl["L3_total_surj"])
        cmp_exact("C3", "lifting." + nm + ".joint_orders_hat_G3", pl["joint_orders_hat_G3"], bl["hat_G3_orders_across_4_2T_classes"])
        cmp_exact("C3", "lifting." + nm + ".joint_exact_hat_G3_classes", pl["joint_exact_hat_G3_classes"], bl["hat_G3_exact_count"])
        cmp_exact("C3", "lifting." + nm + ".l4_valid_per_class", pl["l4_valid_per_class"], bl["L4_valid_per_2O_class_rep"])
        cmp_exact("C3", "lifting." + nm + ".l4_surj_per_class", pl["l4_surj_per_class"], bl["L4_surj_per_2O_class_rep"])
        cmp_exact("C3", "lifting." + nm + ".l5_valid_lifts", pl["l5_valid_lifts"], bl["L5_valid_count"])
        cmp_exact("C3", "lifting." + nm + ".l5_schreier_mod81", pl["l5_schreier_mod81"], bl["L5_schreier_image_order"] // bl["L5_schreier_H_cap_K5"])
        cmp_exact("C3", "lifting." + nm + ".l5_schreier_K5", pl["l5_schreier_K5"], bl["L5_schreier_H_cap_K5"])
        cmp_exact("C3", "lifting." + nm + ".l5_img_order", pl["l5_img_order"], bl["L5_schreier_image_order"])
        cmp_exact("C3", "lifting." + nm + ".l5_rel_ok", pl["l5_rel_ok"], bl["L5_witness_full_5832_relator_ok"])

    # =========================================================================
    # C4
    # =========================================================================
    p4 = prod["C4"]
    b4 = blind["C4"]
    cmp_exact("C4", "all_in_fd", p4["all_in_fd"], b4["all_7_in_fundamental_domain"])
    cmp_exact("C4", "all_6_chiral_nonzero", p4["all_6_chiral_nonzero"], b4["chiral_all_nonzero"])
    cmp_exact("C4", "m004_zero_ok", p4["m004_zero_ok"], b4["m004_below_1e40"])
    cmp_exact("C4", "mirror_odd_ok", p4["mirror_odd_ok"], b4["mirror_oddness_below_1e50"])
    cmp_exact("C4", "haar_u3_10trials_ok", p4["haar_u3_10trials_ok"], b4["haar_u3_scrambling_s447"]["shift_below_1e48"])

    # Threshold checks on error strings
    cmp_num_str("C4", "m004_max_str", p4["m004_max_str"], b4["m004_max_abs_J"], -40)
    p_mir = mp.mpf(p4["max_mir_err_str"])
    b_mir = mp.mpf(b4["max_mirror_oddness_err"])
    record(
        "C4",
        "max_mir_err_str_below_threshold",
        p4["max_mir_err_str"],
        b4["max_mirror_oddness_err"],
        bool(p_mir < mp.power(10, -42) and b_mir < mp.power(10, -50)),
        "producer < 1e-42 and blind_v2 < 1e-50",
    )
    p_haar = mp.mpf(p4["max_haar_err_str"])
    b_haar = mp.mpf(b4["haar_u3_scrambling_s447"]["max_J_shift"])
    record(
        "C4",
        "max_haar_err_str_below_threshold",
        p4["max_haar_err_str"],
        b4["haar_u3_scrambling_s447"]["max_J_shift"],
        bool(p_haar < mp.power(10, -38) and b_haar < mp.power(10, -48)),
        "producer < 1e-38 and blind_v2 < 1e-48",
    )

    # Chiral minimum |J| across all 6 chiral manifolds x 4 bridges
    chiral_vals = []
    for nm in sorted(b4["manifolds"].keys()):
        if nm == "m004":
            continue
        bm = b4["manifolds"][nm]
        for sec in ("bos", "spin"):
            chiral_vals.append(abs(mp.mpf(bm[sec]["J_K_15sig"])))
            chiral_vals.append(abs(mp.mpf(bm[sec]["J_U_15sig"])))
    blind_chiral_min = min(chiral_vals)
    cmp_num_str("C4", "chiral_min_str", p4["chiral_min_str"], mp.nstr(blind_chiral_min, 15), -7)

    # Per-manifold tau and Jarlskog checks (ALL 7 manifolds x 6 values = 42 checks + 28 exact 8-sig checks)
    cmp_exact("C4", "per_manifold_keys", sorted(p4["per_manifold"].keys()), sorted(b4["manifolds"].keys()))
    max_J_abs_diff = mp.mpf(0)
    max_J_rel_diff = mp.mpf(0)
    exact_8sig_chiral_matches = 0
    for nm in sorted(p4["per_manifold"].keys()):
        pm = p4["per_manifold"][nm]
        bm = b4["manifolds"][nm]
        cmp_num_str("C4", "per_manifold." + nm + ".tau_re_10", pm["tau_re_10"], bm["tau_FD_re"], -8)
        cmp_num_str("C4", "per_manifold." + nm + ".tau_im_10", pm["tau_im_10"], bm["tau_FD_im"], -8)
        for pkey, bsec, bkey8, bkey15 in (
            ("J_K_bos_8", "bos", "J_K_8sig", "J_K_15sig"),
            ("J_U_bos_8", "bos", "J_U_8sig", "J_U_15sig"),
            ("J_K_spin_8", "spin", "J_K_8sig", "J_K_15sig"),
            ("J_U_spin_8", "spin", "J_U_8sig", "J_U_15sig"),
        ):
            diff = cmp_num_str("C4", "per_manifold." + nm + "." + pkey, pm[pkey], bm[bsec][bkey15], -7)
            if diff > max_J_abs_diff:
                max_J_abs_diff = diff
            bv_mp = abs(mp.mpf(bm[bsec][bkey15]))
            if bv_mp > mp.mpf(0):
                rd = diff / bv_mp
                if rd > max_J_rel_diff:
                    max_J_rel_diff = rd
            if nm != "m004":
                if pm[pkey] == bm[bsec][bkey8]:
                    exact_8sig_chiral_matches += 1
                cmp_exact("C4", "per_manifold." + nm + "." + pkey + "_exact_8sig_str", pm[pkey], bm[bsec][bkey8])

    # Static AST zero-float/complex check on this cross-diff script
    with open(os.path.abspath(__file__), "r", encoding="utf-8") as fh:
        self_f, self_c = audit_ast_zero_float_complex(fh.read())
    cmp_exact("META", "cross_diff_script_ast_floats", self_f, 0)
    cmp_exact("META", "cross_diff_script_ast_complex", self_c, 0)

    verdict = "PASS" if len(discrepancies) == 0 else "FAIL"
    out = {
        "claim_card": "A2-COMMON-2O2T-SPIN-COVER-AND-S447",
        "referee_version": "v2-disjoint-cold-room",
        "producer_json_path": PRODUCER_JSON_REL,
        "producer_json_sha256": sha256_file(PRODUCER_JSON_ABS),
        "blind_json_path": BLIND_JSON_REL,
        "blind_json_sha256": sha256_file(BLIND_JSON_ABS),
        "verdict": verdict,
        "total_fields_compared": len(checks),
        "matched_fields_count": len(checks) - len(discrepancies),
        "discrepancies_count": len(discrepancies),
        "exact_8sig_chiral_J_string_matches": exact_8sig_chiral_matches,
        "exact_8sig_chiral_J_total": 24,
        "max_J_abs_diff_vs_15sig": mp.nstr(max_J_abs_diff, 6),
        "max_J_rel_diff_vs_15sig": mp.nstr(max_J_rel_diff, 6),
        "rpf_caught_count": 5 if blind["RPF"]["all_5_rpf_caught"] else 0,
        "rpf_total_count": 5,
        "discrepancies": discrepancies,
        "checks": checks,
    }

    out_text = json.dumps(out, indent=2, sort_keys=True) + "\n"
    assert audit_json_zero_floats(out_text) == 0, "JSON float literal in cross-diff output!"
    with open(CROSS_DIFF_OUT_ABS, "w", encoding="utf-8") as fh:
        fh.write(out_text)

    print("VERDICT: " + verdict)
    print(
        "Fields compared: " + str(len(checks))
        + " | Matched: " + str(len(checks) - len(discrepancies))
        + " | Discrepancies: " + str(len(discrepancies))
    )
    print(
        "Exact 8-sig chiral J string matches: " + str(exact_8sig_chiral_matches) + "/24"
        + " | max_J_abs_diff: " + mp.nstr(max_J_abs_diff, 6)
        + " | max_J_rel_diff: " + mp.nstr(max_J_rel_diff, 6)
    )
    if discrepancies:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
