"""Exact checks on the fibre restriction, modular relator and order-three links."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd


def step(point):
    a, b = point
    return ((2*a+b) % 30, (a+b) % 30)


def check_fibre(base_image):
    periods = Counter()
    fixed = set()
    primitive_fixed = set()
    for point in product(range(30), repeat=2):
        end = step(point)
        period = 1
        while end != point:
            end = step(end)
            period += 1
        primitive = gcd(30, gcd(*point)) == 1
        if primitive:
            periods[period] += 1
        if 12 % period == 0:
            fixed.add(point)
            if primitive:
                primitive_fixed.add(point)
    # Combine the nonzero mod-2 and mod-3 factors with the stated 5-line.
    p96 = {(a,b) for a,b in product(range(30), repeat=2)
           if (a%2,b%2) != (0,0) and (a%3,b%3) != (0,0)
           and a%5 != 0 and (b-2*a)%5 == 0}
    if periods != {12:96, 60:480} or len(fixed) != 180 or primitive_fixed != p96:
        raise ValueError("fibre fixed-set mismatch")
    # With trivial fibre holonomy, every mapping-torus relator maps to zero
    # under projection to the base. The stable letter is free in abelianization.
    order = 30 // gcd(base_image, 30)
    if order != 30:
        raise ValueError(f"base-circle character has order {order}, expected 30")
    print("DECISIVE: k=12 full fixed=180, primitive fixed=P96, short orbits=8; primitive periods 12:96 60:480; k=1 base character order=30")


I = ((1,0,0),(0,1,0),(0,0,1))
S = ((0,1,0),(1,0,0),(0,0,1))
T = ((0,0,1),(0,1,0),(-1,0,0))
M = ((0,1,0),(0,0,-1),(-1,0,0))


def transpose(a):
    return tuple(zip(*a))


def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in transpose(b)) for row in a)


def neg(a):
    return tuple(tuple(-x for x in row) for row in a)


def closure(generators):
    seen = {I}
    pending = [I]
    while pending:
        cur = pending.pop()
        for g in generators:
            n = mul(cur,g)
            if n not in seen:
                seen.add(n)
                pending.append(n)
    return seen


def check_relator():
    st = mul(S,T)
    if mul(S,S) != I or mul(mul(st,st),st) != neg(I):
        raise ValueError("unexpected modular relator")
    group = closure((S,T))
    rot = closure((neg(S),T))
    if len(group) != 48 or len(rot) != 24 or group != rot | {neg(a) for a in rot}:
        raise ValueError("unexpected generator image")
    # R=S T^-1 S^-1; signs of S cancel in this commutator.
    word = mul(mul(mul(T,S),transpose(T)),transpose(S))
    if word not in (M,neg(M)) or mul(mul(M,M),M) != I or M == I:
        raise ValueError("mapping-torus word mismatch")
    print("DECISIVE: S^2=I, (ST)^3=-I; signed group=48, projective=24; order of stated M=3")


def check_links():
    links = [I,M]*12
    local = ((Fraction(1,2),0,0),(0,Fraction(1,2),0),(0,0,Fraction(1,4)))
    frames, steps = [], []
    frame = I
    for link in links:
        frames.append(frame)
        steps.append(mul(link, mul(mul(frame,local),transpose(frame))))
        frame = mul(link,frame)
    if frame != I:
        raise ValueError("transport did not close")
    # Each local positive contraction is an exponential of a positive generator.
    # Compare all 24 cut tensors in the initial frame, before averaging.
    expected = tuple(tuple(local[j][j]**48 if i == j else 0 for j in range(3)) for i in range(3))
    for cut, frame in enumerate(frames):
        mon = I
        for offset in range(24):
            mon = mul(steps[(cut+offset)%24],mon)
        gram = mul(mul(transpose(frame),mul(mon,transpose(mon))),frame)
        if gram != expected:
            raise ValueError("unexpected transported cut tensor")
    ratio = Fraction(1,2)**24
    if expected[2][2]/expected[0][0] != ratio**2 or ratio >= Fraction(1,5):
        raise ValueError("singular-value ratio mismatch")
    print("DECISIVE: same order-three links, all 24 transported cut tensors agree, min/max singular ratio=1/16777216")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--nonprimitive-base", action="store_true")
    args = parser.parse_args()
    try:
        check_fibre(2 if args.nonprimitive_base else 1)
        check_relator()
        check_links()
    except ValueError as exc:
        print(exc)
        raise SystemExit(1)
