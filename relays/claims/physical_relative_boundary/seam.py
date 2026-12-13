"""Compare two boundary inclusions over F3, including the section loop."""
from itertools import product
import sys

V = tuple(product(range(3), repeat=3))
F = (0,1,0)


def dot(a,b):
    return sum(i*j for i,j in zip(a,b)) % 3


def image(v, n, sign, a, b):
    # [q,e1]=1. A section shift adds a*e1+b*q to the final column.
    x,y,t = v
    return ((sign*x+a*t)%3, (sign*(y+n*x)+b*t)%3, t)


def kernel(row):
    return frozenset(v for v in V if dot(row,v)==0)


def pushout_size(r,s,omit=False):
    # Count the image in F3^2 and take its index.
    src = (v for v in V if not omit or v[2]==0)
    relations = {(dot(r,v),-dot(s,v)%3) for v in src}
    return 9//len(relations)


def character_count(r,s):
    return sum(all((a*dot(r,v)-b*dot(s,v))%3 == 0 for v in V)
               for a,b in product(range(3),repeat=2))


def main():
    maps = list(product(range(3),(-1,1),range(3),range(3)))
    basis = ((1,0,0),F,(0,0,1))
    rows = set()
    for g in maps:
        if len({image(v,*g) for v in V}) != len(V):
            return 1
        raw = tuple(dot(F,image(e,*g)) for e in basis)
        rows.add(tuple((raw[1]*x)%3 for x in raw))
    planes = {kernel(r) for r in rows}
    transverse = {kernel(r) for r in V if dot(r,F)}
    if planes != transverse or len(planes) != 9:
        return 1
    print("DECISIVE: transverse kernels realized",len(planes))
    counts = {3:0,1:0}
    omit = "--forget-section" in sys.argv
    for r,s in product(sorted(rows),repeat=2):
        size = pushout_size(r,s,omit)
        if size != character_count(r,s) or size != (3 if kernel(r)==kernel(s) else 1):
            return 1
        for g in maps:
            rr = tuple(dot(r,image(e,*g)) for e in basis)
            ss = tuple(dot(s,image(e,*g)) for e in basis)
            if pushout_size(rr,ss) != size:
                return 1
        counts[size] += 1
    print("DECISIVE: ordered kernel pairs of order three and one",counts[3],counts[1])
    print("DECISIVE: common boundary transports",len(maps)*len(rows)**2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
