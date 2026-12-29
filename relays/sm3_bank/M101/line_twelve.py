"""M101 (sm3): does line 12 follow for five letters?  Exact, no data.

A turn takes the letters in K over and has a sign eps[j] on the multiplet of
products of j letters.  What a special point is asked: the first and the third
power of the charges, summed with these signs, for all commuting charges of the
force that is left there.  Those are all x with sum nothing, since an inner turn
leaves every commuting charge.
--control spoils one sign (letter products of two count the first pair wrongly).
"""
import sys
from itertools import combinations, product
import sympy as sp

CONTROL = "--control" in sys.argv
bad = []


def check(name, ok):
    print(("ok    " if ok else "FAILS ") + name)
    if not ok:
        bad.append(name)


def sums(N, k, eps, sizes, x):
    one = three = 0
    for j in sizes:
        for S in combinations(range(N), j):
            s = eps[j] * (-1) ** sum(1 for i in S if i < k)
            if CONTROL and S == (0, 1):
                s = -s
            q = sum(x[i] for i in S)
            one += s * q
            three += s * q ** 3
    return sp.expand(one), sp.expand(three)


def traceless(N):
    y = sp.symbols("x1:%d" % N)
    return list(y) + [-sum(y)], y


# 1. five letters, every k, every sign ------------------------------------
print("1. five letters, even products, all k and all signs (none, two, four)")
x, y = traceless(5)
even = (0, 2, 4)
passes = []
for k in range(6):
    for e in product((1, -1), repeat=3):
        a, c = sums(5, k, dict(zip(even, e)), even, x)
        if a == 0 and c == 0:
            passes.append((k, e))
print("   pass:", passes)
check("only none or all five letters pass", {p[0] for p in passes} == {0, 5})
check("of two and of four the signs are alike", all(e[1] == e[2] for _, e in passes))
check("the sign of the neutral one is free: 8 of 48 (4 of 24)", len(passes) == 8)

# the same if the force did count the letters (x free, weights of the half kind)
z = sp.symbols("z1:6")
counted = []
for k in range(6):
    for e in product((1, -1), repeat=3):
        a = c = 0
        for j, ej in zip(even, e):
            for S in combinations(range(5), j):
                s = ej * (-1) ** sum(1 for i in S if i < k)
                q = sum(z[i] if i in S else -z[i] for i in range(5))
                a += s * q
                c += s * q ** 3
        if sp.expand(a) == 0 and sp.expand(c) == 0:
            counted.append((k, e))
print("   if the force counted the letters:", counted)
check("then the neutral one is heard: 4 of 48 (2 of 24)", len(counted) == 4)

# 2. with forms of the whole space ----------------------------------------
print("2. what forms living in all dimensions can take away")
P2 = sum(t ** 2 for t in x)
C3 = sum(t ** 3 for t in x)
al, be = sp.symbols("alpha beta")
for k in range(1, 5):
    u = sum(x[:k])                      # the one charge that the point singles out
    for e in ((1, 1, 1), (1, 1, -1)):
        a, c = sums(5, k, dict(zip(even, e)), even, x)
        for name, extra in (("u P2", 0), ("u P2 and C3", be * C3)):
            eqs = sp.Poly(sp.expand(c - al * u * P2 - extra), *y).coeffs()
            sol = sp.linsolve(eqs, [al, be] if extra != 0 else [al])
            check("k=%d signs %s: %s not enough" % (k, e, name), sol == sp.S.EmptySet)
        # the first power: is it a number times u ?
        r = sp.simplify(a / u) if k in (1, 4) else None
        if k in (1, 4):
            v = u
            eqs = sp.Poly(sp.expand(c - al * v * P2 - be * C3 - sp.Symbol("g") * v ** 3), *y).coeffs()
            s = sp.linsolve(eqs, [al, be, sp.Symbol("g")])
            print("   k=%d signs %s: first power %s u; third = (u P2, C3, u^3) x %s" % (k, e, r, list(s)))
            check("k=%d signs %s: all goes but a cube of u" % (k, e), len(list(s)) == 1)
        else:
            # three letters alike, their sum nothing, the two others at rest
            T = range(0, 3) if k == 3 else range(2, 5)
            p, q = sp.symbols("p q")
            pt = [0] * 5
            for i, v in zip(T, (p, q, -p - q)):
                pt[i] = v
            cc = sp.expand(sums(5, k, dict(zip(even, e)), even, pt)[1])
            unit = sp.expand(p ** 3 + q ** 3 - (p + q) ** 3)
            n = sp.simplify(cc / unit)
            print("   k=%d signs %s: the three alike among themselves: %s times one triplet" % (k, e, n))
            check("k=%d signs %s: the cube of the three alike is left" % (k, e), n != 0)

# 3. all products, a field that is its own opposite -----------------------
print("3. all thirty-two products, the field its own opposite")
allp = tuple(range(6))
for k in range(6):
    e = {j: 1 for j in allp}
    a, c = sums(5, k, e, allp, x)
    # hand: does a state count otherwise than its opposite (the product of the rest)?
    hand = (-1) ** k == -1
    print("   k=%d: sums vanish %s, a hand %s" % (k, a == 0 and c == 0, hand))
    if k in (0, 2, 4):
        check("k=%d: sums vanish and there is no hand" % k, a == 0 and c == 0 and not hand)
    else:
        check("k=%d: a hand, and the sums vanish only for five" % k, hand and ((a == 0 and c == 0) == (k == 5)))

# 4. the turn that takes each letter into its opposite --------------------
print("4. each letter into its own opposite: the force left is the turnings of five")
p, q = sp.symbols("p q")
so5 = [p, q, 0, -q, -p]
ok = True
for j in even:
    ch = [sum(so5[i] for i in S) for S in combinations(range(5), j)]
    w = [-1 if (CONTROL and S == (0, 1)) else 1 for S in combinations(range(5), j)]
    ok &= sp.expand(sum(a * t for a, t in zip(w, ch))) == 0
    ok &= sp.expand(sum(a * t ** 3 for a, t in zip(w, ch))) == 0
    key = lambda L: sorted(map(str, map(sp.expand, L)))
    ok &= key(ch) == key([-t for t in ch])
check("sums vanish for each multiplet, and every charge has its opposite: no hand", ok)

# 5. the two points unlike: two letters go as i and j along the records ---
print("5. two letters as i and j: the turn takes none at one point, both at the other")
a, b, d = sp.symbols("a b d")
left = [d, d, a, b, -a - b - 2 * d]       # the force that is left in the end
for k in (0, 2):
    o, t = sums(5, k, {0: 1, 2: 1, 4: 1}, even, left)
    print("   k=%d: vanish %s" % (k, o == 0 and t == 0))
    check("k=%d there %s" % (k, "vanishes" if k == 0 else "does not vanish"),
          (o == 0 and t == 0) == (k == 0))

# 6. seven letters --------------------------------------------------------
print("6. seven letters, even products, four dimensions, one sign")
x7, _ = traceless(7)
got = [k for k in range(8)
       if sums(7, k, {j: 1 for j in (0, 2, 4, 6)}, (0, 2, 4, 6), x7) == (0, 0)]
print("   pass:", got)
check("two or five of seven pass as well", got == [0, 2, 5, 7])

print("all as said" if not bad else "%d fail" % len(bad))
sys.exit(1 if bad else 0)
