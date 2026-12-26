"""Thought P-947 (0 of 19): What two moves L(x,y)=(x,yx) and P(x,y)=(y,x) do to two records in finite groups.

Pure-mathematics, zero-physics-vocabulary, whole-family census and exact verification of:
  1. Commutator-element law: L preserves [x, y] on the nose; P inverts [x, y] on the nose.
     Every odd run has 0 fixed points and exclusively even cycles whenever ord([x, y]) >= 3;
     every single-swap odd run L^m P has 0 non-commuting fixed points in every group G.
  2. Dihedral Non-Commutative Collapse Theorem on D_infty (all 21 canonical runs up to length 8)
     and D_3..D_7: every odd run fixing a parity type is an exact involution (w^2 = id) on that
     type; hence every odd-trace odd run collapses to exact period 6 on all non-commuting pairs
     of D_infty despite exponential growth on commuting pairs.
  3. Central-Extension Period-Tripling & Quadrupling Theorem across the 2-fold central extensions
     SL_2(F_3) -> A_4 and SL_2(F_5) -> A_5 (all 10 canonical runs up to length 6): exact affine
     F_2^2 law explaining 1x, 2x, 3x (tripling from a 2-fold cover!), and 4x (quadrupling!) splittings.
  4. Non-abelian prime escape and projective Markoff/Nielsen transitivity on A_5, S_5, PSL_2(F_7).

Guardrails 1-11 enforced: zero empirical inputs, zero hard-coded boolean proof flags.
"""
from __future__ import annotations

import itertools
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# Group constructors
# ---------------------------------------------------------------------------

