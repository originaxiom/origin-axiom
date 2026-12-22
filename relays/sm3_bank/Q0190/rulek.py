"""sm3 (fam1-v1-unset-06): rule K computed from main's frozen census, for cards Q0132 and Q0190.
Every count is my own, from the census file's presentations: surjections onto 2T, 2O, 2I modulo Aut (bpg), the Z/3 and
(Z/2)^3 plants from the relator matrix, the three steps after E6 (census_mine), and the per-object comparison with B993's
2T counts on its 400 manifolds (b993_rows.json, main's own computed values). Standard library, numpy and sympy."""
import hashlib
import itertools
import json
import os
from fractions import Fraction as Fr

import bpg
import census_mine

HERE = os.path.dirname(os.path.abspath(__file__))
CENSUS = os.path.join(HERE, "..", "..", "..", "data", "census", "census_le6_one_cusped.json")
CENSUS_SHA = "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"


def rank_mod(A, p, ncols):
    M = [list(r) for r in A]
    rank, col = 0, 0
    while rank < len(M) and col < ncols:
        piv = next((i for i in range(rank, len(M)) if M[i][col] % p), None)
        if piv is None:
            col += 1
            continue
        M[rank], M[piv] = M[piv], M[rank]
        iv = pow(M[rank][col], -1, p)
        M[rank] = [(x * iv) % p for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][col] % p:
                f = M[i][col]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rank])]
        rank, col = rank + 1, col + 1
    return rank


def exponents(gens, rels):
    return [[r.count(g) - r.count(g.upper()) for g in gens] for r in rels]


def nonzero_homs(A, p, k):
    return sum(1 for v in itertools.product(range(p), repeat=k)
               if any(v) and all(sum(a * b for a, b in zip(row, v)) % p == 0 for row in A))


def kernel_orders():
    """element orders of the kernel of SU(3) x SU(2) x U(1) -> S(U(3) x U(2)), U(1) as diag(z^2, z^2, z^2, z^-3, z^-3)"""
    N = 360
    ker = [Fr(k, N) for k in range(N) if (Fr(-2 * k, N) * 3).denominator == 1 and (Fr(3 * k, N) * 2).denominator == 1]
    return sorted(x.denominator for x in ker)


def compute(control=False):
    raw = open(CENSUS, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    C = json.loads(raw.decode("utf-8"))["manifolds"]
    if control:                                   # planted: m004's relator replaced by its first generator alone
        C = [dict(m, relators=[m["generators"][0]]) if m["name"] == "m004" else m for m in C]
    groups = {"2T": bpg.Group(*bpg.sl2(3)), "2O": bpg.Group(*bpg.two_O()), "2I": bpg.Group(*bpg.sl2(5))}
    rows = []
    for m in C:
        g, r = m["generators"], m["relators"]
        row = {"name": m["name"], "k": len(g)}
        for key, G in groups.items():
            s = G.surjections(g, r)
            row[key] = (s, s // len(G.aut), s % len(G.aut))
        A = exponents(g, r)
        row["z3"] = nonzero_homs(A, 3, len(g))
        row["d3"] = len(g) - rank_mod(A, 3, len(g))
        row["d2"] = len(g) - rank_mod(A, 2, len(g))
        rows.append(row)
    orders = {k: len(G.T) for k, G in groups.items()}
    auts = {k: len(G.aut) for k, G in groups.items()}
    k6, cyc, one, along, s2 = census_mine.post_e6()
    B = json.load(open(os.path.join(HERE, "b993_rows.json")))
    by = {r["name"]: r for r in rows}
    first = [r["name"] for r in rows[:len(B["rows"])]]
    same_names = sorted(b[0] for b in B["rows"]) == sorted(first) and len(set(first)) == len(first)
    agree = sum(1 for nm, k, s, c in B["rows"] if nm in by and by[nm]["k"] == k and by[nm]["2T"][0] == s
                and by[nm]["2T"][1] == c)
    return {"sha": sha, "rows": rows, "orders": orders, "auts": auts, "post": (k6, cyc, one, along, s2),
            "kernel_orders": kernel_orders(), "b993": B, "b993_same_names": same_names, "b993_agree": agree}


def summary(R):
    rows = R["rows"]
    n = len(rows)
    two = [r for r in rows if r["k"] == 2]
    m4 = next(r for r in rows if r["name"] == "m004")
    s = {
        "n": n, "two_gen": len(two), "three_gen": sum(1 for r in rows if r["k"] == 3),
        "exact": all(r[k][2] == 0 for r in rows for k in ("2T", "2O", "2I")),
        "onto_2T": sum(1 for r in rows if r["2T"][1] > 0),
        "at_m004_count": sum(1 for r in rows if r["2T"][1] == 2),
        "onto_2O": sum(1 for r in rows if r["2O"][1] > 0),
        "onto_2I": sum(1 for r in rows if r["2I"][1] > 0),
        "m004": (m4["2T"][1], m4["2O"][1], m4["2I"][1]),
        "z3_holds": sum(1 for r in rows if r["z3"] > 0),
        "z3_formula": sum(1 for r in rows if r["z3"] == 3 ** r["d3"] - 1),
        "z2cube_two_gen": sum(1 for r in two if r["d2"] >= 3),
        "b993_n": len(R["b993"]["rows"]), "b993_agree": R["b993_agree"],
        "b993_onto": sum(1 for b in R["b993"]["rows"] if b[3] > 0),
    }
    k6, cyc, one, along, s2 = R["post"]
    s["post"] = (k6 == 6 and cyc and R["kernel_orders"] == [1, 2, 3, 3, 6, 6], one and along, s2 == Fr(3, 8))
    return s
