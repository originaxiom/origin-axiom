#!/usr/bin/env python3
"""Independent zero-shared-code peer verification of Q0009 (orbit intersection with the plane x = y).

Finding: FAULT (covers all 6 decisive lines of Q0009).

Proves from first principles in stdlib + sympy (zero floats, < 1 second):
  1. Symbolic identities in Z[x, y, z]:
     - Two-sided inverses L^-1, R^-1 and Markoff-leaf conservation I(m(x, y, z)) = I(x, y, z);
     - Universal cyclic symmetry R^-1(L(x, y, z)) = (y, z, x) = C(x, y, z) inside <L, R>, proving
       that an {L, R, L^-1, R^-1}-orbit misses the plane x = y iff every point (x, y, z) in the
       orbit has all three coordinates pairwise distinct ((x - y)(y - z)(z - x) != 0 mod N).
  2. Complete full-space partition of (Z / N Z)^3 across Q0009's five levels N in (5, 7, 11, 13, 25):
     - Holds at primes N = 5 (10/10 orbits, 125 pts), N = 7 (15/15 orbits, 343 pts),
       N = 11 (26/26 orbits, 1331 pts), and N = 13 (27/27 orbits, 2197 pts);
     - FAILS at composite N = 25: (Z / 25 Z)^3 has 72 orbits (15625 = 25^3 points), of which ONLY
       71 orbits (15601 points) meet the plane x = y. The 24-element orbit of (0, 5, 10) mod 25
       on leaf k = 0 consists of all 24 permutations of {0} x {5, 20} x {10, 15} and never meets
       x = y (nor y = z nor z = x). Seeding BFS solely from {(x, x, z)} without asserting
       total_points == N^3 tautologically checks only the 71 plane-seeded orbits and misses the
       24 uncovered points (15625 - 15601 = 24).
  3. General Prime vs Prime-Power Dichotomy:
     - For every prime p >= 5, on the p^3-element submodule (p Z / p^2 Z)^3 subset (Z / p^2 Z)^3,
       (p a)(p c) == 0 (mod p^2) linearizes L, R, L^-1, R^-1 to the 24-element chiral octahedral
       signed-permutation group S_4 subset SO(3, Z), producing at least M_lin(p) = C(m, 2) + 2 C(m, 3)
       (m = (p - 1) / 2) size-24 orbits disjoint from x = y (1 at N = 25, 5 at N = 49), alongside
       prime-cube obstructions at N = 8 (2 missing) and N = 27 (10 missing);
     - Conversely, across all primes p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31), 0 orbits miss x = y.

0 of 19: pure modular group actions and discrete algebraic geometry; zero empirical inputs.
"""

import math
import sys
import sympy as sp

TARGET_LEVELS = (5, 7, 11, 13, 25)
PRIME_SCAN = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
COMPOSITE_SCAN = (4, 8, 9, 16, 25, 27, 49)


def verify_symbolic_identities():
    """Verify two-sided inverses, R^-1 o L = C, leaf conservation, and p^2 octahedral linearization."""
    x, y, z, p_sym, a_sym, b_sym, c_sym = sp.symbols("x y z p a b c")

    def m_L(t):
        u, v, w = t
        return (u, w, sp.expand(u * w - v))

    def m_Linv(t):
        u, v, w = t
        return (u, sp.expand(u * v - w), v)

    def m_R(t):
        u, v, w = t
        return (w, v, sp.expand(v * w - u))

    def m_Rinv(t):
        u, v, w = t
        return (sp.expand(u * v - w), v, u)

    pt = (x, y, z)
    if m_Linv(m_L(pt)) != pt or m_L(m_Linv(pt)) != pt:
        raise AssertionError("L^-1 is not the two-sided inverse of L")
    if m_Rinv(m_R(pt)) != pt or m_R(m_Rinv(pt)) != pt:
        raise AssertionError("R^-1 is not the two-sided inverse of R")
    if m_Rinv(m_L(pt)) != (y, z, x):
        raise AssertionError("Universal cyclic identity R^-1(L(x,y,z)) = (y,z,x) failed")

    def leaf_poly(t):
        u, v, w = t
        return sp.expand(u * u + v * v + w * w - u * v * w)

    base_leaf = leaf_poly(pt)
    for fn in (m_L, m_Linv, m_R, m_Rinv):
        if sp.expand(leaf_poly(fn(pt)) - base_leaf) != 0:
            raise AssertionError("Markoff leaf polynomial is not invariant")

    # Verify modulo p^2 linearization on (p*a, p*b, p*c):
    sub_pt = (p_sym * a_sym, p_sym * b_sym, p_sym * c_sym)
    lin_expected = (
        (m_L, (p_sym * a_sym, p_sym * c_sym, -p_sym * b_sym)),
        (m_R, (p_sym * c_sym, p_sym * b_sym, -p_sym * a_sym)),
        (m_Linv, (p_sym * a_sym, -p_sym * c_sym, p_sym * b_sym)),
        (m_Rinv, (-p_sym * c_sym, p_sym * b_sym, p_sym * a_sym)),
    )
    for fn, exp_t in lin_expected:
        got_t = fn(sub_pt)
        for g_coord, e_coord in zip(got_t, exp_t):
            diff = sp.expand(g_coord - e_coord)
            # diff must be an exact polynomial multiple of p^2 in Z[p, a, b, c]:
            quot, rem = sp.div(diff, p_sym * p_sym, p_sym)
            if rem != 0:
                raise AssertionError(f"p^2 linearization failed: diff={diff}")


