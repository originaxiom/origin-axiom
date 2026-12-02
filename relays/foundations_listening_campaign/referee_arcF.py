#!/usr/bin/env python3
"""
Cold-Room Zero-Trust Referee for Arc F (Subgroups of PSL(2, Z), Bipartite
(3, 2)-Ribbon Maps, Regular Covers, and Exact Chevalley-Weil Homology).

Independent disjoint methods:
  F1-A: Hall recursion for index-d subgroup counts M(d) of C_2 * C_3 and
        Burnside's lemma on S_d conjugacy via wreath-product centralizers
        C_m wr S_r for exact conjugacy-class counts C(d), d = 1..8.
  F1-B: Direct BFS-canonical rooted Schreier coset graph construction and
        explicit bipartite (3, 2)-ribbon map isomorphism classification.
  F1-C: Independent passport, Euler-characteristic genus, regularity,
        torsion-free, orientation-reversal chirality, and monodromy group
        structure audit (including d=7 PSL(2,7)/AGL(1,7) and d=8
        PGL(2,7)/GL(2,3) multi-map passports).
  F2-A: Pure permutation-on-cosets construction of all 10 regular covers
        via Todd-Coxeter coset enumeration of triangle-group quotients
        (zero matrix groups), cross-checked against small-degree coset
        permutation actions (degrees 1..12, including F1 maps at d=7, 8).
  F2-B: Exact symbolic irreducible character table derivation from class
        multiplication algebras (Burnside-Dixon-Schneider simultaneous
        eigenspace decomposition over exact algebraic numbers) with full
        first and second orthogonality verification.
  F2-C: Exact holomorphic and topological Chevalley-Weil multiplicity
        computation for every irreducible representation of every cover,
        cross-checked against direct induced-character class sums.

Constraints: stdlib + sympy only, zero float/complex literals or casts,
zero RNG, pure mathematical vocabulary only.
"""

from __future__ import annotations

import ast
from collections import Counter, defaultdict, deque
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys

import sympy as sp


# =============================================================================
# 0. Pure-integer helpers & Referee Ledger
# =============================================================================

def int_gcd(a: int, b: int) -> int:
    a = abs(a)
    b = abs(b)
    while b:
        a, b = b, a % b
    return a


