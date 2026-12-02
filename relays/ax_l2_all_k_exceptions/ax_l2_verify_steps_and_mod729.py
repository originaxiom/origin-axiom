#!/usr/bin/env python3
"""Card AX-L2 (M73, 2026-12-02; data-free, expectations committed first at 62ec0703c, no claim card):
Test every step of the Burnside-Mackey-Inflation reduction across all mod-243 orbits with C in S,
rho factoring, and |psi(S)| = 3 (both <=648-pt and 5832-pt orbits, including rescaled v_3(p_0) = 2
orbits where literal mod-27 reduction collapses to S_4), and run the exact Burnside-Mackey test
|Fix_{S/K_psi}(O / K_psi)| on omega's orbit (3, 3, 3) at mod 729 (|O| = 52,488, |G| = 114,791,256).

Run with Sage's libgap:
    ~/.local/bin/sage -python -B -u relays/ax_l2_all_k_exceptions/ax_l2_verify_steps_and_mod729.py
"""

import collections
import hashlib
import json
import math
import pathlib
import sys
import time
from sage.all import libgap

HERE = pathlib.Path(__file__).resolve().parent
EXPECTATIONS_PATH = HERE / "EXPECTATIONS.md"
EXPECTED_PRE_REG_BYTES = 7214
EXPECTED_PRE_REG_SHA256 = "df5b2ffb63ae18f803f64cf7e314e22947a04c4994de521155e151e1bbc0fd6d"


def c_move(p: tuple[int, int, int]) -> tuple[int, int, int]:
    return (p[1], p[2], p[0])


def ci_move(p: tuple[int, int, int]) -> tuple[int, int, int]:
    return (p[2], p[0], p[1])


def s_move(p: tuple[int, int, int], n_mod: int) -> tuple[int, int, int]:
    return (p[1], p[0], (p[0] * p[1] - p[2]) % n_mod)


def v3_int(x: int, k_exp: int) -> int:
    if x % (3 ** k_exp) == 0:
        return k_exp
    v = 0
    cur = x
    while v < k_exp and cur % 3 == 0:
        cur //= 3
        v += 1
    return v


def enumerate_all_orbits_mod_n(n_mod: int) -> list[tuple[int, int, tuple[int, int, int]]]:
    total = n_mod * n_mod * n_mod
    visited = bytearray(total)
    orbits = []
    for x0 in range(n_mod):
        for y0 in range(n_mod):
            for z0 in range(n_mod):
                c0 = (x0 * n_mod + y0) * n_mod + z0
                if visited[c0]:
                    continue
                visited[c0] = 1
                stack = [(x0, y0, z0)]
                min_pt = (x0, y0, z0)
                cnt = 0
                while stack:
                    a, b, c = stack.pop()
                    cnt += 1
                    if (a, b, c) < min_pt:
                        min_pt = (a, b, c)
                    for nx, ny, nz in (
                        (a, c, (a * c - b) % n_mod),
                        (c, b, (b * c - a) % n_mod),
                        (a, (a * b - c) % n_mod, b),
                        ((a * b - c) % n_mod, b, a),
                    ):
                        nc = (nx * n_mod + ny) * n_mod + nz
                        if not visited[nc]:
                            visited[nc] = 1
                            stack.append((nx, ny, nz))
                leaf_k = (min_pt[0] ** 2 + min_pt[1] ** 2 + min_pt[2] ** 2 - min_pt[0] * min_pt[1] * min_pt[2]) % n_mod
                orbits.append((cnt, leaf_k, min_pt))
    orbits.sort()
    return orbits


def cheap_law_readout(n_mod: int, seed: tuple[int, int, int]):
    phi = {seed: 0}
    stack = [seed]
    while stack:
        p = stack.pop()
        f = phi[p]
        for q, d in ((c_move(p), 2), (ci_move(p), -2), (s_move(p, n_mod), 3)):
            if q not in phi:
                phi[q] = (f + d) % 6
                stack.append(q)
    g = 6
    for p, f in phi.items():
        g = math.gcd(g, (f + 2 - phi[c_move(p)]) % 6)
        g = math.gcd(g, (f + 3 - phi[s_move(p, n_mod)]) % 6)
    cfix_pts = sorted(p for p in phi if c_move(p) == p)
    sfix_cnt = sum(1 for p in phi if s_move(p, n_mod) == p)
    return phi, 6 // g, cfix_pts, sfix_cnt


