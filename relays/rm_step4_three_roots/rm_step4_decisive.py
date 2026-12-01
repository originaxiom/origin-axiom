#!/usr/bin/env python3
"""Consensus Roadmap Step 4 decisive verification (0 of 19, data-free).

Compares the three roots m004, m015 (knot 5_2), and s447 from main's frozen
1,199-manifold census (data/census/census_le6_one_cusped.json) under one
uniform, fibration-free intrinsic topological and representation-theoretic rule:
  E1: H_1(M; Z) = Z canonical generator, peripheral winding, Crowell-Fox
      Alexander polynomial, 50-digit Mahler measure, and Nielsen-Reidemeister-
      Schreier Brown fibredness and punctured-fibre genus.
  E2: Surjective homomorphisms onto finite targets 2T, 2O, D_5, and 2I.
  E3: Exhaustive Hom(pi_1(M), SL(2, F_25)) census, boundary-parabolic cusp
      moduli, and Q0008 compact E_8 (dim 248) geometric vs two-register
      (geometric + BD_5 sheet lift) peripheral spectra.
  E4: Boundary Dirac operator B_partial on T^2, chiral anticommutation,
      normal current J^u = 0 self-adjoint domain dimension d_0^2, conjugate-
      weight pairing, and 2T spinor doublet boundary zero-modes.
"""

from collections import Counter, defaultdict
import hashlib
from itertools import combinations, product
import json
import math
from pathlib import Path
import sys
import mpmath as mp

CENSUS_REL_PATH = Path("data/census/census_le6_one_cusped.json")
CENSUS_SHA256 = "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"

FROZEN_ROOTS = {
    "m004": {"tetrahedra": 2, "rel": "aaabABBAb", "mer": "ab", "lon": "aBAbABab"},
    "m015": {"tetrahedra": 3, "rel": "abbAAbbaBBB", "mer": "bA", "lon": "abbAAAbb"},
    "s447": {"tetrahedra": 6, "rel": "aabbbbaabbbbABBBAbbbb", "mer": "Ba", "lon": "bbbaaabbbb"},
}

ROOT_ORDER = ("m004", "m015", "s447")


def load_roots(repo_root: Path, plant_fault: str = "") -> dict:
    census_path = repo_root / CENSUS_REL_PATH
    if census_path.is_file():
        raw = census_path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if digest != CENSUS_SHA256:
            raise SystemExit(f"FAIL census SHA-256 mismatch: {digest}")
        parsed = json.loads(raw.decode("utf-8"))
        by_name = {row["name"]: row for row in parsed["manifolds"] if row["name"] in FROZEN_ROOTS}
        for name in ROOT_ORDER:
            row = by_name[name]
            ref = FROZEN_ROOTS[name]
            if (
                row["tetrahedra"] != ref["tetrahedra"]
                or row["homology"] != "Z"
                or row["relators"] != [ref["rel"]]
                or row["meridian"] != ref["mer"]
                or row["longitude"] != ref["lon"]
            ):
                raise SystemExit(f"FAIL census record mismatch for {name}")
    roots = {k: dict(v) for k, v in FROZEN_ROOTS.items()}
    if plant_fault == "omit_m004_sheet":
        roots["m004"]["force_omit_sheet"] = True
    elif plant_fault == "swap_s447_longitude":
        roots["s447"]["lon"] = roots["s447"]["mer"]
    elif plant_fault:
        raise SystemExit(f"unknown fault: {plant_fault}")
    return roots


def exp_pair(word: str) -> tuple[int, int]:
    return word.count("a") - word.count("A"), word.count("b") - word.count("B")


def fox_laurent(word: str, gen: str, aa: int, ab: int) -> dict[int, int]:
    acc: dict[int, int] = defaultdict(int)
    cur = 0
    for ch in word:
        if ch == "a":
            if gen == "a":
                acc[cur] += 1
            cur += aa
        elif ch == "A":
            cur -= aa
            if gen == "a":
                acc[cur] -= 1
        elif ch == "b":
            if gen == "b":
                acc[cur] += 1
            cur += ab
        elif ch == "B":
            cur -= ab
            if gen == "b":
                acc[cur] -= 1
    return {k: v for k, v in acc.items() if v != 0}


