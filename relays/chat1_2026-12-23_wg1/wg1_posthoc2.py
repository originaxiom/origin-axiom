#!/usr/bin/env python3
"""W-G1, post hoc 2 (committed before it runs). The odd and the even waves carry a relative factor that is partly a convention: the lift of
the meridian to SL(2) is fixed up to a sign, and -1 acts as -1 on the odd ones and +1 on the even ones.
1. Is L2(F) irreducible under G, for each five F? (The mean of |character|^2, which no scalar changes.) If it is, it can never be the sum of
   two fives, whatever scalars are put on whatever sector, and the answer to the card is no without any search. If not, its pieces' sizes.
2. The meridian alone with a relative factor k between the ten even and the six odd eigenvalues, k over all 80th roots of unity: for which k is
   it, up to a scalar, an element of Spin(10)? The value k = -1 is the other lift.
3. The meridian's spectrum itself, in sixteenths of a turn, odd and even.
    python3 relays/chat1_2026-12-23_wg1/wg1_posthoc2.py
"""
import contextlib
import io
import sys

import numpy as np

sys.dont_write_bytecode = True
import wg1_home as H

with contextlib.redirect_stdout(io.StringIO()):
    import wg1_posthoc as P

G, _, _ = H.group(P.gens)
ix = {g: i for i, g in enumerate(G)}
sq = np.array([ix[H.mul(g, g)] for g in G])
odd = set(P.d["odd"])
for F in P.fives:
    c = np.array([H.tr(H.part(g, F)) for g in G])
    L2, S2 = (c ** 2 - c[sq]) / 2, (c ** 2 + c[sq]) / 2
    print("1. the %s five: mean |character|^2 of L2(F) %.6f, of S2(F) %.6f" % ("odd " if set(F) <= odd else "even", np.mean(abs(L2) ** 2), np.mean(abs(S2) ** 2)))


def spec(g, O):
    seen, out = set(), []
    for i in O:
        if i in seen:
            continue
        j, m, n = i, 0, 0
        while j not in seen:
            seen.add(j)
            m += g[1][j]
            j, n = g[0][j], n + 1
        out += [(10 * m // n + 80 * k // n) % 80 for k in range(n)]
    return out


A = P.gens[0]
so, se = spec(A, sorted(odd)), spec(A, [i for i in range(16) if i not in odd])
print("3. the meridian's eigenvalues in sixteenths of a turn: odd %s ; even %s" % (sorted(x // 5 for x in so), sorted(x // 5 for x in se)))
ok = [k for k in range(80) if P.spin(so + [(x + k) % 80 for x in se])]
print("2. relative factors (of 80) for which the meridian alone fits Spin(10) x U(1):", ok, "| the other lift, 40:", 40 in ok)
