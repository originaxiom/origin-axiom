"""M137 (sm3): the force's own matter in E8 on a closed odd history with an axis of order n.

1 what one special point gives a field with the phase x: the sum over the odd powers of T, spin and state as matrices
2 which phases a boson and a fermion may have (T done 2n times is nothing to either)
3 how many whole families, with the rule of 1 and with the rule "a quarter alone"
4 one example taken apart, with the sums of charges and of their cubes
--control: the example is counted by the quarter alone; it must give no three, exit 1.
"""
import sys, cmath, math, random
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement as cwr, product
CONTROL = "--control" in sys.argv
e = lambda t: cmath.exp(2j * math.pi * float(t))
H = F(1, 2)

def goes_over(n, b, x):          # B2064, theorem 1
    return all((n * (2 * x + s * 2 * b) - H).denominator == 1 for s in (1, -1))

def point(n, b, x):
    """One special point. T = -(turn by th), across the axis a turn by 1/2n. Spin: e(-1/4) e(+-th/2); state: e(x) e(+-b)."""
    th = F(1, 2 * n) - H
    tot = 0
    for m in range(1, 2 * n, 2):
        spin = e(-F(m, 4)) * (e(m * th / 2) + e(-m * th / 2))
        state = e(m * x) * (e(m * b) + e(-m * b))
        det = 2 * abs(1 - e(F(m, 2 * n))) ** 2
        tot += spin * state / det
    return tot / n

def forms(n, x):                 # the state is the space's own spin, whatever n
    th = F(1, 2 * n) - H
    return point(n, abs(th) / 2, x)

def window(b, x):                # B2053: S/2
    s = lambda t: 0 if (2 * t).denominator == 1 else (1 if t % 1 < H else -1)
    return F(s(x + b) + s(x - b), 2)

bad = 0
print("1  WHAT ONE POINT GIVES")
least = {F(0): 1, F(1, 8): 2, F(1, 6): 3}
cnt = 0
for b, n0 in least.items():
    for n in range(n0, 25):
        over = [F(k, 8 * n) for k in range(8 * n) if goes_over(n, b, F(k, 8 * n))]
        if (n % n0 == 0) != bool(over): bad += 1; print("   closing: unexpected", b, n)
        for x in over:
            cnt += 1
            v = point(n, b, x)
            if abs(2 * v - float(window(b, x))) > 1e-9: bad += 1; print("   differs", n, b, x, v)
        if over and n <= 3 * n0:
            print(f"   cube turned: b={b}, axis {n}: a hand for x =", " ".join(str(x) for x in over if point(n, b, x).real > .1),
                  "| mirror", " ".join(str(x) for x in over if point(n, b, x).real < -.1))
print(f"   each is half of the window's rule, at {cnt} closings, axes to 24")
worst = 0; qonly = True
for n in range(1, 25):
    for k in range(4 * n):
        x = F(k, 4 * n)
        if (2 * n * (x - F(1, 4))).denominator != 1: continue
        v = forms(n, x); w = {F(1, 4): .5, F(3, 4): -.5}.get(x, 0)
        worst = max(worst, abs(v - w))
print(f"   state = the space's own spin: a quarter 1/2, three quarters -1/2, else nothing, axes 1 to 24; worst {worst:.0e}")
if worst > 1e-9: bad += 1

print("2  WHO GOES OVER (boson: 2n x whole; fermion: B2064's rule)")
for b in (F(0), F(1, 8), F(1, 6)):
    n0 = least[b]; out = []
    for n in range(n0, 25, n0):
        xs = [F(k, 4 * n) for k in range(4 * n)]
        B = {x for x in xs if (2 * n * x).denominator == 1}
        Fe = {x for x in xs if goes_over(n, b, x)}
        out.append((n, "the same phases" if B == Fe else "no phase in common" if not B & Fe else "some"))
    for t in sorted({s for _, s in out}): print(f"   b={b}: {t}: axes", *[n for n, r in out if r == t])
print("   own spin: the two agree for even n, and have nothing in common for odd n:",
      all(((F(n, 2)).denominator == 1) == (n % 2 == 0) for n in range(1, 25)))

def table(rule, d):              # twice what one point gives, by k/d
    return [round(2 * rule(F(k, d))) for k in range(d)]

def at_point(u, f, d):
    s = (-sum(u)) % d
    Q = sum(f[a] for a in u); U = sum(f[(a + s) % d] for a in u); E = sum(f[(a - s) % d] for a in u)
    D = L = 0
    for a, c in combinations(u, 2):
        D += f[(a + c) % d]; L += f[(a + c + s) % d]
    return Q, U, E, D, L

