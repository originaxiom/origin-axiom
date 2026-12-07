#!/usr/bin/env python3
"""AGY-W3 Planted-Fault Control — Detects 3 Independent Faults (Exits 1, 0 stderr).

  Fault 1: Assuming congruence on 2T (comparing |SL(2, Z/12Z)| = 1152 vs |G_T| = 36864).
  Fault 2: Projecting 2T = SL(2, F_3) to A_4 = PSL(2, F_3) collapses Inn-orbits (32 -> 8) and cusp width (12 -> 3).
  Fault 3: Dropping central factor |Z(2I)| = 2 undercounts 2I-fiber Epi(pi_1(M_phi), 2I) by 2x (480 -> 240 on LRLR).

0 of 19.
"""

import pathlib
import sys

import w3_out_f2_family_map as prod


def main() -> int:
    ast_rep = prod.audit_ast_file(pathlib.Path(__file__).resolve())
    if not ast_rep["clean"]:
        return 2

    failures = []

    # Fault 1: Congruence assumption on 2T = SL(2, F_3) fails Wohlfahrt order test (36864 > 1152)
    t2 = prod.analyze_group("2T", prod.build_sl2_mod_p(3, proj=False))
    ts0 = t2["t_systems"][0]
    if (not ts0["congruence"]) and (ts0["perm_group_order"] > ts0["sl2_mod_w_order"]):
        failures.append("FAULT1_DETECTED: 2T T-system order 36864 exceeds |SL(2, Z/12Z)| = 1152 (non-congruence)")

    # Fault 2: Testing A_4 = PSL(2, F_3) (12) in place of 2T = SL(2, F_3) (24) loses both T-system size & cusp width
    a4 = prod.analyze_group("A4", prod.build_sl2_mod_p(3, proj=True))
    if (a4["inn_orbit_count"] != t2["inn_orbit_count"]) and (a4["t_systems"][0]["cusp_width_w"] != ts0["cusp_width_w"]):
        failures.append("FAULT2_DETECTED: projecting 2T to A4 collapses Inn-orbits (32->8) and cusp width")

    # Fault 3: Dropping central factor |Z(2I)| = 2 (using |Inn(2I)|=60 instead of |2I|=120) undercounts from 480 to 240
    tbl_2i = prod.build_sl2_mod_p(5, proj=False)
    res_2i = prod.analyze_group("2I", tbl_2i)
    internal = res_2i["_internal"]
    fixed = prod.apply_bundle_to_orbits(tbl_2i, internal["orb_reps"], internal["pair_to_orb"], "LRLR", True)
    if (len(fixed) * tbl_2i["n"] == 480) and (len(fixed) * tbl_2i["inn_order"] == 240):
        failures.append("FAULT3_DETECTED: omitting |Z(2I)| = 2 factor undercounts 2I-fiber Epi from 480 to 240")

    for msg in failures:
        print(msg)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
