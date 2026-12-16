"""One autonomous rule. Exact integer and simultaneous matrix checks only."""
import sys
from itertools import product
from math import isqrt


def check(ok, msg):
    if not ok:
        sys.exit("FAIL: " + msg)


def step(state, cut=False):
    x, gap = state
    carry, digit = divmod(gap, 5)
    mixed = x if cut else x + digit*carry
    return carry, 5*mixed + digit + carry


def back(state):
    new_x, new_gap = state
    mixed, digit = divmod(new_gap-new_x, 5)
    return mixed-digit*new_x, 5*new_x+digit


def mul(a, b):
    i, j, k, l = a
    u, v, r, s = b
    return i*u+j*r, i*v+j*s, k*u+l*r, k*v+l*s


def inv(a):
    i, j, k, l = a
    check(i*l-j*k == 1, 'determinant')
    return l, -j, -k, i


def tr(a):
    return a[0]+a[3]


one = (1, 0, 0, 1)


def encode(z):
    return 1+5*z, 1, 5*z, 1


def move_pair(a, b):
    # No coordinate frame or seed is passed to this update.
    gap = (tr(b)-tr(a))//5
    x = (tr(a)-2)//5
    diff = [v-w for v, w in zip(mul(inv(a), b), one)]
    check(gap and all(v % gap == 0 for v in diff), 'relative factor')
    n = tuple(v//gap for v in diff)

    def advance(m, s):
        return mul(m, tuple(i+s*j for i, j in zip(one, n)))

    digit = gap % 5
    carry = (gap-digit)//5
    ap = advance(a, carry-x)
    bp = advance(ap, 5*x+digit+(1+5*digit)*carry)
    return ap, bp


def algebra():
    for t in product(range(-75, 76), repeat=2):
        check(back(step(t)) == step(back(t)) == t, 'two-sided inverse')
    frames = [one, (0, -1, 1, 0), (2, 3, 1, 2), (1, -4, 3, -11)]
    for x, gap in product(range(1, 26), range(5, 30)):
        a, b = encode(x), encode(x+gap)
        ab, ba = mul(a, b), mul(b, a)
        check(tuple(i-j for i, j in zip(ab, ba)) == (5*gap, -5*gap, 0, -5*gap),
              'product difference')
        check((a[1]*b[2]-a[2]*b[1])//5 % 5 == gap % 5, 'order digit')
        u, v = step((x, gap))
        check(u >= 1 and v >= 5 and 5*u+v > 5*x+gap, 'invariant cone')
        for frame in frames:
            def change(m):
                return mul(mul(frame, m), inv(frame))
            check(move_pair(change(a), change(b)) == (change(encode(u)), change(encode(u+v))),
                  'frame transport')
    print('DECISIVE: 22801 signed inverse checks, 2500 simultaneous matrix updates')


def feedback(cut):
    # The two computations differ solely at the digit-to-shear edge of step one.
    source = (1, 6)
    a = step(source, cut=cut)
    b = step(source, cut=True)
    check(a[1] % 5 == b[1] % 5 == 2, 'immediate digit')
    check(step(a)[1] % 5 != step(b)[1] % 5, 'order has no delayed effect')
    check((a, b, step(a)[1] % 5, step(b)[1] % 5) == ((1, 12), (1, 7), 4, 3),
          'delayed control')
    # Change only the other coordinate. Equal order and first successor order.
    other = (2, 6)
    check(step(other)[1] % 5 == a[1] % 5 and step(step(other))[1] % 5 == 0,
          'other register ignored')
    print('DECISIVE: matched next digit 2, later active 4 versus cut 3, other register 0')


def resolution():
    for r in range(1, 33):
        a, b = (1, 6), (1, 6+5**r)
        for i in range(r+1):
            check((b[1]-a[1]) % (5**(r-i+1)) == 5**(r-i), 'depth propagation')
            check((a[1] % 5 == b[1] % 5) == (i < r), 'first split')
            a, b = step(a), step(b)
    count = 0
    for gap in range(5, 5+5**7):
        state = (1, gap)
        for _ in range(7):
            state = step(state)
        for _ in range(7):
            state = back(state)
        check(state == (1, gap), 'seven steps lose state')
        count += 1
    print(f'DECISIVE: one digit per step through depth 32, {count} seven-step round trips')


def products():
    # 5 A_d is the linear part after clearing denominators.
    total = 0
    for n in range(1, 8):
        den = 5**n
        for word in product(range(5), repeat=n):
            p = one
            for d in word:
                m = (0, 1, 25, 1+5*d)
                check(10*abs(m[1]) < 25 and abs(m[2])+10*abs(m[3]) < 250, 'norm')
                p = mul(m, p)
            check(tr(p) % 5 == 1 and p[0]*p[3]-p[1]*p[2] == (-1)**n*den**2,
                  'trace or determinant')
            disc = tr(p)**2-4*(-1)**n*den**2
            check(disc > 0 and isqrt(disc)**2 != disc, 'rational eigenvalue')
            total += 1
    print(f'DECISIVE: {total} branch products through length 7 have irreducible characteristic polynomial')


if __name__ == '__main__':
    check(sys.argv[1:] in ([], ['--cut-feedback']), 'arguments')
    feedback(len(sys.argv) > 1)
    algebra()
    resolution()
    products()
