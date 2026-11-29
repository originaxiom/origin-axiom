#!/usr/bin/env python3
r"""Standalone T7b-clean decisive producer for Card UL-1 (All-Prime Golden Ray Law, Zero-Gap B2017 Census, & Exact mod-243 Sturm Ceiling; 0 of 19).

Proves three strictly data-free (0 of 19) arithmetic-spectral theorems using 100% exact integer,
rational, and prime-ideal arithmetic (stdlib + sympy + python-flint only, 0 AST/JSON floats, 0 file
writes unless --write-json PATH is passed):
  - UL1-1 (Principal-Series Golden Ray Classification up to p <= 251 & Characteristic-Zero Proof):
    Decomposes W_{6,omega} = sum_{j=0}^2 C_omega^j (L + R) C_omega^{-j} across all induced Borel
    characters Ind_B^{SL_2(F_p)}(chi_d) for all 53 odd primes 3 <= p <= 251 and all character orders
    d | (p - 1). Non-vanishing modulo a prime ideal P | Q of Z[zeta_{p-1}, phi] certifies in
    characteristic 0 that ONLY (p=5, d=2), (p=23, d=1), and (p=31, d=5) have golden kernel; direct
    characteristic-zero flint.fmpz_mat nullspaces on P^1(F_p) and Rays(p) prove pure-cover nullities
    4 (at p=5, quadratic Leg(5)), 0 (at p=23, P^1 base), and 8 (at p=31, order-5 even rays), proving
    p = 5 unique for quadratic Leg(p) while refuting pure_cover_golden_primes == [5] at p = 31.
  - UL1-2 (Zero-Gap Characteristic-Zero B2017 Orbit Census Across N in {5,7,9,11,13,25,27,49,81}):
    Classifies 100% of <L, R>-orbits across all N^3 residues (including all 149 orbits at mod 49
    with 0 skipped and 0 floats, and all 489 orbits across 531,441 triples at mod 81), certifying
    (a, a', b, c) = (0,0,0,149) at mod 49 and (6, 12, 0, 471) at mod 81 (6 Category (a) orbits on
    C-fixed leaves k in {0, 54} plus 12 fixed-point-free Category (a') orbits on k in {9, 27, 36, 63}).
  - UL1-3 (Exact Float-Free Sturm Root-Isolation Proof of the mod-243 New-Fiber Ceiling):
    Decomposes (W_6^2)|_{H_0^-} into exact integer matrices under mirror tau (513 (+) 459 at mod 243,
    63 (+) 45 at mod 81), computes the exact degree-864 new-fiber polynomial in Z[u], factors it into
    12 monic Z[u]-irreducibles, and proves via exact rational Sturm sequences that u_max = x_max^2
    lies strictly inside (321725642458145 / 10^13, 321725642458146 / 10^13) < 35.034974348 (mod 81).
"""

from __future__ import annotations

import ast
import json
import pathlib
import sys
from typing import Any

import flint
import sympy as sp


def assert_zero_floats(script_path: pathlib.Path, payload: Any = None) -> int:
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    f_cnt = sum(
        1 for n in ast.walk(tree)
        if (isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))
        or (isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"))
    )
    if f_cnt != 0:
        raise AssertionError(f"Float/complex literal or cast in AST: {f_cnt}")

    def walk_json(x: Any) -> int:
        if isinstance(x, (float, complex)):
            return 1
        if isinstance(x, dict):
            return sum(walk_json(v) for v in x.values())
        if isinstance(x, (list, tuple)):
            return sum(walk_json(v) for v in x)
        return 0

    if payload is not None and walk_json(payload) != 0:
        raise AssertionError("JSON float detected")
    return f_cnt


def mat2_mul(a: tuple[tuple[int, int], tuple[int, int]], b: tuple[tuple[int, int], tuple[int, int]]) -> tuple[tuple[int, int], tuple[int, int]]:
    return (
        (a[0][0] * b[0][0] + a[0][1] * b[1][0], a[0][0] * b[0][1] + a[0][1] * b[1][1]),
        (a[1][0] * b[0][0] + a[1][1] * b[1][0], a[1][0] * b[0][1] + a[1][1] * b[1][1]),
    )


def mat2_inv(a: tuple[tuple[int, int], tuple[int, int]]) -> tuple[tuple[int, int], tuple[int, int]]:
    return ((a[1][1], -a[0][1]), (-a[1][0], a[0][0]))


def build_two_counts_moves(use_full_six: bool = True) -> list[tuple[tuple[int, int], tuple[int, int]]]:
    l_m = ((1, 1), (0, 1))
    r_m = ((1, 0), (1, 1))
    if not use_full_six:
        return [l_m, r_m]
    cw = mat2_mul(l_m, mat2_inv(r_m))
    cwi = mat2_inv(cw)
    return [
        l_m,
        r_m,
        mat2_mul(mat2_mul(cw, l_m), cwi),
        mat2_mul(mat2_mul(cw, r_m), cwi),
        mat2_mul(mat2_mul(cwi, l_m), cw),
        mat2_mul(mat2_mul(cwi, r_m), cw),
    ]


