"""Even histories and the half turn (EXPECT_HALF_TURN).  Whole numbers, standard library only.
python3 half_turn.py [--control]
A history is (a, b, c, d, n): its matrix and a number that keeps the hole in the reckoning."""
import sys
from itertools import product

CONTROL = "--control" in sys.argv[1:]
ONE = (1, 0, 0, 1, 0)
L, R, P = (1, 0, 1, 1, 1), (1, 1, 0, 1, -1), (0, 1, 1, 0, 0)


def mul(*ms):
    a, b, c, d, n = ONE
    for (e, f, g, h, m) in ms:
        n += (a*d - b*c)*m
        a, b, c, d = a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h
    return (a, b, c, d, n)


def inv(x):
    a, b, c, d, n = x
    s = a*d - b*c
    return (s*d, -s*b, -s*c, s*a, -s*n)


def row(k):
    return (1, 0, k, 1, k)


def word(v):
    return mul(*(L if s == "L" else R for s in v))


def main():
    Q = mul(L, inv(R), L)
    T = mul(Q, Q)
    assert mul(inv(R), L, inv(R)) == Q and T == (-1, 0, 0, -1, 6) and mul(P, L, P) == R
    assert all(mul(T, x) == mul(x, T) for x in (L, R)) and mul(P, T, P) == inv(T)
    swap = str.maketrans("LR", "RL")
    off = 3 if CONTROL else 2
    n = even = odd = twice_even = twice_odd = without = same = big = 0
    for m in range(10):
        for v in map("".join, product("LR", repeat=m)):
            V, B, X = word(v), word(v[::-1]), word(v[::-1].translate(swap))
            for k in range(-12, 13):
                n += 1
                g, h = mul(R, V, R, row(k)), mul(R, V, L, P, row(k))
                s = row(k+1)
                back = mul(s, inv(g), inv(s))
                other = mul(R, X, R, row(-(k+off)))
                even += back != mul(T, other)
                without += back == other
                odd += mul(s, inv(h), inv(s)) != mul(R, B, L, P, row(-(k+off)))
                gt, ht = mul(g, T), mul(h, T)
                twice_even += mul(gt, gt) != mul(g, g, T, T)
                twice_odd += mul(ht, ht) != mul(h, h)
                if k > 0:
                    t = g[0] + g[3]
                    big += 1
                    same += abs(2-t) == abs(2+t)
    print(f"pairs: {n} even, {n} odd (v up to nine letters, k from -12 to 12)")
    print("1. even, backwards = half turn and the partner: exceptions", even, "  and without the half turn it holds", without, "times")
    print("2. odd, backwards = the partner, hole kept: exceptions", odd)
    print("3. half turn done twice, even gives one whole turn: exceptions", twice_even, "  odd gives none: exceptions", twice_odd)
    print(f"4. even with k > 0: {big}; with |2 - t| = |2 + t|: {same}")
    return 1 if even or odd or twice_even or twice_odd or without or same else 0


if __name__ == "__main__":
    sys.exit(main())
