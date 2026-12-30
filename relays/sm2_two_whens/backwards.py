#!/usr/bin/env python3
"""Two whens, step 1: does an odd history know where it begins, or which way it is read? Integer matrices, all lists of adds (L) and ticks (F = add then exchange) up to 12 steps with an odd number of ticks. python3 backwards.py
What the argument uses of a list is the matrix H of its steps, up to a change of names (a whole-number matrix g with determinant 1 or - 1), and the space also knows H gone the other way."""
import itertools
L, F = (1, 1, 0, 1), (1, 1, 1, 0); mul = lambda a, b: (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3], a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])
def mat(w):
    m = (1, 0, 0, 1)
    for c in w: m = mul(m, L if c == "L" else F)
    return m
inv = lambda a: (lambda d: (a[3]*d, -a[1]*d, -a[2]*d, a[0]*d))(a[0]*a[3]-a[1]*a[2]); neg = lambda a: tuple(-x for x in a)
G = [g for g in itertools.product(range(-3, 4), repeat=4) if abs(g[0]*g[3]-g[1]*g[2]) == 1]
def alike(a, b, extra=()):                                  # is there a change of names g with g a = b g ?
    return any(mul(g, a) == mul(b, g) for g in list(extra) + G)
tot = rot = back = backneg = 0
for n in range(1, 13):
    for w in itertools.product("LF", repeat=n):
        if w.count("F") % 2 == 0 or w != min(w[i:] + w[:i] for i in range(n)): continue
        H = mat(w); tot += 1
        rot += all(mul(mat(w[:i]), mat(w[i:] + w[:i])) == mul(H, mat(w[:i])) for i in range(n))      # g is the part that is moved to the end
        R = mat(w[::-1]); other = inv(H); back += alike(R, other); backneg += alike(R, neg(other))
print("odd histories:", tot); print("the same wherever one begins:", rot); print("read backwards, the same as gone the other way:", back, "; the same as gone the other way with the half-turn (both records to minus themselves):", backneg)