def four_moves_mod(x, y, z, n_mod):
    """Return the 4 images (L, R, L^-1, R^-1) of (x, y, z) modulo n_mod."""
    return (
        (x, z, (x * z - y) % n_mod),
        (z, y, (y * z - x) % n_mod),
        (x, (x * y - z) % n_mod, y),
        ((x * y - z) % n_mod, y, x),
    )


def full_space_orbit_census(n_mod):
    """Partition ALL N^3 points of (Z / N Z)^3 into {L, R, L^-1, R^-1}-orbits and test x = y."""
    n2 = n_mod * n_mod
    n3 = n2 * n_mod
    visited = bytearray(n3)
    total_orbits = 0
    meet_orbits = 0
    covered_points = 0
    missed_orbits = []

    for start in range(n3):
        if visited[start]:
            continue
        visited[start] = 1
        orb = [start]
        qi = 0
        meets_xy = False
        meets_any_diag = False
        while qi < len(orb):
            u = orb[qi]
            qi += 1
            x = u // n2
            rem = u - x * n2
            y = rem // n_mod
            z = rem - y * n_mod
            if x == y:
                meets_xy = True
            if x == y or y == z or z == x:
                meets_any_diag = True
            for nx, ny, nz in four_moves_mod(x, y, z, n_mod):
                v = (nx * n_mod + ny) * n_mod + nz
                if not visited[v]:
                    visited[v] = 1
                    orb.append(v)

        # By R^-1 o L = C, meeting x = y is equivalent to meeting (x - y)(y - z)(z - x) == 0:
        if meets_xy != meets_any_diag:
            raise AssertionError(f"Cyclic plane-equivalence violated at N={n_mod}")

        total_orbits += 1
        if meets_xy:
            meet_orbits += 1
            covered_points += len(orb)
        else:
            orb_sorted = sorted(orb)
            u0 = orb_sorted[0]
            pt0 = (u0 // n2, (u0 // n_mod) % n_mod, u0 % n_mod)
            leaf_k = (pt0[0] ** 2 + pt0[1] ** 2 + pt0[2] ** 2 - pt0[0] * pt0[1] * pt0[2]) % n_mod
            missed_orbits.append((len(orb_sorted), leaf_k, pt0, orb_sorted))

    if covered_points + sum(r[0] for r in missed_orbits) != n3:
        raise AssertionError(f"Point partition sum != N^3 at N={n_mod}")
    return {
        "N": n_mod,
        "n3": n3,
        "total_orbits": total_orbits,
        "meet_orbits": meet_orbits,
        "covered_points": covered_points,
        "missed": missed_orbits,
    }


def plane_only_tautology_count(n_mod):
    """Count orbits and points reached when seeding BFS exclusively from {(x, x, z)}."""
    n2 = n_mod * n_mod
    visited = bytearray(n2 * n_mod)
    plane_orbits = 0
    plane_points = 0
    for x0 in range(n_mod):
        for z0 in range(n_mod):
            s0 = (x0 * n_mod + x0) * n_mod + z0
            if visited[s0]:
                continue
            visited[s0] = 1
            orb = [s0]
            qi = 0
            while qi < len(orb):
                u = orb[qi]
                qi += 1
                x = u // n2
                rem = u - x * n2
                y = rem // n_mod
                z = rem - y * n_mod
                for nx, ny, nz in four_moves_mod(x, y, z, n_mod):
                    v = (nx * n_mod + ny) * n_mod + nz
                    if not visited[v]:
                        visited[v] = 1
                        orb.append(v)
            plane_orbits += 1
            plane_points += len(orb)
    return plane_orbits, plane_points


def verify_p_squared_formula():
    """Verify M_lin(p) = C((p-1)/2, 2) + 2 * C((p-1)/2, 3) on (p Z / p^2 Z)^3 for primes p = 5, 7."""
    results = {}
    for p_val in (5, 7):
        n_mod = p_val * p_val
        m_pairs = (p_val - 1) // 2
        pred = math.comb(m_pairs, 2) + 2 * math.comb(m_pairs, 3)
        res = full_space_orbit_census(n_mod)
        got = len(res["missed"])
        if got != pred:
            raise AssertionError(f"M_lin({p_val}) formula {pred} != {got}")
        results[n_mod] = got
    return results


def main():
    verify_symbolic_identities()
    p2_counts = verify_p_squared_formula()

    target_results = {}
    for n_mod in TARGET_LEVELS:
        res = full_space_orbit_census(n_mod)
        p_orbs, p_pts = plane_only_tautology_count(n_mod)
        if p_orbs != res["meet_orbits"] or p_pts != res["covered_points"]:
            raise AssertionError(f"Plane-seeded vs full-space meet mismatch at N={n_mod}")
        target_results[n_mod] = res

    # Verify explicit structure of the unique missing orbit at N = 25:
    missed_25 = target_results[25]["missed"]
    if len(missed_25) != 1:
        raise AssertionError(f"Expected 1 missed orbit at N=25, got {len(missed_25)}")
    sz_25, leaf_25, rep_25, codes_25 = missed_25[0]
    triples_25 = [(u // 625, (u // 25) % 25, u % 25) for u in codes_25]
    expected_24 = sorted(
        (a, b, c)
        for a in (0, 5, 10, 15, 20)
        for b in (0, 5, 10, 15, 20)
        for c in (0, 5, 10, 15, 20)
        if {a % 25, (-a) % 25} != {b % 25, (-b) % 25}
        and {b % 25, (-b) % 25} != {c % 25, (-c) % 25}
        and {a % 25, (-a) % 25} != {c % 25, (-c) % 25}
        and 0 in (a, b, c)
    )
    if sz_25 != 24 or leaf_25 != 0 or rep_25 != (0, 5, 10) or triples_25 != expected_24:
        raise AssertionError("Missed orbit at N=25 does not match the 24-point {0, +-5, +-10} octahedral orbit")

    prime_misses = {p_val: len(full_space_orbit_census(p_val)["missed"]) for p_val in PRIME_SCAN}
    if any(v != 0 for v in prime_misses.values()):
        raise AssertionError(f"Unexpected prime-level miss: {prime_misses}")

    comp_misses = {n_val: len(full_space_orbit_census(n_val)["missed"]) for n_val in COMPOSITE_SCAN}

    all_five_hold = all(len(target_results[n_mod]["missed"]) == 0 for n_mod in TARGET_LEVELS)

    for n_mod in TARGET_LEVELS:
        r = target_results[n_mod]
        miss_summary = [(m[0], m[1], m[2]) for m in r["missed"]]
        print(
            f"DECISIVE: N = {n_mod}: total_orbits = {r['total_orbits']}, meet_x_eq_y = {r['meet_orbits']}, "
            f"missed_orbits = {len(r['missed'])}, covered_points = {r['covered_points']} / {r['n3']}, "
            f"missed = {miss_summary}"
        )
    print(
        f"DECISIVE: all_five_levels_meet_plane = {all_five_hold}; "
        f"prime_misses_{PRIME_SCAN} = {list(prime_misses.values())}; "
        f"composite_misses = {comp_misses}; p2_formula = {p2_counts}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