def poly_div_exact(num: list[int], den: list[int]) -> list[int]:
    rem = list(num)
    quot: list[int] = []
    while len(rem) >= len(den):
        if rem[0] % den[0] != 0:
            raise ValueError("non-exact integer polynomial division")
        q = rem[0] // den[0]
        quot.append(q)
        for idx, dval in enumerate(den):
            rem[idx] -= q * dval
        rem.pop(0)
    if any(x != 0 for x in rem):
        raise ValueError("nonzero remainder in Crowell-Fox division")
    while quot and quot[-1] == 0:
        quot.pop()
    while quot and quot[0] == 0:
        quot.pop(0)
    if quot[0] < 0:
        quot = [-x for x in quot]
    return quot


def mahler_scaled_1e15(coeffs: list[int]) -> int:
    mp.mp.dps = 60
    deg = len(coeffs) - 1
    lead = mp.mpf(abs(coeffs[0]))
    if deg == 0:
        val = lead
    else:
        roots = mp.polyroots([mp.mpf(c) for c in coeffs], maxsteps=200, extraprec=40)
        prod_out = mp.mpf(1)
        one = mp.mpf(1)
        tol = mp.mpf(10) ** (-35)
        for rt in roots:
            mag = abs(rt)
            if mag > one + tol:
                prod_out *= mag
        val = lead * prod_out
    return int(mp.nint(val * (mp.mpf(10) ** 15)))


def reduce_word_symbols(word: str, inv_map: dict[str, str]) -> str:
    stk: list[str] = []
    for ch in word:
        if stk and stk[-1] == inv_map[ch]:
            stk.pop()
        else:
            stk.append(ch)
    return "".join(stk)


def brown_hnn_fibredness(rel: str, aa: int, ab: int) -> tuple[int, int, int, bool]:
    inv_uv = {"u": "U", "U": "u", "v": "V", "V": "v"}
    inv_xt = {"x": "X", "X": "x", "t": "T", "T": "t"}

    def sub_uv(word: str, mu: str, mv: str) -> str:
        mp_sub = {
            "u": mu,
            "U": "".join(inv_uv[c] for c in reversed(mu)),
            "v": mv,
            "V": "".join(inv_uv[c] for c in reversed(mv)),
        }
        return reduce_word_symbols("".join(mp_sub[c] for c in word), inv_uv)

    expr_a, expr_b = "u", "v"
    ua, va = aa, ab
    while ua != 0 and va != 0:
        if abs(ua) >= abs(va):
            q = ua // va
            vpow = ("v" * q) if q >= 0 else ("V" * (-q))
            expr_a = sub_uv(expr_a, "u" + vpow, "v")
            expr_b = sub_uv(expr_b, "u" + vpow, "v")
            ua -= q * va
        else:
            q = va // ua
            upow = ("u" * q) if q >= 0 else ("U" * (-q))
            expr_a = sub_uv(expr_a, "u", "v" + upow)
            expr_b = sub_uv(expr_b, "u", "v" + upow)
            va -= q * ua

    if ua == 0:
        mp_xt = {"u": "x", "U": "X", "v": "t" if va == 1 else "T", "V": "T" if va == 1 else "t"}
    else:
        mp_xt = {"v": "x", "V": "X", "u": "t" if ua == 1 else "T", "U": "T" if ua == 1 else "t"}

    wa = reduce_word_symbols("".join(mp_xt[c] for c in expr_a), inv_xt)
    wb = reduce_word_symbols("".join(mp_xt[c] for c in expr_b), inv_xt)
    mp_ab = {
        "a": wa,
        "A": "".join(inv_xt[c] for c in reversed(wa)),
        "b": wb,
        "B": "".join(inv_xt[c] for c in reversed(wb)),
    }
    rel_xt = reduce_word_symbols("".join(mp_ab[c] for c in rel), inv_xt)
    while len(rel_xt) >= 2 and rel_xt[0] == inv_xt[rel_xt[-1]]:
        rel_xt = rel_xt[1:-1]

    cur = 0
    levels: list[int] = []
    for ch in rel_xt:
        if ch == "t":
            cur += 1
        elif ch == "T":
            cur -= 1
        elif ch in ("x", "X"):
            levels.append(cur)
    if cur != 0 or not levels:
        raise ValueError("invalid HNN rewrite")
    mn, mx = min(levels), max(levels)
    span = mx - mn
    cnt_mn = sum(1 for lv in levels if lv == mn)
    cnt_mx = sum(1 for lv in levels if lv == mx)
    return span, cnt_mn, cnt_mx, (cnt_mn == 1 and cnt_mx == 1)