def families(f, d, squares=True):
    """all pairs of points; returns {number of families: an example}, whole and parted"""
    whole, parted = {}, {}
    if squares:
        for u in cwr(range(d // 2), 5):          # u up to halves; every choice of halves at both points
            vs = {}
            for h in product((0, d // 2), repeat=5):
                w = tuple(a + c for a, c in zip(u, h))
                vs.setdefault((at_point(w, f, d), sum(w) % d == 0), w)
            it = list(vs.items())
            for (p, wp), a in it:
                for (q, wq), c in it:
                    r = {(x + y) for x, y in zip(p, q)}
                    if len(r) == 1:
                        N = abs(r.pop())
                        if N % 2: continue
                        parted.setdefault(N // 2, (a, c))
                        if wp and wq: whole.setdefault(N // 2, (a, c))
    else:
        vs = {}
        for u in cwr(range(d), 5): vs.setdefault((at_point(u, f, d), sum(u) % d == 0), u)
        it = list(vs.items())
        for (p, wp), a in it:
            for (q, wq), c in it:
                r = {(x + y) for x, y in zip(p, q)}
                if len(r) == 1:
                    N = abs(r.pop())
                    if N % 2: continue
                    parted.setdefault(N // 2, (a, c))
                    if wp and wq: whole.setdefault(N // 2, (a, c))
    return whole, parted

print("3  HOW MANY WHOLE FAMILIES (force whole | parted)")
quarter = lambda x: F({F(1, 4): 1, F(3, 4): -1}.get(x, 0), 2)
for d in (4, 8, 12, 16):
    w, p = families(table(quarter, d), d)
    print(f"   a quarter alone, phases of order {d}: {sorted(w)} | {sorted(p)}")
    if 3 in p: bad += 1
w, p = families(table(quarter, 8), 8, squares=False)
print(f"   the same, the two points without one square, order 8: {sorted(w)} | {sorted(p)}")
three = None
for n in (2, 6):
    d = 2 * n; b = F(1, 8)
    f = table((lambda x: point(n, b, x).real), d)
    if CONTROL: f = table(quarter, d)
    w, p = families(f, d)
    print(f"   cube turned by a quarter, axis {n}, the common point: {sorted(w)} | {sorted(p)}")
    if n == 6 and 3 in w: print("      three with the force whole: phases in twelfths, first point", w[3][0], "second", w[3][1])

print("4  THE EXAMPLE: axis 6, T a third on three of the five, u = 1/3 1/3 1/3 0 0 at both points")
u = [F(1, 3)] * 3 + [F(0), F(0)]
rule = (lambda x: 2 * quarter(x % 1)) if CONTROL else (lambda x: 2 * point(6, F(1, 8), x % 1).real)
ten = [round(rule(a)) for a in u]; five = [round(rule(a + c)) for a, c in combinations(u, 2)]
print("   sum of u:", sum(u), "| all go over, boson and fermion:",
      all((12 * x).denominator == 1 and goes_over(6, F(1, 8), x % 1) for x in u + [a + c for a, c in combinations(u, 2)]))
print("   tens", ten, "=", sum(ten), "| fivebars", five, "=", sum(five))
random.seed(1); sums = []
for _ in range(3):
    A = [random.randint(-9, 9) for _ in range(4)]; A.append(-sum(A)); B = [random.randint(-9, 9) for _ in range(4)]; B.append(-sum(B))
    W = [(A[i] + A[j] + B[k], u[k]) for i, j in combinations(range(5), 2) for k in range(5)]
    W += [(-A[i] + B[j] + B[k], u[j] + u[k]) for i in range(5) for j, k in combinations(range(5), 2)]
    W += [(B[i] - B[j], u[i] - u[j]) for i, j in combinations(range(5), 2)] + [(A[i] - A[j], F(0)) for i, j in combinations(range(5), 2)]
    sums.append((sum(round(rule(x)) * c for c, x in W), sum(round(rule(x)) * c ** 3 for c, x in W), len(W)))
print("   sums of charges and of cubes along three random circles (120 pairs of roots):", sums)
ok = sum(ten) == 3 and sum(five) == 3
print("DECISIVE: three whole families with the force whole, axis of order six, a quarter turn of the cube:", ok)
print("DECISIVE: with the space's own spin as the state never three:", bad == 0)
sys.exit(0 if ok and not bad else 1)
