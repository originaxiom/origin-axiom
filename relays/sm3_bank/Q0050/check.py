"""sm3 (fam1-v1-unset-06): banking recomputation for Q0050 (P-644's object-against-rival null on frame C), the part
decidable from its card: the levels, marks and lines of m004 (LR), m003 (-LR) and +-LLLR, in exact integer arithmetic.
Plain run: DECISIVE lines, exit 0. --control reads LLLR as LLR = [[3, 2], [1, 1]]; its levels and lines then miss the
card's, exit 1.
"""
import sys
from math import gcd


def levels(w, primes=(3, 5, 7, 11, 13)):
    """{p: eigenline} for the primes p dividing tr^2 - 4 where w is not +-I mod p and has a single eigenline"""
    (a, b), (c, d) = w
    tr = a + d
    out = {}
    for p in primes:
        if (tr * tr - 4) % p:
            continue
        if any(all(x % p == y % p for x, y in zip((a, b, c, d), (s, 0, 0, s))) for s in (1, -1)):
            continue
        lines = set()
        for x in range(p):
            for y in range(p):
                if (x, y) == (0, 0):
                    continue
                img = ((a * x + b * y) % p, (c * x + d * y) % p)
                if any(img == ((lam * x) % p, (lam * y) % p) for lam in range(1, p)):
                    k = next(k for k in range(1, p) if ((k * x) % p, (k * y) % p) in ((1, v) for v in range(p)) or
                             ((k * x) % p, (k * y) % p) == (0, 1))
                    lines.add(((k * x) % p, (k * y) % p))
        if len(lines) == 1:
            out[p] = lines.pop()
    return out


def on_line(pt, p, v):
    """the point (m1/p, m2/p) lies on the line through v mod p"""
    m1, m2 = pt
    return any(((k * v[0]) % p, (k * v[1]) % p) == (m1 % p, m2 % p) for k in range(1, p))


def main(control):
    LR, mLR = ((2, 1), (1, 1)), ((-2, -1), (-1, -1))
    LLLR = ((3, 2), (1, 1)) if control else ((4, 3), (1, 1))
    m004, m003, riv, rivm = levels(LR), levels(mLR), levels(LLLR), levels(tuple(tuple(-x for x in r) for r in LLLR))
    same = m004 == m003 == {5: (1, 2)}
    marks = on_line((1, 2), 5, m004.get(5, (0, 0))) and on_line((2, 4), 5, m004.get(5, (0, 0)))
    ok_riv = riv == rivm and sorted(riv) == [3, 7] and on_line((0, 1), 3, riv.get(3, (1, 1))) and on_line((1, 3), 7, riv.get(7, (0, 0)))
    print("DECISIVE: m004 (LR) and m003 (-LR) have level 5 alone and the same eigenline (1, 2) mod 5: %s; (1/5, 2/5) and "
          "main's mark (2/5, 4/5) both lie on that line: %s" % (same, marks))
    print("DECISIVE: +-LLLR = +-[[4, 3], [1, 1]] has levels %s (3 and 7 expected), the same for either sign, with (0, 1/3) on "
          "its line mod 3 and (1/7, 3/7) on its line mod 7: %s" % (sorted(riv), ok_riv))
    print("DECISIVE: not decidable from the card: its read-out is the variant the producer's old script defines (a frame "
          "given by reference), its words are drawn with seeds it does not state, and its rule for a rival is its own; so "
          "its component counts and median z's; the card is returned")
    return ok_riv


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