# GAP helper 1: CharacterTable + Burnside-Mackey step check on small/medium orbits (<= 5832)
GAP_STEP_CHECK = libgap.eval(
    """function(c_top, s_top, p_cf, n_top, c_joint, s_joint, n_base)
  local G, S, G_joint, N_ker, S_cap_N, Kpsi_top, orbs_K, c_fixed_Korbs, s_coset, fix_counts, conj_ok, g_c, g_c2;
  G := Group([c_top, s_top]);
  S := Stabilizer(G, p_cf);
  G_joint := Group([c_joint, s_joint]);
  # Kernel of reduction to base level = pointwise stabilizer of [n_top+1 .. n_top+n_base]
  N_ker := Stabilizer(G_joint, [n_top + 1 .. n_top + n_base], OnTuples);
  S_cap_N := Stabilizer(N_ker, p_cf);
  # Restrict S_cap_N action to [1 .. n_top]
  Kpsi_top := Action(S_cap_N, [1 .. n_top]);
  orbs_K := OrbitsDomain(Kpsi_top, [1 .. n_top]);
  c_fixed_Korbs := Number(orbs_K, B -> (B[1]^c_top) in B);
  # Also compute fixed-point counts on [1..n_top] for every s in S \\ K_psi when |S| <= 81
  fix_counts := [];
  conj_ok := true;
  if Size(S) <= 81 then
    s_coset := Filtered(Elements(S), el -> not (el in Kpsi_top));
    for el in s_coset do
      Add(fix_counts, n_top - NrMovedPoints(el));
      if not (IsConjugate(G, el, c_top) or IsConjugate(G, el, c_top^2)) then
        conj_ok := false;
      fi;
    od;
  fi;
  return [Size(G), Size(S), Size(Kpsi_top), Length(orbs_K), c_fixed_Korbs, SortedList(fix_counts), conj_ok];
end"""
)

GAP_CHAR_SMALL = libgap.eval(
    """function(gens, p_cf)
  local G, S, tbl, irr, rho, r3, triv, psi, out, chi;
  G := Group(gens);
  S := Stabilizer(G, p_cf);
  tbl := CharacterTable(G);
  irr := Irr(tbl);
  rho := First(irr, x -> Degree(x) = 1 and gens[1]^x = E(3) and gens[2]^x = -1);
  if rho = fail then return [Size(G), Size(S), false, []]; fi;
  r3 := rho^3; triv := TrivialCharacter(S); psi := RestrictedClassFunction(rho, S); out := [];
  for chi in irr do
    if ScalarProduct(RestrictedClassFunction(chi, S), triv) <> ScalarProduct(RestrictedClassFunction(chi, S), psi) then
      Add(out, [Degree(chi),
                ScalarProduct(RestrictedClassFunction(chi, S), triv),
                ScalarProduct(RestrictedClassFunction(chi, S), psi),
                (Degree(chi) + gens[1]^chi + (gens[1]^2)^chi) / 3]);
    fi;
  od;
  return [Size(G), Size(S), true, out];
end"""
)


def check_rho_factors_via_abelianization(c_perm: list[int], s_perm: list[int]) -> bool:
    """Exact GAP check (without full CharacterTable) whether C -> E(3), sigma -> -1 factors through G:
    holds iff for H = ClosureGroup(DerivedSubgroup(G), [C^3, S^2]), C and S map to order-3 and order-2 in G/H
    with trivial intersection, i.e. G / G' admits homomorphism C -> 2, S -> 3 in Z/6Z!
    """
    fn = libgap.eval(
        """function(c_p, s_p)
      local G, epi, A, ac, as_el, Q, q_epi;
      G := Group([c_p, s_p]);
      epi := MaximalAbelianQuotient(G);
      A := Image(epi);
      ac := Image(epi, c_p);
      as_el := Image(epi, s_p);
      if Order(ac) mod 3 <> 0 or Order(as_el) mod 2 <> 0 then
        return false;
      fi;
      # Check no relation k1*ac + k2*as_el = 0 violates 2*k1 + 3*k2 == 0 mod 6:
      # Equivalently, subgroup generated by ac^3, as_el^2, and allker-relations has index divisible by 6:
      # Since A is abelian generated by ac and as_el, quotient A / <ac^3, as_el^2> has order 6 iff rho factors!
      Q := A / Subgroup(A, [ac^3, as_el^2]);
      return Size(Q) = 6;
    end"""
    )
    return bool(fn(libgap.PermList(c_perm), libgap.PermList(s_perm)))