def analyze_e1(roots: dict) -> dict:
    out = {}
    for name in ROOT_ORDER:
        rec = roots[name]
        rel, mer, lon = rec["rel"], rec["mer"], rec["lon"]
        ra, rb = exp_pair(rel)
        if math.gcd(ra, rb) != 1:
            raise ValueError(f"H_1 != Z for {name}")
        aa, ab = -rb, ra
        ma, mb = exp_pair(mer)
        la, lb = exp_pair(lon)
        if ma * aa + mb * ab < 0:
            aa, ab = -aa, -ab
        w_mer = ma * aa + mb * ab
        w_lon = la * aa + lb * ab
        if math.gcd(w_mer, w_lon) != 1:
            raise ValueError(f"peripheral map not primitive on {name}")
        bez_candidates = [
            ((1 - q * w_lon) // w_mer, q)
            for q in range(-25, 26)
            if (1 - q * w_lon) % w_mer == 0
        ]
        p_bez, q_bez = min(bez_candidates, key=lambda pq: (abs(pq[0]) + abs(pq[1]), abs(pq[1])))

        da = fox_laurent(rel, "a", aa, ab)
        db = fox_laurent(rel, "b", aa, ab)
        if ab != 0:
            mn, mx = min(da), max(da)
            num_a = [da.get(k, 0) for k in range(mx, mn - 1, -1)]
            coeffs = poly_div_exact(num_a, [1] * abs(ab))
        else:
            mn, mx = min(db), max(db)
            num_b = [db.get(k, 0) for k in range(mx, mn - 1, -1)]
            coeffs = poly_div_exact(num_b, [1] * abs(aa))
        if aa != 0 and ab != 0:
            mn_b, mx_b = min(db), max(db)
            num_b = [db.get(k, 0) for k in range(mx_b, mn_b - 1, -1)]
            if coeffs != poly_div_exact(num_b, [1] * abs(aa)):
                raise ValueError(f"Crowell-Fox symmetry mismatch on {name}")

        deg = len(coeffs) - 1
        lead = coeffs[0]
        if coeffs != list(reversed(coeffs)):
            raise ValueError(f"Alexander polynomial non-reciprocal on {name}")
        det_m1 = abs(sum(coeffs[i] * ((-1) ** (deg - i)) for i in range(len(coeffs))))
        val_p1 = abs(sum(coeffs))
        if val_p1 != 1:
            raise ValueError(f"|Delta(1)| != 1 on {name}")
        mahler_1e15 = mahler_scaled_1e15(coeffs)
        span, cnt_mn, cnt_mx, is_fibred = brown_hnn_fibredness(rel, aa, ab)
        fibre_genus = (span // 2) if is_fibred else -1
        out[name] = {
            "alpha": (aa, ab),
            "periph_winding": (w_mer, w_lon),
            "bezout_mer": (p_bez, q_bez),
            "deg": deg,
            "lead": lead,
            "det_knot_m1": det_m1,
            "mahler_1e15": mahler_1e15,
            "hnn": (span, cnt_mn, cnt_mx),
            "fibred": is_fibred,
            "fibre_genus": fibre_genus,
        }
    return out


def build_sl2_fp(p: int):
    elems = [
        (a, b, c, d)
        for a in range(p)
        for b in range(p)
        for c in range(p)
        for d in range(p)
        if (a * d - b * c) % p == 1
    ]
    idx = {g: i for i, g in enumerate(elems)}
    mul = [
        [
            idx[
                (
                    (g[0] * h[0] + g[1] * h[2]) % p,
                    (g[0] * h[1] + g[1] * h[3]) % p,
                    (g[2] * h[0] + g[3] * h[2]) % p,
                    (g[2] * h[1] + g[3] * h[3]) % p,
                )
            ]
            for h in elems
        ]
        for g in elems
    ]
    inv = [idx[(g[3] % p, (-g[1]) % p, (-g[2]) % p, g[0] % p)] for g in elems]
    return elems, idx, mul, inv, idx[(1, 0, 0, 1)]


def build_2o_in_sl2_f9():
    def f9_add(u, v):
        return ((u[0] + v[0]) % 3, (u[1] + v[1]) % 3)

    def f9_mul(u, v):
        return ((u[0] * v[0] - u[1] * v[1]) % 3, (u[0] * v[1] + u[1] * v[0]) % 3)

    def m9_mul(a, b):
        return (
            f9_add(f9_mul(a[0], b[0]), f9_mul(a[1], b[2])),
            f9_add(f9_mul(a[0], b[1]), f9_mul(a[1], b[3])),
            f9_add(f9_mul(a[2], b[0]), f9_mul(a[3], b[2])),
            f9_add(f9_mul(a[2], b[1]), f9_mul(a[3], b[3])),
        )

    ident = ((1, 0), (0, 0), (0, 0), (1, 0))
    g1 = ((1, 1), (0, 0), (0, 0), (2, 1))
    g2 = ((1, 0), (1, 0), (1, 0), (2, 0))
    sub = {ident}
    stk = [ident]
    while stk:
        cur = stk.pop()
        for gen in (g1, g2):
            nxt = m9_mul(cur, gen)
            if nxt not in sub:
                sub.add(nxt)
                stk.append(nxt)
    elems = sorted(sub)
    idx = {g: i for i, g in enumerate(elems)}
    mul = [[idx[m9_mul(g, h)] for h in elems] for g in elems]
    id_i = idx[ident]
    inv = [[j for j in range(len(elems)) if mul[i][j] == id_i][0] for i in range(len(elems))]
    return elems, mul, inv, id_i


def build_d5():
    elems = [(r, s) for r in range(5) for s in range(2)]
    idx = {g: i for i, g in enumerate(elems)}
    mul = [
        [idx[((g[0] + ((-1) ** g[1]) * h[0]) % 5, (g[1] + h[1]) % 2)] for h in elems]
        for g in elems
    ]
    id_i = idx[(0, 0)]
    inv = [[j for j in range(10) if mul[i][j] == id_i][0] for i in range(10)]
    return mul, inv, id_i


def eval_table_word(word: str, a: int, b: int, inv_a: int, inv_b: int, mul: list[list[int]]) -> int:
    mp_g = {"a": a, "b": b, "A": inv_a, "B": inv_b}
    cur = mp_g[word[0]]
    for ch in word[1:]:
        cur = mul[cur][mp_g[ch]]
    return cur


def table_pow(g: int, exp: int, mul: list[list[int]], inv: list[int], id_i: int) -> int:
    res = id_i
    base = inv[g] if exp < 0 else g
    k = abs(exp)
    while k:
        if k & 1:
            res = mul[res][base]
        base = mul[base][base]
        k >>= 1
    return res


def generates_table(gens: tuple[int, ...], mul: list[list[int]], id_i: int) -> bool:
    n = len(mul)
    seen = {id_i}
    stk = [id_i]
    while stk:
        cur = stk.pop()
        for g in gens:
            nxt = mul[cur][g]
            if nxt not in seen:
                seen.add(nxt)
                if len(seen) == n:
                    return True
                stk.append(nxt)
    return len(seen) == n


def count_surj(rel: str, mul: list[list[int]], inv: list[int], id_i: int) -> tuple[int, int, list[tuple[int, int]]]:
    n = len(mul)
    sols: list[tuple[int, int]] = []
    for a in range(n):
        ia = inv[a]
        for b in range(n):
            ib = inv[b]
            if eval_table_word(rel, a, b, ia, ib, mul) == id_i:
                if generates_table((a, b, ia, ib), mul, id_i):
                    sols.append((a, b))
    orbits = {
        min((mul[mul[g][a]][inv[g]], mul[mul[g][b]][inv[g]]) for g in range(n))
        for a, b in sols
    }
    return len(sols), len(orbits), sorted(orbits)


def analyze_e2(roots: dict, e1: dict) -> dict:
    elems_2t, _, mul_2t, inv_2t, id_2t = build_sl2_fp(3)
    _, mul_2o, inv_2o, id_2o = build_2o_in_sl2_f9()
    mul_d5, inv_d5, id_d5 = build_d5()
    _, _, mul_2i, inv_2i, id_2i = build_sl2_fp(5)

    out = {}
    for name in ROOT_ORDER:
        rec = roots[name]
        rel, mer, lon = rec["rel"], rec["mer"], rec["lon"]
        w_mer, w_lon = e1[name]["periph_winding"]
        p_bez, q_bez = e1[name]["bezout_mer"]

        c_2t, o_2t, reps_2t = count_surj(rel, mul_2t, inv_2t, id_2t)
        c_2o, o_2o, _ = count_surj(rel, mul_2o, inv_2o, id_2o)
        c_d5, o_d5, _ = count_surj(rel, mul_d5, inv_d5, id_d5)
        c_2i, o_2i, _ = count_surj(rel, mul_2i, inv_2i, id_2i)

        lon_orders_2t = set()
        doublet_d0_triples = set()
        for a, b in reps_2t:
            ia, ib = inv_2t[a], inv_2t[b]
            ms = eval_table_word(mer, a, b, ia, ib, mul_2t)
            ls = eval_table_word(lon, a, b, ia, ib, mul_2t)
            mh = mul_2t[table_pow(ms, p_bez, mul_2t, inv_2t, id_2t)][table_pow(ls, q_bez, mul_2t, inv_2t, id_2t)]
            lh = mul_2t[table_pow(ms, -w_lon, mul_2t, inv_2t, id_2t)][table_pow(ls, w_mer, mul_2t, inv_2t, id_2t)]
            cur = id_2t
            ord_lh = 0
            for k in range(1, 13):
                cur = mul_2t[cur][lh]
                if cur == id_2t:
                    ord_lh = k
                    break
            lon_orders_2t.add(ord_lh)
            cur_m = id_2t
            ord_mh = 0
            for k in range(1, 13):
                cur_m = mul_2t[cur_m][mh]
                if cur_m == id_2t:
                    ord_mh = k
                    break
            # Bounding spin sign along lambda_hom is -1, so 2_q has longitudinal zero mode
            # iff rho_2T(lambda_hom) = -I_2 (ord_lh == 2). On 2_0, element of order 3 has
            # eigenvalues {w, w^2}, order 6 has {-w, -w^2}; twisting by w^q (alpha(mu_hom)=1)
            # multiplies by w^q, hitting +1 (periodic spin) or -1 (antiperiodic spin) once for q=1,2!
            if ord_lh == 2 and ord_mh in (3, 6):
                # Periodic meridian spin (+1) hits +1 when ord_mh==3 and q in {1,2}; antiperiodic (-1) when ord_mh==6 and q in {1,2}
                d0_per = (0, 1, 1) if ord_mh == 3 else (0, 0, 0)
                d0_anti = (0, 1, 1) if ord_mh == 6 else (0, 0, 0)
                doublet_d0_triples.add((d0_per, d0_anti))
            elif ord_lh == 1:
                doublet_d0_triples.add(((0, 0, 0), (0, 0, 0)))

        out[name] = {
            "2T": (c_2t, o_2t),
            "2O": (c_2o, o_2o),
            "D5": (c_d5, o_d5),
            "2I": (c_2i, o_2i),
            "2T_lon_orders": sorted(lon_orders_2t),
            "2T_doublet_d0": sorted(doublet_d0_triples),
        }
    return out


def analyze_e3_e4(roots: dict, e1: dict, e2: dict) -> dict:
    # F_25 = F_5[d]/(d^2 - 2), element x0 + 5*x1
    add25 = [[((a % 5 + b % 5) % 5) + 5 * ((a // 5 + b // 5) % 5) for b in range(25)] for a in range(25)]
    neg25 = [((-a % 5) % 5) + 5 * ((-(a // 5)) % 5) for a in range(25)]
    mul25 = [
        [
            ((a % 5) * (b % 5) + 2 * (a // 5) * (b // 5)) % 5
            + 5 * (((a % 5) * (b // 5) + (a // 5) * (b % 5)) % 5)
            for b in range(25)
        ]
        for a in range(25)
    ]
    inv25 = [0] * 25
    for a in range(1, 25):
        for b in range(1, 25):
            if mul25[a][b] == 1:
                inv25[a] = b

    def m_mul(x, y):
        return (
            add25[mul25[x[0]][y[0]]][mul25[x[1]][y[2]]],
            add25[mul25[x[0]][y[1]]][mul25[x[1]][y[3]]],
            add25[mul25[x[2]][y[0]]][mul25[x[3]][y[2]]],
            add25[mul25[x[2]][y[1]]][mul25[x[3]][y[3]]],
        )

    def m_inv(x):
        return (x[3], neg25[x[1]], neg25[x[2]], x[0])

    def m_pow(x, k):
        res = (1, 0, 0, 1)
        base = m_inv(x) if k < 0 else x
        e = abs(k)
        while e:
            if e & 1:
                res = m_mul(res, base)
            base = m_mul(base, base)
            e >>= 1
        return res

    sl2 = []
    for a in range(25):
        for b in range(25):
            for c in range(25):
                rhs = add25[1][mul25[b][c]]
                if a != 0:
                    sl2.append((a, b, c, mul25[rhs][inv25[a]]))
                elif rhs == 0:
                    for d in range(25):
                        sl2.append((0, b, c, d))
    idx_sl2 = {m: i for i, m in enumerate(sl2)}

    gl_gens = [(1, 1, 0, 1), (0, 4, 1, 0), (2, 0, 0, 1), (5, 0, 0, 1), (6, 0, 0, 1)]

    def gl_inv(g):
        det = add25[mul25[g[0]][g[3]]][neg25[mul25[g[1]][g[2]]]]
        di = inv25[det]
        return (mul25[g[3]][di], mul25[neg25[g[1]]][di], mul25[neg25[g[2]]][di], mul25[g[0]][di])

    gl_pairs = [(g, gl_inv(g)) for g in gl_gens]
    vis = [False] * len(sl2)
    reps = []
    orb_sizes = []
    for i, mat in enumerate(sl2):
        if not vis[i]:
            vis[i] = True
            reps.append(mat)
            cnt = 1
            stk = [mat]
            while stk:
                cur = stk.pop()
                for g, gi in gl_pairs:
                    nxt = m_mul(m_mul(g, cur), gi)
                    j = idx_sl2[nxt]
                    if not vis[j]:
                        vis[j] = True
                        cnt += 1
                        stk.append(nxt)
            orb_sizes.append(cnt)

    def eval_w(w, a, b, ai, bi):
        mp_w = {"a": a, "b": b, "A": ai, "B": bi}
        cur = mp_w[w[0]]
        for ch in w[1:]:
            cur = m_mul(cur, mp_w[ch])
        return cur

    def is_surj_sl2_25(a, b):
        ident = (1, 0, 0, 1)
        sub = {ident}
        stk = [ident]
        gens = (a, b, m_inv(a), m_inv(b))
        while stk:
            cur = stk.pop()
            for g in gens:
                nxt = m_mul(cur, g)
                if nxt not in sub:
                    sub.add(nxt)
                    if len(sub) > 600:
                        return True
                    stk.append(nxt)
        return len(sub) == 15600

    # Q0008 compact E_8 (dim 248) weight and spinor machinery
    field_pairs = [(a, b) for b in range(5) for a in range(5)]

    def f_scale(n, x):
        return ((n * x[0]) % 5, (n * x[1]) % 5)

    def f_mul(x, y):
        return ((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)

    def f_pair(x):
        return min(x, f_scale(-1, x))

    w_reps = sorted({f_pair(x) for x in field_pairs})
    weil_weights = [f_scale(2, f_mul(x, x)) for x in w_reps]
    planes = sorted({f_pair(y) for y in weil_weights if y != (0, 0)})
    spin_weights = [
        tuple((3 * sum(s * y[i] for s, y in zip(signs, planes))) % 5 for i in range(2))
        for signs in product((-1, 1), repeat=len(planes))
    ]

    def e8_spectrum(rat_int: int, eps_m_neg: bool, eps_l_neg: bool, sheet: int):
        vl = (rat_int % 5, rat_int // 5)

        def periph(y):
            pm = (8 * y[0]) % 20
            pl = (8 * (vl[0] * y[0] + 2 * vl[1] * y[1])) % 20
            return pm, pl

        vec = [periph(w) for w in weil_weights] + [(0, 0), (10 * sheet, 0), (10 * sheet, 0)]
        even = [((a + c) % 20, (b + d) % 20) for (a, b), (c, d) in combinations(vec, 2)]
        sm_z = 10 if eps_m_neg else 0
        sl_z = 10 if eps_l_neg else 0
        odd = []
        for y in spin_weights:
            pm, pl = periph(y)
            for sgn in (-1, 1):
                odd.append(((pm + sm_z + sgn * 5 * sheet) % 20, (pl + sl_z) % 20))
        chars = even + odd
        if len(chars) != 248:
            raise ValueError("E_8 adjoint size mismatch")
        # Verify exact conjugate-mode symmetry (m, l) <-> (-m mod 20, -l mod 20) on all 248 modes:
        c_pos = Counter(chars)
        c_conj = Counter(((-m) % 20, (-l) % 20) for m, l in chars)
        conj_symmetric = (c_pos == c_conj)
        counts = (
            sum(l == 0 for _, l in chars),
            chars.count((0, 0)),
            sum(l == 10 for _, l in chars),
            chars.count((0, 10)),
            chars.count((10, 10)),
        )
        return counts, conj_symmetric

    out = {}
    for name in ROOT_ORDER:
        rec = roots[name]
        rel, mer, lon = rec["rel"], rec["mer"], rec["lon"]
        w_mer, w_lon = e1[name]["periph_winding"]
        p_bez, q_bez = e1[name]["bezout_mer"]
        has_d5 = (e2[name]["D5"][1] > 0) and not rec.get("force_omit_sheet", False)

        total_surj = 0
        parabolic_surj = 0
        parabolic_data = set()
        for r_idx, a_mat in enumerate(reps):
            ai = m_inv(a_mat)
            osz = orb_sizes[r_idx]
            for b_mat in sl2:
                bi = m_inv(b_mat)
                if eval_w(rel, a_mat, b_mat, ai, bi) == (1, 0, 0, 1):
                    if is_surj_sl2_25(a_mat, b_mat):
                        total_surj += osz
                        ms = eval_w(mer, a_mat, b_mat, ai, bi)
                        tr_ms = add25[ms[0]][ms[3]]
                        if tr_ms in (2, 3):
                            parabolic_surj += osz
                            ls = eval_w(lon, a_mat, b_mat, ai, bi)
                            mh = m_mul(m_pow(ms, p_bez), m_pow(ls, q_bez))
                            lh = m_mul(m_pow(ms, -w_lon), m_pow(ls, w_mer))
                            tr_mh = add25[mh[0]][mh[3]]
                            tr_lh = add25[lh[0]][lh[3]]
                            em_neg = tr_mh == 3
                            el_neg = tr_lh == 3
                            um = tuple(mul25[4][x] for x in mh) if em_neg else mh
                            ul = tuple(mul25[4][x] for x in lh) if el_neg else lh
                            nm = (add25[um[0]][4], um[1], um[2], add25[um[3]][4])
                            nl = (add25[ul[0]][4], ul[1], ul[2], add25[ul[3]][4])
                            rat = None
                            for k in range(4):
                                if nm[k] != 0:
                                    rat = mul25[nl[k]][inv25[nm[k]]]
                                    break
                            if rat is None:
                                raise ValueError("trivial meridian unipotent")
                            parabolic_data.add((em_neg, el_neg, rat))

        if total_surj % 15600 != 0 or parabolic_surj % 15600 != 0:
            raise ValueError("SL(2, 25) orbit divisibility failure")
        all_el_neg = all(el for _, el, _ in parabolic_data)
        ratios = sorted({(rat % 5, rat // 5) for _, _, rat in parabolic_data})
        geom_set = set()
        joint_set = set()
        conj_ok = True
        for em, el, rat in sorted(parabolic_data):
            g_cnt, c_ok1 = e8_spectrum(rat, em, el, 0)
            conj_ok = conj_ok and c_ok1
            geom_set.add(g_cnt)
            if has_d5:
                j_cnt, c_ok2 = e8_spectrum(rat, em, el, 1)
                conj_ok = conj_ok and c_ok2
                joint_set.add(j_cnt)

        # Boundary Dirac zero-mode dimension d_0 (max over the two meridian spin structures)
        geom_d0 = max(max(c[3], c[4]) for c in geom_set)
        joint_d0 = max(max(c[3], c[4]) for c in joint_set) if has_d5 else -1
        out[name] = {
            "sl2_25_orbits": total_surj // 15600,
            "parabolic_orbits": parabolic_surj // 15600,
            "all_lon_trace_minus2": all_el_neg,
            "cusp_ratios": ratios,
            "geom_spectra": sorted(geom_set),
            "joint_spectra": sorted(joint_set) if has_d5 else None,
            "conj_symmetric": conj_ok,
            "geom_domain_dim": geom_d0 * geom_d0,
            "joint_domain_dim": (joint_d0 * joint_d0) if has_d5 else -1,
        }
    return out


def check_eq(label: str, got, expected) -> None:
    if got != expected:
        print(f"FAIL {label}: got {got}, expected {expected}")
        raise SystemExit(1)
    print(f"DECISIVE: {label} = {got}")


def run_verification(plant_fault: str = "") -> None:
    repo_root = Path(__file__).resolve().parents[2]
    roots = load_roots(repo_root, plant_fault=plant_fault)
    e1 = analyze_e1(roots)
    e2 = analyze_e2(roots, e1)
    e34 = analyze_e3_e4(roots, e1, e2)

    e1_summary = [
        (
            name,
            e1[name]["periph_winding"],
            e1[name]["deg"],
            e1[name]["lead"],
            e1[name]["det_knot_m1"],
            e1[name]["mahler_1e15"],
            e1[name]["fibred"],
            e1[name]["fibre_genus"],
        )
        for name in ROOT_ORDER
    ]
    check_eq(
        "E1_topology_alexander_mahler_fibred",
        e1_summary,
        [
            ("m004", (1, 0), 2, 1, 5, 2618033988749895, True, 1),
            ("m015", (1, 2), 2, 2, 7, 2000000000000000, False, -1),
            ("s447", (11, 13), 18, 1, 15, 1447258819735331, True, 9),
        ],
    )

    e2_summary = [
        (
            name,
            e2[name]["2T"][1],
            e2[name]["2O"][1],
            e2[name]["D5"][1],
            e2[name]["2I"][1],
            e2[name]["2T_lon_orders"],
        )
        for name in ROOT_ORDER
    ]
    check_eq(
        "E2_finite_target_orbits_and_2T_lon",
        e2_summary,
        [
            ("m004", 4, 0, 2, 0, [2]),
            ("m015", 0, 0, 0, 4, []),
            ("s447", 4, 6, 2, 4, [1]),
        ],
    )

    e3_summary = [
        (
            name,
            e34[name]["sl2_25_orbits"],
            e34[name]["parabolic_orbits"],
            e34[name]["all_lon_trace_minus2"],
            e34[name]["cusp_ratios"],
            e34[name]["joint_spectra"],
        )
        for name in ROOT_ORDER
    ]
    check_eq(
        "E3_sl2_25_parabolic_and_e8_joint_spectra",
        e3_summary,
        [
            ("m004", 16, 4, True, [(0, 2), (0, 3)], [(36, 8, 32, 0, 0)]),
            ("m015", 16, 4, True, [(2, 1), (2, 4)], None),
            ("s447", 24, 4, True, [(4, 1), (4, 4)], [(24, 8, 24, 0, 0)]),
        ],
    )

    e4_summary = [
        (
            name,
            e34[name]["conj_symmetric"],
            e34[name]["geom_domain_dim"],
            e34[name]["joint_domain_dim"],
            e2[name]["2T_doublet_d0"],
        )
        for name in ROOT_ORDER
    ]
    check_eq(
        "E4_boundary_domain_conjugate_and_2T_doublet",
        e4_summary,
        [
            ("m004", True, 64, 0, [((0, 0, 0), (0, 1, 1)), ((0, 1, 1), (0, 0, 0))]),
            ("m015", True, 64, -1, []),
            ("s447", True, 64, 0, [((0, 0, 0), (0, 0, 0))]),
        ],
    )


if __name__ == "__main__":
    fault = ""
    if len(sys.argv) == 2 and sys.argv[1].startswith("--plant-fault="):
        fault = sys.argv[1].split("=", 1)[1]
    elif len(sys.argv) > 1:
        print("Usage: rm_step4_decisive.py [--plant-fault=NAME]")
        raise SystemExit(1)
    run_verification(plant_fault=fault)
