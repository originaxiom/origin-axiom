"""Question C: N = 5, D = 4, all T of order dividing 2n."""
import sys
sys.dont_write_bytecode = True
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
import core


def run(R):
    tested = free = silent = 0
    good = []
    for e in combinations_with_replacement(range(R), 5):
        if sum(e) % R:
            continue
        tested += 1
        st = core.states(e, R)
        zero = all(core.form_is_zero(e, R, m, st) for m in (1, 3))
        ch = core.has_charged(st, 5)
        free += zero
        silent += not ch
        assert ch or zero           # no charged hand: only the empty state is left
        if zero and ch:
            good.append(e)
    return tested, free, silent, good


def rank(rows):
    rows = [[Fraction(v) for v in r] for r in rows]
    rk = 0
    for c in range(len(rows[0])):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(rk + 1, len(rows)):
            if rows[i][c]:
                f = rows[i][c] / rows[rk][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def triple_rank(N=5):
    pairs = list(combinations(range(N), 2))
    return rank([[int(set(p) <= set(t)) for p in pairs]
                 for t in combinations(range(N), 3)])


def main(orders=(2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24)):
    print("C. N = 5, D = 4. T = exponents mod 2n, sum 0, up to permuting.")
    ok = True
    for R in orders:
        t, f, s, g = run(R)
        ok &= g == [(0, 0, 0, 0, 0)]
        print(f"  2n={R:2d}{'' if R <= 12 else ' (extra)'}  T tested: {t:5d}"
              f"  no anomaly: {f:5d}  of these without a charged hand: {s:5d}"
              f"  stands: {g}")
    rk = triple_rank()
    ok &= rk == 10
    print("  rank of the 10 x 10 table triples against pairs of 5 places:", rk)
    print("only T = 1 stands in every row:", ok)
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
