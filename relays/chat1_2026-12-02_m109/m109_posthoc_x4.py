#!/usr/bin/env python3
"""Post hoc to this seat's M109 check (written after its run, before this script's own run): C2.3 where K_psi is not
trivial for m = 2.

The run's X4 tested C2.3 at its first levels, k = 2m + 3: on (3,3,3) at k = 5 (m = 1) K_psi has order 3, a real test; on
(9,9,9) at k = 7 (m = 2) K_psi is trivial, so the m >= 2 case was tested vacuously. This script repeats X4's computation
(the check's own function, imported) one level up on each: (9,9,9) at k = 8 (m = 2) and (3,3,3) at k = 6 (m = 1).

    python3 relays/chat1_2026-12-02_m109/m109_posthoc_x4.py

HOW IT IS READ (set before its run): for each, it reports |O|, |S|, |K|, [S:K], whether K fixes the 27 points over
Fix_C(O_{k-1}) pointwise, |O/K| and the number of C-invariant K-orbits. C2.3 holds there iff [S:K] = 3, K fixes those
points and the count is 3; the m >= 2 case is tested non-vacuously only if |K| > 1 at (9,9,9) k = 8.
"""
import importlib.util
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
_argv = sys.argv
sys.argv = sys.argv[:1]
spec = importlib.util.spec_from_file_location("m109_check", HERE / "m109_check.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
sys.argv = _argv

from sympy.combinatorics import Permutation, PermutationGroup  # noqa: E402


def one(x0, m, k):
    Mk, Mb, Mp = 3 ** k, 3 ** (2 * m + 1), 3 ** (k - 1)
    pts, ix, Cp, sp_ = M.orbit((x0, x0, x0), Mk)
    bpts, bix, bC, bs = M.orbit((x0, x0, x0), Mb)
    n, nb = len(pts), len(bpts)
    G = PermutationGroup([Permutation(Cp + [n + i for i in bC]), Permutation(sp_ + [n + i for i in bs])])
    S = G.stabilizer(ix[(x0, x0, x0)])
    K = S.pointwise_stabilizer(list(range(n, n + nb)))
    fixprev = {((x0 + 3 ** (k - 2) * c) % Mp,) * 3 for c in range(3)}
    over = [i for i, p in enumerate(pts) if (p[0] % Mp, p[1] % Mp, p[2] % Mp) in fixprev]
    pointwise = all(all(g.array_form[i] == i for i in over) for g in K.generators)
    orbs = [o for o in K.orbits() if min(o) < n]
    Cj = Cp + [n + i for i in bC]
    inv = sum(1 for o in orbs if {Cj[i] for i in o} == set(o))
    return {"|O|": n, "|G|": G.order(), "|S|": S.order(), "|K|": K.order(), "[S:K]": S.order() // K.order(),
            "points over Fix_C(O_{k-1})": len(over), "K fixes them": pointwise, "|O/K|": len(orbs),
            "C-invariant K-orbits": inv}


def main():
    for x0, m, k in ((9, 2, 8), (3, 1, 6)):
        r = one(x0, m, k)
        held = r["[S:K]"] == 3 and r["K fixes them"] and r["C-invariant K-orbits"] == 3
        print("POST HOC (%d,%d,%d) k=%d: %s; C2.3 holds there: %s; non-vacuous: %s"
              % (x0, x0, x0, k, r, held, r["|K|"] > 1), flush=True)


if __name__ == "__main__":
    main()
