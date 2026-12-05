"""Check the matrix-realizable pair with integer arithmetic only."""
import sys


def mul(a,b):
    i,j,k,l = a
    m,n,p,q = b
    return tuple(v % 27 for v in (i*m+j*p,i*n+j*q,k*m+l*p,k*n+l*q))


def tr(a):
    return (a[0]+a[3]) % 27


def character(a,b):
    return tr(a),tr(b),tr(mul(a,b))


def edges(p):
    x,y,z = p
    a,b,c = (x*y-z)%27,(y*z-x)%27,(z*x-y)%27
    return (x,z,c),(z,y,b),(x,a,y),(a,y,x),(y,b,z),(c,x,z)


def orbit(p):
    queue, seen = [p], {p}
    for v in queue:
        for w in edges(v):
            if w not in seen:
                seen.add(w)
                queue.append(w)
    return seen


def scale(p):
    return tuple(19*x % 27 for x in p)


def square(p):
    x,y,z = p
    return ((x*x-2)%27,(y*y-2)%27,(x*y*z-x*x-y*y+2)%27)


def main():
    omit = "--omit-double" in sys.argv
    seeds, bits = [], []
    for b in [(-1,9,0,-1),(-4,18,9,-7)]:
        a = (0,-1,1,0)
        assert (b[0]*b[3]-b[1]*b[2])%27 == 1
        p = character(a,b)
        seeds.append(p)
        if not omit:
            a,b = mul(a,a),mul(b,b)
            assert character(a,b) == square(p)
        bits.append(character(a,b) == character(mul(a,b),b))
    left,right = map(orbit,seeds)
    assert len(left) == len(right) == 48 and {scale(s) for s in left} == right
    assert all(tuple(map(scale,edges(s))) == edges(scale(s)) for s in left)
    counts = []
    for points in (left,right):
        prepared = (s if omit else square(s) for s in points)
        counts.append(sum(v == edges(v)[1] for v in prepared))
    print("DECISIVE: labelled edges transported",6*len(left))
    print("DECISIVE: direct matrix equality bits on leaves 4,13",bits)
    print("DECISIVE: equality-positive states out of 48 on leaves 4,13",counts)
    return int(bits != [True,False] or counts != [16,0])


if __name__ == "__main__":
    sys.exit(main())
