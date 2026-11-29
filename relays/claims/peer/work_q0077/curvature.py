"""Identities in Z[C2*C3], independent of tower data and floating point."""
from collections import Counter
from itertools import combinations
import sys


def normal(word):
    stack = []
    for letter in word:
        if stack and (stack[-1] == 0) == (letter == 0):
            old = stack.pop()
            if letter and (old+letter)%3:
                stack.append((old+letter)%3)
        else:
            stack.append(letter)
    return tuple(stack)


def combine(*terms):
    result = Counter()
    for scale, op in terms:
        for w, a in op.items():
            result[w] += scale*a
    return {w:a for w,a in result.items() if a}


def mul(left,right):
    result = Counter()
    for u,a in left.items():
        for v,b in right.items():
            result[normal(u+v)] += a*b
    return {w:a for w,a in result.items() if a}


def star(op):
    return {tuple((-x)%3 for x in reversed(w)):a for w,a in op.items()}


def cyclic(op):
    return [mul(mul(g,op),star(g)) for g in (one,c,star(c))]


one = {():1}
c = {(1,):1}
s = {(0,):1}
l,r = mul(s,star(c)),mul(s,c)
k = mul(mul(star(r),star(l)),mul(r,l))
walk = combine(*[(1,u) for u in cyclic(l)+cyclic(r)])
ks = cyclic(k)
h = combine(*[(1,u) for u in ks])
t = combine((1,h),(1,star(h)))
skew = combine((1,h),(-1,star(h)))  # J = i sqrt(3) skew
assert mul(c,walk)==mul(walk,c) and mul(c,t)==mul(t,c)
assert mul(c,skew)==mul(skew,c)
for doubled in (True,False):
    projection = (combine((1,one),(1,c),(1,star(c))) if doubled else
                  combine((2,one),(-1,c),(-1,star(c))))
    denominator = 4 if doubled else 1
    if '--omit-halving' in sys.argv:
        denominator = 1
    difference = combine((1,mul(walk,walk)),(-3*denominator,one),(-denominator,t))
    if mul(projection,difference):
        print("FAIL squared walk curvature identity");sys.exit(1)
print("DECISIVE: squared normalized walk equals 3I plus curvature in all three charges in the universal group ring")

# 36I - T^2 - J^2/3 is twice the sum of D*D and DD* for all
# D=K_i-K_j. Each term is positive in every unitary representation.
defect = combine((36,one),(-1,mul(t,t)),(1,mul(skew,skew)))
parts = []
for u,v in combinations(ks,2):
    d = combine((1,u),(-1,v))
    parts.extend([(2,mul(star(d),d)),(2,mul(d,star(d)))])
assert defect and defect==combine(*parts)
print("DECISIVE: 36I minus curvature squared minus current squared over three equals six positive squares with coefficient two")
