#!/usr/bin/env python3
"""
Card A2-ORDER30-GALOIS-TORSOR (refiles Q0054, pure arithmetic half) —
Exact |a|-Fiber Partition of All 288 Primitive Order-30 Pairs Into 12 T-Invariant
5-Part Chords (16 T-Orbits) + 4 Non-5-Part Fibers (16 T-Orbits), and Exact Cyclic
Order-4 Galois Group Gal(Q(zeta_30)^+/Q) = (Z/30Z)^x / {+-1} ~= C_4 Partitioning
J_12 Into Four Orbits.

Seat code: fam3-v1-high-03 (agy-002/verify). Standard library only.
Zero AST float literals. Read-only default run. Strictly 0 of 19.
"""
import ast
import math
import pathlib
import sys
from collections import defaultdict


def canon_pair_mod(a, b, N):
    a %= N
    b %= N
    na, nb = (-a) % N, (-b) % N
    return min((a, b), (na, nb))


def analyze_order30():
    N = 30
    pts = []
    pairs_set = set()
    for a in range(N):
        for b in range(N):
            if math.gcd(math.gcd(a, b), N) == 1:
                pts.append((a, b))
                pairs_set.add(canon_pair_mod(a, b, N))
    pairs = sorted(pairs_set)
    assert len(pts) == 576 and len(pairs) == 288

    # Partition by exact |a|-fiber j in {0..15} (for canonical (a, b) with 0 <= a <= 15)
    fibers = defaultdict(list)
    for a, b in pairs:
        assert 0 <= a <= 15
        fibers[a].append((a, b))

    J12 = [j for j in range(16) if j % 5 != 0]
    non5 = [j for j in range(16) if j % 5 == 0]
    assert J12 == [1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14]
    assert non5 == [0, 5, 10, 15]

    p5_count = sum(len(fibers[j]) for j in J12)
    no5_count = sum(len(fibers[j]) for j in non5)
    sizes_j12_sorted = sorted((len(fibers[j]) for j in J12), reverse=True)
    sizes_non5 = [len(fibers[j]) for j in non5]

    # T-action: T(a, b) = (a, b - a) mod 30 on +-v
    def act_T(v):
        return canon_pair_mod(v[0], v[1] - v[0], N)

    all_fibers_T_inv = True
    t_orbits_j12 = 0
    t_orbits_non5 = 0
    per_j12_orbits = {}
    per_non5_orbits = {}
    for j in range(16):
        fset = set(fibers[j])
        if not all(act_T(v) in fset for v in fset):
            all_fibers_T_inv = False
        rem = set(fset)
        n_orb = 0
        while rem:
            cur = min(rem)
            while cur in rem:
                rem.remove(cur)
                cur = act_T(cur)
            n_orb += 1
        if j in J12:
            t_orbits_j12 += n_orb
            per_j12_orbits[j] = n_orb
        else:
            t_orbits_non5 += n_orb
            per_non5_orbits[j] = n_orb

    # Galois group G = (Z/30Z)^x / {+-1} represented by {min(u, 30-u) : gcd(u, 30)=1}
    gal_elems = sorted({min(u, N - u) for u in range(1, N) if math.gcd(u, N) == 1})
    assert gal_elems == [1, 7, 11, 13]

    def gal_mul(u, v):
        p = (u * v) % N
        return min(p, N - p)

    gal_orders = {}
    for u in gal_elems:
        cur, o = u, 1
        while cur != 1:
            cur = gal_mul(cur, u); o += 1
        gal_orders[u] = o
    is_cyclic_c4 = (len(gal_elems) == 4 and sorted(gal_orders.values()) == [1, 2, 4, 4])

    # Galois orbits on J_12 under j -> min(u*j mod 30, (-u*j) mod 30)
    orbs_seen = set()
    gal_orbits = []
    for j in J12:
        if j in orbs_seen:
            continue
        orb = sorted({min((u * j) % N, (-u * j) % N) for u in gal_elems})
        orbs_seen.update(orb)
        gal_orbits.append(orb)
    expected_orbits = [[1, 7, 11, 13], [2, 4, 8, 14], [3, 9], [6, 12]]
    orbits_const_size = all(len({len(fibers[j]) for j in orb}) == 1 for orb in gal_orbits)
    orbit_sizes = [len(fibers[orb[0]]) for orb in gal_orbits]

    # Planted controls
    # PF1: wrong T-action T'(a,b)=(a+b, b) breaks |a|-fiber invariance on J_12
    pf1 = not all(canon_pair_mod(v[0] + v[1], v[1], N)[0] == v[0] for v in fibers[1])
    # PF2: wrong level N=15 has 96 primitive pairs != 288
    pairs15 = {canon_pair_mod(a, b, 15) for a in range(15) for b in range(15) if math.gcd(math.gcd(a, b), 15) == 1}
    pf2 = (len(pairs15) == 96)
    pf_caught = int(pf1) + int(pf2)

    ok = (
        len(pts) == 576 and len(pairs) == 288
        and p5_count == 240 and no5_count == 48
        and sizes_j12_sorted == [30, 30, 30, 30, 20, 20, 15, 15, 15, 15, 10, 10]
        and sizes_non5 == [4, 24, 12, 8]
        and all_fibers_T_inv
        and t_orbits_j12 == 16 and t_orbits_non5 == 16
        and all(v in (1, 2) for v in per_j12_orbits.values())
        and all(v == 4 for v in per_non5_orbits.values())
        and is_cyclic_c4 and gal_orders == {1: 1, 7: 4, 11: 2, 13: 4}
        and gal_orbits == expected_orbits and orbits_const_size and orbit_sizes == [30, 15, 20, 10]
        and pf_caught == 2
    )
    return {
        "ok": ok, "pts": len(pts), "pairs": len(pairs), "p5": p5_count, "no5": no5_count,
        "t_inv": all_fibers_T_inv, "t_orb_j12": t_orbits_j12, "t_orb_no5": t_orbits_non5,
        "c4": is_cyclic_c4, "n_gal_orb": len(gal_orbits), "orb_sz": orbit_sizes, "pf": pf_caught,
    }


