"""M87: what blurs the two sentences of B2126 (EXPECT_M87).  In letters, on tables drawn at random; no measured number.
python3 blur.py [--control]     the control shifts the two pairs by unlike factors: the window must fail"""
import sys
from fractions import Fraction as F
from math import log, pi, sqrt
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(87)
ok = True


def say(text, good):
    global ok
    ok &= bool(good)
    print(("holds   " if good else "FAILS   ")+text)


def r(m, l):
    return np.array([np.prod(l-m[i])/np.prod([m[j]-m[i] for j in range(3) if j != i]) for i in range(3)])


def same_side(m, l):
    return (l[0]-m[0])*(l[1]-m[1]) > 0


def spread():
    """squares of masses, each kind far from the next, partners within a factor of nine or so"""
    m = np.exp(np.cumsum(np.r_[0, rng.uniform(3.5, 7.5, 2)]))
    return m/m[2], m/m[2]*np.exp(rng.uniform(-2.2, 2.2, 3))


# 1. the window
bad = n = 0
for _ in range(4000):
    m, l = spread()
    R = l/m
    f = np.exp(rng.uniform(-3, 3))
    g = f*(np.exp(rng.uniform(-1, 1)) if CONTROL else 1)
    seen = np.array([l[0]*f, l[1]*g, l[2]*f])
    if not (seen[0] < m[1] and seen[1] > m[0]):
        continue                                  # partners so far off that the kinds change places
    n += 1
    no = min(R[0], R[1]) < 1/f < max(R[0], R[1])
    bad += no == same_side(m, seen)
say(f"1. a no just if 1/rho lies between R1 and R2: {n} tables, exceptions {bad}", bad == 0)
if CONTROL:
    sys.exit(0 if ok else 1)


# 2, 3. rho on the way down, from the books' coefficients: light are the forces, three families, one doublet
b1 = [F(41, 10), F(-19, 6), F(-7)]
def rho2(g, L, second=False, steps=4000):
    """log of rho (squares, e over d), first order in the strengths of 1 and 3; with the strong force's own second order"""
    a = [g/(4*pi)]*3
    out, h = 0.0, L/steps
    B = [float(x) for x in b1]
    def slope(a):
        s = 2*(8*a[2]-2*a[0])+(2*108*a[2]**2 if second else 0)      # d-kinds grow downward by the strong force
        return [-2*B[i]*a[i]**2-(-2*26*a[2]**3 if second and i == 2 else 0) for i in range(3)], s
    for _ in range(steps):                       # middle point rule
        k, _s = slope(a)
        mid = [x+h/2*y for x, y in zip(a, k)]
        k, s = slope(mid)
        a = [x+h*y for x, y in zip(a, k)]
        out += h*s
    return out, a[2]


rows = []
for d in (25, 40):
    g, X = 1/d, 1/d/(4*pi)
    # hold what is seen below and move the size: at the top the change of log rho with the size, over X
    top = (rho2(g, .01)[0]/.01)/X
    L = 20
    one, low = rho2(g, L)
    two, low2 = rho2(g, L, True)
    # hold the strong strength below fixed for the second order
    gl, gh = g/2, g*1.5
    for _ in range(60):
        gm = (gl+gh)/2
        gl, gh = (gm, gh) if rho2(gm, L, True, 800)[1] < low else (gl, gm)
    two, low2 = rho2(gm, L, True)
    rows.append((top, (two-one)/low))
    print(f"   strength 1/{d}, distance {L}: log rho changes by {top:.2f} X for each unit of the size;"
          f" second order of the strong force {(two-one)/low:.1f} times its own X below (X below {low:.4f}, at the top {X:.4f})")
say("2. twelve X for each unit of the logarithm of the size", all(abs(t-12) < .1 for t, _ in rows))
say("3. between seven and twelve times the strong force's own X below, at both strengths", all(7 < q < 12 for _, q in rows))


# 4. added and not multiplied
def table(sq):
    q = lambda: np.linalg.qr(rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)))[0]
    return q() @ np.diag(np.sqrt(sq)) @ q()