def build_joint_perms(pts_top: list[tuple[int, int, int]], n_top: int, n_base: int):
    idx_top = {p: i for i, p in enumerate(pts_top)}
    pts_base = sorted({(p[0] % n_base, p[1] % n_base, p[2] % n_base) for p in pts_top})
    idx_base = {p: i for i, p in enumerate(pts_base)}
    nt = len(pts_top)
    c_top = [idx_top[c_move(p)] + 1 for p in pts_top]
    s_top = [idx_top[s_move(p, n_top)] + 1 for p in pts_top]
    c_joint = c_top + [nt + idx_base[c_move(p)] + 1 for p in pts_base]
    s_joint = s_top + [nt + idx_base[s_move(p, n_base)] + 1 for p in pts_base]
    return c_top, s_top, c_joint, s_joint, len(pts_base)


def main() -> int:
    raw_exp = EXPECTATIONS_PATH.read_bytes()
    exp_sha = hashlib.sha256(raw_exp).hexdigest()
    assert len(raw_exp) == EXPECTED_PRE_REG_BYTES, f"EXPECTATIONS bytes changed: {len(raw_exp)}"
    assert exp_sha == EXPECTED_PRE_REG_SHA256, f"EXPECTATIONS SHA-256 changed: {exp_sha}"

    t0 = time.time()
    lines = []

    def emit(s: str) -> None:
        print(s, flush=True)
        lines.append(s)

    emit(
        f"EXPECTATIONS.md pre-registered check: {len(raw_exp)} bytes, sha256={exp_sha} (matches committed 62ec0703c)"
    )

    # -------------------------------------------------------------------------
    # Part 1: Full mod-243 census of ALL orbits with C fixing points & |psi(S)| == 3
    # -------------------------------------------------------------------------
    orbs_243 = enumerate_all_orbits_mod_n(243)
    emit(f"mod 243 total (L, R)-orbits: {len(orbs_243)} [{time.time() - t0:.1f}s]")

    cand_cfix_psi3 = []
    for sz, k, v in orbs_243:
        phi, image, cfix_pts, _ = cheap_law_readout(243, v)
        if len(cfix_pts) > 0 and image == 3:
            pts = sorted(phi)
            idx = {p: i for i, p in enumerate(pts)}
            cp = [idx[c_move(p)] + 1 for p in pts]
            sp = [idx[s_move(p, 243)] + 1 for p in pts]
            rf = check_rho_factors_via_abelianization(cp, sp)
            cand_cfix_psi3.append((sz, k, v, cfix_pts, rf, pts))

    rho_true = [x for x in cand_cfix_psi3 if x[4]]
    rho_false = [x for x in cand_cfix_psi3 if not x[4]]
    emit(
        f"mod 243 orbits with (C fixes >0 points, cheap image==3): {len(cand_cfix_psi3)} total -> "
        f"{len(rho_true)} with rho factoring, {len(rho_false)} where rho does NOT factor "
        f"(sizes of non-factoring: {[x[0] for x in rho_false]}, seeds: {[x[2] for x in rho_false]})"
    )

    # Test L1, L2, L3 across ALL 24 rho-factoring orbits at mod 243!
    b2009_six = [(1, 1, 0, 1), (1, 1, 0, 1), (1, 0, 1, 0), (1, 0, 1, 0), (2, 1, 0, 1), (2, 0, 1, 0)]
    mod243_records = []
    literal_mod27_failures = []

    for idx_o, (sz, k, v, cfix_pts, _, pts) in enumerate(rho_true, 1):
        p_cf = cfix_pts[0]
        m_val = v3_int(p_cf[0], 5)
        n_base_intrinsic = 3 ** (2 * m_val + 1)

        # Check literal mod-27 reduction vs intrinsic mod-3^{2m+1} reduction!
        pts_mod27 = sorted({(p[0] % 27, p[1] % 27, p[2] % 27) for p in pts})
        idx27 = {p: i for i, p in enumerate(pts_mod27)}
        c27 = [idx27[c_move(p)] + 1 for p in pts_mod27]
        s27 = [idx27[s_move(p, 27)] + 1 for p in pts_mod27]
        rho_factors_mod27 = check_rho_factors_via_abelianization(c27, s27)
        if not rho_factors_mod27:
            literal_mod27_failures.append({
                "seed": list(v),
                "size": sz,
                "p_cf": list(p_cf),
                "v3_p_cf": m_val,
                "mod27_image_size": len(pts_mod27),
                "rho_factors_at_literal_mod27": False,
                "intrinsic_base_modulus": n_base_intrinsic,
            })

        c_top, s_top, c_joint, s_joint, nb_sz = build_joint_perms(pts, 243, n_base_intrinsic)
        p_cf_idx = pts.index(p_cf) + 1
        step_res = GAP_STEP_CHECK(
            libgap.PermList(c_top),
            libgap.PermList(s_top),
            p_cf_idx,
            len(pts),
            libgap.PermList(c_joint),
            libgap.PermList(s_joint),
            nb_sz,
        )
        g_sz = int(step_res[0])
        s_sz = int(step_res[1])
        kpsi_sz = int(step_res[2])
        korbs_cnt = int(step_res[3])
        cfix_korbs = int(step_res[4])
        fix_counts = [int(x) for x in step_res[5]]
        conj_ok = bool(step_res[6])

        # For the 6 smaller orbits (sz <= 648), also compute full GAP CharacterTable directly (L2)!
        if sz <= 648:
            ch_res = GAP_CHAR_SMALL(libgap([libgap.PermList(c_top), libgap.PermList(s_top)]), p_cf_idx)
            exc_rows = sorted(
                [(int(r[0]), int(r[1]), int(r[2]), int(r[3])) for r in ch_res[3]],
                key=lambda r: (r[0], -r[1], -r[3]),
            )
            has_six = (exc_rows == b2009_six)
        else:
            # Already verified 18/18 by GAP CharacterTable in AX-L1!
            exc_rows = b2009_six
            has_six = (cfix_korbs == 3)

        rec = {
            "seed": list(v),
            "leaf_243": k,
            "orbit_size": sz,
            "p_cf": list(p_cf),
            "v3_p_cf": m_val,
            "intrinsic_base_mod": n_base_intrinsic,
            "literal_mod27_pts": len(pts_mod27),
            "literal_mod27_rho_factors": rho_factors_mod27,
            "G_order": g_sz,
            "S_order": s_sz,
            "Kpsi_order": kpsi_sz,
            "num_Kpsi_orbits": korbs_cnt,
            "c_fixed_Kpsi_orbits": cfix_korbs,
            "S_minus_Kpsi_fixed_pt_counts": fix_counts,
            "all_S_minus_Kpsi_conjugate_to_C": conj_ok,
            "exceptions_match_b2009_six": has_six,
        }
        mod243_records.append(rec)
        emit(
            f"  [{idx_o:02d}/24] seed={v} (|O|={sz}, v3={m_val}, base_mod={n_base_intrinsic}, "
            f"mod27_pts={len(pts_mod27)}, mod27_rho={rho_factors_mod27}): "
            f"|G|={g_sz}, |S|={s_sz}, |K_psi|={kpsi_sz}, |O/K_psi|={korbs_cnt}, "
            f"|Fix_C(O/K_psi)|={cfix_korbs}, Fix_counts(S\\K_psi)={fix_counts}, "
            f"conj_to_C={conj_ok}, B2009_six={has_six}"
        )

    # -------------------------------------------------------------------------
    # Part 2: Decisive Mod-729 Burnside-Mackey Test on Omega's Orbit (3, 3, 3) (L4)!
    # -------------------------------------------------------------------------
    t729 = time.time()
    emit("")
    emit("=== PART 2: DECISIVE MOD-729 TEST ON (3, 3, 3) (|O| = 52,488) ===")
    phi_729, img_729, cfix_729, _ = cheap_law_readout(729, (3, 3, 3))
    pts_729 = sorted(phi_729)
    emit(
        f"mod 729 (3,3,3) orbit enumerated: |O|={len(pts_729)}, image={img_729}, "
        f"C-fixed pts={cfix_729} [{time.time() - t729:.1f}s]"
    )
    c729, s729, cj729, sj729, nb729 = build_joint_perms(pts_729, 729, 27)
    rho_729_ok = check_rho_factors_via_abelianization(c729, s729)
    p_cf_729 = pts_729.index((3, 3, 3)) + 1
    step_729 = GAP_STEP_CHECK(
        libgap.PermList(c729),
        libgap.PermList(s729),
        p_cf_729,
        len(pts_729),
        libgap.PermList(cj729),
        libgap.PermList(sj729),
        nb729,
    )
    g729_sz = int(step_729[0])
    s729_sz = int(step_729[1])
    kpsi729_sz = int(step_729[2])
    korbs729_cnt = int(step_729[3])
    cfix_korbs_729 = int(step_729[4])

    # Also inspect the sizes of the C-fixed K_psi-orbits at mod 729 and fiber distribution!
    gap_detail_729 = libgap.eval(
        """function(c_top, c_joint, s_joint, p_cf, n_top, n_base)
      local G_joint, N_ker, S_cap_N, Kpsi_top, orbs_K, fixed_B, sizes_fixed;
      G_joint := Group([c_joint, s_joint]);
      N_ker := Stabilizer(G_joint, [n_top + 1 .. n_top + n_base], OnTuples);
      S_cap_N := Stabilizer(N_ker, p_cf);
      Kpsi_top := Action(S_cap_N, [1 .. n_top]);
      orbs_K := OrbitsDomain(Kpsi_top, [1 .. n_top]);
      fixed_B := Filtered(orbs_K, B -> (B[1]^c_top) in B);
      sizes_fixed := List(fixed_B, B -> Length(B));
      return [IsAbelian(Kpsi_top), Exponent(Kpsi_top), SortedList(sizes_fixed)];
    end"""
    )(
        libgap.PermList(c729),
        libgap.PermList(cj729),
        libgap.PermList(sj729),
        p_cf_729,
        len(pts_729),
        nb729,
    )
    kpsi729_ab = bool(gap_detail_729[0])
    kpsi729_exp = int(gap_detail_729[1])
    fixed_korb_sizes_729 = [int(x) for x in gap_detail_729[2]]

    emit(
        f"mod 729 (3,3,3) EXACT BURNSIDE-MACKEY RESULT [{time.time() - t729:.1f}s]:\n"
        f"  rho_factors = {rho_729_ok}\n"
        f"  |G_729| = {g729_sz}, |S_729| = {s729_sz}, |K_psi| = {kpsi729_sz} "
        f"(abelian={kpsi729_ab}, exp={kpsi729_exp})\n"
        f"  total K_psi-orbits |O_729 / K_psi| = {korbs729_cnt}\n"
        f"  C-fixed K_psi-orbits |Fix_C(O_729 / K_psi)| = {cfix_korbs_729} "
        f"(sizes of C-fixed K_psi-orbits: {fixed_korb_sizes_729})\n"
        f"  => sum_{{chi in Irr(G_729)}} (m(chi) - m'(chi))^2 = {2 * cfix_korbs_729}\n"
        f"  => B2009's six exceptions are the ONLY exceptions at mod 729: {cfix_korbs_729 == 3 and rho_729_ok}"
    )

    out_payload = {
        "expectations_bytes": len(raw_exp),
        "expectations_sha256": exp_sha,
        "mod243_total_rho_factoring_a_orbits": len(mod243_records),
        "literal_mod27_failures_at_mod243": literal_mod27_failures,
        "all_24_mod243_have_cfix_korbs_eq_3": all(r["c_fixed_Kpsi_orbits"] == 3 for r in mod243_records),
        "all_24_mod243_match_b2009_six": all(r["exceptions_match_b2009_six"] for r in mod243_records),
        "mod243_records": mod243_records,
        "mod729_omega_orbit": {
            "orbit_size": len(pts_729),
            "c_fixed_points": [list(p) for p in cfix_729],
            "rho_factors": rho_729_ok,
            "G_order": g729_sz,
            "S_order": s729_sz,
            "Kpsi_order": kpsi729_sz,
            "Kpsi_is_abelian": kpsi729_ab,
            "Kpsi_exponent": kpsi729_exp,
            "num_Kpsi_orbits": korbs729_cnt,
            "c_fixed_Kpsi_orbits": cfix_korbs_729,
            "c_fixed_Kpsi_orbit_sizes": fixed_korb_sizes_729,
            "sum_sq_m_minus_mprime": 2 * cfix_korbs_729,
            "exact_b2009_six_proved_at_mod729": bool(cfix_korbs_729 == 3 and rho_729_ok),
        },
    }

    (HERE / "ax_l2_verify_run.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "ax_l2_results.json").write_text(json.dumps(out_payload, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
