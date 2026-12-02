#!/usr/bin/env python3
"""Planted-fault negative control for PEER_Q0007 (exits 1 with zero stderr when all 3 faults caught).

Tests three independent planted errors against the halving detector:
  1. Unhalved scale fault (testing p_neutral(x) instead of 2^(-d) p_neutral(2x)) AND 4-move
     non-commutation fault (W_4 = L + R + L^-1 + R^-1 fails W_4 C = C W_4) on the (3, 3, 3)
     72-point cusp sister mod 27.
  2. Off-cusp leaf fault: (1, 1, 1) on leaf k = 2 mod 27 fails halving (lands in category 'c').
  3. Wrong-prime cusp fault: non-singleton cusp orbit (0, 1, 2) on leaf k = 0 mod 5 fails S(x) | h(x).
"""

import sys
import flint

from verify_q0007 import (
    P1,
    classify_exact_zx,
    classify_mod_prime,
    decompose_c_orbits,
    four_images_mod,
    primitive_cube_root_mod,
    six_images_mod,
)


def build_orbit(start_pt, n_mod):
    n2 = n_mod * n_mod
    s0 = (start_pt[0] * n_mod + start_pt[1]) * n_mod + start_pt[2]
    orb = [s0]
    vis = {s0}
    qi = 0
    while qi < len(orb):
        u = orb[qi]
        qi += 1
        x = u // n2
        rem = u - x * n2
        y = rem // n_mod
        z = rem - y * n_mod
        for nx, ny, nz in four_images_mod(x, y, z, n_mod):
            v = (nx * n_mod + ny) * n_mod + nz
            if v not in vis:
                vis.add(v)
                orb.append(v)
    return sorted(orb)


def main():
    caught = 0
    w1 = primitive_cube_root_mod(P1)
    inv2_1 = pow(2, P1 - 2, P1)

    # Plant 1: Unhalved polynomial p_neutral(x) (omitting 2x halving) + 4-move C-non-commutation on (3,3,3) mod 27
    orb_27 = build_orbit((3, 3, 3), 27)
    n2 = 27 * 27
    commutes_w4 = True
    for u in orb_27:
        x = u // n2
        rem = u - x * n2
        y = rem // 27
        z = rem - y * 27
        # Compare C(W_4(x,y,z)) multiset vs W_4(C(x,y,z)) multiset:
        cw4 = sorted((ny, nz, nx) for nx, ny, nz in four_images_mod(x, y, z, 27))
        w4c = sorted(four_images_mod(y, z, x, 27))
        if cw4 != w4c:
            commutes_w4 = False
            break

    fix_orbs, three_orbs = decompose_c_orbits(orb_27, 27)
    all_c = fix_orbs + three_orbs
    d = len(all_c)
    d3 = len(three_orbs)
    off = len(fix_orbs)
    u_ci = {u: ci for ci, co in enumerate(all_c) for u in co}
    u_ph = {u: ph for co in all_c for ph, u in enumerate(co)}

    m0 = flint.nmod_mat(d, d, P1)
    for ci, co_i in enumerate(all_c):
        v_i = co_i[0]
        x = v_i // n2
        rem = v_i - x * n2
        y = rem // 27
        z = rem - y * 27
        for nx, ny, nz in six_images_mod(x, y, z, 27):
            cj = u_ci[(nx * 27 + ny) * 27 + nz]
            m0[ci, cj] = int(m0[ci, cj]) + 1

    w_pows = (1, w1, (w1 * w1) % P1)
    m1 = flint.nmod_mat(d3, d3, P1)
    for cj, co_j in enumerate(three_orbs):
        v_j = co_j[0]
        x = v_j // n2
        rem = v_j - x * n2
        y = rem // 27
        z = rem - y * 27
        for nx, ny, nz in six_images_mod(x, y, z, 27):
            u = (nx * 27 + ny) * 27 + nz
            ci = u_ci[u]
            if ci >= off:
                m1[ci - off, cj] = int(m1[ci - off, cj]) + w_pows[u_ph[u] % 3]

    unhalved_divides = (m0.charpoly() % m1.charpoly()).degree() < 0
    if (not commutes_w4) and (not unhalved_divides):
        caught += 1

    # Plant 2: Off-cusp orbit (1, 1, 1) on leaf k = 2 mod 27 fails halving
    orb_off = build_orbit((1, 1, 1), 27)
    fix_off, three_off = decompose_c_orbits(orb_off, 27)
    all_off = fix_off + three_off
    u_ci_off = {u: ci for ci, co in enumerate(all_off) for u in co}
    u_ph_off = {u: ph for co in all_off for ph, u in enumerate(co)}
    if classify_exact_zx(all_off, three_off, len(fix_off), u_ci_off, u_ph_off, 27) == "c":
        caught += 1

    # Plant 3: Prime-level N = 5 cusp orbit (0, 1, 2) on leaf k = 0 mod 5 fails S | h
    orb_5 = build_orbit((0, 1, 2), 5)
    fix_5, three_5 = decompose_c_orbits(orb_5, 5)
    all_5 = fix_5 + three_5
    u_ci_5 = {u: ci for ci, co in enumerate(all_5) for u in co}
    u_ph_5 = {u: ph for co in all_5 for ph, u in enumerate(co)}
    if not classify_mod_prime(all_5, three_5, len(fix_5), u_ci_5, u_ph_5, 5, P1, w1, inv2_1):
        caught += 1

    if caught == 3:
        print("CONTROL CAUGHT ALL 3 PLANTED HALVING FAULTS (unhalved/4-move, k!=0 mod 27, prime N=5 cusp)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
