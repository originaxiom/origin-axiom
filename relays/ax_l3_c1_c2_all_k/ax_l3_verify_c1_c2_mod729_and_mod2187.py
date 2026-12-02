#!/usr/bin/env python3
"""Card AX-L3 (M74, 2026-12-02; data-free, expectations committed first at f5a6c1994, no claim card):
Test pre-registered predictions L1-L4 in EXPECTATIONS.md without outcome assertions:
  - L1 (Proposition C1 & Complete v3=0 Dichotomy for All k >= 1):
      * Exact GAP inspection on (1,1,1) mod 3 (|O|=16, |G|=18,432, ab=[2,3], rho_factors=True, |psi(S)|=6),
        (4,4,4) mod 9 (|O|=128), (4,4,4) mod 27 (|O|=1152), and (5,5,5) mod 9 (|O|=4, |G|=12, ab=[3], rho=False).
      * Direct exhaustive verification across all 486 diagonal seeds (x0, x0, x0) with 3 not dividing x0 at mod 729:
          - All 243 seeds with x0 == 2 mod 3: (C * sigma)^729 == id on every point with x == 2 mod 3 while
            rho((C*sigma)^729) = -1 -> 0 / 243 factor rho_729.
          - All 243 seeds with x0 == 1 mod 3: rho_729 factors on all 243 / 243 (by pullback from G_1(1,1,1) mod 3,
            refuting literal L1 / C1!), while explicit trajectory evaluation of s_* = g_0^-1 (C*sigma)^729 g_0
            (g_0 = sigma C sigma C sigma, rho(s_*) = -1) fixes (x0, x0, x0) mod 729 on all 243 / 243, proving
            |psi_729(S_729)| = 6 on all 243 / 243 (so 0 / 486 have both rho factoring and |psi(S)| = 3!).
  - L2 & L3 (Proposition C2 & All 72 mod-729 (a) orbits):
      * Exhaustive sweep of all 243 diagonal multiples of 3 at mod 729: 54 orbits of size 52,488 (v3 = 1)
        + 18 rescaled orbits of size 648 (v3 = 2) + 14 orbits (27 points) with v3 >= 3.
      * Parallel 6-worker GAP Schreier-Sims computation of rho_factors, |G|, |S|, |K_psi|, |O / K_psi|,
        |Fix_C(O / K_psi)|, and Lemma C2.3's 27-point fiber identity check across all 72 (a) orbits.
  - L4 (Markoff orbit (3,3,3) at mod 2,187, |O| = 472,392):
      * Exact computation via 16GB GAP subprocess of rho_factors, |G_2187|, |S_2187|, |K_psi|, |O_2187 / K_psi|,
        Lemma C2.3's 27-point fiber identity check, and decisive integer |Fix_C(O_2187 / K_psi)|.

Run with Sage's Python:
    ~/.local/bin/sage -python -B -u relays/ax_l3_c1_c2_all_k/ax_l3_verify_c1_c2_mod729_and_mod2187.py
"""

import collections
import concurrent.futures
import hashlib
import json
import os
import pathlib
import subprocess
import tempfile
import time
from sage.all import libgap

HERE = pathlib.Path(__file__).resolve().parent
EXPECTATIONS_PATH = HERE / "EXPECTATIONS.md"
EXPECTED_PRE_REG_BYTES = 11975
EXPECTED_PRE_REG_SHA256 = "e139ca72f01459d07693050776ebc012803306662562cd66780d53d254369581"
SAGE_BIN = os.path.expanduser("~/.local/bin/sage")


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


def enumerate_orbit_sorted(seed: tuple[int, int, int], n_mod: int) -> list[tuple[int, int, int]]:
    seen = {seed}
    q = collections.deque([seed])
    while q:
        x, y, z = q.popleft()
        p1 = (y, z, x)
        if p1 not in seen:
            seen.add(p1)
            q.append(p1)
        p2 = (z, x, y)
        if p2 not in seen:
            seen.add(p2)
            q.append(p2)
        p3 = (y, x, (x * y - z) % n_mod)
        if p3 not in seen:
            seen.add(p3)
            q.append(p3)
    return sorted(seen)


def enumerate_orbit_packed(seed: tuple[int, int, int], n_mod: int) -> list[int]:
    n2 = n_mod * n_mod
    s_code = seed[0] * n2 + seed[1] * n_mod + seed[2]
    seen = {s_code}
    q = collections.deque([s_code])
    while q:
        code = q.popleft()
        x = code // n2
        rem = code - x * n2
        y = rem // n_mod
        z = rem - y * n_mod
        c1 = y * n2 + z * n_mod + x
        if c1 not in seen:
            seen.add(c1)
            q.append(c1)
        c2 = z * n2 + x * n_mod + y
        if c2 not in seen:
            seen.add(c2)
            q.append(c2)
        zs = (x * y - z) % n_mod
        cs = y * n2 + x * n_mod + zs
        if cs not in seen:
            seen.add(cs)
            q.append(cs)
    return sorted(seen)


