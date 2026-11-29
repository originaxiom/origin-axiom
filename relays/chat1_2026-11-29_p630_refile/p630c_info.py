#!/usr/bin/env python3
"""Information only, post hoc: written after p630c_check.py's decisive run (024aa92c9) and after its referee's
report. It decides nothing and carries no condition; it prints the breakdowns the card cites, so that they can be
rerun. It imports p630c_check.py (run it without -I, from the repository root):

    python3 relays/chat1_2026-11-29_p630_refile/p630c_info.py

It takes the positive y found by the decisive run as given (y = 1 at smooth points, 2 at the cone points, for every
m = 1 to 8; DECISIVE lines Y_1 to Y_8) and does not recompute the spectra. It prints:
  1. the slopes alpha of the lines on which the sealed test holds, and the slopes' line counts;
  2. the domain's line counts: lines with a degenerate sector (one sector, all three), lines with an excluded sector;
  3. the lines whose exponent set differs from their slope's set read with no domain, and how many change verdict;
  4. the sealed tests' counts read per slope with no domain, counted over the 662 lines;
  5. the 'together' test under other conventions: k_m = 1 for every m; y in {1, 2} times any odd power, no cutoff;
     odd powers only, no cutoff;
  6. the holding lines whose exponent set has a single value, and each holding slope's set in units of its least
     exponent.
"""
import os
import sys
from collections import Counter
from fractions import Fraction as Fr

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p630c_check as C  # noqa: E402

POS = {m: [Fr(1), Fr(2)] for m in range(1, 9)}
TOG = [sorted({y * k for m, k in F for y in POS[m]}) for F in C.FIELDS]


def lies_any(E, sets):
    return any(C.lies(set(E), al) for al in sets) if E else False


def slope_sets(slopes):
    P = {rd: C.polys(rd) for rd in ("S", "St")}
    out = {}
    for a in slopes:
        e2s, e3s = [], []
        for sec, (lf, rf) in C.SECTORS.items():
            ql, qr = C.SIXY[lf], C.SIXY[rf]
            mu = C.E(ql * a, qr * a)
            for rd in ("S", "St"):
                e2, e3 = C.predict(P[rd], mu)
                e2s.append(e2)
                e3s.append(e3)
        out[a] = ([x for x in e2s if x > 0], [x for x in e2s + e3s if x > 0])
    return out


def main():
    s, lines, tally, s3 = C.line_sets()
    print("line-sectors: %s; closed form on the tropical sectors: %s" % (tally, s3))
    holds = [ab for ab, E2, E in lines if lies_any(E, TOG)]
    slope_count = Counter(ab[0] for ab, E2, E in lines)
    hs = Counter(ab[0] for ab in holds)
    print("1. holding lines %d; by slope: %s" % (len(holds), ", ".join("%s: %d of %d" % (a, hs[a], slope_count[a])
                                                                       for a in sorted(hs))))
    print("   every line of those slopes holds: %s; holding lines on other slopes: %d"
          % (all(hs[a] == slope_count[a] for a in hs), len([ab for ab in holds if ab[0] not in hs])))
    deg, exc = Counter(), 0
    for a, b in [ab for ab, E2, E in lines]:
        n_deg = sum(1 for sec, (lf, rf) in C.SECTORS.items() if C.torsion_deg(a, b, C.SIXY[lf], C.SIXY[rf]))
        n_exc = sum(1 for sec, (lf, rf) in C.SECTORS.items()
                    if not C.torsion_deg(a, b, C.SIXY[lf], C.SIXY[rf])
                    and (C.zero_theta(a, b, C.SIXY[lf]) or C.zero_theta(a, b, C.SIXY[rf])))
        if n_deg:
            deg[n_deg] += 1
        exc += bool(n_exc)
    print("2. lines with a degenerate sector %d (by number of degenerate sectors: %s); lines with an excluded sector %d"
          % (sum(deg.values()), dict(sorted(deg.items())), exc))
    SS = slope_sets(sorted(slope_count))
    differ = [(ab, E) for ab, E2, E in lines if set(E) != set(SS[ab[0]][1])]
    flips = [ab for ab, E in differ if lies_any(E, TOG) != lies_any(SS[ab[0]][1], TOG)]
    print("3. lines whose set differs from their slope's: %d; of them changing the 'together' verdict: %d"
          % (len(differ), len(flips)))
    cnt = Counter()
    for ab, E2, E in lines:
        e2, e = SS[ab[0]]
        cnt["m2/m3 one direction"] += any(C.lies(set(e2), POS[m]) for m in POS)
        cnt["m2/m3 together"] += lies_any(e2, TOG)
        cnt["with m1/m3 one direction"] += any(C.lies(set(e), POS[m]) for m in POS)
        cnt["with m1/m3 together"] += lies_any(e, TOG)
    print("4. per slope, no domain, over the 662 lines: %s" % dict(cnt))
    k1 = [sorted({y for m, k in F for y in POS[m]}) for F in C.FIELDS]
    odd = [Fr(k) for k in range(1, 400, 2)]
    odd12 = sorted(set(odd + [2 * k for k in odd]))
    print("5. together with k_m = 1: %d; y in {1, 2} times any odd power, no cutoff: %d; odd powers only: %d"
          % (sum(lies_any(E, k1) for ab, E2, E in lines), sum(lies_any(E, [odd12]) for ab, E2, E in lines),
             sum(lies_any(E, [odd]) for ab, E2, E in lines)))
    single = [ab for ab, E2, E in lines if ab in set(holds) and len(set(E)) == 1]
    print("6. holding lines with a single-valued set: %d: %s" % (len(single), ["%s,%s" % ab for ab in single]))
    for a in sorted(hs):
        e = sorted(set(SS[a][1]))
        u = min(e)
        print("   slope %s: set %s; in units of the least exponent %s: %s"
              % (a, [str(x) for x in e], u, [str(x / u) for x in e]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
