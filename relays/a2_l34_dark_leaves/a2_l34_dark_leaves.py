#!/usr/bin/env python3
"""Card A2-L34 — Exact All-Level Proof & Exhaustive Verification of Why Leaves k = 18 mod 27 Stay Dark (M92).

Run with: /Users/dri/.local/bin/sage -python relays/a2_l34_dark_leaves/a2_l34_dark_leaves.py
Standalone, data-free, object-terms only. Strictly 0 of 19; no Claim Card.
"""

import collections
import hashlib
import json
import math
import pathlib
import sys
import time
from typing import Any, Dict, List, Tuple

from sage.all import libgap

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("a2_l34_out.json")
OUT_SHA_PATH = SCRIPT_PATH.with_name("OUTPUT_SHA256.txt")


# ---------------------------------------------------------------------------
# GAP helper: exact rho-factoring, |G|, |S|, |psi|, and w = (C o sigma)^4 check
# NOTE: GAP composes permutations left-to-right, so function composition C o sigma
# ("apply sigma first, then C") is the GAP product gS * gC.
# ---------------------------------------------------------------------------

GAP_DARK_ORBIT = libgap.eval(r"""
function(pC1, pS1, zero_idx)
    local n, gC, gS, gC2, G, N2, N3, r2, r3, o2, o3, img2, img3, psi_ord,
          ordG, S, ordS, w, ordW, w_in_S, S_eq_w;
    n := Length(pC1);
    gC := PermList(pC1);
    gS := PermList(pS1);
    gC2 := gC * gC;
    N2 := Group([gC, gS * gC * gS]);
    N3 := Group([gS, gC * gS * gC2, gC2 * gS * gC]);
    r2 := not (gS in N2);
    r3 := not (gC in N3);
    G := Group([gC, gS]);
    ordG := Size(G);
    S := Stabilizer(G, zero_idx);
    ordS := Size(S);
    if ordS * n <> ordG then
        Error("Orbit-stabilizer size mismatch");
    fi;
    w := (gS * gC)^4;
    ordW := Order(w);
    w_in_S := w in S;
    S_eq_w := (S = Subgroup(G, [w]));
    if r2 and r3 then
        o2 := Length(Orbit(N2, 1));
        o3 := Length(Orbit(N3, 1));
        if 2 * o2 = n then img2 := 1; else img2 := 2; fi;
        if 3 * o3 = n then img3 := 1; else img3 := 3; fi;
        psi_ord := img2 * img3;
        return rec(factors := true, psi_ord := psi_ord, ordG := ordG, ordS := ordS,
                   ordW := ordW, w_in_S := w_in_S, S_eq_w := S_eq_w);
    else
        return rec(factors := false, psi_ord := 0, ordG := ordG, ordS := ordS,
                   ordW := ordW, w_in_S := w_in_S, S_eq_w := S_eq_w);
    fi;
end
""")


# ---------------------------------------------------------------------------
# Constructive 3-adic Vieta-twist descent (exact all-level proof algorithm)
# ---------------------------------------------------------------------------

def mat2_mul_mod(A: Tuple[int, int, int, int], B: Tuple[int, int, int, int], mod: int) -> Tuple[int, int, int, int]:
    return (
        (A[0] * B[0] + A[1] * B[2]) % mod,
        (A[0] * B[1] + A[1] * B[3]) % mod,
        (A[2] * B[0] + A[3] * B[2]) % mod,
        (A[2] * B[1] + A[3] * B[3]) % mod,
    )


def mat2_pow_mod(A: Tuple[int, int, int, int], exp: int, mod: int) -> Tuple[int, int, int, int]:
    res = (1 % mod, 0, 0, 1 % mod)
    base = (A[0] % mod, A[1] % mod, A[2] % mod, A[3] % mod)
    e = exp
    while e > 0:
        if e & 1:
            res = mat2_mul_mod(res, base, mod)
        base = mat2_mul_mod(base, base, mod)
        e >>= 1
    return res


def apply_T_a_pow(a: int, b: int, c: int, power: int, M: int) -> Tuple[int, int, int]:
    """Apply T_a^power = (C o sigma)^power on reduced coordinates (a, b, c) mod M."""
    Ma = ((3 * a) % M, (-1) % M, 1 % M, 0)
    P = mat2_pow_mod(Ma, power, M)
    nb = (P[0] * b + P[1] * c) % M
    nc = (P[2] * b + P[3] * c) % M
    return (a % M, nb, nc)