def count_ast_floats(path: pathlib.Path) -> int:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))


def run_control():
    """Failing control: wrong T-action (a+b, b) breaks |a|-fiber invariance and N=15 != 288; exits 1 with 0 stderr."""
    N = 30
    f1 = [canon_pair_mod(1, b, N) for b in range(N) if math.gcd(math.gcd(1, b), N) == 1]
    t_wrong_inv = all(canon_pair_mod(v[0] + v[1], v[1], N)[0] == v[0] for v in f1)
    pairs15 = len({canon_pair_mod(a, b, 15) for a in range(15) for b in range(15) if math.gcd(math.gcd(a, b), 15) == 1})
    ok_planted = t_wrong_inv and (pairs15 == 288)
    print("CONTROL_FAIL: wrong_T_fiber_inv=%s pairs_N15=%d ok=%s" % (t_wrong_inv, pairs15, ok_planted))
    return 0 if ok_planted else 1


def main():
    if "--control" in sys.argv[1:]:
        sys.exit(run_control())
    af = count_ast_floats(pathlib.Path(__file__).resolve())
    r = analyze_order30()
    all_ok = bool(r["ok"] and af == 0)
    print(
        "DECISIVE: ORDER30_GALOIS_TORSOR ok=%s pts=%d pairs=%d p5=%d no5=%d T_inv=%s "
        "T_orb=(%d,%d) gal_C4=%s gal_orbs=%d orb_sz=%s PF=%d/2 floats=%d"
        % (
            all_ok, r["pts"], r["pairs"], r["p5"], r["no5"], r["t_inv"],
            r["t_orb_j12"], r["t_orb_no5"], r["c4"], r["n_gal_orb"], r["orb_sz"], r["pf"], af,
        )
    )
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
