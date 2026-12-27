"""Independent seam stress tests on positive digit cycles and an exact tail control."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
import sys


def check(ok, message, *ctx):
    if not ok:
        print("FAILED:", message, *ctx)
        raise SystemExit(1)


@lru_cache(None)
def frames(digits):
    # One double for odd lists, the two choices of phase for even lists.
    v = ''.join('01'[j % 2] * a for j, a in enumerate(digits*(1+len(digits)%2)))
    inv = str.maketrans("01", "10")
    phases = (v,) if len(digits)%2 else (v, v.translate(inv))
    result = []
    for w in phases:
        a, b, c, d = 1, 0, 0, 1
        for letter in w:
            if letter == '0':
                a, b = a+c, b+d
            else:
                c, d = a+c, b+d
        # Left products above give the reversed cycle. Reversing both
        # words keeps their full contact count. Rotate by conjugation.
        w = w[::-1]
        for i, t in enumerate(w):
            result.append((w[i-1], a, b, c, d, (a+d)**2-4))
            if t == '0':
                a, b, c, d = a-c, a+b-c-d, c, c+d
            else:
                a, b, c, d = a+b, b, c+d-a-b, d-b
            check(a*d-b*c == 1 and min(a,b,c,d)>0, "bad frame")
    return result


@lru_cache(None)
def count4(x, y):
    # 4 times the intersection of the two averaged lifts. The second
    # pass is reverse-complement, with conjugate inverse matrix.
    count = 0
    for p,a,b,c,d,D in frames(x):
        for r,u,v,w,t,E in frames(y):
            # Reverse-complement can also be formed directly on digits.
            if p != r and ((a-d)*(u-t) + 2*(b*w+c*v))**2 < D*E:
                count += 1
        for r,u,v,w,t,E in frames(y[::-1]):
            if p != r and ((a-d)*(u-t) + 2*(b*w+c*v))**2 < D*E:
                count += 1
    return count


def run(zero):
    words = [v for n in (1,2) for v in product((1,2,3),repeat=n)] + [(1,2,3),(3,1,2),(21,),(2,12)]
    n = changed = 0
    worst = F(0)
    for x,y,d in product(words, repeat=3):
        folded = count4(x+y,d)
        check(folded == count4(d,x+y), "symmetry", x,y,d)
        K = sum(min(a,b) for a in x+y for b in d)
        check(4*(2*K-len(x+y)*len(d)) <= folded <= 8*K, "height", x,y,d)
        err = F(abs(folded-count4(x,d)-count4(y,d)),4*len(d))
        check(err <= (0 if zero else 4), "join bound", x,y,d,err)
        changed += int(err>0)
        worst = max(worst,err)
        n += 1
    check(changed > 0, "no nonzero remainder")
    print("DECISIVE: triples changed maximum normalized defect", n, changed, worst)
    for d in words:
        m = 2*sum(d)+3
        # Check stabilization, not just boundedness, after removing the tail.
        for suffix in [(),(1,),(2,1)]:
            a = [count4((j,)+suffix,d) for j in (m, m+1, m+4, m+9)]
            check(len(set(a)) == 1, "long-run saturation", suffix,d,a)
    print("DECISIVE: fixed opponent saturation fixtures", len(words)*3)
    # An exactly telescoping toy population, not an equilibrium computation.
    # rho_n=1/(n(n+1)), b_h=1/h. Check the nonzero spectrum reduction
    # on a finite window with the entire tail retained as one terminal mass.
    for m in (2,7,31):
        rho = [F(1,j*(j+1)) for j in range(1,m)] + [F(1,m)]
        trace2 = 0
        for h,j in product(range(1,m+1),repeat=2):
            gram = 2*sum(t for a,t in enumerate(rho,1) if a>=h and a>=j)
            check(gram == F(2,max(h,j)), "wrong tail Gram")
            trace2 += gram*gram
        check(trace2 == sum(F(8,k)-F(4,k*k) for k in range(1,m+1)), "trace square")
    print("DECISIVE: Gram and logarithmic square trace identity at 2 7 31")


if __name__ == '__main__':
    check(sys.argv[1:] in ([], ['--no-seam']), "bad argument")
    run(bool(sys.argv[1:]))