def int_lcm(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return abs(a // int_gcd(a, b) * b)


def int_fact(n: int) -> int:
    res = 1
    for k in range(2, n + 1):
        res *= k
    return res


def int_comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def divisors(n: int) -> list[int]:
    return [d for d in range(1, n + 1) if n % d == 0]


class RefereeLedger:
    def __init__(self) -> None:
        self.checks: list[tuple[str, bool, str]] = []

    def check(self, name: str, cond: bool, detail: str = "") -> None:
        self.checks.append((name, bool(cond), detail))

    def summary(self) -> tuple[int, int, list[tuple[str, str]]]:
        total = len(self.checks)
        passed = sum(1 for _, ok, _ in self.checks if ok)
        failures = [(name, detail) for name, ok, detail in self.checks if not ok]
        return passed, total, failures


# =============================================================================
# 1. AST & Self-Hygiene Verification
# =============================================================================

FORBIDDEN_IMPORTS = {
    "random",
    "secrets",
    "numpy",
    "scipy",
    "mpmath",
    "math",
    "cmath",
    "arcF_ladder_dessins_covers",
}

FORBIDDEN_CALLS = {"float", "complex"}


def audit_self_ast(script_path: Path, ledger: RefereeLedger) -> str:
    src = script_path.read_text(encoding="utf-8")
    sha256 = hashlib.sha256(src.encode("utf-8")).hexdigest()
    tree = ast.parse(src, filename=str(script_path))

    float_lits = 0
    complex_lits = 0
    bad_imports = 0
    bad_casts = 0

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                float_lits += 1
            elif isinstance(node.value, complex):
                complex_lits += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    bad_imports += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                bad_casts += 1

    ledger.check("AST_zero_float_literals", float_lits == 0, f"count={float_lits}")
    ledger.check("AST_zero_complex_literals", complex_lits == 0, f"count={complex_lits}")
    ledger.check("AST_zero_forbidden_imports", bad_imports == 0, f"count={bad_imports}")
    ledger.check("AST_zero_float_complex_casts", bad_casts == 0, f"count={bad_casts}")
    return sha256


# =============================================================================
# 2. Permutation Group Primitives (tuple-based, right-to-left composition)
# =============================================================================

def perm_id(n: int) -> tuple[int, ...]:
    return tuple(range(n))


def perm_mul(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
    """Composition (p * q)(x) = p[q[x]]."""
    return tuple(p[q[i]] for i in range(len(p)))


def perm_inv(p: tuple[int, ...]) -> tuple[int, ...]:
    inv = [0] * len(p)
    for i, v in enumerate(p):
        inv[v] = i
    return tuple(inv)


def perm_pow(p: tuple[int, ...], k: int) -> tuple[int, ...]:
    n = len(p)
    if k < 0:
        p = perm_inv(p)
        k = -k
    res = perm_id(n)
    base = p
    while k > 0:
        if k & 1:
            res = perm_mul(res, base)
        base = perm_mul(base, base)
        k >>= 1
    return res


def perm_cycles(p: tuple[int, ...]) -> list[tuple[int, ...]]:
    n = len(p)
    seen = [False] * n
    cyc: list[tuple[int, ...]] = []
    for i in range(n):
        if not seen[i]:
            cur = i
            orbit: list[int] = []
            while not seen[cur]:
                seen[cur] = True
                orbit.append(cur)
                cur = p[cur]
            cyc.append(tuple(orbit))
    return cyc


def perm_cycle_type(p: tuple[int, ...]) -> list[int]:
    return sorted((len(c) for c in perm_cycles(p)), reverse=True)


def perm_order(p: tuple[int, ...]) -> int:
    ord_val = 1
    for c in perm_cycles(p):
        ord_val = int_lcm(ord_val, len(c))
    return ord_val


def generate_group(gens: list[tuple[int, ...]], degree: int) -> list[tuple[int, ...]]:
    ident = perm_id(degree)
    all_gens = list(gens) + [perm_inv(g) for g in gens]
    seen = {ident}
    queue = deque([ident])
    while queue:
        cur = queue.popleft()
        for g in all_gens:
            nxt = perm_mul(cur, g)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return sorted(seen)


def group_structure_invariants(elems: list[tuple[int, ...]], degree: int) -> dict:
    ident = perm_id(degree)
    elem_set = set(elems)
    order = len(elems)
    invs = {e: perm_inv(e) for e in elems}

    # Conjugacy classes
    remaining = set(elems)
    classes: list[list[tuple[int, ...]]] = []
    while remaining:
        rep = min(remaining)
        cset = set()
        for g in elems:
            conj = perm_mul(perm_mul(g, rep), invs[g])
            cset.add(conj)
        classes.append(sorted(cset))
        remaining -= cset

    # Center
    center = [c[0] for c in classes if len(c) == 1]

    # Derived subgroup [G, G]
    comm_gens: set[tuple[int, ...]] = set()
    for a in elems:
        ia = invs[a]
        for b in elems:
            comm = perm_mul(perm_mul(a, b), perm_mul(ia, invs[b]))
            comm_gens.add(comm)
    derived = generate_group(sorted(comm_gens), degree)

    class_profile = sorted((len(c), perm_order(c[0])) for c in classes)
    return {
        "order": order,
        "center_order": len(center),
        "derived_order": len(derived),
        "class_profile": class_profile,
        "num_classes": len(classes),
        "is_perfect": len(derived) == order,
        "ident_present": ident in elem_set,
    }


# =============================================================================
# 3. F1-A: Hall Recursion for M(d) + Burnside Wreath-Product Lemma for C(d)
# =============================================================================

def count_order_dividing_p_wreath(p: int, m: int, r: int) -> int:
    """
    Exact count of elements x in C_m wr S_r satisfying x^p = 1 (p prime).
    EGF: exp(gcd(p, m) * z + m^(p-1) * z^p / p).
    """
    g = int_gcd(p, m)
    total = 0
    rfact = int_fact(r)
    for k in range(r // p + 1):
        rem = r - p * k
        coeff = rfact // (int_fact(rem) * int_fact(k) * (p ** k))
        total += coeff * (g ** rem) * ((m ** (p - 1)) ** k)
    return total


def compute_hall_and_burnside(max_d: int, ledger: RefereeLedger) -> tuple[list[int], list[int]]:
    """
    Independently compute:
      M(d) = number of index-d subgroups of PSL(2, Z) = C_2 * C_3 (Hall recursion)
      C(d) = number of conjugacy classes of index-d subgroups (Burnside's lemma
             on Hom_trans(C_2 * C_3, S_d) using C_m wr S_r centralizers).
    """
    # Exact involution and order-dividing-3 counts in S_n via recurrence
    I2 = [0] * (max_d + 1)
    I3 = [0] * (max_d + 1)
    I2[0] = 1
    I3[0] = 1
    for n in range(1, max_d + 1):
        I2[n] = I2[n - 1] + ((n - 1) * I2[n - 2] if n >= 2 else 0)
        I3[n] = I3[n - 1] + ((n - 1) * (n - 2) * I3[n - 3] if n >= 3 else 0)
        # Cross-check against wreath formula at m=1
        ledger.check(
            f"F1A_I2_I3_wreath_match_n{n}",
            I2[n] == count_order_dividing_p_wreath(2, 1, n)
            and I3[n] == count_order_dividing_p_wreath(3, 1, n),
            f"I2={I2[n]}, I3={I3[n]}",
        )

    h = [I2[n] * I3[n] for n in range(max_d + 1)]

    # Hall recursion: M(d) = h(d)/(d-1)! - sum_{k=1}^{d-1} M(k) * h(d-k)/(d-k)!
    M_frac: dict[int, Fraction] = {}
    M_list: list[int] = []
    for d in range(1, max_d + 1):
        val = Fraction(h[d], int_fact(d - 1))
        for k in range(1, d):
            val -= M_frac[k] * Fraction(h[d - k], int_fact(d - k))
        ledger.check(
            f"F1A_Hall_M_integer_d{d}",
            val.denominator == 1 and val.numerator > 0,
            f"M({d})={val}",
        )
        M_frac[d] = val
        M_list.append(val.numerator)

    # F(r, m) = |Hom(C_2 * C_3, C_m wr S_r)|
    F: dict[tuple[int, int], int] = {}
    for m in range(1, max_d + 1):
        F[(0, m)] = 1
        for r in range(1, max_d // m + 1):
            F[(r, m)] = count_order_dividing_p_wreath(2, m, r) * count_order_dividing_p_wreath(3, m, r)

    # T(r, m) = |Fix_{Hom_trans(C_2*C_3, S_{rm})}(g_{(m^r)})|
    # Ordered by increasing total degree d = r * m, then increasing r
    T: dict[tuple[int, int], int] = {}
    pairs_by_deg: list[tuple[int, int]] = []
    for d in range(1, max_d + 1):
        for m in divisors(d):
            pairs_by_deg.append((d // m, m))
    pairs_by_deg.sort(key=lambda rm: (rm[0] * rm[1], rm[0]))

    for r, m in pairs_by_deg:
        val = F[(r, m)]
        for s in range(1, r + 1):
            choose = int_comb(r - 1, s - 1)
            for t in divisors(m):
                if s == r and t == 1:
                    continue
                val -= choose * (t ** (s - 1)) * T[(s, m // t)] * F[(r - s, m)]
        ledger.check(f"F1A_T_nonneg_r{r}_m{m}", val >= 0, f"T({r},{m})={val}")
        T[(r, m)] = val

    # Verify T(d, 1) == (d-1)! * M(d)
    for d in range(1, max_d + 1):
        ledger.check(
            f"F1A_T_matches_Hall_d{d}",
            T[(d, 1)] == int_fact(d - 1) * M_list[d - 1],
            f"T({d},1)={T[(d, 1)]}, (d-1)!M(d)={int_fact(d - 1) * M_list[d - 1]}",
        )

    # Burnside lemma: C(d) = sum_{m | d} T(d/m, m) / ((d/m)! * m^(d/m))
    C_list: list[int] = []
    for d in range(1, max_d + 1):
        burnside_sum = Fraction(0, 1)
        for m in divisors(d):
            r = d // m
            burnside_sum += Fraction(T[(r, m)], int_fact(r) * (m ** r))
        ledger.check(
            f"F1A_Burnside_C_integer_d{d}",
            burnside_sum.denominator == 1 and burnside_sum.numerator > 0,
            f"C({d})={burnside_sum}",
        )
        C_list.append(burnside_sum.numerator)

    return M_list, C_list


# =============================================================================
# 4. F1-B & F1-C: BFS-Canonical Rooted Schreier Coset Graphs & Bipartite
#    (3, 2)-Ribbon Map Isomorphism
# =============================================================================

def bfs_canonical_ribbon(
    s0: tuple[int, ...], s1: tuple[int, ...], root: int
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """
    Canonical dart numbering of a connected bipartite (3, 2)-ribbon map
    rooted at `root`, traversing s0 (black cyclic link) then s1 (white link).
    """
    d = len(s0)
    label = [-1] * d
    order = [0] * d
    label[root] = 0
    order[0] = root
    head = 0
    tail = 1
    while head < tail:
        u = order[head]
        head += 1
        v0 = s0[u]
        if label[v0] == -1:
            label[v0] = tail
            order[tail] = v0
            tail += 1
        v1 = s1[u]
        if label[v1] == -1:
            label[v1] = tail
            order[tail] = v1
            tail += 1
    assert tail == d, "Disconnected ribbon map passed to bfs_canonical_ribbon"
    new_s0 = tuple(label[s0[order[i]]] for i in range(d))
    new_s1 = tuple(label[s1[order[i]]] for i in range(d))
    return new_s0, new_s1


def verify_ribbon_isomorphism(
    map_a: tuple[tuple[int, ...], tuple[int, ...]],
    map_b: tuple[tuple[int, ...], tuple[int, ...]],
) -> list[tuple[int, ...]]:
    """
    Explicitly find all bipartite (3, 2)-ribbon map isomorphisms pi: A -> B
    satisfying pi(s0_a(x)) = s0_b(pi(x)) and pi(s1_a(x)) = s1_b(pi(x)).
    """
    s0_a, s1_a = map_a
    s0_b, s1_b = map_b
    d = len(s0_a)
    isos: list[tuple[int, ...]] = []
    for img0 in range(d):
        pi = [-1] * d
        used = [False] * d
        pi[0] = img0
        used[img0] = True
        queue = deque([0])
        ok = True
        while queue and ok:
            u = queue.popleft()
            v = pi[u]
            for nxt_a, nxt_b in ((s0_a[u], s0_b[v]), (s1_a[u], s1_b[v])):
                if pi[nxt_a] == -1:
                    if used[nxt_b]:
                        ok = False
                        break
                    pi[nxt_a] = nxt_b
                    used[nxt_b] = True
                    queue.append(nxt_a)
                elif pi[nxt_a] != nxt_b:
                    ok = False
                    break
        if ok and all(x != -1 for x in pi):
            # Explicitly check commutation on every dart
            pt = tuple(pi)
            if all(pt[s0_a[i]] == s0_b[pt[i]] and pt[s1_a[i]] == s1_b[pt[i]] for i in range(d)):
                isos.append(pt)
    return isos


def enumerate_rooted_schreier_graphs(d: int) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    """
    Directly build ALL connected BFS-canonical rooted Schreier coset graphs
    of C_2 * C_3 of degree d (each corresponding bijectively to an index-d
    subgroup of PSL(2, Z)).
    """
    s0 = [-1] * d
    s0_inv = [-1] * d
    s1 = [-1] * d
    results: list[tuple[tuple[int, ...], tuple[int, ...]]] = []

    def step_s0(u: int, disc: int) -> None:
        if u == d:
            if disc == d:
                results.append((tuple(s0), tuple(s1)))
            return
        if u >= disc:
            # Component of root 0 closed before discovering all d darts
            return

        prev = s0_inv[u]
        if prev != -1:
            prev2 = s0_inv[prev]
            if prev2 != -1:
                # Incoming chain prev2 -> prev -> u: forced closure u -> prev2
                v = prev2
                if s0_inv[v] == -1:
                    s0[u] = v
                    s0_inv[v] = u
                    step_s1(u, disc)
                    s0[u] = -1
                    s0_inv[v] = -1
                return
            else:
                # Incoming chain prev -> u (length 1): pick isolated v > u
                # Option 1: already-discovered isolated vertex v in (u, disc)
                for v in range(u + 1, disc):
                    if s0[v] == -1 and s0_inv[v] == -1:
                        s0[u] = v
                        s0_inv[v] = u
                        step_s1(u, disc)
                        s0[u] = -1
                        s0_inv[v] = -1
                # Option 2: brand-new vertex v = disc
                if disc < d:
                    v = disc
                    s0[u] = v
                    s0_inv[v] = u
                    step_s1(u, disc + 1)
                    s0[u] = -1
                    s0_inv[v] = -1
                return
        else:
            # u has no incoming s0 edge: either 1-cycle or start/link of 3-cycle
            # Option 1: 1-cycle u -> u
            s0[u] = u
            s0_inv[u] = u
            step_s1(u, disc)
            s0[u] = -1
            s0_inv[u] = -1

            # Option 2: u -> v for already-discovered v != u with s0_inv[v] == -1
            # and either s0[v] == -1 (isolated, v > u) or s0[v] = w with s0[w] == -1
            # (forming u -> v -> w, closed later at w > u).
            for v in range(disc):
                if v == u or s0_inv[v] != -1:
                    continue
                sv = s0[v]
                if sv == -1 or (sv != v and s0[sv] == -1):
                    s0[u] = v
                    s0_inv[v] = u
                    step_s1(u, disc)
                    s0[u] = -1
                    s0_inv[v] = -1

            # Option 3: brand-new vertex v = disc
            if disc < d:
                v = disc
                s0[u] = v
                s0_inv[v] = u
                step_s1(u, disc + 1)
                s0[u] = -1
                s0_inv[v] = -1

    def step_s1(u: int, disc: int) -> None:
        if s1[u] != -1:
            step_s0(u + 1, disc)
            return

        # Option 1: 1-cycle u -> u
        s1[u] = u
        step_s0(u + 1, disc)
        s1[u] = -1

        # Option 2: pair u with already-discovered v in (u, disc) with s1[v] == -1
        for v in range(u + 1, disc):
            if s1[v] == -1:
                s1[u] = v
                s1[v] = u
                step_s0(u + 1, disc)
                s1[u] = -1
                s1[v] = -1

        # Option 3: pair u with brand-new vertex v = disc
        if disc < d:
            v = disc
            s1[u] = v
            s1[v] = u
            step_s0(u + 1, disc + 1)
            s1[u] = -1
            s1[v] = -1

    step_s0(0, 1)
    return results


def audit_F1(
    arc_data: dict, ledger: RefereeLedger
) -> dict[int, list[dict]]:
    """
    Full independent audit of F1_dessins_census for d = 1..8.
    Returns classified unrooted ribbon maps keyed by degree d (used also as
    independent coset-representation cross-checks for F2 at d=7, 8).
    """
    max_d = 8
    M_hall, C_burnside = compute_hall_and_burnside(max_d, ledger)

    f1_ref = arc_data["F1_dessins_census"]
    ledger.check(
        "F1_Burnside_sequence_matches_json",
        C_burnside == f1_ref["dessin_counts_sequence"],
        f"burnside={C_burnside}, json={f1_ref['dessin_counts_sequence']}",
    )

    census_by_d: dict[int, list[dict]] = {}
    all_multi_passports: list[dict] = []

    for d in range(1, max_d + 1):
        rooted = enumerate_rooted_schreier_graphs(d)
        rooted_set = set(rooted)
        ledger.check(
            f"F1B_rooted_unique_d{d}",
            len(rooted) == len(rooted_set),
            f"len={len(rooted)}, unique={len(rooted_set)}",
        )
        ledger.check(
            f"F1B_rooted_count_matches_Hall_M_d{d}",
            len(rooted) == M_hall[d - 1],
            f"bfs_rooted={len(rooted)}, Hall_M({d})={M_hall[d - 1]}",
        )

        # Verify every rooted graph is a valid C_2*C_3 action and BFS-canonical
        valid_all = True
        for s0, s1 in rooted:
            if perm_pow(s0, 3) != perm_id(d) or perm_pow(s1, 2) != perm_id(d):
                valid_all = False
                break
            if bfs_canonical_ribbon(s0, s1, 0) != (s0, s1):
                valid_all = False
                break
        ledger.check(f"F1B_all_rooted_valid_canonical_d{d}", valid_all, f"d={d}")

        # Partition rooted graphs into unrooted bipartite ribbon-map isomorphism classes
        classes: dict[tuple[tuple[int, ...], tuple[int, ...]], list[tuple[tuple[int, ...], tuple[int, ...]]]] = defaultdict(list)
        for m in rooted:
            s0, s1 = m
            all_rootings = [bfs_canonical_ribbon(s0, s1, r) for r in range(d)]
            canon = min(all_rootings)
            classes[canon].append(m)

        ledger.check(
            f"F1B_class_count_matches_Burnside_d{d}",
            len(classes) == C_burnside[d - 1],
            f"iso_classes={len(classes)}, burnside={C_burnside[d - 1]}",
        )

        # Explicit pairwise isomorphism check among distinct class representatives
        # and explicit orbit-stabilizer check on every class
        reps = sorted(classes.keys())
        iso_ok = True
        for i, rep in enumerate(reps):
            autos = verify_ribbon_isomorphism(rep, rep)
            aut_size = len(autos)
            if d % aut_size != 0 or len(classes[rep]) != d // aut_size:
                iso_ok = False
            for member in classes[rep]:
                if len(verify_ribbon_isomorphism(rep, member)) != aut_size:
                    iso_ok = False
            for j in range(i + 1, len(reps)):
                if len(verify_ribbon_isomorphism(rep, reps[j])) != 0:
                    iso_ok = False
        ledger.check(f"F1B_explicit_ribbon_iso_and_orbit_stab_d{d}", iso_ok, f"classes={len(reps)}")

        # Compute full invariants for each unrooted ribbon map
        dessin_records: list[dict] = []
        canon_set = set(reps)
        for rep in reps:
            s0, s1 = rep
            s_inf = perm_inv(perm_mul(s0, s1))
            ct0 = perm_cycle_type(s0)
            ct1 = perm_cycle_type(s1)
            ct_inf = perm_cycle_type(s_inf)

            # Euler characteristic of bipartite ribbon map: V_black + V_white - E + F
            v_black = len(ct0)
            v_white = len(ct1)
            edges = d
            faces = len(ct_inf)
            chi = v_black + v_white - edges + faces
            assert (2 - chi) >= 0 and (2 - chi) % 2 == 0
            genus = (2 - chi) // 2

            # Monodromy group G = <s0, s1> <= S_d
            grp = generate_group([s0, s1], d)
            g_order = len(grp)
            aut_size = len(verify_ribbon_isomorphism(rep, rep))
            is_regular_by_group = (g_order == d)
            is_regular_by_aut = (aut_size == d)
            assert is_regular_by_group == is_regular_by_aut

            # Torsion-free (clean cubic): all s0 cycles length 3 AND all s1 cycles length 2
            is_clean_tf = all(c == 3 for c in ct0) and all(c == 2 for c in ct1)

            # Orientation reversal (mirror map): (s0^{-1}, s1^{-1})
            mirror = (perm_inv(s0), perm_inv(s1))
            mirror_canon = min(bfs_canonical_ribbon(mirror[0], mirror[1], r) for r in range(d))
            assert mirror_canon in canon_set
            is_chiral = (mirror_canon != rep)
            assert is_chiral == (len(verify_ribbon_isomorphism(rep, mirror)) == 0)

            dessin_records.append(
                {
                    "rep": rep,
                    "mirror_canon": mirror_canon,
                    "genus": genus,
                    "passport": [ct0, ct1, ct_inf],
                    "group_order": g_order,
                    "group_elems": grp,
                    "is_regular": is_regular_by_group,
                    "is_clean_tf": is_clean_tf,
                    "is_chiral": is_chiral,
                }
            )

        census_by_d[d] = dessin_records

        # Check chiral maps pair up cleanly in disjoint mirror pairs
        chiral_reps = {rec["rep"]: rec["mirror_canon"] for rec in dessin_records if rec["is_chiral"]}
        chiral_pairs_ok = (
            len(chiral_reps) % 2 == 0
            and all(chiral_reps.get(m) == r for r, m in chiral_reps.items())
        )
        ledger.check(f"F1C_chiral_mirror_pairing_d{d}", chiral_pairs_ok, f"chiral={len(chiral_reps)}")

        # Aggregate fields and compare against arcF_out.json
        by_genus = {str(g): c for g, c in sorted(Counter(r["genus"] for r in dessin_records).items())}
        reg_recs = [r for r in dessin_records if r["is_regular"]]
        reg_details = sorted(
            [r["group_order"], r["genus"], r["passport"][2]] for r in reg_recs
        )
        clean_count = sum(1 for r in dessin_records if r["is_clean_tf"])
        chiral_count = sum(1 for r in dessin_records if r["is_chiral"])

        passport_groups: dict[tuple, list[dict]] = defaultdict(list)
        for rec in dessin_records:
            pkey = tuple(tuple(x) for x in rec["passport"])
            passport_groups[pkey].append(rec)

        multi_passports_d = [
            (pkey, recs) for pkey, recs in passport_groups.items() if len(recs) > 1
        ]
        for pkey, recs in multi_passports_d:
            # All maps with the same passport necessarily share the same genus
            genera = {r["genus"] for r in recs}
            assert len(genera) == 1
            all_multi_passports.append(
                {
                    "d": d,
                    "genus": recs[0]["genus"],
                    "count": len(recs),
                    "passport": [list(x) for x in pkey],
                    "group_orders_and_chiral": sorted(
                        [[r["group_order"], r["is_chiral"]] for r in recs],
                        key=lambda x: (-x[0], x[1]),
                    ),
                    "recs": recs,
                }
            )

        json_entry = next(e for e in f1_ref["census_d1_to_d8"] if e["d"] == d)
        ledger.check(
            f"F1C_total_dessins_d{d}",
            len(dessin_records) == json_entry["total_dessins"],
            f"got={len(dessin_records)}, json={json_entry['total_dessins']}",
        )
        ledger.check(
            f"F1C_by_genus_d{d}",
            by_genus == json_entry["by_genus"],
            f"got={by_genus}, json={json_entry['by_genus']}",
        )
        ledger.check(
            f"F1C_regular_count_d{d}",
            len(reg_recs) == json_entry["regular_count"],
            f"got={len(reg_recs)}, json={json_entry['regular_count']}",
        )
        ledger.check(
            f"F1C_regular_details_d{d}",
            reg_details == sorted(json_entry["regular_details"]),
            f"got={reg_details}, json={sorted(json_entry['regular_details'])}",
        )
        ledger.check(
            f"F1C_clean_torsion_free_d{d}",
            clean_count == json_entry["clean_torsion_free_count"],
            f"got={clean_count}, json={json_entry['clean_torsion_free_count']}",
        )
        ledger.check(
            f"F1C_chiral_dessins_d{d}",
            chiral_count == json_entry["chiral_dessins"],
            f"got={chiral_count}, json={json_entry['chiral_dessins']}",
        )
        ledger.check(
            f"F1C_multi_dessin_passports_count_d{d}",
            len(multi_passports_d) == json_entry["multi_dessin_passports"],
            f"got={len(multi_passports_d)}, json={json_entry['multi_dessin_passports']}",
        )

    # Compare full first_multi_passports list against arcF_out.json
    def canon_mp(entry: dict) -> tuple:
        return (
            entry["d"],
            entry["genus"],
            entry["count"],
            tuple(tuple(x) for x in entry["passport"]),
            tuple(sorted((x[0], x[1]) for x in entry["group_orders_and_chiral"])),
        )

    got_mp = sorted(canon_mp(e) for e in all_multi_passports)
    ref_mp = sorted(canon_mp(e) for e in f1_ref["first_multi_passports"])
    ledger.check(
        "F1C_first_multi_passports_exact_match",
        got_mp == ref_mp,
        f"count={len(got_mp)}",
    )

    # Explicitly verify monodromy group isomorphism types in d=7 and d=8 multi-passports
    # 1. d=7 order 168 chiral pair -> PSL(2, 7) (simple, derived=168, center=1, classes 1,21,24,24,42,56)
    mp_d7_168 = [
        r for e in all_multi_passports if e["d"] == 7 for r in e["recs"] if r["group_order"] == 168
    ]
    inv_168_ok = len(mp_d7_168) == 2 and all(
        group_structure_invariants(r["group_elems"], 7)["class_profile"]
        == [(1, 1), (21, 2), (24, 7), (24, 7), (42, 4), (56, 3)]
        and group_structure_invariants(r["group_elems"], 7)["is_perfect"]
        and group_structure_invariants(r["group_elems"], 7)["center_order"] == 1
        for r in mp_d7_168
    )
    ledger.check("F1C_d7_multi_passport_PSL2_7_structure", inv_168_ok, f"pair_len={len(mp_d7_168)}")

    # 2. d=7 order 42 chiral pair -> AGL(1, 7) = C_7 rtimes C_6 (center=1, derived=7, 7 classes)
    mp_d7_42 = [
        r for e in all_multi_passports if e["d"] == 7 for r in e["recs"] if r["group_order"] == 42
    ]
    inv_42_ok = len(mp_d7_42) == 2 and all(
        group_structure_invariants(r["group_elems"], 7)["derived_order"] == 7
        and group_structure_invariants(r["group_elems"], 7)["center_order"] == 1
        and group_structure_invariants(r["group_elems"], 7)["class_profile"]
        == [(1, 1), (6, 7), (7, 2), (7, 3), (7, 3), (7, 6), (7, 6)]
        for r in mp_d7_42
    )
    ledger.check("F1C_d7_multi_passport_AGL1_7_structure", inv_42_ok, f"pair_len={len(mp_d7_42)}")

    # 3. d=8 order 336 achiral pair -> PGL(2, 7) (center=1, derived=168, 9 classes)
    mp_d8_336 = [
        r for e in all_multi_passports if e["d"] == 8 for r in e["recs"] if r["group_order"] == 336
    ]
    inv_336_ok = len(mp_d8_336) == 2 and all(
        not r["is_chiral"]
        and group_structure_invariants(r["group_elems"], 8)["derived_order"] == 168
        and group_structure_invariants(r["group_elems"], 8)["center_order"] == 1
        and group_structure_invariants(r["group_elems"], 8)["class_profile"]
        == [(1, 1), (21, 2), (28, 2), (42, 4), (42, 8), (42, 8), (48, 7), (56, 3), (56, 6)]
        for r in mp_d8_336
    )
    ledger.check("F1C_d8_multi_passport_PGL2_7_structure", inv_336_ok, f"pair_len={len(mp_d8_336)}")

    # 4. d=8 order 48 chiral pair -> GL(2, 3) (center=2, derived=24, 8 classes)
    mp_d8_48 = [
        r for e in all_multi_passports if e["d"] == 8 for r in e["recs"] if r["group_order"] == 48
    ]
    inv_48_ok = len(mp_d8_48) == 2 and all(
        r["is_chiral"]
        and group_structure_invariants(r["group_elems"], 8)["derived_order"] == 24
        and group_structure_invariants(r["group_elems"], 8)["center_order"] == 2
        and group_structure_invariants(r["group_elems"], 8)["class_profile"]
        == [(1, 1), (1, 2), (6, 4), (6, 8), (6, 8), (8, 3), (8, 6), (12, 2)]
        for r in mp_d8_48
    )
    ledger.check("F1C_d8_multi_passport_GL2_3_structure", inv_48_ok, f"pair_len={len(mp_d8_48)}")

    return census_by_d


# =============================================================================
# 5. F2-A: Todd-Coxeter Coset Enumeration (Pure Permutation Representations)
# =============================================================================

GEN_MAP = {"s": 0, "S": 1, "u": 2, "U": 3}
GEN_INV = [1, 0, 3, 2]


def parse_word(word: str) -> list[int]:
    return [GEN_MAP[ch] for ch in word]


def todd_coxeter_regular(relator_words: list[str], max_cosets: int = 2000) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """
    HLT Todd-Coxeter coset enumeration on the trivial subgroup {1} for a
    2-generator presentation <s, u | relators>.
    Returns the exact right-regular permutation representation (s_perm, u_perm)
    acting on the cosets {0, ..., |G|-1} (left-to-right coset action converted
    to right-to-left permutation convention by taking inverses if needed; both
    yield isomorphic regular representations, and we verify all relators!).
    """
    rels = [parse_word(w) for w in relator_words]
    table: list[list[int]] = [[-1, -1, -1, -1]]
    rep: list[int] = [0]

    def find(c: int) -> int:
        while rep[c] != c:
            c = rep[c]
        return c

    def merge(a: int, b: int) -> None:
        u = find(a)
        v = find(b)
        if u == v:
            return
        if u > v:
            u, v = v, u
        rep[v] = u
        dead = [v]
        while dead:
            d = dead.pop()
            for g in range(4):
                mu = table[d][g]
                if mu == -1:
                    continue
                table[d][g] = -1
                table[mu][GEN_INV[g]] = -1
                a2 = find(d)
                b2 = find(mu)
                x = table[a2][g]
                if x != -1:
                    ux, ub = find(x), find(b2)
                    if ux != ub:
                        if ux > ub:
                            ux, ub = ub, ux
                        rep[ub] = ux
                        dead.append(ub)
                else:
                    y = table[b2][GEN_INV[g]]
                    if y != -1:
                        uy, ua = find(y), find(a2)
                        if uy != ua:
                            if uy > ua:
                                uy, ua = ua, uy
                            rep[ua] = uy
                            dead.append(ua)
                    else:
                        table[a2][g] = b2
                        table[b2][GEN_INV[g]] = a2

    def define(c: int, g: int) -> int:
        c = find(c)
        if table[c][g] != -1:
            return table[c][g]
        nc = len(table)
        assert nc < max_cosets, "Todd-Coxeter exceeded max_cosets"
        table.append([-1, -1, -1, -1])
        rep.append(nc)
        table[c][g] = nc
        table[nc][GEN_INV[g]] = c
        return nc

    def scan_and_fill(coset: int, word: list[int]) -> None:
        # Forward scan
        f_idx = 0
        f_cur = find(coset)
        wlen = len(word)
        while f_idx < wlen:
            nxt = table[f_cur][word[f_idx]]
            if nxt == -1:
                break
            f_cur = find(nxt)
            f_idx += 1
        if f_idx == wlen:
            merge(f_cur, find(coset))
            return

        # Backward scan
        b_idx = wlen - 1
        b_cur = find(coset)
        while b_idx >= f_idx:
            nxt = table[b_cur][GEN_INV[word[b_idx]]]
            if nxt == -1:
                break
            b_cur = find(nxt)
            b_idx -= 1

        if b_idx < f_idx:
            merge(f_cur, b_cur)
            return
        if b_idx == f_idx:
            # Single gap: f_cur * word[f_idx] = b_cur
            g = word[f_idx]
            f_cur = find(f_cur)
            b_cur = find(b_cur)
            if table[f_cur][g] != -1:
                merge(table[f_cur][g], b_cur)
            elif table[b_cur][GEN_INV[g]] != -1:
                merge(table[b_cur][GEN_INV[g]], f_cur)
            else:
                table[f_cur][g] = b_cur
                table[b_cur][GEN_INV[g]] = f_cur
            return

        # Fill forward until one gap remains, then close
        while f_idx < b_idx:
            f_cur = define(f_cur, word[f_idx])
            f_idx += 1
        g = word[f_idx]
        f_cur = find(f_cur)
        b_cur = find(b_cur)
        if table[f_cur][g] != -1:
            merge(table[f_cur][g], b_cur)
        elif table[b_cur][GEN_INV[g]] != -1:
            merge(table[b_cur][GEN_INV[g]], f_cur)
        else:
            table[f_cur][g] = b_cur
            table[b_cur][GEN_INV[g]] = f_cur

    # Main HLT loop: scan every relator on every live coset, and define missing entries
    cursor = 0
    while cursor < len(table):
        if rep[cursor] == cursor:
            for rword in rels:
                if rep[cursor] != cursor:
                    break
                scan_and_fill(cursor, rword)
            if rep[cursor] == cursor:
                for g in range(4):
                    if rep[cursor] != cursor:
                        break
                    if table[cursor][g] == -1:
                        define(cursor, g)
        cursor += 1

    # Extract live cosets and compress indices
    live = [c for c in range(len(table)) if rep[c] == c]
    idx_map = {c: i for i, c in enumerate(live)}
    n = len(live)

    # Note: table[c][g] represents right multiplication (c * g).
    # In our right-to-left perm_mul convention (p * q)(x) = p[q[x]],
    # left-to-right right-multiplication satisfies (c * g1) * g2, which is
    # anti-homomorphic unless we invert: phi(g)(c) = c * g^{-1} IS a homomorphism
    # (phi(g1) * phi(g2))(c) = phi(g1)(c * g2^{-1}) = c * g2^{-1} * g1^{-1} = c * (g1 g2)^{-1}!
    s_perm = tuple(idx_map[find(table[c][GEN_INV[0]])] for c in live)
    u_perm = tuple(idx_map[find(table[c][GEN_INV[2]])] for c in live)

    # Independent verification of bijection and EVERY relator word under perm_mul!
    assert sorted(s_perm) == list(range(n))
    assert sorted(u_perm) == list(range(n))
    g_perms = [s_perm, perm_inv(s_perm), u_perm, perm_inv(u_perm)]
    ident = perm_id(n)
    for rword in rels:
        acc = ident
        for gid in rword:
            acc = perm_mul(acc, g_perms[gid])
        assert acc == ident, f"Relator failed in Todd-Coxeter output: {rword}"

    return s_perm, u_perm


# =============================================================================
# 6. F2-B: Exact Symbolic Irreducible Character Table (Burnside-Dixon-Schneider)
# =============================================================================

def poly_eval_matrix(poly_expr: sp.Expr, lam: sp.Symbol, mat: sp.Matrix) -> sp.Matrix:
    """Evaluate a univariate polynomial poly_expr(lam) at square matrix mat."""
    p = sp.Poly(poly_expr, lam)
    m = mat.rows
    res = sp.zeros(m, m)
    power = sp.eye(m)
    coeffs = list(reversed(p.all_coeffs()))
    for c in coeffs:
        if c != 0:
            res += c * power
        power = power * mat
    return res


def rational_split_subspace(mat: sp.Matrix) -> list[sp.Matrix]:
    """
    Split a rational m x m matrix into its Q-irreducible primary eigenspaces
    using pure rational arithmetic (exact charpoly factorization over Q +
    rational nullspace of f(mat)).
    """
    m = mat.rows
    if m == 1:
        return [sp.eye(1)]
    lam = sp.Symbol("lam")
    cpoly = mat.charpoly(lam).as_expr()
    _, factors = sp.factor_list(cpoly, lam, domain=sp.QQ)
    if len(factors) == 1:
        return [sp.eye(m)]
    spaces: list[sp.Matrix] = []
    for fac, _mult in factors:
        fm = poly_eval_matrix(fac, lam, mat)
        ns = fm.nullspace()
        if ns:
            spaces.append(sp.Matrix.hstack(*ns))
    return spaces


def algebraic_split_subspace(mat: sp.Matrix) -> list[sp.Matrix]:
    """
    Split a small Q-irreducible m x m matrix (here m <= 2) into its exact
    1D eigenspaces over its splitting field in radicals.
    """
    m = mat.rows
    if m == 1:
        return [sp.eye(1)]
    lam = sp.Symbol("lam")
    cpoly = mat.charpoly(lam).as_expr()
    roots_list = sp.solve(cpoly, lam)
    unique_eigs: list[sp.Expr] = []
    for ev in roots_list:
        ev_e = sp.expand(ev)
        if not any(sp.expand(ev_e - prev) == 0 for prev in unique_eigs):
            unique_eigs.append(ev_e)

    spaces: list[sp.Matrix] = []
    for ev in unique_eigs:
        ns = (mat - ev * sp.eye(m)).nullspace()
        if ns:
            basis = sp.Matrix.hstack(*[sp.Matrix([sp.radsimp(sp.expand(x)) for x in v]) for v in ns])
            spaces.append(basis)
    return spaces


def restrict_operator_to_subspace(A: sp.Matrix, B: sp.Matrix) -> sp.Matrix:
    """
    Given A (r x r) and full-column-rank basis B (r x m) of an A-invariant
    subspace, compute exact m x m matrix M such that A * B = B * M.
    """
    AB = A * B
    m = B.cols
    _, pivots = B.T.rref()
    assert len(pivots) == m
    B_sub = B.extract(list(pivots), list(range(m)))
    AB_sub = AB.extract(list(pivots), list(range(m)))
    M = B_sub.inv() * AB_sub
    return M.applyfunc(lambda x: sp.radsimp(sp.expand(x)))


def exact_alg_zero(expr: sp.Expr) -> bool:
    """Fast exact zero test for algebraic expressions in Q(sqrt(D))."""
    e = sp.expand(expr)
    if e == 0:
        return True
    return sp.simplify(e) == 0


def compute_exact_character_table(
    elems: list[tuple[int, ...]], degree: int, ledger: RefereeLedger, label: str
) -> dict:
    """
    Compute the exact symbolic irreducible character table of finite group G
    purely from its permutation multiplication table via Burnside-Dixon-Schneider
    simultaneous eigenspace decomposition of the class-sum algebra Z(C[G]).
    Phase 1 splits purely over Q (exact rational arithmetic); Phase 2 splits
    remaining Galois-conjugate blocks in exact radicals.
    """
    ident = perm_id(degree)
    order = len(elems)
    invs = {e: perm_inv(e) for e in elems}

    # Partition into conjugacy classes; place {1} at index 0
    remaining = set(elems)
    classes: list[list[tuple[int, ...]]] = []
    classes.append([ident])
    remaining.remove(ident)
    while remaining:
        rep = min(remaining)
        cset = {perm_mul(perm_mul(g, rep), invs[g]) for g in elems}
        classes.append(sorted(cset))
        remaining -= cset

    r = len(classes)
    elem_to_class: dict[tuple[int, ...], int] = {}
    for idx, cls in enumerate(classes):
        for e in cls:
            elem_to_class[e] = idx

    class_sizes = [len(c) for c in classes]
    class_orders = [perm_order(c[0]) for c in classes]
    inv_class = [elem_to_class[invs[c[0]]] for c in classes]

    # Exact class multiplication constants c_{ijk} = |{(x,y) in C_i x C_j : xy = z_k}|
    # Matrix A_i has (A_i)_{j, k} = c_{ijk} so A_i * w_rho = omega_rho(K_i) * w_rho
    class_mats: list[sp.Matrix] = []
    for i in range(r):
        mat_rows = [[0] * r for _ in range(r)]
        for k in range(r):
            zk = classes[k][0]
            for x in classes[i]:
                y = perm_mul(invs[x], zk)
                j = elem_to_class[y]
                mat_rows[j][k] += 1
        class_mats.append(sp.Matrix(mat_rows))

    # Sanity check: class-sum matrices pairwise commute
    commute_ok = all(
        class_mats[i] * class_mats[j] == class_mats[j] * class_mats[i]
        for i in range(r)
        for j in range(i + 1, r)
    )
    ledger.check(f"F2B_{label}_class_algebra_commutative", commute_ok, f"r={r}")

    # Phase 1: Pure rational simultaneous splitting over Q
    subspaces: list[sp.Matrix] = [sp.eye(r)]
    for i in range(1, r):
        if all(B.cols == 1 for B in subspaces):
            break
        A_i = class_mats[i]
        next_subspaces: list[sp.Matrix] = []
        for B in subspaces:
            if B.cols == 1:
                next_subspaces.append(B)
                continue
            M = restrict_operator_to_subspace(A_i, B)
            sub_q = rational_split_subspace(M)
            for N in sub_q:
                next_subspaces.append(B * N)
        subspaces = next_subspaces

    # Phase 2: Exact algebraic splitting of remaining Galois-conjugate blocks
    for i in range(1, r):
        if all(B.cols == 1 for B in subspaces):
            break
        A_i = class_mats[i]
        next_subspaces = []
        for B in subspaces:
            if B.cols == 1:
                next_subspaces.append(B)
                continue
            M = restrict_operator_to_subspace(A_i, B)
            sub_a = algebraic_split_subspace(M)
            for N in sub_a:
                next_subspaces.append((B * N).applyfunc(lambda x: sp.radsimp(sp.expand(x))))
        subspaces = next_subspaces

    ledger.check(
        f"F2B_{label}_exact_1D_eigenspace_split",
        len(subspaces) == r and all(B.cols == 1 for B in subspaces),
        f"spaces={len(subspaces)}, r={r}",
    )

    # Extract exact irreducible characters chi_rho(C_i)
    irreps: list[dict] = []
    for B in subspaces:
        w = [sp.radsimp(sp.expand(B[k, 0] / B[0, 0])) for k in range(r)]
        # Verify w is an exact common eigenvector of ALL class matrices A_i
        for i in range(r):
            Aw = class_mats[i] * sp.Matrix(w)
            for k in range(r):
                assert exact_alg_zero(Aw[k, 0] - w[i] * w[k])

        # d_rho^2 = |G| / sum_i (omega(K_i) * omega(K_{i^*}) / |C_i|)
        denom = sp.expand(
            sum(w[i] * w[inv_class[i]] / sp.Integer(class_sizes[i]) for i in range(r))
        )
        dim_sq = sp.simplify(sp.Integer(order) / denom)
        dim_expr = sp.sqrt(dim_sq)
        assert dim_expr.is_Integer and int(dim_expr) > 0, f"Non-integer irrep dim: {dim_expr}"
        dim = int(dim_expr)

        chi = [sp.radsimp(sp.expand(sp.Integer(dim) * w[i] / sp.Integer(class_sizes[i]))) for i in range(r)]
        irreps.append({"dim": dim, "chi": chi, "omega": w})

    # Zero-trust orthogonality verification
    sum_dim_sq = sum(ir["dim"] ** 2 for ir in irreps)
    ledger.check(f"F2B_{label}_sum_dim_sq_equals_order", sum_dim_sq == order, f"{sum_dim_sq}=={order}")

    # First orthogonality: (1/|G|) sum_i |C_i| chi_a(C_i) chi_b(C_{i^*}) == delta_{a,b}
    orth1_ok = True
    for a in range(r):
        for b in range(r):
            ip = sp.expand(
                sum(
                    sp.Integer(class_sizes[i]) * irreps[a]["chi"][i] * irreps[b]["chi"][inv_class[i]]
                    for i in range(r)
                )
                / sp.Integer(order)
            )
            expected = sp.Integer(1) if a == b else sp.Integer(0)
            if not exact_alg_zero(ip - expected):
                orth1_ok = False
    ledger.check(f"F2B_{label}_first_orthogonality", orth1_ok, f"r={r}")

    # Second orthogonality: sum_a chi_a(C_i) chi_a(C_{j^*}) == (|G|/|C_i|) delta_{i,j}
    orth2_ok = True
    for i in range(r):
        for j in range(r):
            val = sp.expand(
                sum(irreps[a]["chi"][i] * irreps[a]["chi"][inv_class[j]] for a in range(r))
            )
            expected = sp.Integer(order // class_sizes[i]) if i == j else sp.Integer(0)
            if not exact_alg_zero(val - expected):
                orth2_ok = False
    ledger.check(f"F2B_{label}_second_orthogonality", orth2_ok, f"r={r}")

    # Identify trivial irrep and dual (complex conjugate) index for each irrep
    triv_idx = -1
    dual_idx: list[int] = [-1] * r
    for a in range(r):
        if all(exact_alg_zero(irreps[a]["chi"][i] - 1) for i in range(r)):
            triv_idx = a
        for b in range(r):
            if all(exact_alg_zero(irreps[b]["chi"][i] - irreps[a]["chi"][inv_class[i]]) for i in range(r)):
                dual_idx[a] = b
                break
    ledger.check(
        f"F2B_{label}_trivial_and_duals_identified",
        triv_idx != -1 and all(x != -1 for x in dual_idx),
        f"triv={triv_idx}",
    )

    return {
        "order": order,
        "classes": classes,
        "elem_to_class": elem_to_class,
        "class_sizes": class_sizes,
        "class_orders": class_orders,
        "inv_class": inv_class,
        "irreps": irreps,
        "triv_idx": triv_idx,
        "dual_idx": dual_idx,
    }


# =============================================================================
# 7. F2-C: Exact Chevalley-Weil Formula & Induced-Character Cross-Check
# =============================================================================

def gauss_sum_substitutions(e_s: int, z: sp.Symbol) -> dict[sp.Expr, sp.Expr]:
    """
    Exact verified Gauss-sum embeddings of quadratic radicals into the
    cyclotomic quotient ring Q[z] / (Phi_{e_s}(z)), with exact algebraic
    verification that g(z)^2 == D (mod Phi_{e_s}(z)) for every entry.
    """
    phi = sp.cyclotomic_poly(e_s, z)
    subs: dict[sp.Expr, sp.Expr] = {}
    if e_s == 3:
        # Gauss sum sum_{t=0}^2 z^{t^2} = 1 + 2z = +I*sqrt(3)
        g = sum(z ** ((t * t) % 3) for t in range(3))
        assert sp.rem(sp.expand(g * g - sp.Integer(-3)), phi, z) == 0
        subs[sp.I * sp.sqrt(3)] = g
    elif e_s == 5:
        # Gauss sum sum_{t=0}^4 z^{t^2} = 1 + 2z + 2z^4 = +sqrt(5)
        g = sum(z ** ((t * t) % 5) for t in range(5))
        assert sp.rem(sp.expand(g * g - sp.Integer(5)), phi, z) == 0
        subs[sp.sqrt(5)] = g
    elif e_s == 6:
        # zeta_6^2 = zeta_3 => 1 + 2*zeta_6^2 = 2*zeta_6 - 1 = +I*sqrt(3)
        g = sp.rem(sp.expand(1 + 2 * (z ** 2)), phi, z)
        assert sp.rem(sp.expand(g * g - sp.Integer(-3)), phi, z) == 0
        subs[sp.I * sp.sqrt(3)] = g
    elif e_s == 7:
        # Gauss sum sum_{t=0}^6 z^{t^2} = 1 + 2z + 2z^2 + 2z^4 = +I*sqrt(7)
        g = sum(z ** ((t * t) % 7) for t in range(7))
        assert sp.rem(sp.expand(g * g - sp.Integer(-7)), phi, z) == 0
        subs[sp.I * sp.sqrt(7)] = g
    elif e_s == 8:
        # Generalized quadratic Gauss sum: zeta_8 + zeta_8^3 = +I*sqrt(2)
        g = z + z ** 3
        assert sp.rem(sp.expand(g * g - sp.Integer(-2)), phi, z) == 0
        subs[sp.I * sp.sqrt(2)] = g
    return subs


def compute_chevalley_weil_exact(
    s_perm: tuple[int, ...],
    u_perm: tuple[int, ...],
    degree: int,
    name: str,
    ledger: RefereeLedger,
) -> dict:
    """
    Given a regular cover generated by (s, u) (with h1 = s, h2 = u,
    h3 = (s * u)^{-1}, so h1 * h2 * h3 = 1), compute:
      - Exact branch orders [e1, e2, e3] and genus g
      - Exact irreducible character table (from scratch)
      - Exact holomorphic Chevalley-Weil multiplicity d_rho in H^{1,0}(Sigma_g)
        via exact cyclotomic polynomial arithmetic in Q[z]/(Phi_{e_s}(z))
      - Exact topological Chevalley-Weil multiplicity m_rho in H_1(Sigma_g; C)
      - Independent direct induced-character class sum formula
    """
    elems = generate_group([s_perm, u_perm], degree)
    order = len(elems)

    h1 = s_perm
    h2 = u_perm
    h3 = perm_inv(perm_mul(s_perm, u_perm))
    assert perm_mul(perm_mul(h1, h2), h3) == perm_id(degree)

    e1, e2, e3 = perm_order(h1), perm_order(h2), perm_order(h3)
    branch_orders = [e1, e2, e3]

    # Exact Riemann-Hurwitz genus
    g_frac = Fraction(1, 1) + Fraction(order, 2) * (
        Fraction(1, 1) - Fraction(1, e1) - Fraction(1, e2) - Fraction(1, e3)
    )
    ledger.check(
        f"F2C_{name}_RH_genus_integer",
        g_frac.denominator == 1 and g_frac.numerator >= 0,
        f"g={g_frac}",
    )
    genus = g_frac.numerator

    # Full exact character table from scratch
    ct = compute_exact_character_table(elems, degree, ledger, name)
    r = len(ct["irreps"])
    e2c = ct["elem_to_class"]
    irreps = ct["irreps"]
    triv_idx = ct["triv_idx"]
    dual_idx = ct["dual_idx"]

    # Cyclic powers of h1, h2, h3
    inertia = [(h1, e1), (h2, e2), (h3, e3)]
    inertia_classes = [
        [e2c[perm_pow(h, k)] for k in range(e)]
        for h, e in inertia
    ]

    z = sp.Symbol("z")
    cyclotomic_data = [
        (e_s, sp.cyclotomic_poly(e_s, z), gauss_sum_substitutions(e_s, z))
        for _h, e_s in inertia
    ]

    # Exact eigenvalue multiplicities N_{s, alpha}(rho) and Chevalley-Weil d_rho, m_rho
    d_hol: list[int] = []
    m_top: list[int] = []
    eig_mults_ok = True

    for a in range(r):
        chi = irreps[a]["chi"]
        dim = irreps[a]["dim"]
        delta_triv = 1 if a == triv_idx else 0
        cw_sum = Fraction(delta_triv - dim, 1)
        n0_sum = 0

        for s_idx, (e_s, phi_e, gsubs) in enumerate(cyclotomic_data):
            c_pows = inertia_classes[s_idx]
            chi_in_ring = [sp.expand(chi[c_pows[k]]).subs(gsubs) for k in range(e_s)]
            total_n = 0
            for alpha in range(e_s):
                poly_acc = sp.expand(
                    sum(
                        chi_in_ring[k] * (z ** ((e_s - (k * alpha) % e_s) % e_s))
                        for k in range(e_s)
                    )
                )
                rem = sp.rem(poly_acc, phi_e, z) / sp.Integer(e_s)
                if not rem.is_Integer or int(rem) < 0:
                    eig_mults_ok = False
                n_val = int(rem)
                total_n += n_val
                if alpha == 0:
                    n0_sum += n_val
                else:
                    cw_sum += Fraction(n_val * (e_s - alpha), e_s)
            if total_n != dim:
                eig_mults_ok = False

        assert cw_sum.denominator == 1 and cw_sum.numerator >= 0, f"Invalid d_rho={cw_sum} for {name}"
        d_hol.append(cw_sum.numerator)
        m_top.append(2 * delta_triv + dim - n0_sum)

    ledger.check(f"F2C_{name}_eigenvalue_mults_valid", eig_mults_ok, f"r={r}")

    # Verify sum d_rho * dim(rho) == g (holomorphic dimension!)
    dim_H10 = sum(d_hol[a] * irreps[a]["dim"] for a in range(r))
    ledger.check(f"F2C_{name}_holomorphic_dim_equals_g", dim_H10 == genus, f"dim_H10={dim_H10}, g={genus}")

    # Verify m_rho^{CW} = d_rho + d_{bar rho} equals direct Euler-Poincare m_top
    m_cw = [d_hol[a] + d_hol[dual_idx[a]] for a in range(r)]
    ledger.check(
        f"F2C_{name}_CW_matches_topological_mults",
        m_cw == m_top,
        f"m_cw={m_cw}, m_top={m_top}",
    )

    dim_H1_kept = sum(m_cw[a] * irreps[a]["dim"] for a in range(r))
    dim_H1_inv = m_cw[triv_idx]
    chi_norm2_from_mults = sum(m * m for m in m_cw)

    ledger.check(f"F2C_{name}_dim_H1_equals_2g", dim_H1_kept == 2 * genus, f"{dim_H1_kept}=={2 * genus}")
    ledger.check(f"F2C_{name}_H1_invariants_zero", dim_H1_inv == 0, f"H1^G={dim_H1_inv}")

    # Reconstruct character on each class from irreps AND independently from induced class sums
    # Ind_{<h_s>}^G(1)(C_i) = (|G| / (|C_i| * e_s)) * |C_i cap <h_s>|
    class_profile_cw: list[list[int]] = []
    class_profile_ind: list[list[int]] = []
    inertia_subgroups = [{perm_pow(h, k) for k in range(e)} for h, e in inertia]

    for i in range(r):
        chi_cw_expr = sp.expand(sum(sp.Integer(m_cw[a]) * irreps[a]["chi"][i] for a in range(r)))
        assert chi_cw_expr.is_Integer, f"Non-integer H1 character value: {chi_cw_expr}"
        chi_cw_int = int(chi_cw_expr)

        # Direct induced-character class sum formula
        cls_set = set(ct["classes"][i])
        ind_sum = Fraction(0, 1)
        for s_idx, (_h, e_s) in enumerate(inertia):
            inter = len(cls_set & inertia_subgroups[s_idx])
            ind_sum += Fraction(order * inter, ct["class_sizes"][i] * e_s)
        chi_ind_frac = Fraction(2 + (order if i == 0 else 0), 1) - ind_sum
        assert chi_ind_frac.denominator == 1
        chi_ind_int = chi_ind_frac.numerator

        class_profile_cw.append([ct["class_sizes"][i], ct["class_orders"][i], chi_cw_int])
        class_profile_ind.append([ct["class_sizes"][i], ct["class_orders"][i], chi_ind_int])

    ledger.check(
        f"F2C_{name}_character_CW_matches_induced_formula",
        class_profile_cw == class_profile_ind,
        f"classes={r}",
    )

    # Independent norm^2 from class sum: (1/|G|) sum |C_i| * chi(C_i)^2
    chi_norm2_from_classes = Fraction(
        sum(row[0] * (row[2] ** 2) for row in class_profile_ind), order
    )
    ledger.check(
        f"F2C_{name}_norm2_mults_matches_class_sum",
        chi_norm2_from_classes == Fraction(chi_norm2_from_mults, 1),
        f"mults={chi_norm2_from_mults}, classes={chi_norm2_from_classes}",
    )

    # Record active irreps in H^{1,0} and H_1
    active_H10 = sorted((irreps[a]["dim"], d_hol[a]) for a in range(r) if d_hol[a] > 0)
    active_H1 = sorted((irreps[a]["dim"], m_cw[a], dual_idx[a] != a) for a in range(r) if m_cw[a] > 0)

    return {
        "name": name,
        "group_order": order,
        "branch_orders": branch_orders,
        "genus": genus,
        "dim_H1_kept": dim_H1_kept,
        "dim_H1_gauged_invariants": dim_H1_inv,
        "chi_norm2_sum_mult_sq": chi_norm2_from_mults,
        "class_character_profile": sorted(class_profile_cw),
        "active_H10": active_H10,
        "active_H1": active_H1,
    }


def build_small_degree_coset_reps(census_by_d: dict[int, list[dict]]) -> dict[str, tuple[tuple[int, ...], tuple[int, ...], int]]:
    """
    Independent second permutation-on-cosets realization of all 10 groups
    on small coset spaces (degrees 1, 2, 3, 3, 4, 4, 5, 12, 8, 7), pulling
    Bolza GL(2,3) and Klein PSL(2,7) directly from our F1 ribbon-map census!
    """
    # X(6) = S_3 x A_4 acting transitively on 3 * 4 = 12 cosets of C_2 x C_3
    s_s3 = (1, 0, 2)
    u_s3 = (1, 2, 0)
    s_a4 = (1, 0, 3, 2)
    u_a4 = (1, 2, 0, 3)
    s_x6 = tuple(s_s3[a] * 4 + s_a4[b] for a in range(3) for b in range(4))
    u_x6 = tuple(u_s3[a] * 4 + u_a4[b] for a in range(3) for b in range(4))

    # Pull Bolza GL(2,3) (order 48, degree 8) and Klein PSL(2,7) (order 168, degree 7)
    # directly from our F1 bipartite ribbon-map census!
    bolza_rec = next(r for r in census_by_d[8] if r["group_order"] == 48)
    klein_rec = next(r for r in census_by_d[7] if r["group_order"] == 168)
    # Note: in F1, rep = (s0, s1) where s0^3 = 1, s1^2 = 1; here s has order 2, u has order 3.
    bolza_u, bolza_s = bolza_rec["rep"]
    klein_u, klein_s = klein_rec["rep"]

    return {
        "C1_trivial": ((0,), (0,), 1),
        "C2": ((1, 0), (0, 1), 2),
        "C3": ((0, 1, 2), (1, 2, 0), 3),
        "S3_Delta232": (s_s3, u_s3, 3),
        "A4_Delta233": (s_a4, u_a4, 4),
        "S4_Delta234": ((0, 1, 3, 2), (1, 2, 0, 3), 4),
        "A5_Delta235": ((1, 0, 3, 2, 4), (0, 2, 4, 3, 1), 5),
        "X6_PSL2_Z6_Delta236": (s_x6, u_x6, 12),
        "Bolza_GL2_F3_Delta238": (bolza_s, bolza_u, 8),
        "Klein_PSL2_F7_Delta237": (klein_s, klein_u, 7),
    }


def audit_F2(
    arc_data: dict, census_by_d: dict[int, list[dict]], ledger: RefereeLedger
) -> list[dict]:
    """
    Independently construct all 10 regular covers via TWO disjoint pure-permutation
    coset constructions (Todd-Coxeter regular coset enumeration + small-degree
    coset actions), compute exact Chevalley-Weil decompositions for all 10,
    and compare every single field against arcF_out.json.
    """
    presentations: list[tuple[str, list[str], int]] = [
        ("C1_trivial", ["s", "u"], 1),
        ("C2", ["ss", "u"], 2),
        ("C3", ["s", "uuu"], 3),
        ("S3_Delta232", ["ss", "uuu", "susu"], 6),
        ("A4_Delta233", ["ss", "uuu", "sususu"], 12),
        ("S4_Delta234", ["ss", "uuu", "susususu"], 24),
        ("A5_Delta235", ["ss", "uuu", "sususususu"], 60),
        # X(6) = PSL(2, Z/6Z) = S_3 x A_4: quotient of Delta(2,3,6) by ((su)^2 (su^{-1})^2)^2 = 1
        ("X6_PSL2_Z6_Delta236", ["ss", "uuu", "susususususu", "sususUsUsususUsU"], 72),
        # Bolza = GL(2, 3): central extension of Delta(2,3,4) = S_4 via [(su)^4, s] = 1
        ("Bolza_GL2_F3_Delta238", ["ss", "uuu", "susususususususu", "sususususUSUSUSUSS"], 48),
        # Klein = PSL(2, 7): Dyck-Coxeter presentation Delta(2,3,7) with [s, u]^4 = 1
        ("Klein_PSL2_F7_Delta237", ["ss", "uuu", "sususususususu", "suSUsuSUsuSUsuSU"], 168),
    ]

    small_reps = build_small_degree_coset_reps(census_by_d)
    f2_ref = {entry["name"]: entry for entry in arc_data["F2_regular_covers_chevalley_weil"]["regular_covers"]}

    ledger.check("F2_cover_count_is_10", len(f2_ref) == 10, f"json_count={len(f2_ref)}")

    reports: list[dict] = []
    for name, rels, expected_order in presentations:
        # Construction 1: Todd-Coxeter regular permutation representation on |G| cosets
        s_tc, u_tc = todd_coxeter_regular(rels)
        deg_tc = len(s_tc)
        ledger.check(
            f"F2A_{name}_TC_coset_order",
            deg_tc == expected_order,
            f"tc_deg={deg_tc}, expected={expected_order}",
        )
        res_tc = compute_chevalley_weil_exact(s_tc, u_tc, deg_tc, f"{name}_TC", ledger)

        # Construction 2: Small-degree faithful coset permutation representation
        s_sm, u_sm, deg_sm = small_reps[name]
        res_sm = compute_chevalley_weil_exact(s_sm, u_sm, deg_sm, f"{name}_coset", ledger)

        # Cross-check that both independent permutation constructions yield identical results!
        fields_to_match = [
            "group_order",
            "branch_orders",
            "genus",
            "dim_H1_kept",
            "dim_H1_gauged_invariants",
            "chi_norm2_sum_mult_sq",
            "class_character_profile",
            "active_H10",
            "active_H1",
        ]
        both_match = all(res_tc[k] == res_sm[k] for k in fields_to_match)
        ledger.check(
            f"F2_TC_matches_small_coset_{name}",
            both_match,
            f"order={res_tc['group_order']}, g={res_tc['genus']}, active_H1={res_tc['active_H1']}",
        )

        # Verify specific structural theorems (H1=0 on finite ladder; 1+1bar, 2+2bar, 3+3bar on higher genus)
        if name in {"C1_trivial", "C2", "C3", "S3_Delta232", "A4_Delta233", "S4_Delta234", "A5_Delta235"}:
            ledger.check(
                f"F2_finite_rung_H1_vanishes_{name}",
                res_tc["dim_H1_kept"] == 0 and res_tc["chi_norm2_sum_mult_sq"] == 0 and res_tc["active_H1"] == [],
                f"dim_H1={res_tc['dim_H1_kept']}",
            )
        elif name == "X6_PSL2_Z6_Delta236":
            # g=1: 1 + 1bar (two conjugate 1D irreps with mult 1)
            ledger.check(
                "F2_X6_exact_1_plus_1bar",
                res_tc["genus"] == 1
                and res_tc["chi_norm2_sum_mult_sq"] == 2
                and res_tc["active_H10"] == [(1, 1)]
                and res_tc["active_H1"] == [(1, 1, True), (1, 1, True)],
                f"H10={res_tc['active_H10']}, H1={res_tc['active_H1']}",
            )
        elif name == "Bolza_GL2_F3_Delta238":
            # g=2: 2 + 2bar (two conjugate 2D irreps with mult 1)
            ledger.check(
                "F2_Bolza_exact_2_plus_2bar",
                res_tc["genus"] == 2
                and res_tc["chi_norm2_sum_mult_sq"] == 2
                and res_tc["active_H10"] == [(2, 1)]
                and res_tc["active_H1"] == [(2, 1, True), (2, 1, True)],
                f"H10={res_tc['active_H10']}, H1={res_tc['active_H1']}",
            )
        elif name == "Klein_PSL2_F7_Delta237":
            # g=3: 3 + 3bar (two conjugate 3D irreps with mult 1)
            ledger.check(
                "F2_Klein_exact_3_plus_3bar",
                res_tc["genus"] == 3
                and res_tc["chi_norm2_sum_mult_sq"] == 2
                and res_tc["active_H10"] == [(3, 1)]
                and res_tc["active_H1"] == [(3, 1, True), (3, 1, True)],
                f"H10={res_tc['active_H10']}, H1={res_tc['active_H1']}",
            )

        # Compare EVERY field against arcF_out.json
        j = f2_ref[name]
        ledger.check(f"F2_json_group_order_{name}", res_tc["group_order"] == j["group_order"], f"{res_tc['group_order']}=={j['group_order']}")
        ledger.check(f"F2_json_branch_orders_{name}", res_tc["branch_orders"] == j["branch_orders"], f"{res_tc['branch_orders']}=={j['branch_orders']}")
        ledger.check(f"F2_json_genus_{name}", res_tc["genus"] == j["genus"], f"{res_tc['genus']}=={j['genus']}")
        ledger.check(f"F2_json_dim_H1_kept_{name}", res_tc["dim_H1_kept"] == j["dim_H1_kept"], f"{res_tc['dim_H1_kept']}=={j['dim_H1_kept']}")
        ledger.check(
            f"F2_json_dim_H1_invariants_{name}",
            res_tc["dim_H1_gauged_invariants"] == j["dim_H1_gauged_invariants"],
            f"{res_tc['dim_H1_gauged_invariants']}=={j['dim_H1_gauged_invariants']}",
        )
        ledger.check(
            f"F2_json_chi_norm2_{name}",
            res_tc["chi_norm2_sum_mult_sq"] == j["chi_norm2_sum_mult_sq"],
            f"{res_tc['chi_norm2_sum_mult_sq']}=={j['chi_norm2_sum_mult_sq']}",
        )
        ledger.check(
            f"F2_json_class_character_profile_{name}",
            res_tc["class_character_profile"] == sorted(j["class_character_profile"]),
            f"len={len(res_tc['class_character_profile'])}",
        )
        reports.append(res_tc)

    return reports


# =============================================================================
# 8. Main Entrypoint
# =============================================================================

def main() -> int:
    script_path = Path(__file__).resolve()
    out_json_path = script_path.parent / "arcF_out.json"
    ledger = RefereeLedger()

    sha256 = audit_self_ast(script_path, ledger)
    arc_data = json.loads(out_json_path.read_text(encoding="utf-8"))

    # Top-level metadata sanity checks
    ledger.check("META_arc_label", arc_data.get("arc") == "ArcF_ladder_dessins_covers", str(arc_data.get("arc")))
    ledger.check(
        "META_ast_hygiene_clean",
        arc_data.get("ast_hygiene", {}).get("clean") is True
        and arc_data.get("ast_hygiene", {}).get("float_literals") == 0
        and arc_data.get("ast_hygiene", {}).get("complex_literals") == 0
        and arc_data.get("ast_hygiene", {}).get("casts") == 0
        and arc_data.get("ast_hygiene", {}).get("bad_imports") == 0,
        str(arc_data.get("ast_hygiene")),
    )
    ledger.check("META_firewall", arc_data.get("firewall") == "0 of 19", str(arc_data.get("firewall")))

    # F1 Audit
    census_by_d = audit_F1(arc_data, ledger)

    # F2 Audit
    f2_reports = audit_F2(arc_data, census_by_d, ledger)

    passed, total, failures = ledger.summary()
    verdict = "PASS" if passed == total else "FAIL"

    print(f"REFEREE SCRIPT: {script_path}")
    print(f"SCRIPT SHA-256: {sha256}")
    print(f"TARGET JSON   : {out_json_path}")
    print(f"CHECKS PASSED : {passed} / {total}")
    print("F2 IRREP DECOMPOSITION SUMMARY:")
    for rep in f2_reports:
        print(
            f"  {rep['name']:24s} |G|={rep['group_order']:3d} "
            f"branch={rep['branch_orders']} g={rep['genus']} "
            f"H1^G={rep['dim_H1_gauged_invariants']} dimH1={rep['dim_H1_kept']} "
            f"<chi,chi>={rep['chi_norm2_sum_mult_sq']} "
            f"H10={rep['active_H10']} H1={rep['active_H1']}"
        )
    if failures:
        print("FAILURES:")
        for fname, fdetail in failures:
            print(f"  [FAIL] {fname}: {fdetail}")
    print(f"VERDICT: {verdict}")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
