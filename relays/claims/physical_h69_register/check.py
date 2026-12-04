"""Independent finite equality and matrix-lift checks; all arithmetic is exact."""
import sys


def moves(p):
    x, y, z = p
    xy, yz, zx = (x*y-z) % 27, (y*z-x) % 27, (z*x-y) % 27
    return ((x,z,zx), (z,y,yz), (x,xy,y), (xy,y,x), (y,yz,z), (zx,x,z))


def orbit(p):
    found, todo = {p}, [p]
    while todo:
        for q in moves(todo.pop()):
            if q not in found:
                found.add(q)
                todo.append(q)
    return found


def double(p):
    x, y, z = p
    return tuple(t % 27 for t in (x*x-2, y*y-2, x*y*z-x*x-y*y+2))


def scale(p):
    return tuple(-2*t % 27 for t in p)


def leaf(p):
    x, y, z = p
    return (x*x+y*y+z*z-x*y*z) % 27


def fixed(p, prepare):
    q = prepare(p)
    return moves(q)[1] == q


def matrix_count(y, z, n):
    # J=[[0,-1],[1,0]]. trace(JB)=b-c, trace(B)=a+d.
    return sum((a*(y-a)-(c+z)*c) % n == 1
               for a in range(n) for c in range(n))


def main():
    p = (0,1,9)
    q = scale(p)
    left, right = orbit(p), orbit(q)
    assert len(left) == len(right) == 48 and {scale(s) for s in left} == right
    assert all(tuple(map(scale, moves(s))) == moves(scale(s)) for s in left)
    assert {leaf(s) for s in left} == {1} and {leaf(s) for s in right} == {4}
    print("Six labelled edges per state:", 6*len(left), "equivariant")
    prepare = (lambda s: s) if "--omit-double" in sys.argv else double
    bits = fixed(p,prepare), fixed(q,prepare)
    hist = [sum(fixed(s,prepare) for s in orb) for orb in (left,right)]
    print("Equality at matched preparations:", bits, "fixed counts:", hist)
    if bits != (False,True):
        return 1
    lifts = {n: [matrix_count(y,9,n) for y in (1,-2)] for n in (3,9,27)}
    print("Matrix counts fixing J (first, second):", lifts)
    assert lifts[3][0] and lifts[3][1]
    assert all(lifts[n][0] == 0 and lifts[n][1] > 0 for n in (9,27))
    return 0


if __name__ == "__main__":
    sys.exit(main())
