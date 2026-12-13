"""Exact checks of the marked lattice, its boundary symmetry and a shared quotient."""
import sys
from itertools import combinations, product
from math import gcd


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def action(g,v):
    a,b,c,d = g
    x,y = v
    return a*x+b*y, c*x+d*y


def matmul(g,h):
    a,b,c,d = g
    e,f,j,k = h
    return a*e+b*j, a*f+b*k, c*e+d*j, c*f+d*k


def inverse(g):
    a,b,c,d = g
    return d,-b,-c,a


def twist(v,n=1):
    x,y = v
    return 1-n*x*y,n*x*x,-n*y*y,1+n*x*y


def carry(g,cols):
    return tuple(action(g,v) for v in cols)


def total(cols):
    u,v,w = map(twist,cols)
    return matmul(w,matmul(v,u))


def index(cols):
    return gcd(*(det(a,b) for a,b in combinations(cols,2)))


def characters(cols):
    return frozenset((i,j) for i,j in product(range(3),repeat=2)
                     if all((i*x+j*y)%3 == 0 for x,y in cols))


def adjacent(cols,i,back):
    out = list(cols)
    j = (i+1)%3
    a,b = cols[i],cols[j]
    if back:
        out[i],out[j] = action(twist(a,-1),b), (-a[0],-a[1])
    else:
        out[i],out[j] = (-b[0],-b[1]), action(twist(b),a)
    return tuple(out)


def markoff(cols):
    u,v,w = cols
    return -det(u,v),-det(v,w),-det(w,u)


def main():
    seed = ((1,0),(1,-3),(-2,3))
    p = total(seed)
    q = (1,-1)
    if p != twist(q,-9) or index(seed) != 3:
        return 1
    # The fixed first two columns require w=(-(y+z)/3,z).
    # Enumerate primitive positive Markoff continuations in a finite box.
    choices = set()
    for z in range(1,101):
        for y in range(1,101):
            if 9+y*y+z*z != 3*y*z or (y+z)%3:
                continue
            w = (-(y+z)//3,z)
            if gcd(*w) == 1:
                choices.add(markoff(seed[:2]+(w,)))
    if len(choices) < 2:
        return 1
    states = {seed}
    for _ in range(4):
        following = set()
        for cols in states:
            for i,back in product(range(3),(False,True)):
                nxt = adjacent(cols,i,back)
                if index(nxt) != 3 or index(cols+nxt) != 3:
                    return 1
                if i < 2 and total(nxt) != total(cols):
                    return 1
                if i == 2:
                    g = matmul(twist(nxt[2]),inverse(twist(cols[2])))
                    if total(nxt) != matmul(matmul(g,total(cols)),inverse(g)):
                        return 1
                following.add(nxt)
        states = following
    print("DECISIVE: depth-four marked endpoints and primitive continuations in box",len(states),len(choices))
    left_frame, right_frame = twist((1,0)),twist((0,1))
    sectors = set()
    counts = {1:0,3:0}
    for n,sign in product(range(-24,25),(-1,1)):
        g = tuple(sign*a for a in twist(q,n))
        if matmul(p,g) != matmul(g,p):
            return 1
        right = carry(g,seed)
        left = right if "--move-both" in sys.argv else seed
        sectors.add(characters(right))
        expected = 3 if n%3 == 0 else 1
        shared = left+right
        if index(shared) != expected or len(characters(shared)) != expected:
            return 1
        if index(right+(seed[0],)) != expected or total(right) != p:
            return 1
        if index(carry(left_frame,shared)) != expected:
            return 1
        new_glue = matmul(matmul(left_frame,g),inverse(right_frame))
        reframed = carry(left_frame,seed) + carry(new_glue,carry(right_frame,seed))
        if reframed != carry(left_frame,shared):
            return 1
        counts[expected] += 1
    print("DECISIVE: distinct column lattices at fixed boundary",len(sectors))
    print("DECISIVE: signed gluings of quotient order three and one",counts[3],counts[1])
    return int(len(sectors) != 3)


if __name__ == "__main__":
    sys.exit(main())
