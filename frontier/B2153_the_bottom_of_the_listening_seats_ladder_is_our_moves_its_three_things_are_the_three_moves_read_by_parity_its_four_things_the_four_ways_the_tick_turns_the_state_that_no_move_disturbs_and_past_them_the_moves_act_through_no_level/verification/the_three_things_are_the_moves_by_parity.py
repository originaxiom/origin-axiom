"""The skeleton, joint a (second half): are the listening seats' "three things" (the only quandle of three things in which order matters, R_3,
with the group of six behind it) our three moves read by parity?
The moves on a pair of records act on the pair of exponents by 2 x 2 whole-number matrices: add one way L, add the other way R, exchange P.
Asked, exactly: read modulo two, (1) are L, R, P three different things, each undone by itself; (2) are they ALL such things there are;
(3) does each, acting on the others by x * y = x y x^-1, keep itself and swap the two others (that is R_3); (4) is the tick (add then exchange) a ring of three;
(5) the same modulo three, as the control that must NOT give three things.
python3 the_three_things_are_the_moves_by_parity.py [plant]     the plant reads modulo three in the place of two and must fail"""
import itertools, sys
P_ = 3 if "plant" in sys.argv else 2
def mul(a, b, p): return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2)) % p for j in range(2)) for i in range(2))
def group(p): return [m for m in (((a, b), (c, d)) for a, b, c, d in itertools.product(range(p), repeat=4)) if (m[0][0] * m[1][1] - m[0][1] * m[1][0]) % p]
def inv(m, p, G): return next(x for x in G if mul(m, x, p) == ((1, 0), (0, 1)))
def read(p):
    G = group(p); one = ((1, 0), (0, 1)); L, R, P = ((1, 1), (0, 1)), ((1, 0), (1, 1)), ((0, 1), (1, 0)); three = [L, R, P]
    undone = all(mul(m, m, p) == one for m in three); differ = len(set(three)) == 3; allof = sorted(m for m in G if m != one and mul(m, m, p) == one) == sorted(three)
    star = lambda x, y: mul(mul(x, y, p), inv(x, p, G), p); r3 = all(star(x, x) == x and {star(x, y) for y in three if y != x} == {y for y in three if y != x} and all(star(x, y) != y for y in three if y != x) for x in three)
    tick = mul(L, P, p); n, q = 1, tick
    while q != one: q = mul(q, tick, p); n += 1
    return len(G), differ, undone, allof, r3, n
if __name__ == "__main__":
    n, differ, undone, allof, r3, order = read(P_)
    print("modulo %d: %d invertible matrices; the three moves differ: %s; each is undone by itself: %s; they are all such things: %s; each keeps itself and swaps the two others: %s; the tick has order %d" % (P_, n, differ, undone, allof, r3, order))
    ok = n == 6 and differ and undone and allof and r3 and order == 3
    if P_ == 2:
        c = read(3); print("control, modulo 3: %d matrices; each undone by itself: %s; all such things: %s; R_3: %s; the tick has order %d" % (c[0], c[2], c[3], c[4], c[5])); ok &= not (c[2] and c[3] and c[4])
    print("so: the three things are our three moves read by parity, and the group of six is all there is modulo two" if ok else "NOT SO"); sys.exit(0 if ok else 1)