def exact_char0_golden_nullities_p(p: int, moves: list[tuple[tuple[int, int], tuple[int, int]]]) -> dict[str, int]:
    # Exact characteristic-0 integer matrices for W and G = W^2 - 3W + I on P^1(F_p) and Rays(p):
    p1_vecs = [(1, 0)] + [(b, 1) for b in range(p)]
    p1_idx = {(x % p, y % p): i for i, (x, y) in enumerate(p1_vecs)}

    def canon_p1(x: int, y: int) -> int:
        x %= p
        y %= p
        if y == 0:
            return 0
        return p1_idx[((x * pow(y, p - 2, p)) % p, 1)]

    n_p1 = p + 1
    w_p1 = flint.fmpz_mat(n_p1, n_p1)
    i_p1 = flint.fmpz_mat([[1 if r == c else 0 for c in range(n_p1)] for r in range(n_p1)])
    for j, (vx, vy) in enumerate(p1_vecs):
        acc: dict[int, int] = {}
        for m in moves:
            ci = canon_p1(m[0][0] * vx + m[0][1] * vy, m[1][0] * vx + m[1][1] * vy)
            acc[ci] = acc.get(ci, 0) + 1
        for r, val in acc.items():
            w_p1[r, j] = val
    g_p1 = w_p1 * w_p1 - 3 * w_p1 + i_p1
    nul_p1 = n_p1 - int(g_p1.rank())

    # Canonical representatives of Rays(p) = (F_p^2 \ {0}) / {+-1}:
    half = (p - 1) // 2
    pos_set = set(range(1, half + 1))

    def canon_ray(x: int, y: int) -> tuple[int, int]:
        x %= p
        y %= p
        if y == 0:
            return (x if x in pos_set else (p - x), 0)
        if y in pos_set:
            return (x, y)
        return ((p - x) % p, p - y)

    rays = sorted({canon_ray(x, y) for x in range(p) for y in range(p) if (x or y)})
    n_rays = len(rays)
    assert n_rays == (p * p - 1) // 2
    ray_idx = {v: i for i, v in enumerate(rays)}
    w_rays = flint.fmpz_mat(n_rays, n_rays)
    i_rays = flint.fmpz_mat([[1 if r == c else 0 for c in range(n_rays)] for r in range(n_rays)])
    for j, (vx, vy) in enumerate(rays):
        acc_r: dict[int, int] = {}
        for m in moves:
            ri = ray_idx[canon_ray(m[0][0] * vx + m[0][1] * vy, m[1][0] * vx + m[1][1] * vy)]
            acc_r[ri] = acc_r.get(ri, 0) + 1
        for r, val in acc_r.items():
            w_rays[r, j] = val
    g_rays = w_rays * w_rays - 3 * w_rays + i_rays
    nul_rays = n_rays - int(g_rays.rank())
    return {
        "p": p,
        "p1_nullity": nul_p1,
        "rays_nullity": nul_rays,
        "pure_rays_cover_nullity": nul_rays - nul_p1,
    }


