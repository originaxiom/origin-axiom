#!/usr/bin/env python3
"""M55: a force that counts the letters. Exact. python3 check.py"""
from fractions import Fraction as F
rep = {0: (1, 0), 2: (10, 3), 4: (5, 1)}                    # letters: states, weight under SU(5) twice
for nm, q in (("q = number of letters", lambda k: F(k)), ("q = number less 5/2, which a field that is its own opposite asks for", lambda k: F(k) - F(5, 2))):
    print(nm, ": sum q %s, sum q^3 %s, with SU(5) twice %s; opposite has the opposite charge: %s" % (sum(n * q(k) for k, (n, _) in rep.items()), sum(n * q(k) ** 3 for k, (n, _) in rep.items()), sum(t * q(k) for k, (_, t) in rep.items()), all(q(5 - k) == -q(k) for k in range(6))))