print("4. tables with a no, partners off by a factor between 1.5 and 3 (masses); a term added to the d- and to the e-table alike")
flips = []
for x in (.01, .03, .1, .3, 1., 3.):
    c = tot = 0
    while tot < 1500:
        m, _ = spread()
        s = rng.choice((-1, 1))
        off = np.exp(2*rng.uniform(log(1.5), log(3), 2))
        l = m*np.array([off[0]**s, off[1]**-s, 1.])
        Y = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3))
        Y /= sqrt(2)                              # each entry of size one, in the mean of the squares
        Y *= x*sqrt(m[0])                         # the size of an entry beside the lightest d-kind
        a = np.sort(np.linalg.svd(table(m)+Y, compute_uv=False)**2)
        b = np.sort(np.linalg.svd(table(l)+Y.T, compute_uv=False)**2)
        tot += 1
        c += same_side(a, b)
    flips.append(c/tot)
    print(f"   entry {x:g} times the lightest d-kind: a no becomes a yes in {100*c/tot:.1f} of a hundred")
say("4. it turns noes into yeses when it is like the lightest pair, and not when a hundredth of it", flips[0] < .01 and flips[4] > .1)

# 5. the second u-kind and the shares
power = []
for eps in (1e-4, 1e-3):
    move, size = [], []
    for _ in range(1500):
        t1 = np.exp(rng.uniform(log(1e-5), log(1e-3)))
        t2 = t1*np.exp(rng.uniform(1, 4))
        v = np.array([sqrt(t1), sqrt(t2), sqrt(1-t1-t2)])*np.exp(2j*pi*rng.random(3))
        S = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3))
        S = (S+S.T)/2/sqrt(2)
        w = np.linalg.svd(np.outer(v, v)+eps*S)[0][:, 0]
        s = abs(w)**2
        move.append(abs(log(s[0]/s[1]/(t1/t2))))
        size.append(2*eps/sqrt(t1))
    q = np.median(np.array(move)/np.array(size))
    power.append(q)
    print(f"5. second u-table of size {eps:g}: the ratio of the shares moves by {np.median(move):.3f} in the middle, that is {q:.2f} times 2 eps/root(t1)")
say("5. the move goes as the size over the root of the small share", .1 < power[0] < 2 and abs(power[0]/power[1]-1) < .1)


# 6. when is "far apart" far enough
def exact_t2(m, l, t1):
    q = r(m, l)
    f = lambda t2: np.linalg.det(np.array([[m[i], 1, q[i]/t] for i, t in enumerate((t1, t2, 1-t1-t2))])*np.array([1/m[2], 1, 1]))*t2
    g = np.exp(np.linspace(log(1e-12), log((1-t1)*.999), 1500))
    v = [f(t) for t in g]
    roots = []
    for a, b, fa, fb in zip(g, g[1:], v, v[1:]):
        if fa*fb < 0:
            for _ in range(70):
                c = sqrt(a*b)
                a, b = (c, b) if f(c)*fa > 0 else (a, c)
            roots.append(sqrt(a*b))
    return roots


cases = []
while len(cases) < 1200:
    m, l = spread()
    l = np.sort(l)
    if min(abs(l[:2]/m[:2]-1)) < .3 or l[0] > .6*m[1] or l[1] < 1.6*m[0]:
        continue
    t1 = np.exp(rng.uniform(log(1e-7), log(3e-1)))
    has = any(t < .5 for t in exact_t2(m, l, t1))
    cases.append((t1*m[1]/m[0], same_side(m, l), has))
C = np.array(cases)
for lo, hi in ((0, 1e-3), (1e-3, 1e-2), (1e-2, 1e-1), (1e-1, 1), (1, 1e9)):
    s = (C[:, 0] >= lo) & (C[:, 0] < hi)
    no = s & (C[:, 1] == 0)
    print(f"6. t1 m2/m1 from {lo:g} to {hi:g}: {int(no.sum())} tables with one heavier and one lighter; the full relation can still be met by {int((no & (C[:, 2] == 1)).sum())}")
small, large = C[C[:, 0] < 1e-3], C[C[:, 0] > 1]
say("6. with t1 m2/m1 small a no of the short form is a no of the full relation, and not when it is above one",
    not ((small[:, 1] == 0) & (small[:, 2] == 1)).any() and ((large[:, 1] == 0) & (large[:, 2] == 1)).any())
sys.exit(0 if ok else 1)
