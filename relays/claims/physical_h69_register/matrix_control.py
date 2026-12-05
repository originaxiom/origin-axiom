"""Second check: ordinary matrix operations for the two realizable preparations."""
from check import double, fixed, moves, orbit

N = 27


def mul(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) % N
                 for i in range(2) for j in range(2))


def det(a):
    return (a[0]*a[3]-a[1]*a[2]) % N


def traces(a,b):
    return tuple((m[0]+m[3]) % N for m in (a,b,mul(a,b)))


def main():
    j = (0,-1,1,0)
    seeds = []
    for b,expected in [((-1,9,0,-1), True), ((-4,18,9,-7), False)]:
        assert det(b) == det(j) == 1
        seed = traces(j,b)
        seeds.append(seed)
        a2, b2 = mul(j,j), mul(b,b)
        after = traces(a2,b2)
        moved = traces(mul(a2,b2), b2)
        assert after == double(seed) and moved == moves(after)[1]
        assert (after == moved) == expected
        print("Trace preparation, squared, moved:", seed, after, moved)
    orbs = [orbit(s) for s in seeds]
    def scale19(s):
        return tuple(19*x % N for x in s)
    assert {scale19(s) for s in orbs[0]} == orbs[1]
    assert all(tuple(map(scale19,moves(s))) == moves(scale19(s)) for s in orbs[0])
    print("Orbit sizes and equality positives (4,13):",
          [(len(o),sum(fixed(s,double) for s in o)) for o in orbs])


if __name__ == "__main__":
    main()