def constructive_descent_to_zero(a: int, b: int, c: int, m: int) -> Tuple[int, Tuple[int, int, int], int]:
    """Given (a, b, c) mod 3^(m-1) with a^2 + b^2 + c^2 = 2 mod 3:
    1. Apply C^j (j in {0,1,2}) so that 3 does not divide a, 3 does not divide b, and 3 | c.
    2. Compute base-3 digits t_1, ..., t_{m-2} explicitly via t_r = -(c / 3^r) * (a*b)^(-1) mod 3
       and apply T_a^(4 * K) where K = sum_{r=1}^{m-2} t_r * 3^(r-1) < 3^(m-2).
    3. Apply C^2 to move the resulting zero coordinate to slot 1: p* = (0, a, b*).
    Returns (j, p*, K) and asserts exact zero coordinate AND exact stabilization (C o sigma)^4(p*) == p*.
    """
    M = 3 ** (m - 1)
    a %= M
    b %= M
    c %= M
    # Step 1: cyclic shift C^j so 3 | c
    if c % 3 == 0:
        j = 0
    elif a % 3 == 0:
        j = 1
        a, b, c = b, c, a
    elif b % 3 == 0:
        j = 2
        a, b, c = c, a, b
    else:
        raise AssertionError("No coordinate divisible by 3")
    assert a % 3 != 0 and b % 3 != 0 and c % 3 == 0

    # Step 2: digit-by-digit lift using exact matrix M_a^(4 * 3^(r-1)) = I + 3^r B_r, B_r = [[0,-a],[a,0]] mod 3
    Ma4 = mat2_pow_mod(((3 * a) % M, (-1) % M, 1 % M, 0), 4, M)
    step_mat = Ma4
    K = 0
    cb, cc = b, c
    p3 = 3
    for r in range(1, m - 1):
        assert cc % p3 == 0, f"Divisibility failed at digit r={r}"
        u = (cc // p3) % 3
        inv_ab = (a * b) % 3  # since x^(-1) == x mod 3 for x in {1, 2}
        assert inv_ab in (1, 2)
        t = (-u * inv_ab) % 3
        if t:
            P = mat2_pow_mod(step_mat, t, M)
            cb, cc = (P[0] * cb + P[1] * cc) % M, (P[2] * cb + P[3] * cc) % M
            K += t * (p3 // 3)
        p3 *= 3
        assert cc % p3 == 0, f"Digit cancellation failed at r={r}"
        if r < m - 2:
            step_mat = mat2_pow_mod(step_mat, 3, M)

    assert cc == 0, f"Descent failed to reach c=0 mod {M}: got {cc}"
    # Verify single closed-form power T_a^(4K) from (a, b, c) gives exact same point (a, cb, 0)
    a2, b2, c2 = apply_T_a_pow(a, b, c, 4 * K, M)
    assert (a2, b2, c2) == (a, cb, 0)

    # Step 3: C^2 moves zero to slot 1 -> p* = (0, a, cb)
    p_star = (0, a, cb)
    # Verify exact stabilization by w = (C o sigma)^4 directly on p* in (Z/3^m Z)^3!
    N = 3 ** m
    x, y, z = 0, (3 * a) % N, (3 * cb) % N
    for _ in range(4):
        # sigma(x,y,z) = (y, x, xy - z)
        x, y, z = y, x, (x * y - z) % N
        # C(x,y,z) = (y, z, x)
        x, y, z = y, z, x
    assert (x, y, z) == (0, (3 * a) % N, (3 * cb) % N), "w = (C o sigma)^4 failed to stabilize p*"
    return j, p_star, K


def canonical_offdiag_2color(a: int, b: int, c: int, s1: int, s2: int) -> int:
    """Explicit canonical Z/2Z-coloring on off-diagonal J = {s1, s2} (s1 < s2) dark-leaf orbits.
    Returns 0 if cyclic order of slots (0-mod-3, s1-mod-9, s2-mod-9) is positive, 1 if negative.
    """
    tags = []
    for v in (a, b, c):
        if v % 3 == 0:
            tags.append(0)
        else:
            sq = (v * v) % 9
            if sq == s1:
                tags.append(1)
            elif sq == s2:
                tags.append(2)
            else:
                raise AssertionError(f"Unexpected square mod 9: {sq} not in ({s1}, {s2})")
    return 0 if tuple(tags) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else 1


# ---------------------------------------------------------------------------
# Full (Z/NZ)^3 census by leaf mod 27 (mod 27 & mod 81, zero left out)
# ---------------------------------------------------------------------------

def full_census_by_leaf_mod27(N: int) -> Dict[str, Any]:
    t0 = time.time()
    N2 = N * N
    total = N * N2
    vis = bytearray(total)
    by_k27: Dict[int, collections.Counter] = collections.defaultdict(collections.Counter)
    div3_orbits_full = []

    for start in range(total):
        if vis[start]:
            continue
        x0 = start // N2
        rem = start - x0 * N2
        y0 = rem // N
        z0 = rem - y0 * N
        leaf_k = (x0 * x0 + y0 * y0 + z0 * z0 - x0 * y0 * z0) % N
        k27 = leaf_k % 27

        vis[start] = 1
        q = [start]
        tag = {start: 0}
        head = 0
        min_code = start
        k_gen = 6
        while head < len(q):
            code = q[head]; head += 1
            if code < min_code:
                min_code = code
            x = code // N2; rem = code - x * N2; y = rem // N; z = rem - y * N
            t = tag[code]

            cC = (y * N + z) * N + x
            if not vis[cC]:
                vis[cC] = 1; tag[cC] = (t + 2) % 6; q.append(cC)
            else:
                d = (t + 2 - tag[cC]) % 6
                if d: k_gen = math.gcd(k_gen, d)

            cS = (y * N + x) * N + ((x * y - z) % N)
            if not vis[cS]:
                vis[cS] = 1; tag[cS] = (t + 3) % 6; q.append(cS)
            else:
                d = (t + 3 - tag[cS]) % 6
                if d: k_gen = math.gcd(k_gen, d)

        k_ord = 6 // k_gen
        by_k27[k27][k_ord] += 1
        if leaf_k % 3 == 0:
            mx = min_code // N2; my = (min_code % N2) // N; mz = min_code % N
            assert mx % 3 == 0 and my % 3 == 0 and mz % 3 == 0, "Non-multiple-of-3 point on 3|k leaf!"
            div3_orbits_full.append((len(q), leaf_k, (mx, my, mz), k_ord))

    div3_orbits_full.sort()
    table = {}
    for k27 in range(27):
        c = by_k27[k27]
        tot = sum(c.values())
        if tot > 0:
            table[str(k27)] = {
                "total": tot,
                "K1": c[1],
                "K2": c[2],
                "K3": c[3],
                "K6": c[6],
            }
    return {
        "N": N,
        "total_orbits": sum(sum(c.values()) for c in by_k27.values()),
        "by_k_mod_27": table,
        "div3_orbits_signature": div3_orbits_full,
        "seconds": round(time.time() - t0, 3),
    }


# ---------------------------------------------------------------------------
# Reduced-coordinate exhaustive census for 3 | k at mod 27, 81, 243
# ---------------------------------------------------------------------------

def reduced_census_div3(m: int, verify_full_sig=None) -> Dict[str, Any]:
    t0 = time.time()
    N = 3 ** m
    M = 3 ** (m - 1)
    M2 = M * M
    total = M * M2
    vis = bytearray(total)

    div3_sig = []
    by_k27: Dict[int, collections.Counter] = collections.defaultdict(collections.Counter)
    k9_contrast = collections.Counter()
    dark_orbits = []
    dark_points_descent_verified = 0
    offdiag_edges_2color_verified = 0

    for start in range(total):
        if vis[start]:
            continue
        a0 = start // M2; rem = start - a0 * M2; b0 = rem // M; c0 = rem - b0 * M
        k_div9 = (a0 * a0 + b0 * b0 + c0 * c0 - 3 * a0 * b0 * c0) % (N // 9)
        leaf_k = 9 * k_div9
        k27 = leaf_k % 27

        vis[start] = 1
        q = [start]
        tag = {start: 0}
        head = 0
        min_code = start
        k_gen = 6
        fix_C = 0
        fix_sigma = 0
        zero_a_pts = 0
        has_zero = False
        sub_vals = set()
        J_vals = set()
        v3_triples = set()

        while head < len(q):
            code = q[head]; head += 1
            if code < min_code:
                min_code = code
            a = code // M2; rem = code - a * M2; b = rem // M; c = rem - b * M
            if a == 0:
                zero_a_pts += 1
            if a == 0 or b == 0 or c == 0:
                has_zero = True
            if k27 == 18:
                sub_vals.add((a * a + b * b + c * c - 3 * a * b * c) % M)
                unit_sqs = tuple(sorted((v * v) % 9 for v in (a, b, c) if v % 3 != 0))
                assert len(unit_sqs) == 2
                J_vals.add(unit_sqs)
            elif k27 == 9:
                def v3_x(v):
                    if v == 0:
                        return m
                    r = 1
                    while v % 3 == 0:
                        v //= 3
                        r += 1
                    return r
                v3_triples.add(tuple(sorted((v3_x(a), v3_x(b), v3_x(c)))))

            t = tag[code]
            cC = (b * M + c) * M + a
            if cC == code:
                fix_C += 1
            if not vis[cC]:
                vis[cC] = 1; tag[cC] = (t + 2) % 6; q.append(cC)
            else:
                d = (t + 2 - tag[cC]) % 6
                if d: k_gen = math.gcd(k_gen, d)

            cS = (b * M + a) * M + ((3 * a * b - c) % M)
            if cS == code:
                fix_sigma += 1
            if not vis[cS]:
                vis[cS] = 1; tag[cS] = (t + 3) % 6; q.append(cS)
            else:
                d = (t + 3 - tag[cS]) % 6
                if d: k_gen = math.gcd(k_gen, d)

        k_ord = 6 // k_gen
        sz = len(q)
        ma = min_code // M2; mb = (min_code % M2) // M; mc = min_code % M
        rep = (3 * ma, 3 * mb, 3 * mc)
        by_k27[k27][k_ord] += 1
        div3_sig.append((sz, leaf_k, rep, k_ord))

        if k27 == 9:
            k9_contrast[(k_ord, has_zero, fix_sigma > 0, len(v3_triples) == 1, sorted(v3_triples)[0] if len(v3_triples) == 1 else None)] += 1
            continue

        if k27 != 18:
            continue

        # Exhaustive dark-leaf assertions & checks
        assert fix_C == 0
        assert len(sub_vals) == 1, f"sub-leaf invariant failed: {sub_vals}"
        assert len(J_vals) == 1, f"J invariant failed: {J_vals}"
        sub_k_div9 = next(iter(sub_vals))
        J = next(iter(J_vals))
        is_diag = (J[0] == J[1])

        # Verify constructive 3-adic descent on EVERY SINGLE POINT of the orbit!
        for code in q:
            a = code // M2; rem = code - a * M2; b = rem // M; c = rem - b * M
            _, p_star, _ = constructive_descent_to_zero(a, b, c, m)
            p_code = (p_star[0] * M + p_star[1]) * M + p_star[2]
            assert p_code in tag, "Constructive descent exited orbit!"
            dark_points_descent_verified += 1

        # On off-diagonal orbits, verify the canonical 2-coloring on EVERY C and sigma edge!
        if not is_diag:
            s1, s2 = J
            for code in q:
                a = code // M2; rem = code - a * M2; b = rem // M; c = rem - b * M
                col = canonical_offdiag_2color(a, b, c, s1, s2)
                colC = canonical_offdiag_2color(b, c, a, s1, s2)
                colS = canonical_offdiag_2color(b, a, (3 * a * b - c) % M, s1, s2)
                assert colC == col, "Canonical 2-coloring not preserved by C"
                assert colS == (1 - col), "Canonical 2-coloring not flipped by sigma"
                offdiag_edges_2color_verified += 2

        # Exact GAP check on this dark-leaf orbit
        q.sort()
        idx = {code: i + 1 for i, code in enumerate(q)}
        pC1 = []
        pS1 = []
        zero_idx = None
        for i, code in enumerate(q):
            a = code // M2; rem = code - a * M2; b = rem // M; c = rem - b * M
            if a == 0 and zero_idx is None:
                zero_idx = i + 1
            pC1.append(idx[(b * M + c) * M + a])
            pS1.append(idx[(b * M + a) * M + ((3 * a * b - c) % M)])
        assert zero_idx is not None
        gres = GAP_DARK_ORBIT(pC1, pS1, zero_idx)

        factors = bool(gres["factors"])
        psi_ord = int(gres["psi_ord"])
        ordG = int(gres["ordG"])
        ordS = int(gres["ordS"])
        ordW = int(gres["ordW"])
        w_in_S = bool(gres["w_in_S"])
        S_eq_w = bool(gres["S_eq_w"])

        # Assert exact theorem predictions on every single orbit
        assert factors is True
        assert w_in_S is True
        assert ordW == 3 ** (m - 2)
        assert ordG == 216 * (27 ** (m - 3))
        if is_diag:
            assert sz == 4 * (3 ** (2 * m - 4))
            assert k_ord == 6 and psi_ord == 6
            assert fix_sigma == 2
            assert ordS == 2 * (3 ** (m - 2))
            assert zero_a_pts == 4 * (3 ** (m - 3))
        else:
            assert sz == 8 * (3 ** (2 * m - 4))
            assert k_ord == 3 and psi_ord == 3
            assert fix_sigma == 0
            assert ordS == 3 ** (m - 2)
            assert S_eq_w is True
            assert zero_a_pts == 8 * (3 ** (m - 3))

        dark_orbits.append({
            "leaf_k": leaf_k,
            "sub_k_mod_3m1": 9 * sub_k_div9,
            "J_mod9": list(J),
            "regime": "diagonal" if is_diag else "off_diagonal",
            "size": sz,
            "rep": list(rep),
            "k_ord": k_ord,
            "factors": factors,
            "psi_ord": psi_ord,
            "ordG": ordG,
            "ordS": ordS,
            "ordW": ordW,
            "w_in_S": w_in_S,
            "S_eq_w": S_eq_w,
            "fix_C": fix_C,
            "fix_sigma": fix_sigma,
            "n_x_eq_0": zero_a_pts,
        })

    div3_sig.sort()
    if verify_full_sig is not None:
        assert div3_sig == verify_full_sig, f"Reduced vs full (Z/{N}Z)^3 mismatch!"

    dark_grouped = collections.Counter(
        (d["regime"], d["size"], d["k_ord"], d["factors"], d["psi_ord"], d["ordG"], d["ordS"], d["ordW"], d["w_in_S"], d["S_eq_w"], d["fix_sigma"], d["n_x_eq_0"])
        for d in dark_orbits
    )

    k9_list = [
        {
            "count": cnt,
            "k_ord": k[0],
            "has_zero": k[1],
            "has_fix_sigma": k[2],
            "constant_v3_triple": k[3],
            "v3_triple": list(k[4]) if k[4] is not None else None,
        }
        for k, cnt in sorted(k9_contrast.items(), key=lambda x: (x[0][0], x[0][1], x[0][2], x[0][3], str(x[0][4])))
    ]

    return {
        "m": m,
        "N": N,
        "seconds": round(time.time() - t0, 3),
        "verified_against_full_ZN3": verify_full_sig is not None,
        "div3_by_k_mod_27": {
            str(k27): {
                "total": sum(by_k27[k27].values()),
                "K1": by_k27[k27][1],
                "K2": by_k27[k27][2],
                "K3": by_k27[k27][3],
                "K6": by_k27[k27][6],
            }
            for k27 in (0, 9, 18)
        },
        "dark_leaf_count": 3 ** (m - 3),
        "dark_orbit_count": len(dark_orbits),
        "dark_points_descent_verified": dark_points_descent_verified,
        "offdiag_edges_2color_verified": offdiag_edges_2color_verified,
        "dark_grouped": [
            {
                "count": cnt,
                "regime": k[0],
                "size": k[1],
                "k_ord": k[2],
                "factors": k[3],
                "psi_ord": k[4],
                "ordG": k[5],
                "ordS": k[6],
                "ordW": k[7],
                "w_in_S": k[8],
                "S_eq_w": k[9],
                "fix_sigma": k[10],
                "n_x_eq_0": k[11],
            }
            for k, cnt in sorted(dark_grouped.items())
        ],
        "dark_orbits": dark_orbits,
        "k9_contrast": k9_list,
    }


# ---------------------------------------------------------------------------
# Exhaustive all-27-dark-leaves verification at mod 729 (m = 6) + high tower m = 7..20
# ---------------------------------------------------------------------------

def verify_all_mod729_dark_leaves() -> Dict[str, Any]:
    t0 = time.time()
    m = 6
    N = 729
    M = 243
    mod_sub = 81
    summary = collections.Counter()
    total_orbits = 0
    total_pts = 0
    rep_descents_verified = 0

    for idx_leaf in range(27):
        target_k = 18 + 27 * idx_leaf
        u_target = (target_k // 9) % mod_sub
        pts = []
        for a in range(M):
            a3 = a % 3
            for b in range(M):
                b3 = b % 3
                s2 = (a3 * a3 + b3 * b3) % 3
                if s2 == 0:
                    continue
                roots = [c0 for c0 in range(3) if (s2 + c0 * c0) % 3 == 2]
                for r in range(1, m - 2):
                    pr = 3 ** r
                    pr1 = 3 * pr
                    new_roots = []
                    for c0 in roots:
                        val = (a * a + b * b + c0 * c0 - 3 * a * b * c0 - u_target) % pr1
                        deriv = (2 * c0 - 3 * a * b) % 3
                        if deriv != 0:
                            inv_d = 1 if deriv == 1 else 2
                            t = (-(val // pr) * inv_d) % 3
                            new_roots.append(c0 + t * pr)
                        elif val == 0:
                            new_roots.extend([c0, c0 + pr, c0 + 2 * pr])
                    roots = new_roots
                for c0 in roots:
                    pts.append((a, b, c0))
                    pts.append((a, b, c0 + mod_sub))
                    pts.append((a, b, c0 + 2 * mod_sub))

        n_tot = len(pts)
        assert n_tot == 236196, f"Expected 236196 points on leaf {target_k}, got {n_tot}"
        total_pts += n_tot
        idx = {p: i for i, p in enumerate(pts)}
        vis = bytearray(n_tot)
        leaf_orbs = 0
        for i in range(n_tot):
            if vis[i]:
                continue
            leaf_orbs += 1
            vis[i] = 1
            q = [i]
            tag = {i: 0}
            head = 0
            k_gen = 6
            fix_s = 0
            n_x0 = 0
            sub_vals = set()
            J_vals = set()
            while head < len(q):
                u = q[head]; head += 1
                a, b, c = pts[u]
                if a == 0:
                    n_x0 += 1
                sub_vals.add((a * a + b * b + c * c - 3 * a * b * c) % M)
                J_vals.add(tuple(sorted((v * v) % 9 for v in (a, b, c) if v % 3 != 0)))
                t = tag[u]
                vC = idx[(b, c, a)]
                if not vis[vC]:
                    vis[vC] = 1; tag[vC] = (t + 2) % 6; q.append(vC)
                else:
                    d = (t + 2 - tag[vC]) % 6
                    if d: k_gen = math.gcd(k_gen, d)
                vS = idx[(b, a, (3 * a * b - c) % M)]
                if vS == u:
                    fix_s += 1
                if not vis[vS]:
                    vis[vS] = 1; tag[vS] = (t + 3) % 6; q.append(vS)
                else:
                    d = (t + 3 - tag[vS]) % 6
                    if d: k_gen = math.gcd(k_gen, d)
            k_ord = 6 // k_gen
            assert len(sub_vals) == 1 and len(J_vals) == 1
            J = next(iter(J_vals))
            is_diag = (J[0] == J[1])
            # Verify constructive descent on first point of orbit lands inside orbit
            a0, b0, c0 = pts[i]
            _, p_star, _ = constructive_descent_to_zero(a0, b0, c0, m)
            assert idx[p_star] in tag
            rep_descents_verified += 1
            if is_diag:
                assert len(q) == 26244 and k_ord == 6 and fix_s == 2 and n_x0 == 108
            else:
                assert len(q) == 52488 and k_ord == 3 and fix_s == 0 and n_x0 == 216
            summary[("diagonal" if is_diag else "off_diagonal", len(q), k_ord, fix_s, n_x0)] += 1
        assert leaf_orbs == 6
        total_orbits += leaf_orbs

    return {
        "m": m,
        "N": N,
        "dark_leaf_count": 27,
        "total_points_checked": total_pts,
        "total_orbits_checked": total_orbits,
        "rep_descents_verified": rep_descents_verified,
        "seconds": round(time.time() - t0, 3),
        "grouped": [
            {"count": cnt, "regime": k[0], "size": k[1], "k_ord": k[2], "fix_sigma": k[3], "n_x_eq_0": k[4]}
            for k, cnt in sorted(summary.items())
        ],
    }


def verify_high_tower_constructive_descent() -> Dict[str, Any]:
    """Deterministic constructive descent + exact w=(C o sigma)^4 stabilization test for m = 7..20 (3^7..3^20)."""
    results = []
    for m in (7, 8, 9, 10, 12, 15, 20):
        M = 3 ** (m - 1)
        tested = 0
        # Deterministic grid of dark-leaf points (a, b, c) with 3 nmid a, 3 nmid b, 3 | c across all residue classes
        for idx_a in range(1, 10):
            a = (3 * idx_a + (1 if idx_a % 2 else 2)) % M
            for idx_b in range(1, 10):
                b = (3 * idx_b + (2 if (idx_a + idx_b) % 2 else 1)) % M
                c = (3 * (idx_a * 7 + idx_b * 13 + m)) % M
                # Permute slots cyclically to test all 3 positions of the divisible coordinate
                for shift in range(3):
                    pt = (a, b, c) if shift == 0 else ((b, c, a) if shift == 1 else (c, a, b))
                    constructive_descent_to_zero(pt[0], pt[1], pt[2], m)
                    tested += 1
        results.append({"m": m, "N": f"3^{m}", "points_verified": tested})
    return {"high_tower_checks": results}


def main() -> int:
    t0 = time.time()
    print("=== A2-L34: Full (Z/NZ)^3 leaf-mod-27 census at mod 27 & mod 81 ===", flush=True)
    full27 = full_census_by_leaf_mod27(27)
    print(f"  mod 27: {full27['total_orbits']} total orbits [{full27['seconds']}s]", flush=True)
    full81 = full_census_by_leaf_mod27(81)
    print(f"  mod 81: {full81['total_orbits']} total orbits [{full81['seconds']}s]", flush=True)

    print("=== A2-L34: Exhaustive reduced census + GAP + point-by-point descent at mod 27, 81, 243 ===", flush=True)
    red27 = reduced_census_div3(3, verify_full_sig=full27["div3_orbits_signature"])
    print(f"  mod 27: {red27['dark_orbit_count']} dark orbits, {red27['dark_points_descent_verified']} pts descent-verified [{red27['seconds']}s]", flush=True)
    red81 = reduced_census_div3(4, verify_full_sig=full81["div3_orbits_signature"])
    print(f"  mod 81: {red81['dark_orbit_count']} dark orbits, {red81['dark_points_descent_verified']} pts descent-verified [{red81['seconds']}s]", flush=True)
    red243 = reduced_census_div3(5, verify_full_sig=None)
    print(f"  mod 243: {red243['dark_orbit_count']} dark orbits, {red243['dark_points_descent_verified']} pts descent-verified [{red243['seconds']}s]", flush=True)

    print("=== A2-L34: Exhaustive all-27 dark leaves at mod 729 (m = 6) ===", flush=True)
    mod729 = verify_all_mod729_dark_leaves()
    print(f"  mod 729: {mod729['total_orbits_checked']} dark orbits ({mod729['total_points_checked']} pts) [{mod729['seconds']}s]", flush=True)

    print("=== A2-L34: High-tower constructive descent m = 7..20 ===", flush=True)
    high_tower = verify_high_tower_constructive_descent()
    for r in high_tower["high_tower_checks"]:
        print(f"  N = {r['N']}: {r['points_verified']} deterministic points verified", flush=True)

    # Strip large signature lists before JSON output
    del full27["div3_orbits_signature"]
    del full81["div3_orbits_signature"]

    out = {
        "card": "A2-L34",
        "firewall": "0 of 19",
        "full_census_mod27": full27,
        "full_census_mod81": full81,
        "reduced_div3_mod27": red27,
        "reduced_div3_mod81": red81,
        "reduced_div3_mod243": red243,
        "all_dark_leaves_mod729": mod729,
        "high_tower": high_tower,
        "total_seconds": round(time.time() - t0, 3),
    }

    payload = json.dumps(out, indent=2, sort_keys=True) + "\n"
    OUT_JSON_PATH.write_text(payload, encoding="utf-8")
    sha = hashlib.sha256(OUT_JSON_PATH.read_bytes()).hexdigest()
    OUT_SHA_PATH.write_text(f"{sha}  {OUT_JSON_PATH.name}\n", encoding="utf-8")
    print(f"WROTE {OUT_JSON_PATH.name} (SHA-256 {sha[:16]}) in {time.time() - t0:.2f}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
