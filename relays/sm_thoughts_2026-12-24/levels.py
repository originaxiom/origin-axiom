"""Checks for THE_TICK_IS_FIBONACCI.md (SM seat, for M97, P-908). Exact. No value is compared with a measured one. python3 levels.py"""
import itertools
from fractions import Fraction as F
import numpy as np
LL, PP = np.array([[1, 1], [0, 1]]), np.array([[0, 1], [1, 0]])                                     # on the counts of a, b: L: a -> a, b -> ba; P: a <-> b (columns are images)
def mat(run):
    M = np.eye(2, dtype=int)
    for c in run: M = M @ (LL if c == "L" else PP)
    return M
q8 = {"i": np.array([[1, 0, 0], [0, -1, 0], [0, 0, -1]])}
def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g: out.pop()
        else: out.append(g)
    return tuple(out)
inv = lambda w: tuple(-g for g in reversed(w))
def sub(w, im): return red([h for g in w for h in (im[g] if g > 0 else inv(im[-g]))])
def auto(run):
    im = {1: (1,), 2: (2,)}
    for c in run: m = {1: (1,), 2: (2, 1)} if c == "L" else {1: (2,), 2: (1,)}; im = {g: sub(m[g], im) for g in (1, 2)}
    return im
def qm(x, y): a, b, c, d = x; e, f, g, h = y; return (a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e)
Q = {1: (0, 1, 0, 0), 2: (0, 0, 1, 0), -1: (0, -1, 0, 0), -2: (0, 0, -1, 0)}
def val(w):
    r = (1, 0, 0, 0)
    for g in w: r = qm(r, Q[g])
    return r
def turn(run):
    im = auto(run); c1, c2 = np.array(val(im[1])[1:]), np.array(val(im[2])[1:]); R = np.array([c1, c2, np.cross(c1, c2)]).T; return next(k for k in range(1, 5) if (np.linalg.matrix_power(R, k) == np.eye(3)).all())
# 1. the tick is Fibonacci's rule: with x_i = T^i b T^-i the relations of its group read x_i x_(i+1) = x_(i+2)
im = auto("LP"); print("1. the tick: a ->", im[1], ", b ->", im[2], "(1 = a, 2 = b): with x_0 = b, x_1 = a this is x_2 = x_0 x_1. T done k times nothing leaves the Fibonacci group F(2, k)")
M = mat("LP"); luc = [1, 3]
while len(luc) < 9: luc.append(luc[-1] + luc[-2])
print("   the size of its abelian part, |det(M^k - 1)|, k = 1 .. 9:", [abs(round(np.linalg.det(np.linalg.matrix_power(M, k) - np.eye(2)))) for k in range(1, 10)], "| Lucas numbers:", luc)
# 2. an odd run with trace t: on one count modulo N (N odd) it acts as r with r r = -1 just if N divides t t + 4
bad = 0
for t in range(0, 40):
    for N in range(3, 200, 2):
        rs = [r for r in range(N) if (r * r - t * r - 1) % N == 0 and (r * r + 1) % N == 0]; bad += (len(rs) > 0) != ((t * t + 4) % N == 0)
print("2. r r = t r + 1 and r r = -1 modulo N (odd, to 199) has a solution just if N | t t + 4, t to 39: exceptions", bad)
lev = sorted({N for N in range(3, 200, 2) if any((r * r + 1) % N == 0 for r in range(N))}); own = sorted({N for N in range(3, 200, 2) for t in range(N) if (t * t + 4) % N == 0}); print("   the odd levels at which -1 is a square, and those that some odd run L^t P has for its own: the same to 199:", lev == own, lev[:8])
oddpart = lambda m: m if m % 2 else oddpart(m // 2)
for run in ("LP", "LLP", "LLLP", "LPLPLP", "LPLPLLP", "LLLLLP"): m = mat(run); t = int(np.trace(m)); assert round(np.linalg.det(m)) == -1; print("   %-8s trace %d, t t + 4 = %2d, own level %2d, turn of the cube of order %d" % (run, t, t * t + 4, oddpart(t * t + 4), turn(run)))
# 3. where the answers meet: the state with spin at the quarter closes when T is done 2n times, n = 1, 2, 3 times an odd number; the five things x -> r x + b, r r = -1, ask that 4 divide 2n
odd = lambda x: x.denominator == 1 and x.numerator % 2 == 1; goes = lambda th, b, n: odd(4 * n * (th + b)) and odd(4 * n * (th - b))
B = {1: F(0), 4: F(1, 8), 3: F(1, 6)}
for o, nm in ((1, "none"), (4, "a quarter"), (3, "a third")): ns = [n for n in range(1, 61) if goes(F(1, 4), B[o], n)]; print("3. turn %-9s: T done k = 2n times closes the state at k = %s ...; some k divisible by 4: %s" % (nm, [2 * n for n in ns[:4]], any(2 * n % 4 == 0 for n in ns)))
hit = []
for n in range(1, 8):
    for w in itertools.product(("L", "LP"), repeat=n):
        if sum(c == "LP" for c in w) % 2:
            run = "".join(w); t = int(np.trace(mat(run)))
            if turn(run) == 4 and (t * t + 4) % 5 == 0: hit.append((n, run, t))
print("   runs that turn the cube by a quarter and have five in their own level, least size first:", hit[:6])
run = hit[0][1]; m = mat(run) % 5; vec = [(x, y) for x in range(5) for y in range(5) if (x, y) != (0, 0)]; r = next(r for r in (2, 3) if any(((x * m[0][0] + y * m[1][0]) % 5, (x * m[0][1] + y * m[1][1]) % 5) == (r * x % 5, r * y % 5) for x, y in vec)); s = next((x, y) for x, y in vec if ((x * m[0][0] + y * m[1][0]) % 5, (x * m[0][1] + y * m[1][1]) % 5) == (r * x % 5, r * y % 5))
print("   on %s: a -> shift by %d, b -> shift by %d, T: x -> %d x modulo 5; T T: x -> %d x; T done 4 times: x -> %d x" % (run, s[0], s[1], r, r * r % 5, pow(r, 4, 5)))
# 4. where all three quotients of the tick's group are present: k divisible by 3, 4 and 6; the state's phases there
print("4. on the tick the state (k divisible by 3), the five (by 4) and the crystal (by 6) are all quotients first at k = 12; with an axis of order 6 the doublet closes at theta in", [str(F(k, 24)) for k in range(24) if goes(F(k, 24), F(1, 6), 6)], "- the quarter among them:", goes(F(1, 4), F(1, 6), 6))
