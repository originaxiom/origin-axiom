#!/usr/bin/env python3
"""Post hoc, outside the verdict (after the run and its referee): the least set of lines holding both carriers that is
closed under both T and the units (a union of <T, -I>-cusps closed under (Z/NZ)^x), the reading of the card's "rules"
its referee proposed. Uses the check's own functions.

    python3 relays/chat1_2026-11-30_peer_q0131/q0131_posthoc.py
"""
import pathlib
import sys
from fractions import Fraction as F

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import q0131_check as C  # noqa: E402


def closure_tu(S):
    out, st = set(S), list(S)
    while st:
        v = st.pop()
        for w in [C.T(v)] + [C.scale(v, u) for u in C.units(C.order(v))]:
            if w not in out:
                out.add(w)
                st.append(w)
    return out


carriers = [C.line(F(2, 5), F(1, 10)), C.line(F(2, 5), F(1, 2))]
K = {C.line(F(2, 5), F(k, 10)) for k in (1, 3, 5, 7, 9)}
Kp = {C.line(F(1, 5), F(k, 10)) for k in (1, 3, 5, 7, 9)}
least = closure_tu(set(carriers))
four = C.unit_closure(set(carriers))
print("closed under T and the units: %d lines, equal to K u K': %s" % (len(least), least == K | Kp))
print("the unit-closed 4-line set is closed under T: %s" % all(C.T(v) in four for v in four))
