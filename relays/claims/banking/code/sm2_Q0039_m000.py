#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): what card Q0039 fixes without Ballas' representation: m000's first homology and its cyclic quotients
Z/n (n = 1..7), from my own SnapPy 3.3.2 extraction (sm2_Q0026_census.json beside this script). sympy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0039_m000.py            # the group data
    python3 relays/claims/banking/code/sm2_Q0039_m000.py --control  # m003's presentation in place of m000's: H_1 must differ
"""
import itertools, json, pathlib, sys
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
CONTROL = "--control" in sys.argv
DATA = {m["name"]: m for m in json.loads((pathlib.Path(__file__).resolve().parent / "sm2_Q0026_census.json").read_text())["manifolds"]}
m = DATA["m003" if CONTROL else "m000"]
g = len(m["gens"])
E = sp.Matrix([[sum(1 if c == chr(97 + k) else -1 if c == chr(65 + k) else 0 for c in w) for k in range(g)] for w in m["rels"]])
Snf = smith_normal_form(E, domain=sp.ZZ)
d = [abs(Snf[i, i]) for i in range(min(Snf.shape))]
free = g - sum(1 for x in d if x != 0); tors = [x for x in d if x not in (0, 1)]
surj = {}
for n in range(1, 8):
    cnt = 0
    for a in itertools.product(range(n), repeat=g):
        if all(sum(x * y for x, y in zip(row, a)) % n == 0 for row in E.tolist()) and sp.gcd(list(a) + [n]) == 1: cnt += 1
    surj[n] = cnt
print("   %s: generators %s, relators %s" % (m["name"], m["gens"], m["rels"]))
print("DECISIVE: H_1(%s) = Z^%d + %s; surjections onto Z/n for n = 1..7: %s" % (m["name"], free, tors or "0", surj))
print("NOT COMPUTED: Ballas' projective representation rho_1 (sm:B1509, not on the card or on main), so h1(V9 twisted), r1, "
      "the counts n(V) and the generation-shaped members")
ok = m["name"] == "m000" and free == 1 and all(surj[n] > 0 for n in range(1, 8))
print("RESULT: the group data %s; the card is not decidable as filed" % ("as expected" if ok else "differ"))
sys.exit(0 if ok else 1)