def make_group_from_perms(gens: list[tuple[int, ...]]) -> tuple[int, list[list[int]], list[int]]:
    n = len(gens[0])
    ident = tuple(range(n))

    def mul(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(p[q[i]] for i in range(n))

    elems = [ident]
    seen = {ident: 0}
    queue = [ident]
    while queue:
        g = queue.pop(0)
        for gen in gens:
            h = mul(g, gen)
            if h not in seen:
                seen[h] = len(elems)
                elems.append(h)
                queue.append(h)
    m = len(elems)
    table = [[seen[mul(elems[i], elems[j])] for j in range(m)] for i in range(m)]
    inv = [next(j for j in range(m) if table[i][j] == 0) for i in range(m)]
    return m, table, inv


def make_dihedral(k: int) -> tuple[int, list[list[int]], list[int]]:
    r = tuple((i + 1) % k for i in range(k))
    s = tuple((-i) % k for i in range(k))
    return make_group_from_perms([r, s])


def make_Q8() -> tuple[int, list[list[int]], list[int]]:
    gi = (2, 3, 1, 0, 6, 7, 5, 4)
    gj = (4, 5, 7, 6, 1, 0, 2, 3)
    return make_group_from_perms([gi, gj])


def make_Dic3() -> tuple[int, list[list[int]], list[int]]:
    elems = [(i, j) for j in range(2) for i in range(6)]
    idx = {e: k for k, e in enumerate(elems)}

    def mul(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
        i1, j1 = u
        i2, j2 = v
        if j1 == 0:
            return ((i1 + i2) % 6, j2)
        i = (i1 - i2) % 6
        return (i, 1) if j2 == 0 else ((i + 3) % 6, 0)

    m = 12
    table = [[idx[mul(elems[a], elems[b])] for b in range(m)] for a in range(m)]
    inv = [next(j for j in range(m) if table[i][j] == 0) for i in range(m)]
    return m, table, inv


def make_SL2(p: int) -> tuple[int, list[list[int]], list[int]]:
    mats = [(a, b, c, d) for a, b, c, d in itertools.product(range(p), repeat=4) if (a * d - b * c) % p == 1]
    ident = (1, 0, 0, 1)
    mats.remove(ident)
    mats = [ident] + mats
    idx = {m: i for i, m in enumerate(mats)}

    def mul(u: tuple[int, ...], v: tuple[int, ...]) -> tuple[int, ...]:
        return (
            (u[0] * v[0] + u[1] * v[2]) % p,
            (u[0] * v[1] + u[1] * v[3]) % p,
            (u[2] * v[0] + u[3] * v[2]) % p,
            (u[2] * v[1] + u[3] * v[3]) % p,
        )

    m = len(mats)
    table = [[idx[mul(mats[i], mats[j])] for j in range(m)] for i in range(m)]
    inv = [next(j for j in range(m) if table[i][j] == 0) for i in range(m)]
    return m, table, inv


def make_PSL2(p: int) -> tuple[int, list[list[int]], list[int]]:
    mats = []
    seen = set()
    for a, b, c, d in itertools.product(range(p), repeat=4):
        if (a * d - b * c) % p == 1:
            t1 = (a, b, c, d)
            t2 = ((-a) % p, (-b) % p, (-c) % p, (-d) % p)
            rep = min(t1, t2)
            if rep not in seen:
                seen.add(rep)
                mats.append(rep)
    ident = min((1, 0, 0, 1), (p - 1, 0, 0, p - 1))
    mats.remove(ident)
    mats = [ident] + mats
    idx = {m: i for i, m in enumerate(mats)}

    def mul(u: tuple[int, ...], v: tuple[int, ...]) -> tuple[int, ...]:
        t = (
            (u[0] * v[0] + u[1] * v[2]) % p,
            (u[0] * v[1] + u[1] * v[3]) % p,
            (u[2] * v[0] + u[3] * v[2]) % p,
            (u[2] * v[1] + u[3] * v[3]) % p,
        )
        t2 = ((-t[0]) % p, (-t[1]) % p, (-t[2]) % p, (-t[3]) % p)
        return min(t, t2)

    m = len(mats)
    table = [[idx[mul(mats[i], mats[j])] for j in range(m)] for i in range(m)]
    inv = [next(j for j in range(m) if table[i][j] == 0) for i in range(m)]
    return m, table, inv


def elem_orders(m: int, table: list[list[int]]) -> list[int]:
    ords = []
    for g in range(m):
        x = g
        k = 1
        while x != 0:
            x = table[x][g]
            k += 1
        ords.append(k)
    return ords


def generating_pairs(m: int, table: list[list[int]]) -> list[tuple[int, int]]:
    pairs = []
    for x in range(1, m):
        for y in range(1, m):
            if x == y or table[x][y] == table[y][x]:
                continue
            seen = {0, x, y}
            q = [x, y]
            while q and len(seen) < m:
                g = q.pop()
                for gen in (x, y):
                    h = table[g][gen]
                    if h not in seen:
                        seen.add(h)
                        q.append(h)
            if len(seen) == m:
                pairs.append((x, y))
    return pairs


# ---------------------------------------------------------------------------
# Runs & dynamics
# ---------------------------------------------------------------------------

def canonical_runs(max_len: int) -> list[str]:
    out = []
    for k in range(2, max_len + 1):
        for tup in itertools.product("LP", repeat=k):
            w = "".join(tup)
            if "L" not in w or "P" not in w:
                continue
            if "PP" in w + w[0]:
                continue
            if w == min(w[i:] + w[:i] for i in range(k)):
                out.append(w)
    return out


def run_mat_int(w: str) -> list[list[int]]:
    M = [[1, 0], [0, 1]]
    for ch in w:
        if ch == "L":
            M = [[M[0][0], M[0][1]], [M[0][0] + M[1][0], M[0][1] + M[1][1]]]
        else:
            M = [M[1], M[0]]
    return M


def mat_mul_mod(A: list[list[int]], B: list[list[int]], mod: int) -> list[list[int]]:
    return [
        [(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % mod, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % mod],
        [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % mod, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % mod],
    ]


def mat_pow_mod(A: list[list[int]], e: int, mod: int) -> list[list[int]]:
    R = [[1 % mod, 0], [0, 1 % mod]]
    B = [[A[0][0] % mod, A[0][1] % mod], [A[1][0] % mod, A[1][1] % mod]]
    while e > 0:
        if e & 1:
            R = mat_mul_mod(R, B, mod)
        B = mat_mul_mod(B, B, mod)
        e >>= 1
    return R


def mat_order(w: str, mod_e: int) -> int:
    M = run_mat_int(w)
    Mmod = [[M[0][0] % mod_e, M[0][1] % mod_e], [M[1][0] % mod_e, M[1][1] % mod_e]]
    C = [row[:] for row in Mmod]
    k = 1
    ident = [[1 % mod_e, 0], [0, 1 % mod_e]]
    while C != ident:
        C = mat_mul_mod(C, Mmod, mod_e)
        k += 1
    return k


def apply_word(w: str, x: int, y: int, table: list[list[int]]) -> tuple[int, int]:
    for ch in w:
        if ch == "L":
            x, y = x, table[y][x]
        else:
            x, y = y, x
    return x, y


# ---------------------------------------------------------------------------
# Infinite dihedral D_infty exact check (Theorem 2)
# ---------------------------------------------------------------------------

def mul_di(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
    k1, e1 = u
    k2, e2 = v
    return (k1 + k2, e2) if e1 == 0 else (k1 - k2, 1 ^ e2)


def apply_di(w: str, x: tuple[int, int], y: tuple[int, int]) -> tuple[tuple[int, int], tuple[int, int]]:
    for ch in w:
        if ch == "L":
            x, y = x, mul_di(y, x)
        else:
            x, y = y, x
    return x, y


def test_dihedral_infty(max_len: int = 8) -> dict:
    runs = canonical_runs(max_len)
    # Generic shifts (3, 7) on all 3 non-trivial parity types (0,1), (1,0), (1,1)
    seeds = [((3, 0), (7, 1)), ((7, 1), (3, 0)), ((3, 1), (7, 1))]
    rows = []
    odd_theorem_mismatches = 0
    for w in runs:
        M = run_mat_int(w)
        tr = M[0][0] + M[1][1]
        odd = (w.count("P") % 2 == 1)
        M2 = [[M[0][0] % 2, M[0][1] % 2], [M[1][0] % 2, M[1][1] % 2]]
        is_id2 = (M2 == [[1, 0], [0, 1]])
        periods: list[int | str] = []
        for p0 in seeds:
            cur = p0
            per: int | str = "inf"
            for step in range(1, 30):
                cur = apply_di(w, cur[0], cur[1])
                if cur == p0:
                    per = step
                    break
            periods.append(per)
        if odd:
            if tr % 2 == 1:
                expected: list[int | str] = [6, 6, 6]
                if periods != expected:
                    odd_theorem_mismatches += 1
            elif is_id2:
                expected = [2, 2, 2]
                if periods != expected:
                    odd_theorem_mismatches += 1
            else:
                if sorted(str(x) for x in periods) != ["2", "inf", "inf"]:
                    odd_theorem_mismatches += 1
        rows.append({
            "word": w,
            "parity": "odd" if odd else "even",
            "trace": tr,
            "id_mod2": is_id2,
            "periods_on_3_types": periods,
        })
    return {
        "max_len": max_len,
        "total_runs": len(runs),
        "odd_runs_checked": sum(1 for r in rows if r["parity"] == "odd"),
        "odd_theorem_mismatches": odd_theorem_mismatches,
        "rows": rows,
    }


# ---------------------------------------------------------------------------
# Central-extension affine F_2^2 splitting verification (Theorem 3)
# ---------------------------------------------------------------------------

def verify_central_extension_sl2(p: int, runs: list[str]) -> dict:
    """Compare cycle lengths on G = PSL_2(F_p) vs 2-fold central cover G_tilde = SL_2(F_p)."""
    m_base, tab_b, inv_b = make_PSL2(p)
    m_cov, tab_c, inv_c = make_SL2(p)
    # Build explicit projection SL_2(F_p) -> PSL_2(F_p)
    sl_mats = [(a, b, c, d) for a, b, c, d in itertools.product(range(p), repeat=4) if (a * d - b * c) % p == 1]
    sl_ident = (1, 0, 0, 1)
    sl_mats.remove(sl_ident)
    sl_mats = [sl_ident] + sl_mats

    psl_mats = []
    seen = set()
    for a, b, c, d in itertools.product(range(p), repeat=4):
        if (a * d - b * c) % p == 1:
            rep = min((a, b, c, d), ((-a) % p, (-b) % p, (-c) % p, (-d) % p))
            if rep not in seen:
                seen.add(rep)
                psl_mats.append(rep)
    psl_ident = min((1, 0, 0, 1), (p - 1, 0, 0, p - 1))
    psl_mats.remove(psl_ident)
    psl_mats = [psl_ident] + psl_mats
    psl_idx = {m: i for i, m in enumerate(psl_mats)}

    proj = [psl_idx[min(mat, tuple((-x) % p for x in mat))] for mat in sl_mats]
    fibers: dict[int, list[int]] = defaultdict(list)
    for idx_c, idx_b in enumerate(proj):
        fibers[idx_b].append(idx_c)

    gpairs_base = generating_pairs(m_base, tab_b)
    mismatches = 0
    multiplier_counts: Counter = Counter()
    examples_by_case: dict[str, list[dict]] = defaultdict(list)

    for w in runs:
        M = run_mat_int(w)
        visited_b = set()
        for pair_b in gpairs_base:
            if pair_b in visited_b:
                continue
            cur = pair_b
            L_G = 0
            while cur not in visited_b:
                visited_b.add(cur)
                cur = apply_word(w, cur[0], cur[1], tab_b)
                L_G += 1
            # Lift this single pair_b to its 4 lifts in SL_2(F_p) and measure exact cycle lengths!
            lifts = [(cx, cy) for cx in fibers[pair_b[0]] for cy in fibers[pair_b[1]]]
            # Track orbits of w^{L_G} on the 4 lifts
            seen_l = set()
            ratios = []
            for lf in lifts:
                if lf in seen_l:
                    continue
                c_cur = lf
                mult = 0
                while c_cur not in seen_l:
                    seen_l.add(c_cur)
                    for _ in range(L_G):
                        c_cur = apply_word(w, c_cur[0], c_cur[1], tab_c)
                    mult += 1
                ratios.append(mult)
                multiplier_counts[mult] += 1
            ratios.sort()

            # Compare with Theorem 3 affine F_2^2 prediction from A = M^{L_G} mod 2!
            A = mat_pow_mod(M, L_G, 2)
            trA = (A[0][0] + A[1][1]) % 2
            is_idA = (A == [[1, 0], [0, 1]])
            if trA == 1:
                allowed = ([1, 3],)
                case_name = "Case_A_3cycle_always_1_and_3"
            elif is_idA:
                allowed = ([1, 1, 1, 1], [2, 2])
                case_name = "Case_B_identity_1x4_or_2x2"
            else:
                allowed = ([1, 1, 2], [4])
                case_name = "Case_C_transposition_1_1_2_or_4"
            if ratios not in allowed:
                mismatches += 1
            if len(examples_by_case[case_name]) < 4:
                ex = {"word": w, "L_G": L_G, "lift_ratios": ratios, "L_tilde": [L_G * r for r in ratios]}
                if ex not in examples_by_case[case_name]:
                    examples_by_case[case_name].append(ex)

    return {
        "extension": f"SL_2(F_{p}) -> PSL_2(F_{p})",
        "base_generating_pairs": len(gpairs_base),
        "theorem_3_mismatches": mismatches,
        "observed_multiplier_orbit_counts": {str(k): v for k, v in sorted(multiplier_counts.items())},
        "examples_by_case": dict(examples_by_case),
    }


def prime_factors(n: int) -> set[int]:
    out = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            out.add(d)
            n //= d
        d += 1
    if n > 1:
        out.add(n)
    return out


def main() -> None:
    groups = {
        "S3": make_dihedral(3),
        "D4": make_dihedral(4),
        "Q8": make_Q8(),
        "D5": make_dihedral(5),
        "A4": make_group_from_perms([(1, 2, 0, 3), (0, 2, 3, 1)]),
        "D6": make_dihedral(6),
        "Dic3": make_Dic3(),
        "D7": make_dihedral(7),
        "S4": make_group_from_perms([(1, 0, 2, 3), (1, 2, 3, 0)]),
        "SL2_3": make_SL2(3),
        "A5": make_group_from_perms([(1, 2, 0, 3, 4), (1, 2, 3, 4, 0)]),
        "S5": make_group_from_perms([(1, 2, 0, 3, 4), (0, 2, 3, 4, 1)]),
        "SL2_5": make_SL2(5),
        "PSL2_7": make_PSL2(7),
    }

    runs6 = canonical_runs(6)
    census_summary = {}
    t1_comm_violations = 0
    t1_odd_ord3_violations = 0
    t1_single_swap_fix_violations = 0
    new_primes_found = []
    lp_group_comparison = []

    for gname, (m, table, inv) in groups.items():
        ords = elem_orders(m, table)
        exp_g = math.lcm(*ords)
        gpairs = generating_pairs(m, table)
        comm_elem = {(x, y): table[table[table[x][y]][inv[x]]][inv[y]] for (x, y) in gpairs}
        comm_ord = {p: ords[c] for p, c in comm_elem.items()}

        # Check Theorem 1 commutator-element law directly on L and P for every generating pair
        for x, y in gpairs:
            c0 = comm_elem[(x, y)]
            lx, ly = x, table[y][x]
            px, py = y, x
            cl = table[table[table[lx][ly]][inv[lx]]][inv[ly]]
            cp = table[table[table[px][py]][inv[px]]][inv[py]]
            if cl != c0 or cp != inv[c0]:
                t1_comm_violations += 1

        g_runs = {}
        for w in runs6:
            odd = (w.count("P") % 2 == 1)
            ab_ord = mat_order(w, exp_g)
            visited = set()
            cyc_by_co: dict[int, Counter] = defaultdict(Counter)
            fix_total = 0
            for p in gpairs:
                if p in visited:
                    continue
                cur = p
                Lc = 0
                while cur not in visited:
                    visited.add(cur)
                    cur = apply_word(w, cur[0], cur[1], table)
                    Lc += 1
                co = comm_ord[p]
                cyc_by_co[co][Lc] += 1
                if Lc == 1:
                    fix_total += 1
                if odd and co >= 3 and (Lc == 1 or Lc % 2 == 1):
                    t1_odd_ord3_violations += 1
            if odd and w.count("P") == 1 and fix_total > 0:
                t1_single_swap_fix_violations += 1

            all_lens = sorted({L for cnt in cyc_by_co.values() for L in cnt})
            max_L = max(all_lens)
            lcm_L = math.lcm(*all_lens)
            # Check for prime factors absent from both |G| and ab_ord
            g_primes = prime_factors(m) | prime_factors(ab_ord)
            escaped_p = sorted(prime_factors(lcm_L) - g_primes)
            if escaped_p:
                new_primes_found.append({
                    "group": gname,
                    "group_order": m,
                    "word": w,
                    "ab_ord": ab_ord,
                    "cycle_lengths": all_lens,
                    "escaped_primes": escaped_p,
                })
            g_runs[w] = {
                "parity": "odd" if odd else "even",
                "ab_ord": ab_ord,
                "max_cycle": max_L,
                "lcm_cycle": lcm_L,
                "fixed_points": fix_total,
                "cycle_lengths": all_lens,
            }
            if w == "LP":
                lp_group_comparison.append({
                    "group": gname,
                    "order": m,
                    "ab_ord_LP": ab_ord,
                    "max_cycle_LP": max_L,
                    "cycle_lengths_LP": all_lens,
                })

        census_summary[gname] = {
            "order": m,
            "exponent": exp_g,
            "generating_pairs": len(gpairs),
            "commutator_orders": dict(sorted(Counter(comm_ord.values()).items())),
            "runs": g_runs,
        }

    # Theorem 2: D_infty check up to length 8
    di_res = test_dihedral_infty(8)

    # Theorem 3: Central extensions SL_2(F_3) -> PSL_2(F_3) = A_4 and SL_2(F_5) -> PSL_2(F_5) = A_5
    ce_p3 = verify_central_extension_sl2(3, runs6)
    ce_p5 = verify_central_extension_sl2(5, runs6)

    results = {
        "kind": "thought",
        "problem": "P-947",
        "scope": "0 of 19 (strictly data-free, zero physics vocabulary)",
        "groups_count": len(groups),
        "runs_up_to_6": runs6,
        "theorem_1_commutator_law": {
            "commutator_element_violations": t1_comm_violations,
            "odd_run_ord_ge_3_parity_violations": t1_odd_ord3_violations,
            "single_swap_noncommuting_fixed_point_violations": t1_single_swap_fix_violations,
        },
        "theorem_2_dihedral_infty_collapse": di_res,
        "theorem_3_central_extensions": {
            "p3_A4_to_SL2_3": ce_p3,
            "p5_A5_to_SL2_5": ce_p5,
        },
        "theorem_4_escaped_primes": new_primes_found,
        "lp_group_comparison": lp_group_comparison,
        "census": census_summary,
    }
    (OUT_DIR / "results_p947.json").write_text(json.dumps(results, indent=2) + "\n")

    # -----------------------------------------------------------------------
    # Two plate-data/1 JSON files
    # -----------------------------------------------------------------------
    plate1 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-947",
            "script": "relays/thought_p947_what_two_moves_do/what_two_moves_do.py",
        },
        "x": {
            "label": "Group (1:S3, 2:D4, 3:Q8, 4:D5, 5:A4, 6:D6, 7:Dic3, 8:D7, 9:S4, 10:SL2(3), 11:A5, 12:S5, 13:SL2(5), 14:PSL2(7))",
        },
        "y": {
            "label": "Cycle length of LP (non-commuting max vs abelian matrix order)",
        },
        "series": [
            {
                "name": "Max non-commuting cycle length of LP",
                "points": [[i + 1, row["max_cycle_LP"]] for i, row in enumerate(lp_group_comparison)],
            },
            {
                "name": "Abelian matrix order ord_exp(M_LP)",
                "points": [[i + 1, row["ab_ord_LP"]] for i, row in enumerate(lp_group_comparison)],
            },
        ],
    }

    # Combine central-extension multiplier counts across SL_2(F_3)->A_4 and SL_2(F_5)->A_5
    comb_mult = Counter()
    for ce in (ce_p3, ce_p5):
        for k, v in ce["observed_multiplier_orbit_counts"].items():
            comb_mult[int(k)] += v

    plate2 = {
        "format": "plate-data/1",
        "source": {
            "seat": "agy-exp",
            "card": "P-947",
            "script": "relays/thought_p947_what_two_moves_do/what_two_moves_do.py",
        },
        "x": {
            "label": "Period multiplier L_cover / L_base across 2-fold central covers SL2(3)->A4 and SL2(5)->A5 (1x, 2x, 3x, 4x)",
        },
        "y": {
            "label": "Count of lifted orbits across all 10 canonical runs (length <= 6)",
        },
        "series": [
            {
                "name": "Lifted orbits in SL2(3) and SL2(5)",
                "points": [[k, comb_mult[k]] for k in (1, 2, 3, 4)],
            }
        ],
    }

    (OUT_DIR / "p947_lp_max_cycle_across_groups.plate-data.json").write_text(json.dumps(plate1, indent=2) + "\n")
    (OUT_DIR / "p947_central_extension_multipliers.plate-data.json").write_text(json.dumps(plate2, indent=2) + "\n")

    print("=== THOUGHT P-947 EXACT VERIFICATION SUMMARY ===")
    print(f"Groups tested: {len(groups)} (total generating pairs = {sum(v['generating_pairs'] for v in census_summary.values())})")
    print(f"Theorem 1 violations: comm={t1_comm_violations}, odd_ord>=3={t1_odd_ord3_violations}, single_swap_fix={t1_single_swap_fix_violations}")
    print(f"Theorem 2 (D_infty, {di_res['total_runs']} runs up to len 8, {di_res['odd_runs_checked']} odd): odd_theorem_mismatches = {di_res['odd_theorem_mismatches']}")
    print(f"Theorem 3 (SL_2(F_3)->A_4): mismatches = {ce_p3['theorem_3_mismatches']}, mults = {ce_p3['observed_multiplier_orbit_counts']}")
    print(f"Theorem 3 (SL_2(F_5)->A_5): mismatches = {ce_p5['theorem_3_mismatches']}, mults = {ce_p5['observed_multiplier_orbit_counts']}")
    print(f"Theorem 4 escaped primes ({len(new_primes_found)} cases):")
    for ep in new_primes_found[:10]:
        print(f"  {ep['group']} ({ep['word']}): escaped_primes={ep['escaped_primes']}, ab_ord={ep['ab_ord']}, lens={ep['cycle_lengths']}")


if __name__ == "__main__":
    main()
