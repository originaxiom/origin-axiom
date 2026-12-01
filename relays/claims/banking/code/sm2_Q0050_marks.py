#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0050, the parts its definitions fix. Standard library only.

    python3 relays/claims/banking/code/sm2_Q0050_marks.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0050_marks.py --control  # +-LLLR's matrix transposed: its level-3 line must move, exit 1

The card's definitions: an object w's level is a prime p dividing tr(w)^2 - 4 at which w is not +-I mod p; its mark the
single eigenline v_p of w mod p; its line v_p / p. Checked exactly:
  * m004 = LR = [[2, 1], [1, 1]] and m003 = -LR: one level, 5, and the same mark, the line (1/5, 2/5), whose double is
    (2/5, 4/5), main's mark: the same line. So any read-out that takes the object only through its level and mark gives
    m003 the read-out of m004, as the card says (by construction).
  * +-LLLR = +-[[4, 3], [1, 1]]: levels 3 and 7, with lines (0, 1/3) and (1/7, 3/7), as the card's rule gives them.
What decides the card and is not recomputable from it: the counts of components differing beyond 3 jackknife errors
(20 of 36 at level 3; 8 of 43, 9 of 35 and 1 of 37 at level 7). They are read-outs of the seat's own variant of B1924's
instrument, on words drawn with seeds the card does not give, by a rule for reading a rival that is the seat's own.
"""
import sys

CONTROL = "--control" in sys.argv

def primes(n):
    n = abs(n); out = []; p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0: n //= p
        p += 1
    if n > 1: out.append(n)
    return out

def marks(w):
    (a, b), (c, d) = w
    t = a + d; res = {}
    for p in primes(t * t - 4 * (a * d - b * c)):
        if all(x % p == 0 for x in (a - d, b, c)): continue           # +-I mod p (or scalar): no level
        lines = [(x, y) for x in range(p) for y in range(p) if (x, y) != (0, 0)
                 and ((a * x + b * y) * y - (c * x + d * y) * x) % p == 0]
        proj = sorted({min(((k * x) % p, (k * y) % p) for k in range(1, p)) for x, y in lines})
        res[p] = proj
    return res

def line(v, p):
    return "(%s, %s)" % tuple("0" if x == 0 else "%d/%d" % (x, p) for x in v)

def same_line(u, v, p):
    return any(((k * u[0] - v[0]) % p, (k * u[1] - v[1]) % p) == (0, 0) for k in range(1, p))

LR = [[2, 1], [1, 1]]; mLR = [[-2, -1], [-1, -1]]
W = [[4, 3], [1, 1]] if not CONTROL else [[4, 1], [3, 1]]
m4, m3, ww = marks(LR), marks(mLR), marks(W)
mW = marks([[-x for x in r] for r in W])
ok = {}
ok["m004"] = list(m4) == [5] and len(m4[5]) == 1 and same_line(m4[5][0], (1, 2), 5) and same_line(m4[5][0], (2, 4), 5)
ok["m003 = m004"] = m3 == m4
ok["LLLR"] = (sorted(ww) == [3, 7] and mW == ww and all(len(v) == 1 for v in ww.values())
              and same_line(ww[3][0], (0, 1), 3) and same_line(ww[7][0], (1, 3), 7))
print("levels and marks: m004 %s; m003 %s; +-LLLR %s" % ({p: [line(v, p) for v in vs] for p, vs in m4.items()},
      {p: [line(v, p) for v in vs] for p, vs in m3.items()}, {p: [line(v, p) for v in vs] for p, vs in ww.items()}))
print("DECISIVE: m004 = LR has the single level 5 and the mark (1/5, 2/5), the line of main's mark (2/5, 4/5): %s" % ok["m004"])
print("DECISIVE: m003 = -LR has m004's level and mark, so a read-out taking the object only through them is equal by construction: %s"
      % ok["m003 = m004"])
print("DECISIVE: +-LLLR = +-[[4, 3], [1, 1]] has levels 3 and 7 with the lines (0, 1/3) and (1/7, 3/7), the card's: %s" % ok["LLLR"])
print("NOT RECOMPUTABLE FROM THE CARD: the counts of differing components (20 of 36; 8 of 43, 9 of 35, 1 of 37), read-outs of the"
      " seat's own variant on words drawn with seeds the card does not give")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: what the card defines holds; the counts that carry its claim are not recomputable from it" if good
                      else "the definitional checks do not reproduce"))
sys.exit(0 if good else 1)
