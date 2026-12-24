"""How the end of an odd run closes: which closings carry the common point's doublet with spin, with what net hand, and with which fields (SM seat, for M99). Exact arithmetic for every decision; the hand's sums to 1e-9. No value is compared with a measured one.
python3 closing.py
At the end: T (the turn along the run) and l (round the puncture), T l T^-1 = l^-1. X = e(t) U on the doublet, tr U = 2 cos 2 pi b; the flat frame's spin sign is -1 along l and +1 along T T (B2053)."""
import collections
import itertools
from fractions import Fraction as F
import numpy as np
BS = {F(0): "none", F(1, 8): "a quarter", F(1, 6): "a third", F(1, 4): "a half"}
odd = lambda x: x.denominator == 1 and x.numerator % 2 == 1
goes = lambda th, b, n: odd(4 * n * (th + b)) and odd(4 * n * (th - b))                            # exp(4 pi i n (th +- b)) = -1: the field goes over T^(2n) = 1
sF = lambda x: 0 if (2 * x).denominator == 1 else 1 if x % 1 < F(1, 2) else -1
S = lambda th, b: sF(th + b) + sF(th - b)
print("closings that shrink l: the whole turn along l is (-1)(-1) = 1; its n-th power is -1 for n in", [n for n in range(1, 200) if 1 ** n == -1])

# 1. the condition from matrices: at a special point T is a turn by pi / n about the axis with a reflection along it
s0, s3 = np.eye(2), np.diag([1.0, -1.0])
def That(th, b, n):                                                                                    # spinor (along the axis) x doublet (eigenvectors of U)
    tw = np.diag(np.exp(-1j * np.pi / (2 * n) * np.array([1, -1]))); U = np.diag(np.exp(2j * np.pi * float(b) * np.array([1, -1]))); return np.kron(s3 @ tw, np.exp(2j * np.pi * float(th)) * U)
bad = 0; grid = {n: [F(k, 24 * n) for k in range(24 * n)] for n in range(1, 13)}
for n, g in grid.items():
    for b in BS:
        for th in g: bad += np.allclose(np.linalg.matrix_power(That(th, b, n), 2 * n), np.eye(4), atol=1e-9) != goes(th, b, n)
print("1. T-hat^(2n) = 1 just where 4n(theta + b) and 4n(theta - b) are odd: exceptions", bad, "(n to 12, theta in steps of 1/24n)")
for b, nm in BS.items():
    small = next(((n, [str(th) for th in g if goes(th, b, n)]) for n, g in grid.items() if any(goes(th, b, n) for th in g)), None); ns = [n for n, g in grid.items() if any(goes(th, b, n) for th in g)]; q = [n for n in grid if goes(F(1, 4), b, n)]
    print("   turn %-9s: closes for n in %s; smallest %d, theta in %s; at the quarter for n in %s" % (nm, ns, small[0], small[1], q))

# 2. the net hand of the closed space: the sum over the two special points of (1/n) sum over odd powers k of tr T-hat^k / |det(1 - g^k)|, against S / 2 of the open run
worst, cases, count = 0.0, 0, collections.Counter()
for n, g in grid.items():
    for b in BS:
        for th in g:
            if not goes(th, b, n): continue
            tot = 0
            for k in range(1, 2 * n, 2):
                ph = np.pi * k / n; rot = np.array([[np.cos(ph), -np.sin(ph), 0], [np.sin(ph), np.cos(ph), 0], [0, 0, -1]]); tot += 2 / n * np.trace(np.linalg.matrix_power(That(th, b, n), k)) / abs(np.linalg.det(np.eye(3) - rot))
            val = tot / (-1j) if abs(tot.imag) > 1e-9 else tot; cases += 1; worst = max(worst, abs(val - S(th, b) / 2)); count[(BS[b], S(th, b) // 2)] += 1
print("2. net hand of the closed space less S/2 of the open run, %d cases: largest difference %.1e; how often each hand:" % (cases, worst), dict(count))

# 3. phases by hypercharge (no quarter), and the quarter with a field of the five
Y = {"Q": 1, "u": -4, "d": 2, "e": 6, "L": -3}
for b, nm in BS.items():
    ok = [(n, ph) for n in range(1, 41) for ph in {F(k, 4 * n * m) for m in (1, 2, 3) for k in range(4 * n * m)} if all(goes(y * ph, b, n) for y in Y.values())]; hd = collections.Counter("whole" if len({S(y * ph, b) for y in Y.values()}) == 1 and S(ph, b) else "empty" if not any(S(y * ph, b) for y in Y.values()) else "not balanced" for n, ph in ok)
    print("3. hypercharge alone, turn %-9s: closings of all fifteen states (n to 40): %d %s" % (nm, len(ok), dict(hd)))
TENS = list(itertools.combinations(range(5), 2))
for b, n in ((F(0), 1), (F(1, 8), 2), (F(1, 6), 3)):
    res = collections.Counter(); wholes = set()
    den = 4 * n
    for al in itertools.combinations_with_replacement(range(den), 5):
        if sum(al) % den: continue
        y = [F(al[i] + al[k], den) for i, k in TENS] + [F(-x, den) for x in al]
        if all(goes(F(1, 4) + v, b, n) for v in y + [F(0)]): h = [S(F(1, 4) + v, b) for v in y]; kind = "whole" if len(set(h)) == 1 and h[0] else "empty" if not any(h) else "not balanced"; res[kind] += 1; wholes |= {tuple(str(F(x, den)) for x in al)} if kind == "whole" else set()
    print("4. the quarter with a field T of SU(5), turn %-9s, n = %d: fields that close (classes) %s; the whole ones: %s" % (BS[b], n, dict(res), wholes))
a = [(n, str(F(k, 2 * n))) for n in range(1, 30, 2) for k in range(1, n) if F(k, 2 * n) < F(1, 24)][:1]; print("   without a turn, a hypercharge field that is not off and keeps the generation whole closes first at (n, phi) =", a)
# 5. the gauge multiplet's own fermion, theta = 0 or 1/2
print("5. theta = 0 and 1/2 go over for n in", {nm: ([n for n in range(1, 13) if goes(F(0), b, n)], [n for n in range(1, 13) if goes(F(1, 2), b, n)]) for b, nm in BS.items()}, "| hand there:", {nm: S(F(0), b) for b, nm in BS.items()})
