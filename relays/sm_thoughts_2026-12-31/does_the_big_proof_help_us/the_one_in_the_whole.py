"""A way from ONE history to the tones of all of them (H. Maass, 1949; known mathematics, made again here).

One row of the ring, three adds and an exchange, multiplies its long direction by e = (3 + root 13)/2 and turns the
short one over (e e' = -1). Its closed way on the surface of all shapes is 2 ln e long. A wave that runs round it fits
if after one round it comes back with a plus (pitch t = pi k/ln e) or with a minus (t = pi (k + 1/2)/ln e).

Out of such a wave a wave on a whole surface is built. Take the whole numbers of the field of root 13, up to e.
Each (number a, its mirror a') is given the angle t ln|a/a'|, and with a minus the signs of a and of a' besides:
that is the wave, read at the place ln|a/a'| of the way, and it is well said only if the wave fits. Then
      f(x + i y) = root y * sum over them of (its angle) * K_it(2 pi n y) * cos or sin (2 pi n x),   n = |a a'|,
cos for the plus, sin for the minus. The theorem: f obeys every turn (a, b; 13 c, d), with the sign (d by 13).

The control: a pitch that does not fit; and the right pitch on the wrong side. Both must fail.
Exit 0 if all is as it should be."""
import math, cmath, sys
import numpy as np

R13 = math.sqrt(13); E = (3 + R13) / 2; LN = math.log(E)

def numbers(top):
    """One of each class of numbers (u + v root 13)/2 up to e and up to a minus, with |a a'| = n <= top."""
    out = []; lim = int(2 * math.sqrt(top) * E) + 3
    for v in range(-lim, lim + 1):
        for u in range(-2 * lim, 2 * lim + 1):
            if (u - v) % 2: continue
            m = u * u - 13 * v * v
            if m == 0 or abs(m) > 4 * top: continue
            a, b = (u + v * R13) / 2, (u - v * R13) / 2
            if a <= 0: continue
            r = math.log(abs(a / b)) / (2 * LN)          # e moves this by one
            if -1e-12 <= r < 1 - 1e-12: out.append((abs(m) // 4, a, b, u, v))
    return out

def cube(u, v):
    """The number by 2 is nought or one of the three powers of e: 0, 1, 2; None if nought."""
    # u, v of one parity; (u + v root 13)/2 = (u - v)/2 + v w, w = (1 + root 13)/2; e = 1 + w
    p, q = ((u - v) // 2) % 2, v % 2
    return {(0, 0): None, (1, 0): 0, (1, 1): 1, (0, 1): 2}[(p, q)]

def coefficients(nums, top, t, side, third=0):
    c = np.zeros(top + 1, complex)
    for n, a, b, u, v in nums:
        w = cmath.exp(1j * t * math.log(abs(a / b)))
        if side < 0: w *= math.copysign(1, a) * math.copysign(1, b)
        if third:
            k = cube(u, v)
            if k is None: continue
            w *= cmath.exp(2j * math.pi * third * k / 3)
        c[n] += w
    return c

U = np.arange(0, 12, 0.04); WU = np.where(U == 0, 0.5, 1.0) * 0.04
def bessel(t, x):
    """K_it(x), from its integral."""
    return (np.exp(-np.outer(x, np.cosh(U))) * np.cos(t * U)) @ WU

def wave(c, t, side, z):
    x, y = z.real, z.imag; top = min(len(c) - 1, int(42 / (2 * math.pi * y)) + 2); n = np.arange(1, top + 1)
    g = np.cos(2 * math.pi * n * x) if side > 0 else np.sin(2 * math.pi * n * x)
    return math.sqrt(y) * np.sum(c[1:top + 1] * bessel(t, 2 * math.pi * n * y) * g)

def by13(d): return 1 if pow(d % 13, 6, 13) == 1 else -1

def test(c, t, side, level):
    """The largest fault of f(turned z) = (d by 13) f(z), in units of f itself; over turns with both signs."""
    worst, size, signs = 0, 0, set()
    for lc, d in ((level, 1), (level, 5), (level, 7), (level, 9), (level, -3), (2 * level, 11), (2 * level, 15)):
        a = pow(d, -1, lc); b = (a * d - 1) // lc; assert a * d - b * lc == 1
        for off in (0.13 + 1.1j, -0.31 + 0.83j):
            z = (-d + off) / lc; w = (a * z + b) / (lc * z + d); s = by13(d); signs.add(s)
            f, g = wave(c, t, side, z), wave(c, t, side, w); worst = max(worst, abs(g - s * f)); size = max(size, abs(f))
    assert signs == {1, -1}
    return worst / size, size

if __name__ == "__main__":
    top = 760; nums = numbers(top); ok = True
    per_n = [sum(1 for q in nums if q[0] == n) for n in (1, 2, 3, 4, 9, 12, 13, 17, 27)]
    print("numbers of the field up to its unit, with a size of 1, 2, 3, 4, 9, 12, 13, 17, 27: %s" % per_n); ok &= per_n == [1, 0, 2, 1, 3, 2, 1, 2, 4]
    print("ONE ROW OF THE RING, the surface with remainders by 13")
    for side, name, ts in ((1, "back with a plus ", (math.pi / LN, 2 * math.pi / LN)), (-1, "back with a minus", (math.pi / 2 / LN, 3 * math.pi / 2 / LN))):
        for t in ts:
            r, size = test(coefficients(nums, top, t, side), t, side, 13); ok &= r < 1e-9
            print("  %s, pitch %.6f: largest fault %.1e   %s" % (name, t, r, "A TONE" if r < 1e-9 else "NO"))
    print("THE RING ITSELF, three rows: a wave that needs all three rounds, the surface with remainders by 52")
    for k, third in ((1, 1), (2, 2), (4, 1)):
        t = math.pi * k / (3 * LN)
        good = [q for q in (1, 2) if test(coefficients(nums, top, t, 1, q), t, 1, 52)[0] < 1e-9]; ok &= len(good) == 1
        print("  pitch %.6f (%d thirds of the first): %s" % (t, k, "A TONE, with one of the two cube roots and not with the other" if len(good) == 1 else "NO"))
    print("THE CONTROL")
    for text, t, side in (("a pitch that does not fit", math.pi / LN + 0.1, 1), ("the plus's pitch on the side of the minus", math.pi / LN, -1), ("the minus's pitch on the side of the plus", math.pi / 2 / LN, 1)):
        r, size = test(coefficients(nums, top, t, side), t, side, 13); ok &= r > 1e-2
        print("  %s: largest fault %.2f   %s" % (text, r, "fails, as it must" if r > 1e-2 else "PASSES, SO THE TEST IS WORTH NOTHING"))
    print("ALL AS IT SHOULD BE" if ok else "SOMETHING IS WRONG"); sys.exit(0 if ok else 1)
