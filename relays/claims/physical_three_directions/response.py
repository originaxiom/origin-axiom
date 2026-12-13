"""Check pair traces by matrix multiplication without trace-coordinate moves."""
import sys


def multiply(a, b):
    i, j, k, l = a
    m, n, p, q = b
    return i*m+j*p, i*n+j*q, k*m+l*p, k*n+l*q


def inverse(a):
    i, j, k, l = a
    return l, -j, -k, i


def act(a, v):
    i, j, k, l = a
    x, y = v
    return i*x+j*y, k*x+l*y


def twist_matrix(v):
    x, y = v
    if x == 0:
        b, d = -y, 0
    else:
        b = 0 if abs(x) == 1 else (-pow(y, -1, abs(x))) % abs(x)
        d = (1 + y*b)//x
    basis = x, b, y, d
    assert x*d-y*b == 1
    shear = (1, -1 if "--reverse-hand" in sys.argv else 1, 0, 1)
    return multiply(multiply(basis,shear),inverse(basis))


def total(vectors):
    first, second, third = map(twist_matrix, vectors)
    return multiply(third, multiply(second, first))


def signature(vectors):
    a, b, c = map(twist_matrix, vectors)
    pairs = (multiply(a,b), multiply(b,c), multiply(c,a))
    return tuple(sorted(m[0]+m[3] for m in pairs))


def steps(vectors):
    for i in range(3):
        a, b, c = vectors[i:]+vectors[:i]
        for left, right in (((-b[0],-b[1]), act(twist_matrix(b),a)),
                            (act(inverse(twist_matrix(a)),b), (-a[0],-a[1]))):
            rotated = left, right, c
            assert total(rotated) == total((a,b,c))
            out = rotated[3-i:]+rotated[:3-i]
            if i < 2:
                assert total(out) == total(vectors)
            else:
                # Moving the last factor to the front of the list
                # conjugates the reverse product by its inverse.
                old, new = twist_matrix(a), twist_matrix(left)
                g = multiply(new,inverse(old))
                assert total(out) == multiply(multiply(g,total(vectors)),inverse(g))
            yield out


def main():
    seed = ((1,0),(1,-3),(-2,3))
    before = (-7,-7,-7)
    if total(seed) != (-8,-9,9,10) or signature(seed) != before:
        return 1
    outcomes = []
    for nxt in steps(seed):
        if signature(nxt) != (-34,-7,-7):
            return 1
        outcomes.extend(signature(last) for last in steps(nxt))
    counts = outcomes.count(before), outcomes.count((-223,-34,-7))
    print("Reverse product at seed", total(seed))
    print("First steps with one changed pair",len(outcomes)//6)
    print("Second steps returning and advancing",counts)
    return int(counts != (12,24))


if __name__ == "__main__":
    sys.exit(main())
