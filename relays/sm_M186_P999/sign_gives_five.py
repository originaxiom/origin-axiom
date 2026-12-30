"""M186: our word round a line in our own space, and what one comes back with is a sign (twice round is nothing).  How many kinds of piece are there?  The whole group, by counting cosets.   python3 sign_gives_five.py"""
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup
F, x, y, z = free_group("x y z")
def plait(word):
    """the three pieces of a closed plait of three strands: what each becomes after the crossings"""
    g = [x, y, z]
    for c in word:
        i = abs(c) - 1; p, q = g[i], g[i + 1]
        if c > 0: g[i], g[i + 1] = p * q * p**-1, p
        else: g[i], g[i + 1] = q, q**-1 * p * q
    return g
def group(word, order):
    g = plait(word); return FpGroup(F, [g[0] * x**-1, g[1] * y**-1, g[2] * z**-1, x**order, y**order, z**order])
for name, w in (("our word (the tick done twice)", [1, -2, 1, -2]), ("a trefoil", [1, 1, 1, 2]), ("the plain ring", [1, 2])): print("%-34s twice round is nothing: %s elements" % (name, group(w, 2).order()), flush=True)
# with two times round nothing: the group made hard, its pieces, and what one piece does to the kinds
G = group([1, -2, 1, -2], 2); P, T = G._to_perm_group(); X = T(x); cl = P.conjugacy_class(X); cl = sorted(cl, key=lambda p: p.array_form)
print("our word with a sign: %d elements, %d kinds of piece; what they make when two meet: orders %s" % (P.order(), len(cl), sorted({(a * b).order() for a in cl for b in cl if a != b})))
act = [cl.index(X * c * X**-1) for c in cl]; fixed = sum(i == j for i, j in enumerate(act)); swaps = (len(cl) - fixed) // 2; print("going round one piece: %d kind stays, %d pairs change places; as a change of %d letters: + on %d, - on %d" % (fixed, swaps, len(cl), fixed + swaps, swaps))
plus, minus = fixed + swaps, swaps; print("of the %d ways to turn such letters into one another %d come back as they were: %d + %d + 1" % ((plus + minus)**2 - 1, plus**2 + minus**2 - 1, plus**2 - 1, minus**2 - 1))