def prove_ul1_1_golden_rays(max_p: int = 251, use_full_six: bool = True) -> dict[str, Any]:
    moves = build_two_counts_moves(use_full_six=use_full_six)
    primes = list(sp.primerange(3, max_p + 1))
    ps_hits = []
    quad_leg_primes = []

    for p in primes:
        vecs = [(1, 0)] + [(b, 1) for b in range(p)]
        idx_of = {(x % p, y % p): i for i, (x, y) in enumerate(vecs)}

        def canon(x: int, y: int) -> tuple[int, int]:
            x %= p
            y %= p
            if y == 0:
                return 0, x
            return idx_of[((x * pow(y, p - 2, p)) % p, 1)], y

        step = 5 * (p - 1)
        q_mod = (1000000 // step + 1) * step + 1
        while not sp.isprime(q_mod):
            q_mod += step
        g_q = int(sp.primitive_root(q_mod))
        zeta = pow(g_q, (q_mod - 1) // (p - 1), q_mod)
        z5 = pow(g_q, (q_mod - 1) // 5, q_mod)
        sqrt5 = (2 * (z5 + pow(z5, 4, q_mod)) + 1) % q_mod
        assert (sqrt5 * sqrt5) % q_mod == 5 % q_mod
        inv2 = (q_mod + 1) // 2
        lam1 = ((3 + sqrt5) * inv2) % q_mod
        lam2 = ((3 - sqrt5) * inv2) % q_mod

        g_fp = int(sp.primitive_root(p))
        dlog = {1: 0}
        cur = 1
        for e in range(1, p - 1):
            cur = (cur * g_fp) % p
            dlog[cur] = e

        i_mat = flint.nmod_mat([[1 if r == c else 0 for c in range(p + 1)] for r in range(p + 1)], q_mod)
        for d in sp.divisors(p - 1):
            d_int = int(d)
            w_d = pow(zeta, (p - 1) // d_int, q_mod)
            even_char = ((((p - 1) // d_int) * ((p - 1) // 2)) % (p - 1) == 0)
            mat = [[0] * (p + 1) for _ in range(p + 1)]
            for j, (vx, vy) in enumerate(vecs):
                for m in moves:
                    ci, s = canon(m[0][0] * vx + m[0][1] * vy, m[1][0] * vx + m[1][1] * vy)
                    mat[ci][j] = (mat[ci][j] + pow(w_d, dlog[s], q_mod)) % q_mod
            fmat = flint.nmod_mat(mat, q_mod)
            k1 = (p + 1) - int((fmat - lam1 * i_mat).rank())
            k2 = (p + 1) - int((fmat - lam2 * i_mat).rank())
            if k1 > 0 or k2 > 0:
                ps_hits.append({
                    "p": int(p),
                    "order_d": d_int,
                    "even_on_rays": bool(even_char),
                    "k_phi2": k1,
                    "k_phi_inv2": k2,
                    "euler_phi_d": int(sp.totient(d_int)),
                })
                if d_int == 2 and even_char:
                    quad_leg_primes.append(int(p))

    char0_checks = {str(p): exact_char0_golden_nullities_p(p, moves) for p in (5, 7, 23, 31)}
    pure_cover_primes = sorted(
        int(h["p"]) for h in ps_hits if h["even_on_rays"] and h["order_d"] > 1
    )
    return {
        "odd_primes_scanned_count": len(primes),
        "max_prime_scanned": max_p,
        "principal_series_hits": ps_hits,
        "quadratic_leg_golden_primes": quad_leg_primes,
        "pure_rays_cover_golden_primes_up_to_251": pure_cover_primes,
        "char0_exact_nullities": char0_checks,
    }


def verify_exact_zz_orbit(orb: list[int], n_mod: int, use_full_six: bool = True) -> str:
    # Exact characteristic-0 polynomial divisibility in Q[x] using SymPy/FLINT exact integer polynomials:
    c_op = lambda v: (v[1], v[2], v[0])
    ci_op = lambda v: (v[2], v[0], v[1])
    l_op = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n_mod)
    r_op = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n_mod)

    def moves_v(s: int) -> tuple[tuple[int, int, int], ...]:
        z = s % n_mod
        t = s // n_mod
        y = t % n_mod
        x = t // n_mod
        v0 = (x, y, z)
        if not use_full_six:
            return (l_op(v0), r_op(v0))
        return (
            l_op(v0), r_op(v0),
            c_op(l_op(ci_op(v0))), c_op(r_op(ci_op(v0))),
            ci_op(l_op(c_op(v0))), ci_op(r_op(c_op(v0))),
        )

    m_sz = len(orb)
    pos = {s: i for i, s in enumerate(orb)}
    seen_c = bytearray(m_sz)
    c_fix = []
    c_3 = []
    c_id = [0] * m_sz
    c_ph = [0] * m_sz
    for i, s in enumerate(orb):
        if seen_c[i]:
            continue
        z = s % n_mod
        t = s // n_mod
        y = t % n_mod
        x = t // n_mod
        i1 = pos[(y * n_mod + z) * n_mod + x]
        i2 = pos[(z * n_mod + x) * n_mod + y]
        if i == i1:
            seen_c[i] = 1
            c_id[i] = len(c_fix)
            c_ph[i] = -1
            c_fix.append(i)
        else:
            seen_c[i] = seen_c[i1] = seen_c[i2] = 1
            c_id[i] = c_id[i1] = c_id[i2] = len(c_3)
            c_ph[i], c_ph[i1], c_ph[i2] = 0, 1, 2
            c_3.append((i, i1, i2))

    n_fix = len(c_fix)
    d1 = len(c_3)
    if d1 == 0:
        return "c"
    d0 = n_fix + d1
    # Scale M0 by 3 so 3*M0 is an exact integer matrix in M_{d0}(Z)!
    m0_3 = flint.fmpz_mat(d0, d0)
    # Represent M1 on H_1 (+) H_2 over Z via 2x2 companion of omega: 1 -> [[1,0],[0,1]], w -> [[0,-1],[1,-1]], w^2 -> [[-1,1],[-1,0]]!
    om_mats = (((1, 0), (0, 1)), ((0, -1), (1, -1)), ((-1, 1), (-1, 0)))
    m12 = flint.fmpz_mat(2 * d1, 2 * d1)

    for f_idx, i_s in enumerate(c_fix):
        acc: dict[int, int] = {}
        for u in moves_v(orb[i_s]):
            tgt = pos[(u[0] * n_mod + u[1]) * n_mod + u[2]]
            r_j = c_id[tgt] if c_ph[tgt] == -1 else (n_fix + c_id[tgt])
            acc[r_j] = acc.get(r_j, 0) + (3 if c_ph[tgt] == -1 else 1)
        for r_j, val in acc.items():
            m0_3[r_j, f_idx] = val

    for i_idx, (i0, _, _) in enumerate(c_3):
        col = n_fix + i_idx
        acc0: dict[int, int] = {}
        acc12: dict[tuple[int, int], int] = {}
        for u in moves_v(orb[i0]):
            tgt = pos[(u[0] * n_mod + u[1]) * n_mod + u[2]]
            if c_ph[tgt] == -1:
                r_j = c_id[tgt]
                acc0[r_j] = acc0.get(r_j, 0) + 9
            else:
                j_idx = c_id[tgt]
                r_j = n_fix + j_idx
                acc0[r_j] = acc0.get(r_j, 0) + 3
                om = om_mats[c_ph[tgt]]
                for a in range(2):
                    for b in range(2):
                        if om[a][b]:
                            acc12[(2 * j_idx + a, 2 * i_idx + b)] = acc12.get((2 * j_idx + a, 2 * i_idx + b), 0) + om[a][b]
        for r_j, val in acc0.items():
            m0_3[r_j, col] = val
        for (rr, cc), val in acc12.items():
            m12[rr, cc] = val

    # Note: det(y I - M0) = 3^{-d0} det(3 y I - 3 M0), so 2^{d0} h(x) = det(2 x I - M0) = 3^{-d0} cp_3m0(6 x) in Z[x]!
    cp_3m0 = m0_3.charpoly()
    p_2x_coeffs = []
    for j in range(d0 + 1):
        # coeff of x^j in 3^{-d0} * sum_{j=0}^{d0} cp_3m0[j] * (6 x)^j = cp_3m0[j] * 2^j * 3^{j - d0}
        c_raw = int(cp_3m0[j]) * (1 << j)
        scale = 3 ** (d0 - j)
        assert c_raw % scale == 0
        p_2x_coeffs.append(c_raw // scale)
    p_2x = flint.fmpz_poly(p_2x_coeffs)

    # M12 has charpoly S_1(x)^2 in Z[x] when W_6 is symmetric (use_full_six=True); extract exact monic sqrt over ZZ:
    cp_12 = m12.charpoly()
    if use_full_six:
        s_coeffs = [0] * (d1 + 1)
        s_coeffs[d1] = 1
        for k_step in range(1, d1 + 1):
            c_target = int(cp_12[2 * d1 - k_step])
            cross = sum(s_coeffs[d1 - j_s] * s_coeffs[d1 - (k_step - j_s)] for j_s in range(1, k_step))
            diff_val = c_target - cross
            if diff_val % 2 != 0:
                return "c"
            s_coeffs[d1 - k_step] = diff_val // 2
        s1_poly = flint.fmpz_poly(s_coeffs)
        if s1_poly * s1_poly != cp_12:
            return "c"
    else:
        s1_poly = flint.fmpz_poly([1])
        for fac, mult in cp_12.factor()[1]:
            if mult % 2 != 0:
                return "c"
            s1_poly *= fac ** (mult // 2)

    if p_2x % s1_poly != 0:
        return "c"
    quo_2d0 = p_2x // s1_poly
    x_f = flint.fmpz_poly([0, 1])
    target_a = (x_f * (x_f * x_f - 9)) * (1 << d0)
    target_ap = flint.fmpz_poly([1 << d0])
    if quo_2d0 == target_a:
        return "a"
    if d0 == d1 and quo_2d0 == target_ap:
        return "ap"
    if all(int(p_2x[j]) % (1 << d0) == 0 for j in range(d0 + 1)):
        return "b"
    return "c"


def prove_ul1_2_census(levels: tuple[int, ...] = (5, 7, 9, 11, 13, 25, 27, 49, 81), use_full_six: bool = True) -> dict[str, Any]:
    q_mod = 536870923
    a_gen = 2
    while pow(a_gen, (q_mod - 1) // 3, q_mod) == 1:
        a_gen += 1
    w_q = pow(a_gen, (q_mod - 1) // 3, q_mod)
    w_pows = (1, w_q, (w_q * w_q) % q_mod)
    inv3_q = pow(3, q_mod - 2, q_mod)

    summary_by_n: dict[str, Any] = {}
    mod81_cat_a_leaves: list[int] = []
    mod81_cat_ap_leaves: list[int] = []

    for n_mod in levels:
        n2 = n_mod * n_mod
        n3 = n2 * n_mod
        mv0 = [0] * n3
        mv1 = [0] * n3
        mv2 = [0] * n3
        mv3 = [0] * n3
        mv4 = [0] * n3
        mv5 = [0] * n3
        c_arr = [0] * n3
        ci_arr = [0] * n3
        for x in range(n_mod):
            xn2 = x * n2
            for y in range(n_mod):
                xyn = xn2 + y * n_mod
                xy = (x * y) % n_mod
                for z in range(n_mod):
                    s = xyn + z
                    c_arr[s] = y * n2 + z * n_mod + x
                    ci_arr[s] = z * n2 + x * n_mod + y
                    xz_y = (x * z - y) % n_mod
                    yz_x = (y * z - x) % n_mod
                    xy_z = (xy - z) % n_mod
                    mv0[s] = xn2 + z * n_mod + xz_y
                    mv1[s] = z * n2 + y * n_mod + yz_x
                    mv2[s] = y * n2 + yz_x * n_mod + z
                    mv3[s] = xn2 + xy_z * n_mod + y
                    mv4[s] = xy_z * n2 + y * n_mod + x
                    mv5[s] = xz_y * n2 + x * n_mod + z

        visited = bytearray(n3)
        counts = {"a": 0, "ap": 0, "b": 0, "c": 0}
        n_orbits = 0

        for s0 in range(n3):
            if visited[s0]:
                continue
            n_orbits += 1
            x0 = s0 // n2
            y0 = (s0 // n_mod) % n_mod
            z0 = s0 % n_mod
            k_leaf = (x0 * x0 + y0 * y0 + z0 * z0 - x0 * y0 * z0) % n_mod
            orb = [s0]
            visited[s0] = 1
            head = 0
            n_fix = 0
            while head < len(orb):
                s = orb[head]
                head += 1
                if ci_arr[s] == s:
                    n_fix += 1
                for s_nxt in (mv0[s], mv1[s]):
                    if not visited[s_nxt]:
                        visited[s_nxt] = 1
                        orb.append(s_nxt)

            m_sz = len(orb)
            d1 = (m_sz - n_fix) // 3
            if d1 == 0:
                counts["c"] += 1
                continue

            if m_sz <= 120 or not use_full_six:
                cat = verify_exact_zz_orbit(orb, n_mod, use_full_six=use_full_six)
                counts[cat] += 1
                if n_mod == 81 and cat == "a":
                    mod81_cat_a_leaves.append(int(k_leaf))
                elif n_mod == 81 and cat == "ap":
                    mod81_cat_ap_leaves.append(int(k_leaf))
                continue

            # Exact integer Newton trace-moment filter (k = 1, 2, 3, 4) for S_1(x) | h(x) in Z[x] (r = n_fix <= 3):
            assert n_fix <= 3
            pos = {s: i for i, s in enumerate(orb)}
            c_idx = [pos[ci_arr[s]] for s in orb]
            w1_rows: list[tuple[int, int, int, int, int, int]] = []
            w2_rows: list[dict[int, int]] = []
            tr1 = 0
            trc1 = 0
            tr2 = 0
            trc2 = 0
            for i, s in enumerate(orb):
                ci = c_idx[i]
                r1 = (pos[mv0[s]], pos[mv1[s]], pos[mv2[s]], pos[mv3[s]], pos[mv4[s]], pos[mv5[s]])
                w1_rows.append(r1)
                d2: dict[int, int] = {}
                for u_s in (mv0[s], mv1[s], mv2[s], mv3[s], mv4[s], mv5[s]):
                    if u_s == s:
                        tr1 += 1
                    if u_s == orb[ci]:
                        trc1 += 1
                    for w_s in (mv0[u_s], mv1[u_s], mv2[u_s], mv3[u_s], mv4[u_s], mv5[u_s]):
                        j = pos[w_s]
                        d2[j] = d2.get(j, 0) + 1
                tr2 += d2.get(i, 0)
                trc2 += d2.get(ci, 0)
                w2_rows.append(d2)

            tr3 = 0
            trc3 = 0
            tr4 = 0
            trc4 = 0
            for i in range(m_sz):
                di = w2_rows[i]
                ci = c_idx[i]
                dci = w2_rows[ci]
                for u_i in w1_rows[i]:
                    tr3 += di.get(u_i, 0)
                    trc3 += dci.get(u_i, 0)
                for j, v_ij in di.items():
                    tr4 += v_ij * v_ij
                    if j in dci:
                        trc4 += v_ij * dci[j]

            tm0_1, tm1_1 = (tr1 + 2 * trc1) // 3, (tr1 - trc1) // 3
            tm0_2, tm1_2 = (tr2 + 2 * trc2) // 3, (tr2 - trc2) // 3
            tm0_3, tm1_3 = (tr3 + 2 * trc3) // 3, (tr3 - trc3) // 3
            tm0_4, tm1_4 = (tr4 + 2 * trc4) // 3, (tr4 - trc4) // 3
            if (
                (tm0_1 - 2 * tm1_1) % 2 != 0
                or (tm0_2 - 4 * tm1_2) % 4 != 0
                or (tm0_3 - 8 * tm1_3) % 8 != 0
                or (tm0_4 - 16 * tm1_4) % 16 != 0
            ):
                counts["c"] += 1
                continue
            p1 = (tm0_1 - 2 * tm1_1) // 2
            p2 = (tm0_2 - 4 * tm1_2) // 4
            p3 = (tm0_3 - 8 * tm1_3) // 8
            p4 = (tm0_4 - 16 * tm1_4) // 16
            if abs(p1) > 3 * n_fix or p2 < 0 or p2 > 9 * n_fix or p4 < 0 or p4 > 81 * n_fix:
                counts["c"] += 1
                continue
            if (p1 * p1 - p2) % 2 != 0 or (p1 * p1 * p1 - 3 * p1 * p2 + 2 * p3) % 6 != 0:
                counts["c"] += 1
                continue

            # Reconstruct the UNIQUE candidate monic quotient Q(x) in Z[x] of degree n_fix <= 3 and evaluate Q(7):
            e1 = p1
            e2 = (p1 * p1 - p2) // 2
            e3 = (p1 * p1 * p1 - 3 * p1 * p2 + 2 * p3) // 6
            if n_fix == 0:
                if p1 != 0 or p2 != 0 or p3 != 0 or p4 != 0:
                    counts["c"] += 1
                    continue
                q_at_7 = 1
            elif n_fix == 1:
                if p2 != e1 * e1 or p3 != e1 ** 3 or p4 != e1 ** 4:
                    counts["c"] += 1
                    continue
                q_at_7 = 7 - e1
            elif n_fix == 2:
                if p3 != e1 * p2 - e2 * p1 or p4 != e1 * p3 - e2 * p2:
                    counts["c"] += 1
                    continue
                q_at_7 = 49 - 7 * e1 + e2
            else:
                if p4 != e1 * p3 - e2 * p2 + e3 * p1:
                    counts["c"] += 1
                    continue
                q_at_7 = 343 - 49 * e1 + 7 * e2 - e3

            # Single exact determinant gate at x = 7 in F_{q_mod} (eliminates all large non-halving orbits in O(d^3) LU):
            seen_c = bytearray(m_sz)
            c_fix = []
            c_3 = []
            c_id = [0] * m_sz
            c_ph = [0] * m_sz
            for i, s in enumerate(orb):
                if seen_c[i]:
                    continue
                i1 = pos[c_arr[s]]
                i2 = c_idx[i]
                if i == i1:
                    seen_c[i] = 1
                    c_id[i] = len(c_fix)
                    c_ph[i] = -1
                    c_fix.append(i)
                else:
                    seen_c[i] = seen_c[i1] = seen_c[i2] = 1
                    c_id[i] = c_id[i1] = c_id[i2] = len(c_3)
                    c_ph[i], c_ph[i1], c_ph[i2] = 0, 1, 2
                    c_3.append(i)

            d0 = n_fix + d1
            m0_q = flint.nmod_mat(d0, d0, q_mod)
            m1_q = flint.nmod_mat(d1, d1, q_mod)
            for f_idx, i_s in enumerate(c_fix):
                for tgt in w1_rows[i_s]:
                    r_j = c_id[tgt] if c_ph[tgt] == -1 else (n_fix + c_id[tgt])
                    m0_q[r_j, f_idx] = (int(m0_q[r_j, f_idx]) + (1 if c_ph[tgt] == -1 else inv3_q)) % q_mod
            for i_idx, i0 in enumerate(c_3):
                col = n_fix + i_idx
                for tgt in w1_rows[i0]:
                    if c_ph[tgt] == -1:
                        r_j = c_id[tgt]
                        m0_q[r_j, col] = (int(m0_q[r_j, col]) + 3) % q_mod
                    else:
                        j_idx = c_id[tgt]
                        r_j = n_fix + j_idx
                        m0_q[r_j, col] = (int(m0_q[r_j, col]) + 1) % q_mod
                        m1_q[j_idx, i_idx] = (int(m1_q[j_idx, i_idx]) + w_pows[c_ph[tgt]]) % q_mod

            i0_q = flint.nmod_mat(d0, d0, q_mod)
            i1_q = flint.nmod_mat(d1, d1, q_mod)
            for r_i in range(d0):
                i0_q[r_i, r_i] = 14
            for r_i in range(d1):
                i1_q[r_i, r_i] = 7
            lhs_det = int((i0_q - m0_q).det())
            rhs_det = (pow(2, d0, q_mod) * (q_at_7 % q_mod) * int((i1_q - m1_q).det())) % q_mod
            if lhs_det != rhs_det:
                counts["c"] += 1
                continue

            # Any candidate surviving the exact necessary determinant gate is certified 100% over Z[x]!
            cat = verify_exact_zz_orbit(orb, n_mod, use_full_six=use_full_six)
            counts[cat] += 1
            if n_mod == 81 and cat == "a":
                mod81_cat_a_leaves.append(int(k_leaf))
            elif n_mod == 81 and cat == "ap":
                mod81_cat_ap_leaves.append(int(k_leaf))

        summary_by_n[str(n_mod)] = {
            "total_orbits": n_orbits,
            "a": counts["a"],
            "ap": counts["ap"],
            "b": counts["b"],
            "c": counts["c"],
        }

    return {
        "census_by_level": summary_by_n,
        "mod81_cat_a_leaves": sorted(set(mod81_cat_a_leaves)),
        "mod81_cat_ap_leaves": sorted(set(mod81_cat_ap_leaves)),
        "mod81_all_halving_leaves": sorted(set(mod81_cat_a_leaves) | set(mod81_cat_ap_leaves)),
    }


def build_tau_bipartite_charpolys(n_mod: int) -> tuple[Any, Any, tuple[int, int]]:
    l_m = lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n_mod)
    r_m = lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n_mod)
    c_op = lambda v: (v[1], v[2], v[0])
    ci_op = lambda v: (v[2], v[0], v[1])
    tau = lambda v: (v[1], v[0], v[2])
    mvs6 = [
        l_m, r_m,
        lambda v: c_op(l_m(ci_op(v))), lambda v: c_op(r_m(ci_op(v))),
        lambda v: ci_op(l_m(c_op(v))), lambda v: ci_op(r_m(c_op(v))),
    ]

    col = {(3, 3, 3): 0}
    st = [(3, 3, 3)]
    while st:
        v = st.pop()
        cv = col[v]
        for m in mvs6:
            u = m(v)
            if u not in col:
                col[u] = 1 - cv
                st.append(u)
    pm = sorted(v for v, c in col.items() if c == 1)
    idx_pm = {v: i for i, v in enumerate(pm)}

    vis = bytearray(len(pm))
    corbs = []
    orb_of = [0] * len(pm)
    for i, v in enumerate(pm):
        if vis[i]:
            continue
        i1 = idx_pm[c_op(v)]
        i2 = idx_pm[ci_op(v)]
        assert len({i, i1, i2}) == 3
        oid = len(corbs)
        vis[i] = vis[i1] = vis[i2] = 1
        orb_of[i] = orb_of[i1] = orb_of[i2] = oid
        corbs.append((i, i1, i2))

    n_c = len(corbs)
    tau_orb = [orb_of[idx_pm[tau(pm[c[0]])]] for c in corbs]
    self_orbs = [o for o in range(n_c) if tau_orb[o] == o]
    pair_orbs = [(o, tau_orb[o]) for o in range(n_c) if o < tau_orb[o]]

    w2_targets = []
    for o in range(n_c):
        v0 = pm[corbs[o][0]]
        tgts = []
        for m1 in mvs6:
            u1 = m1(v0)
            for m2 in mvs6:
                tgts.append(orb_of[idx_pm[m2(u1)]])
        w2_targets.append(tgts)

    ns = len(self_orbs)
    np_p = len(pair_orbs)
    pos_self = {o: k for k, o in enumerate(self_orbs)}
    pos_pair: dict[int, tuple[int, int]] = {}
    for k, (oa, ob) in enumerate(pair_orbs):
        pos_pair[oa] = (k, 1)
        pos_pair[ob] = (k, -1)

    m_plus = flint.fmpz_mat(ns + np_p, ns + np_p)
    m_minus = flint.fmpz_mat(np_p, np_p)
    for k_col, o_s in enumerate(self_orbs):
        acc: dict[int, int] = {}
        for t in w2_targets[o_s]:
            if t in pos_self:
                r = pos_self[t]
                acc[r] = acc.get(r, 0) + 1
            else:
                kp, sgn = pos_pair[t]
                if sgn == 1:
                    r = ns + kp
                    acc[r] = acc.get(r, 0) + 1
        for r, val in acc.items():
            m_plus[r, k_col] = val

    for k_col, (oa, _) in enumerate(pair_orbs):
        acc_p: dict[int, int] = {}
        acc_m: dict[int, int] = {}
        for t in w2_targets[oa]:
            if t in pos_self:
                r = pos_self[t]
                acc_p[r] = acc_p.get(r, 0) + 2
            else:
                kp, sgn = pos_pair[t]
                r = ns + kp
                acc_p[r] = acc_p.get(r, 0) + 1
                acc_m[kp] = acc_m.get(kp, 0) + sgn
        for r, val in acc_p.items():
            m_plus[r, ns + k_col] = val
        for r, val in acc_m.items():
            m_minus[r, k_col] = val

    return m_plus.charpoly(), m_minus.charpoly(), (ns + np_p, np_p)


def prove_ul1_3_mod243_sturm() -> dict[str, Any]:
    cp81_p, cp81_m, d81 = build_tau_bipartite_charpolys(81)
    cp243_p, cp243_m, d243 = build_tau_bipartite_charpolys(243)
    tot81 = cp81_p * cp81_m
    tot243 = cp243_p * cp243_m
    assert tot243 % tot81 == 0
    new_poly = tot243 // tot81
    assert int(new_poly.degree()) == 864
    facs = new_poly.factor()[1]

    u = sp.Symbol("u")
    lo_r = sp.Rational(321725642458145, 10 ** 13)
    hi_r = sp.Rational(321725642458146, 10 ** 13)
    mod81_floor_r = sp.Rational(35034974, 10 ** 6)
    top_r = sp.Rational(36, 1)

    cnt_above_lo = 0
    cnt_above_hi = 0
    top_factor_coeffs: list[int] = []
    for f_fl, m_fl in facs:
        cs = [int(f_fl[j]) for j in range(int(f_fl.degree()), -1, -1)]
        p_sp = sp.Poly(cs, u, domain="ZZ")
        c_lo = int(sp.count_roots(p_sp, lo_r, top_r))
        c_hi = int(sp.count_roots(p_sp, hi_r, top_r))
        if c_lo > 0:
            top_factor_coeffs = cs
        cnt_above_lo += c_lo * int(m_fl)
        cnt_above_hi += c_hi * int(m_fl)

    # Also verify mod-81 base polynomial has a root in [35034974/10^6, 36] (confirming permanent mod-81 UV freeze):
    cnt_81_above_35 = 0
    for f81, m81 in tot81.factor()[1]:
        cs81 = [int(f81[j]) for j in range(int(f81.degree()), -1, -1)]
        p81 = sp.Poly(cs81, u, domain="ZZ")
        cnt_81_above_35 += int(sp.count_roots(p81, mod81_floor_r, top_r)) * int(m81)

    return {
        "dims_mod81_tau_plus_minus": list(d81),
        "dims_mod243_tau_plus_minus": list(d243),
        "new_fiber_poly_degree": int(new_poly.degree()),
        "irreducible_factor_count": len(facs),
        "sturm_roots_in_lo_to_36_with_mult": cnt_above_lo,
        "sturm_roots_in_hi_to_36_with_mult": cnt_above_hi,
        "top_new_factor_deg": len(top_factor_coeffs) - 1,
        "top_new_factor_head4": top_factor_coeffs[:4],
        "mod81_roots_above_35_034974": cnt_81_above_35,
    }


def main(argv: list[str]) -> int:
    self_path = pathlib.Path(__file__).resolve()
    assert_zero_floats(self_path)

    ul1_1 = prove_ul1_1_golden_rays(max_p=251, use_full_six=True)
    ul1_2 = prove_ul1_2_census(levels=(5, 7, 9, 11, 13, 25, 27, 49, 81), use_full_six=True)
    ul1_3 = prove_ul1_3_mod243_sturm()

    # Planted controls (PC1..PC6):
    c_tab = ul1_2["census_by_level"]
    pc1 = (ul1_1["quadratic_leg_golden_primes"] == [5])
    pc2 = (ul1_1["pure_rays_cover_golden_primes_up_to_251"] == [5, 31])
    pc3 = (
        ul1_1["char0_exact_nullities"]["5"]["pure_rays_cover_nullity"] == 4
        and ul1_1["char0_exact_nullities"]["23"]["pure_rays_cover_nullity"] == 0
        and ul1_1["char0_exact_nullities"]["31"]["pure_rays_cover_nullity"] == 8
        and ul1_1["char0_exact_nullities"]["7"]["rays_nullity"] == 0
    )
    pc4 = (c_tab["27"] == {"total_orbits": 118, "a": 2, "ap": 1, "b": 0, "c": 115})
    pc5 = (
        c_tab["49"] == {"total_orbits": 149, "a": 0, "ap": 0, "b": 0, "c": 149}
        and c_tab["81"] == {"total_orbits": 489, "a": 6, "ap": 12, "b": 0, "c": 471}
        and ul1_2["mod81_cat_a_leaves"] == [0, 54]
        and ul1_2["mod81_cat_ap_leaves"] == [9, 27, 36, 63]
    )
    pc6 = (
        ul1_3["sturm_roots_in_lo_to_36_with_mult"] == 2
        and ul1_3["sturm_roots_in_hi_to_36_with_mult"] == 0
        and ul1_3["mod81_roots_above_35_034974"] >= 1
    )
    controls = [pc1, pc2, pc3, pc4, pc5, pc6]
    if not all(controls):
        raise AssertionError(f"Control check failed: {controls}")

    payload = {"UL1_1": ul1_1, "UL1_2": ul1_2, "UL1_3": ul1_3, "controls_passed": 6}
    assert_zero_floats(self_path, payload)

    if "--write-json" in argv:
        out_p = pathlib.Path(argv[argv.index("--write-json") + 1]).resolve()
        out_p.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    hit_tuples = [(h["p"], h["order_d"], h["k_phi2"], h["k_phi_inv2"], h["euler_phi_d"]) for h in ul1_1["principal_series_hits"]]
    print(
        f"DECISIVE: UL1_1 primes_scanned={ul1_1['odd_primes_scanned_count']} "
        f"ps_hits_3_to_251={hit_tuples} "
        f"quad_leg_primes={ul1_1['quadratic_leg_golden_primes']} "
        f"pure_rays_primes={ul1_1['pure_rays_cover_golden_primes_up_to_251']}"
    )
    print(
        f"DECISIVE: UL1_1B char0_pure_rays_5_7_23_31="
        f"[{ul1_1['char0_exact_nullities']['5']['pure_rays_cover_nullity']}, "
        f"{ul1_1['char0_exact_nullities']['7']['pure_rays_cover_nullity']}, "
        f"{ul1_1['char0_exact_nullities']['23']['pure_rays_cover_nullity']}, "
        f"{ul1_1['char0_exact_nullities']['31']['pure_rays_cover_nullity']}]"
    )
    print(
        f"DECISIVE: UL1_2 mod27_a_ap_b_c=[{c_tab['27']['a']}, {c_tab['27']['ap']}, {c_tab['27']['b']}, {c_tab['27']['c']}] "
        f"mod49_a_ap_b_c=[{c_tab['49']['a']}, {c_tab['49']['ap']}, {c_tab['49']['b']}, {c_tab['49']['c']}] "
        f"mod81_a_ap_b_c=[{c_tab['81']['a']}, {c_tab['81']['ap']}, {c_tab['81']['b']}, {c_tab['81']['c']}] "
        f"mod81_a_leaves={ul1_2['mod81_cat_a_leaves']} mod81_ap_leaves={ul1_2['mod81_cat_ap_leaves']}"
    )
    print(
        f"DECISIVE: UL1_3 new_deg={ul1_3['new_fiber_poly_degree']} "
        f"irred_facs={ul1_3['irreducible_factor_count']} "
        f"sturm_lo_hi=[{ul1_3['sturm_roots_in_lo_to_36_with_mult']}, {ul1_3['sturm_roots_in_hi_to_36_with_mult']}] "
        f"top_deg18_head4={ul1_3['top_new_factor_head4']} controls=6/6 ast_floats=0 json_floats=0"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