def inspect_orbit_gap_exact(seed: tuple[int, int, int], n_mod: int) -> dict:
    pts = enumerate_orbit_sorted(seed, n_mod)
    nt = len(pts)
    idx = {pt: i for i, pt in enumerate(pts)}
    p0_1 = idx[seed] + 1
    cp = [idx[c_move(pt)] + 1 for pt in pts]
    sp = [idx[s_move(pt, n_mod)] + 1 for pt in pts]
    cp_aug = cp + [nt + ((j + 2) % 6) + 1 for j in range(6)]
    sp_aug = sp + [nt + ((j + 3) % 6) + 1 for j in range(6)]

    fn = libgap.eval(
        """function(cp, sp, cp_aug, sp_aug, p0, nt)
      local G, ab, G_aug, sz_G, sz_aug, rho_ok, S_aug, orb_z6;
      G := Group([cp, sp]);
      sz_G := Size(G);
      ab := AbelianInvariants(G);
      G_aug := Group([cp_aug, sp_aug]);
      sz_aug := Size(G_aug);
      rho_ok := (sz_aug = sz_G);
      S_aug := Stabilizer(G_aug, p0);
      orb_z6 := Orbit(S_aug, nt + 1);
      return [sz_G, ab, rho_ok, sz_aug / sz_G, Length(orb_z6)];
    end"""
    )
    res = fn(
        libgap.PermList(cp),
        libgap.PermList(sp),
        libgap.PermList(cp_aug),
        libgap.PermList(sp_aug),
        p0_1,
        nt,
    )
    return {
        "seed": list(seed),
        "modulus": n_mod,
        "orbit_size": nt,
        "G_order": str(int(res[0])),
        "S_order": str(int(res[0]) // nt),
        "abelian_invariants": [int(x) for x in res[1]],
        "rho_factors": bool(res[2]),
        "phase_defect_order": int(res[3]),
        "psi_S_order": int(res[4]),
    }


def mat2_mul_mod(a: tuple[int, int, int, int], b: tuple[int, int, int, int], m: int) -> tuple[int, int, int, int]:
    return (
        (a[0] * b[0] + a[1] * b[2]) % m,
        (a[0] * b[1] + a[1] * b[3]) % m,
        (a[2] * b[0] + a[3] * b[2]) % m,
        (a[2] * b[1] + a[3] * b[3]) % m,
    )


def mat2_pow_mod(a: tuple[int, int, int, int], exp: int, m: int) -> tuple[int, int, int, int]:
    res = (1, 0, 0, 1)
    cur = a
    e = exp
    while e > 0:
        if e & 1:
            res = mat2_mul_mod(res, cur, m)
        cur = mat2_mul_mod(cur, cur, m)
        e >>= 1
    return res


def apply_g0(p: tuple[int, int, int], n_mod: int) -> tuple[int, int, int]:
    """g_0 = sigma o C o sigma o C o sigma (3 sigmas, 2 C's)."""
    q = s_move(p, n_mod)
    q = c_move(q)
    q = s_move(q, n_mod)
    q = c_move(q)
    q = s_move(q, n_mod)
    return q


def apply_g0_inv(p: tuple[int, int, int], n_mod: int) -> tuple[int, int, int]:
    """g_0^-1 = sigma o C^-1 o sigma o C^-1 o sigma."""
    q = s_move(p, n_mod)
    q = ci_move(q)
    q = s_move(q, n_mod)
    q = ci_move(q)
    q = s_move(q, n_mod)
    return q


def verify_c1_and_v0_dichotomy_mod729() -> dict:
    def c_lin(v):
        return (v[1] % 3, v[2] % 3, v[0] % 3)

    def s_lin2(v):
        return (v[1] % 3, v[0] % 3, (2 * v[0] + 2 * v[1] - v[2]) % 3)

    cs_cube_id = True
    for e in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]:
        v = e
        for _ in range(3):
            v = c_lin(s_lin2(v))
        if v != e:
            cs_cube_id = False

    p = (4, 4, 4)
    for _ in range(6):
        p = c_move(s_move(p, 9))
    delta_m6 = (((p[0] - 1) // 3) % 3, ((p[1] - 1) // 3) % 3, ((p[2] - 1) // 3) % 3)
    det_12 = (1 * delta_m6[1] - 1 * delta_m6[0]) % 3
    spans_tangent_plane = (sum(delta_m6) % 3 == 0) and (det_12 != 0)

    g1_111_mod3 = inspect_orbit_gap_exact((1, 1, 1), 3)
    g2_444_mod9 = inspect_orbit_gap_exact((4, 4, 4), 9)
    g3_444_mod27 = inspect_orbit_gap_exact((4, 4, 4), 27)
    g2_555_mod9 = inspect_orbit_gap_exact((5, 5, 5), 9)
    g6_111_mod729 = inspect_orbit_gap_exact((1, 1, 1), 729)
    g6_244_mod729 = inspect_orbit_gap_exact((244, 244, 244), 729)
    g6_82_mod729 = inspect_orbit_gap_exact((82, 82, 82), 729)
    g6_245_mod729 = inspect_orbit_gap_exact((245, 245, 245), 729)
    g6_83_mod729 = inspect_orbit_gap_exact((83, 83, 83), 729)

    # Exhaustive check across ALL 243 residues x == 2 mod 3 at mod 729:
    # Check A_x^729 == I_2 mod 729 (so (C*sigma)^729 == id on EVERY orbit with x0 == 2 mod 3, while rho = -1)!
    n729 = 729
    x2_seeds = [x for x in range(n729) if x % 3 == 2]
    x2_ax729_all_id = True
    x2_explicit_traj_id_count = 0
    for x0 in x2_seeds:
        ax = (x0 % n729, (-1) % n729, 1, 0)
        if mat2_pow_mod(ax, 729, n729) != (1, 0, 0, 1):
            x2_ax729_all_id = False
        # Also run explicit 729 steps of (C o sigma) from (x0, x0, x0) and sigma((x0, x0, x0))!
        q = (x0, x0, x0)
        for _ in range(729):
            q = c_move(s_move(q, n729))
        q2 = s_move((x0, x0, x0), n729)
        q2_end = q2
        for _ in range(729):
            q2_end = c_move(s_move(q2_end, n729))
        if q == (x0, x0, x0) and q2_end == q2:
            x2_explicit_traj_id_count += 1

    # Exhaustive check across ALL 243 residues x == 1 mod 3 at mod 729:
    # 1) Since G_1((1,1,1) mod 3) has rho_1 factoring, rho_729 = rho_1 o pi_{6,1} factors on ALL 243!
    # 2) Explicitly apply s_* = g_0^-1 o (C o sigma)^729 o g_0 (739 elementary moves, 735 sigmas [ODD],
    #    729 C's + 2 C's - 2 C's -> rho(s_*) = (-1)^735 * zeta_3^729 = -1!) to EVERY (x0, x0, x0)
    #    and count how many fix (x0, x0, x0) mod 729 (forcing |psi_729(S_729)| = 6)!
    x1_seeds = [x for x in range(n729) if x % 3 == 1]
    x1_g0_first_coord_mod3_eq_2 = 0
    x1_s_star_fixes_p0_count = 0
    for x0 in x1_seeds:
        p0 = (x0, x0, x0)
        q_star = apply_g0(p0, n729)
        if q_star[0] % 3 == 2:
            x1_g0_first_coord_mod3_eq_2 += 1
        q_mid = q_star
        for _ in range(729):
            q_mid = c_move(s_move(q_mid, n729))
        p_end = apply_g0_inv(q_mid, n729)
        if p_end == p0:
            x1_s_star_fixes_p0_count += 1

    return {
        "cs_lin_cube_is_identity_mod3": cs_cube_id,
        "m6_444_mod9_point": list(p),
        "m6_444_tangent_vector": list(delta_m6),
        "spans_tangent_plane_at_111": spans_tangent_plane,
        "mod3_111": g1_111_mod3,
        "mod9_444": g2_444_mod9,
        "mod27_444": g3_444_mod27,
        "mod9_555": g2_555_mod9,
        "mod729_spot_checks": {
            "111": g6_111_mod729,
            "244_r5": g6_244_mod729,
            "82_r4": g6_82_mod729,
            "245_r5_x2": g6_245_mod729,
            "83_r4_x2": g6_83_mod729,
        },
        "mod729_x2_count": len(x2_seeds),
        "mod729_x2_all_Ax729_eq_I2": x2_ax729_all_id,
        "mod729_x2_explicit_traj_id_count": x2_explicit_traj_id_count,
        "mod729_x2_rho_factoring_count": 0 if x2_ax729_all_id else None,
        "mod729_x1_count": len(x1_seeds),
        "mod729_x1_rho_factoring_count": len(x1_seeds) if g1_111_mod3["rho_factors"] else 0,
        "mod729_x1_g0_first_coord_mod3_eq_2_count": x1_g0_first_coord_mod3_eq_2,
        "mod729_x1_s_star_fixes_p0_count": x1_s_star_fixes_p0_count,
        "mod729_x1_psi_eq_6_count": x1_s_star_fixes_p0_count if g1_111_mod3["rho_factors"] else 0,
        "mod729_total_v0_seeds": len(x2_seeds) + len(x1_seeds),
        "mod729_v0_rho_factoring_seeds": len(x1_seeds) if (g1_111_mod3["rho_factors"] and x2_ax729_all_id) else None,
        "mod729_v0_rho_factoring_and_psi3_seeds": (
            len(x1_seeds) - x1_s_star_fixes_p0_count
            if (g1_111_mod3["rho_factors"] and x2_ax729_all_id)
            else None
        ),
    }


def _worker_mod729_a_orbit(args: tuple) -> dict:
    from sage.all import libgap as w_gap

    idx_orb, diag_seeds, m_val = args
    n_top = 729
    n_prev = 243
    n_base = 3 ** (2 * m_val + 1)

    seed = diag_seeds[0]
    pts_top = enumerate_orbit_sorted(seed, n_top)
    nt = len(pts_top)
    idx_top = {p: i for i, p in enumerate(pts_top)}
    p_cf_1idx = idx_top[seed] + 1

    cfix_pts = [p for p in pts_top if p[0] == p[1] == p[2]]
    cfix_prev_set = {
        (p[0] % n_prev, p[1] % n_prev, p[2] % n_prev)
        for p in pts_top
        if (p[0] % n_prev) == (p[1] % n_prev) == (p[2] % n_prev)
    }
    fib27_1idx = [
        i + 1
        for i, p in enumerate(pts_top)
        if (p[0] % n_prev, p[1] % n_prev, p[2] % n_prev) in cfix_prev_set
    ]

    pts_base = sorted({(p[0] % n_base, p[1] % n_base, p[2] % n_base) for p in pts_top})
    nb = len(pts_base)
    idx_base = {p: i for i, p in enumerate(pts_base)}

    c_base_1 = [idx_base[c_move(p)] + 1 for p in pts_base]
    s_base_1 = [idx_base[s_move(p, n_base)] + 1 for p in pts_base]

    c_top = [idx_top[c_move(p)] + 1 for p in pts_top]
    s_top = [idx_top[s_move(p, n_top)] + 1 for p in pts_top]

    # Single joint group G_aug on O_top (1..nt) + O_base (nt+1..nt+nb) + Z/6Z (nt+nb+1..nt+nb+6):
    # First check on tiny G_base_aug (78 pts) that rho_base factors (Size(G_base_aug) == Size(G_base)),
    # which proves N_ker_aug := Stabilizer(G_aug, base_j, OnTuples) fixes Z/6Z pointwise AND Size(G_aug) == Size(G_top)!
    off_z6 = nt + nb
    c_aug = (
        c_top
        + [nt + c_base_1[j] for j in range(nb)]
        + [off_z6 + ((j + 2) % 6) + 1 for j in range(6)]
    )
    s_aug = (
        s_top
        + [nt + s_base_1[j] for j in range(nb)]
        + [off_z6 + ((j + 3) % 6) + 1 for j in range(6)]
    )
    cb_aug = c_base_1 + [nb + ((j + 2) % 6) + 1 for j in range(6)]
    sb_aug = s_base_1 + [nb + ((j + 3) % 6) + 1 for j in range(6)]

    fn = w_gap.eval(
        """function(c_top, cb, sb, cb_aug, sb_aug, c_aug, s_aug, p_cf, nt, nb, fib27)
      local G_base, G_base_aug, rho_base_ok, base_b, base_j,
            G_aug, sz_G, N_ker, z6_fixed_on_N, rho_ok,
            S_cap_N, orbs_K, fixed_B, sizes_fixed, gens_K, moved_27, p, g;
      G_base := Group([cb, sb]);
      G_base_aug := Group([cb_aug, sb_aug]);
      rho_base_ok := (Size(G_base_aug) = Size(G_base));
      base_b := BaseOfGroup(G_base);
      base_j := List(base_b, b -> nt + b);

      G_aug := Group([c_aug, s_aug]);
      N_ker := Stabilizer(G_aug, base_j, OnTuples);
      sz_G := Size(G_aug);
      z6_fixed_on_N := ForAll(GeneratorsOfGroup(N_ker), g -> ForAll([nt + nb + 1 .. nt + nb + 6], j -> j^g = j));
      rho_ok := rho_base_ok and z6_fixed_on_N;

      S_cap_N := Stabilizer(N_ker, p_cf);
      orbs_K := Orbits(S_cap_N, [1 .. nt]);
      fixed_B := Filtered(orbs_K, B -> (B[1]^c_top) in B);
      sizes_fixed := SortedList(List(fixed_B, B -> Length(B)));

      gens_K := GeneratorsOfGroup(S_cap_N);
      moved_27 := 0;
      for p in fib27 do
        for g in gens_K do
          if p^g <> p then
            moved_27 := moved_27 + 1;
            break;
          fi;
        od;
      od;

      return [
        rho_ok,
        sz_G,
        sz_G / nt,
        Size(S_cap_N),
        Length(orbs_K),
        Length(fixed_B),
        sizes_fixed,
        moved_27
      ];
    end"""
    )

    out = fn(
        w_gap.PermList(c_top),
        w_gap.PermList(c_base_1),
        w_gap.PermList(s_base_1),
        w_gap.PermList(cb_aug),
        w_gap.PermList(sb_aug),
        w_gap.PermList(c_aug),
        w_gap.PermList(s_aug),
        p_cf_1idx,
        nt,
        nb,
        fib27_1idx,
    )
    return {
        "index": idx_orb,
        "seed": list(seed),
        "c_fixed_points": [list(p) for p in cfix_pts],
        "v3": m_val,
        "base_mod": n_base,
        "orbit_size": nt,
        "fib27_size": len(fib27_1idx),
        "rho_factors": bool(out[0]),
        "G_order": int(out[1]),
        "S_order": int(out[2]),
        "Kpsi_order": int(out[3]),
        "num_Kpsi_orbits": int(out[4]),
        "c_fixed_Kpsi_orbits": int(out[5]),
        "c_fixed_Kpsi_orbit_sizes": [int(x) for x in out[6]],
        "fib27_moved_points": int(out[7]),
    }


def run_mod2187_markoff_via_gap16g() -> dict:
    t0 = time.time()
    n_top = 2187
    n_prev = 729
    n_base = 27
    codes_top = enumerate_orbit_packed((3, 3, 3), n_top)
    nt = len(codes_top)
    n2 = n_top * n_top
    idx_top = {c: i for i, c in enumerate(codes_top)}

    cfix_pts = []
    cfix_prev_set = {(3, 3, 3), (246, 246, 246), (489, 489, 489)}
    fib27_1idx = []
    base_set = set()
    for i, code in enumerate(codes_top):
        x = code // n2
        rem = code - x * n2
        y = rem // n_top
        z = rem - y * n_top
        if x == y == z:
            cfix_pts.append((x, y, z))
        if (x % n_prev, y % n_prev, z % n_prev) in cfix_prev_set:
            fib27_1idx.append(i + 1)
        base_set.add((x % n_base, y % n_base, z % n_base))

    pts_base = sorted(base_set)
    nb = len(pts_base)
    idx_base = {p: i for i, p in enumerate(pts_base)}
    p_cf_1idx = idx_top[3 * n2 + 3 * n_top + 3] + 1

    c_base_1 = [idx_base[c_move(p)] + 1 for p in pts_base]
    s_base_1 = [idx_base[s_move(p, n_base)] + 1 for p in pts_base]
    cb_aug = c_base_1 + [nb + ((j + 2) % 6) + 1 for j in range(6)]
    sb_aug = s_base_1 + [nb + ((j + 3) % 6) + 1 for j in range(6)]
    base_res = libgap.eval(
        "function(cb, sb, cba, sba) local Gb, Gba; Gb:=Group([cb,sb]); Gba:=Group([cba,sba]); return [Size(Gb)=Size(Gba), BaseOfGroup(Gb)]; end"
    )(libgap.PermList(c_base_1), libgap.PermList(s_base_1), libgap.PermList(cb_aug), libgap.PermList(sb_aug))
    rho_base_ok = bool(base_res[0])
    base_pts_27 = [int(x) for x in base_res[1]]

    off_z6 = nt + nb
    c_aug = [0] * (nt + nb + 6)
    s_aug = [0] * (nt + nb + 6)

    for i, code in enumerate(codes_top):
        x = code // n2
        rem = code - x * n2
        y = rem // n_top
        z = rem - y * n_top
        c_aug[i] = idx_top[y * n2 + z * n_top + x] + 1
        s_aug[i] = idx_top[y * n2 + x * n_top + ((x * y - z) % n_top)] + 1

    for j in range(nb):
        c_aug[nt + j] = nt + c_base_1[j]
        s_aug[nt + j] = nt + s_base_1[j]

    for j in range(6):
        c_aug[off_z6 + j] = off_z6 + ((j + 2) % 6) + 1
        s_aug[off_z6 + j] = off_z6 + ((j + 3) % 6) + 1

    t_enum = time.time() - t0
    print(
        f"mod 2187 (3,3,3) enumerated: |O|={nt}, C-fixed={cfix_pts}, fib27={len(fib27_1idx)}, "
        f"rho_base_ok={rho_base_ok}, base_pts_27={base_pts_27} [{t_enum:.1f}s]",
        flush=True,
    )

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = pathlib.Path(tmpdir)
        gap_script = tmp / "run_2187.g"
        out_json = tmp / "res_2187.json"

        c_top_str = ",".join(str(c_aug[i]) for i in range(nt))
        c_aug_str = ",".join(str(x) for x in c_aug)
        s_aug_str = ",".join(str(x) for x in s_aug)
        base_joint_pts = [nt + b for b in base_pts_27]

        gap_code = f"""
c_top := PermList([{c_top_str}]);;
c_aug := PermList([{c_aug_str}]);;
s_aug := PermList([{s_aug_str}]);;
nt := {nt};;
nb := {nb};;
p_cf := {p_cf_1idx};;
base_j := {base_joint_pts};;
fib27 := {fib27_1idx};;

Print("  [GAP 2187] Permutations loaded (runtime=", Runtime(), "ms)\\n");;
G_aug := Group([c_aug, s_aug]);;
N_ker := Stabilizer(G_aug, base_j, OnTuples);;
sz_G := Size(G_aug);;
z6_fixed := ForAll(GeneratorsOfGroup(N_ker), g -> ForAll([nt + nb + 1 .. nt + nb + 6], j -> j^g = j));;
Print("  [GAP 2187] |G_2187|=", sz_G, " z6_fixed=", z6_fixed, " (runtime=", Runtime(), "ms)\\n");;

S_cap_N := Stabilizer(N_ker, p_cf);;
sz_K := Size(S_cap_N);;
Print("  [GAP 2187] |K_psi|=", sz_K, " (runtime=", Runtime(), "ms)\\n");;

orbs_K := Orbits(S_cap_N, [1 .. nt]);;
fixed_B := Filtered(orbs_K, B -> (B[1]^c_top) in B);;
sizes_fixed := SortedList(List(fixed_B, B -> Length(B)));;

gens_K := GeneratorsOfGroup(S_cap_N);;
moved_27 := 0;;
for p in fib27 do
  for g in gens_K do
    if p^g <> p then
      moved_27 := moved_27 + 1;;
      break;;
    fi;;
  od;;
od;;

out_s := OutputTextFile("{out_json}", false);;
SetPrintFormattingStatus(out_s, false);;
AppendTo(out_s,
  "{{\\"z6_fixed_on_N\\":", LowercaseString(String(z6_fixed)),
  ",\\"G_order\\":\\"", String(sz_G), "\\"",
  ",\\"S_order\\":\\"", String(sz_G / nt), "\\"",
  ",\\"Kpsi_order\\":\\"", String(sz_K), "\\"",
  ",\\"num_Kpsi_orbits\\":", String(Length(orbs_K)),
  ",\\"c_fixed_Kpsi_orbits\\":", String(Length(fixed_B)),
  ",\\"c_fixed_Kpsi_orbit_sizes\\":", String(sizes_fixed),
  ",\\"fib27_moved_points\\":", String(moved_27),
  "}}\\n"
);;
CloseStream(out_s);;
QUIT_GAP(0);;
"""
        gap_script.write_text(gap_code, encoding="utf-8")
        t_gap0 = time.time()
        subprocess.run(
            [SAGE_BIN, "-gap", "-q", "-o", "16g", "--quitonbreak", str(gap_script)],
            check=True,
        )
        t_gap = time.time() - t_gap0
        data = json.loads(out_json.read_text(encoding="utf-8"))
        data["rho_factors"] = bool(rho_base_ok and data["z6_fixed_on_N"])
        data["orbit_size"] = nt
        data["c_fixed_points"] = [list(p) for p in cfix_pts]
        data["fib27_size"] = len(fib27_1idx)
        data["enum_seconds"] = round(t_enum, 2)
        data["gap_seconds"] = round(t_gap, 2)
        data["sum_sq_m_minus_mprime"] = 2 * data["c_fixed_Kpsi_orbits"]
        data["exact_b2009_six_proved_at_mod2187"] = bool(
            data["rho_factors"] and data["c_fixed_Kpsi_orbits"] == 3
        )
        return data


def _verify_mod243_fib27_markoff() -> dict:
    pts_top = enumerate_orbit_sorted((3, 3, 3), 243)
    nt = len(pts_top)
    idx_top = {p: i for i, p in enumerate(pts_top)}
    cfix_81 = {(3, 3, 3), (30, 30, 30), (57, 57, 57)}
    fib27_1idx = [i + 1 for i, p in enumerate(pts_top) if (p[0] % 81, p[1] % 81, p[2] % 81) in cfix_81]
    pts_base = sorted({(p[0] % 27, p[1] % 27, p[2] % 27) for p in pts_top})
    nb = len(pts_base)
    idx_base = {p: i for i, p in enumerate(pts_base)}
    c_joint = [idx_top[c_move(p)] + 1 for p in pts_top] + [nt + idx_base[c_move(p)] + 1 for p in pts_base]
    s_joint = [idx_top[s_move(p, 243)] + 1 for p in pts_top] + [nt + idx_base[s_move(p, 27)] + 1 for p in pts_base]
    p_cf = idx_top[(3, 3, 3)] + 1
    out = libgap.eval(
        """function(cj, sj, p_cf, nt, nb, fib27)
      local G, N, K, gens, moved, p, g;
      G := Group([cj, sj]);
      N := Stabilizer(G, [nt+1..nt+nb], OnTuples);
      K := Stabilizer(N, p_cf);
      gens := GeneratorsOfGroup(K);
      moved := 0;
      for p in fib27 do
        for g in gens do
          if p^g <> p then moved := moved + 1; break; fi;
        od;
      od;
      return [Size(K), Length(fib27), moved];
    end"""
    )(libgap.PermList(c_joint), libgap.PermList(s_joint), p_cf, nt, nb, fib27_1idx)
    return {"Kpsi_order": int(out[0]), "fib27_size": int(out[1]), "fib27_moved_points": int(out[2])}


def main() -> int:
    raw_exp = EXPECTATIONS_PATH.read_bytes()
    exp_sha = hashlib.sha256(raw_exp).hexdigest()
    assert len(raw_exp) == EXPECTED_PRE_REG_BYTES, f"EXPECTATIONS bytes changed: {len(raw_exp)}"
    assert exp_sha == EXPECTED_PRE_REG_SHA256, f"EXPECTATIONS SHA-256 changed: {exp_sha}"

    t0 = time.time()
    lines: list[str] = []

    def emit(s: str) -> None:
        print(s, flush=True)
        lines.append(s)

    emit(
        f"EXPECTATIONS.md pre-registered check: {len(raw_exp)} bytes, sha256={exp_sha} (matches committed f5a6c1994)"
    )

    # -------------------------------------------------------------------------
    # Part 1: L1 — Proposition C1 & Complete v3=0 Dichotomy at mod 3, 9, 27, 729
    # -------------------------------------------------------------------------
    emit("\n=== PART 1: L1 — PROPOSITION C1 & EXHAUSTIVE v3=0 DICHOTOMY AT MOD 729 ===")
    t_p1 = time.time()
    c1_res = verify_c1_and_v0_dichotomy_mod729()
    emit(
        f"C1 & v3=0 dichotomy results [{time.time() - t_p1:.1f}s]:\n"
        f"  (1,1,1) mod 3:  |O|={c1_res['mod3_111']['orbit_size']}, |G|={c1_res['mod3_111']['G_order']}, "
        f"ab={c1_res['mod3_111']['abelian_invariants']}, rho_factors={c1_res['mod3_111']['rho_factors']}, |psi(S)|={c1_res['mod3_111']['psi_S_order']}\n"
        f"  (4,4,4) mod 9:  |O|={c1_res['mod9_444']['orbit_size']}, |G|={c1_res['mod9_444']['G_order']}, "
        f"ab={c1_res['mod9_444']['abelian_invariants']}, rho_factors={c1_res['mod9_444']['rho_factors']}, |psi(S)|={c1_res['mod9_444']['psi_S_order']}\n"
        f"  (4,4,4) mod 27: |O|={c1_res['mod27_444']['orbit_size']}, |G|={c1_res['mod27_444']['G_order']}, "
        f"ab={c1_res['mod27_444']['abelian_invariants']}, rho_factors={c1_res['mod27_444']['rho_factors']}, |psi(S)|={c1_res['mod27_444']['psi_S_order']}\n"
        f"  (5,5,5) mod 9:  |O|={c1_res['mod9_555']['orbit_size']}, |G|={c1_res['mod9_555']['G_order']}, "
        f"ab={c1_res['mod9_555']['abelian_invariants']}, rho_factors={c1_res['mod9_555']['rho_factors']}, |psi(S)|={c1_res['mod9_555']['psi_S_order']}\n"
        f"  mod 729 spot-checks:\n"
        f"    (1,1,1)   mod 729: |O|={c1_res['mod729_spot_checks']['111']['orbit_size']}, rho={c1_res['mod729_spot_checks']['111']['rho_factors']}, |psi(S)|={c1_res['mod729_spot_checks']['111']['psi_S_order']}\n"
        f"    (244,244,244) r=5: |O|={c1_res['mod729_spot_checks']['244_r5']['orbit_size']}, rho={c1_res['mod729_spot_checks']['244_r5']['rho_factors']}, |psi(S)|={c1_res['mod729_spot_checks']['244_r5']['psi_S_order']}\n"
        f"    (82,82,82)    r=4: |O|={c1_res['mod729_spot_checks']['82_r4']['orbit_size']}, rho={c1_res['mod729_spot_checks']['82_r4']['rho_factors']}, |psi(S)|={c1_res['mod729_spot_checks']['82_r4']['psi_S_order']}\n"
        f"    (245,245,245) r=5: |O|={c1_res['mod729_spot_checks']['245_r5_x2']['orbit_size']}, rho={c1_res['mod729_spot_checks']['245_r5_x2']['rho_factors']}\n"
        f"    (83,83,83)    r=4: |O|={c1_res['mod729_spot_checks']['83_r4_x2']['orbit_size']}, rho={c1_res['mod729_spot_checks']['83_r4_x2']['rho_factors']}\n"
        f"  mod 729 exhaustive 486 v3=0 diagonal seeds:\n"
        f"    - x0 == 2 mod 3 ({c1_res['mod729_x2_count']} seeds): all A_x^729 == I_2: {c1_res['mod729_x2_all_Ax729_eq_I2']}, "
        f"explicit traj fixed={c1_res['mod729_x2_explicit_traj_id_count']}/243 -> rho_729 factors on {c1_res['mod729_x2_rho_factoring_count']} / 243\n"
        f"    - x0 == 1 mod 3 ({c1_res['mod729_x1_count']} seeds): rho_729 factors on {c1_res['mod729_x1_rho_factoring_count']} / 243, "
        f"explicit s_*=g0^-1(C*sigma)^729 g0 fixes p0 on {c1_res['mod729_x1_s_star_fixes_p0_count']} / 243 -> |psi_729(S)|=6 on {c1_res['mod729_x1_psi_eq_6_count']} / 243\n"
        f"    => Total v3=0 seeds where rho_729 factors: {c1_res['mod729_v0_rho_factoring_seeds']} / 486 (LITERAL L1/C1 REFUTED ON x0 == 1 mod 3!)\n"
        f"    => Total v3=0 seeds with BOTH rho_729 factoring AND |psi_729(S)| == 3: {c1_res['mod729_v0_rho_factoring_and_psi3_seeds']} / 486"
    )

    # Enumerate all 243 multiples of 3 at mod 729 (v3 >= 1)
    n729 = 729
    n729_sq = n729 * n729
    diag_assigned = [False] * n729
    v12_a_orbits = []
    v3plus_orbits = []
    t_mult3 = time.time()
    for x0 in range(0, n729, 3):
        if diag_assigned[x0]:
            continue
        m_val = v3_int(x0, 6)
        codes = enumerate_orbit_packed((x0, x0, x0), n729)
        code_set = set(codes)
        diag_in_orb = []
        for y in range(0, n729, 3):
            if (y * n729_sq + y * n729 + y) in code_set:
                diag_assigned[y] = True
                diag_in_orb.append((y, y, y))
        if m_val in (1, 2):
            v12_a_orbits.append((diag_in_orb, m_val, len(codes)))
        else:
            ex = inspect_orbit_gap_exact((x0, x0, x0), n729)
            v3plus_orbits.append({
                "diag_seeds": [p[0] for p in diag_in_orb],
                "v3": m_val,
                "orbit_size": len(codes),
                "rho_factors": ex["rho_factors"],
                "abelian_invariants": ex["abelian_invariants"],
            })

    total_v3plus_diag = sum(len(r["diag_seeds"]) for r in v3plus_orbits)
    v3plus_rho_true = sum(1 for r in v3plus_orbits if r["rho_factors"])
    emit(
        f"mod 729 multiples-of-3 diagonal sweep [{time.time() - t_mult3:.1f}s]:\n"
        f"  v3 in {{1,2}}: {sum(len(x[0]) for x in v12_a_orbits)} diagonal points across {len(v12_a_orbits)} (a) orbits "
        f"(v3=1 count={sum(1 for x in v12_a_orbits if x[1]==1)}, v3=2 count={sum(1 for x in v12_a_orbits if x[1]==2)})\n"
        f"  v3 >= 3: {total_v3plus_diag} diagonal points across {len(v3plus_orbits)} orbits -> "
        f"{v3plus_rho_true} factor rho_729 (sizes: {sorted(collections.Counter(r['orbit_size'] for r in v3plus_orbits).items())})"
    )

    # -------------------------------------------------------------------------
    # Part 2: L2 & L3 — All 72 (a) Orbits at mod 729 (54 of size 52,488 + 18 of size 648)
    # -------------------------------------------------------------------------
    emit(f"\n=== PART 2: L2 & L3 — PARALLEL GAP VERIFICATION OF ALL {len(v12_a_orbits)} MOD-729 (a) ORBITS ===")
    t_p2 = time.time()
    v12_sorted = sorted(v12_a_orbits, key=lambda x: (x[2], x[0][0]))
    tasks = [(i + 1, diag_pts, mv) for i, (diag_pts, mv, _) in enumerate(v12_sorted)]

    mod729_a_records = []
    with concurrent.futures.ProcessPoolExecutor(max_workers=6) as pool:
        for rec in pool.map(_worker_mod729_a_orbit, tasks):
            mod729_a_records.append(rec)
            emit(
                f"  [{rec['index']:02d}/{len(tasks)}] seed={tuple(rec['seed'])} (|O|={rec['orbit_size']}, v3={rec['v3']}): "
                f"rho={rec['rho_factors']}, |G|={rec['G_order']}, |S|={rec['S_order']}, |K_psi|={rec['Kpsi_order']}, "
                f"|O/K_psi|={rec['num_Kpsi_orbits']}, |Fix_C(O/K_psi)|={rec['c_fixed_Kpsi_orbits']} "
                f"{rec['c_fixed_Kpsi_orbit_sizes']}, fib27_moved={rec['fib27_moved_points']}"
            )

    v1_recs = [r for r in mod729_a_records if r["v3"] == 1]
    v2_recs = [r for r in mod729_a_records if r["v3"] == 2]
    emit(
        f"mod 729 all-{len(mod729_a_records)} (a)-orbit summary [{time.time() - t_p2:.1f}s]:\n"
        f"  v3=1 (52,488 pts): {len(v1_recs)} orbits, all rho_factors={all(r['rho_factors'] for r in v1_recs)}, "
        f"all |Fix_C(O/K_psi)|==3: {all(r['c_fixed_Kpsi_orbits']==3 for r in v1_recs)}, "
        f"all fib27_moved==0: {all(r['fib27_moved_points']==0 for r in v1_recs)}, "
        f"(|G|,|S|,|K_psi|,|O/K_psi|) distribution={dict(collections.Counter((r['G_order'],r['S_order'],r['Kpsi_order'],r['num_Kpsi_orbits']) for r in v1_recs))}\n"
        f"  v3=2 (648 pts):    {len(v2_recs)} orbits, all rho_factors={all(r['rho_factors'] for r in v2_recs)}, "
        f"all |Fix_C(O/K_psi)|==3: {all(r['c_fixed_Kpsi_orbits']==3 for r in v2_recs)}, "
        f"all fib27_moved==0: {all(r['fib27_moved_points']==0 for r in v2_recs)}, "
        f"(|G|,|S|,|K_psi|,|O/K_psi|) distribution={dict(collections.Counter((r['G_order'],r['S_order'],r['Kpsi_order'],r['num_Kpsi_orbits']) for r in v2_recs))}"
    )

    mod243_check = _verify_mod243_fib27_markoff()
    emit(f"mod 243 (3,3,3) fib27_moved check: {mod243_check}")

    # -------------------------------------------------------------------------
    # Part 3: L4 — Markoff Orbit (3, 3, 3) at mod 2,187 (|O| = 472,392)
    # -------------------------------------------------------------------------
    emit("\n=== PART 3: L4 — MARKOFF ORBIT (3, 3, 3) AT MOD 2,187 (|O| = 472,392) ===")
    mod2187_res = run_mod2187_markoff_via_gap16g()
    emit(
        f"mod 2187 (3,3,3) EXACT BURNSIDE-MACKEY RESULT [enum={mod2187_res['enum_seconds']}s, gap={mod2187_res['gap_seconds']}s]:\n"
        f"  rho_factors = {mod2187_res['rho_factors']}\n"
        f"  |G_2187| = {mod2187_res['G_order']}, |S_2187| = {mod2187_res['S_order']}, |K_psi| = {mod2187_res['Kpsi_order']}\n"
        f"  total K_psi-orbits |O_2187 / K_psi| = {mod2187_res['num_Kpsi_orbits']}\n"
        f"  fib27_moved_points (Lemma C2.3 check) = {mod2187_res['fib27_moved_points']} / {mod2187_res['fib27_size']}\n"
        f"  C-fixed K_psi-orbits |Fix_C(O_2187 / K_psi)| = {mod2187_res['c_fixed_Kpsi_orbits']} "
        f"(sizes: {mod2187_res['c_fixed_Kpsi_orbit_sizes']})\n"
        f"  => sum_{{chi in Irr(G_2187)}} (m(chi) - m'(chi))^2 = {mod2187_res['sum_sq_m_minus_mprime']}\n"
        f"  => B2009's six exceptions are the ONLY exceptions at mod 2187: {mod2187_res['exact_b2009_six_proved_at_mod2187']}"
    )

    payload = {
        "expectations_bytes": len(raw_exp),
        "expectations_sha256": exp_sha,
        "c1_and_v0_dichotomy": c1_res,
        "mod729_v3plus_diagonal_points": total_v3plus_diag,
        "mod729_v3plus_rho_factoring_count": v3plus_rho_true,
        "mod729_v3plus_orbits": v3plus_orbits,
        "mod729_a_orbits_total": len(mod729_a_records),
        "mod729_a_v1_52488_count": len(v1_recs),
        "mod729_a_v2_648_count": len(v2_recs),
        "all_72_mod729_a_have_cfix_korbs_eq_3": all(r["c_fixed_Kpsi_orbits"] == 3 for r in mod729_a_records),
        "all_72_mod729_a_have_fib27_moved_eq_0": all(r["fib27_moved_points"] == 0 for r in mod729_a_records),
        "mod243_markoff_fib27_check": mod243_check,
        "mod729_a_records": [
            {
                k: (str(v) if isinstance(v, int) and not isinstance(v, bool) and v > 10**15 else v)
                for k, v in r.items()
            }
            for r in mod729_a_records
        ],
        "mod2187_markoff_orbit": mod2187_res,
        "total_wall_seconds": round(time.time() - t0, 2),
    }

    (HERE / "ax_l3_verify_run.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (HERE / "ax_l3_results.json").write_text(json.dumps(payload, indent=2, default=str) + "\n", encoding="utf-8")
    emit(f"\nALL AX-L3 VERIFICATIONS COMPLETE [{time.time() - t0:.1f}s]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
