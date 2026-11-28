#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0012: an own recomputation, sharing nothing with the producer's code.
  C1 T_m(x, y, z) = (y, U_{m-1}(y) z - U_{m-2}(y) x, U_m(y) z - U_{m-1}(y) x) for m = 1..8 with sympy: I = x^2 + y^2 + z^2
     - 2xyz - 1 preserved symbolically, (1, 1, 1) fixed, the Jacobian's eigenvalues there, y = ln|mu| / ln lambda_m.
  C5/C6 B1788's closed form e(m2/m3) = 1/2 - (||2 q_L a|| + ||2 q_R a||)/2 (6Y charges up (1, -4), down (1, 2), leptons
     (-3, 6)) on the 41 distinct slopes of B1785's census, in exact rationals: the lines whose positive exponents are all
     equal, those whose positive exponents are odd multiples of their gcd, and whether one unit serves every line.
  A  the golden chain (periodic ring of N Fibonacci anyons, H = -sum_i P_i onto the trivial channel), resolved to momentum
     0 by orbit representatives; V = the number of identity labels; h = (1 - s)/2 from the fit
     ln|<phi|V|0>| = b + s ln N + c/N + d/N^2 over N = 12, 14, ..., 30, phi the first and second excited k = 0 levels.
    python3 relays/claims/banking/q0012_own.py                  the decisive run
    python3 relays/claims/banking/q0012_own.py --plant-charge   the failing control: the down charges (1, 2) replaced
                                                                by (1, 1), and C1 at T_m with U_m(y) z + U_{m-1}(y) x
Exit 0 when every value comes out as the card states; 1 otherwise."""
import sys
from fractions import Fraction
from functools import reduce
from math import gcd
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl
import sympy

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-charge"]):
    print("usage: no argument, or --plant-charge"); sys.exit(2)
PLANT = ARGS == ["--plant-charge"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

# C1
x, y, z = sympy.symbols("x y z")
U = lambda n, t: sympy.chebyshevu(n, t) if n >= 0 else (0 if n == -1 else -sympy.chebyshevu(-n - 2, t))
I = x ** 2 + y ** 2 + z ** 2 - 2 * x * y * z - 1
for m in range(1, 9):
    third = U(m, y) * z + U(m - 1, y) * x if PLANT else U(m, y) * z - U(m - 1, y) * x
    T = sympy.Matrix([y, U(m - 1, y) * z - U(m - 2, y) * x, third])
    keeps = sympy.expand(I.subs({x: T[0], y: T[1], z: T[2]}, simultaneous=True) - I) == 0
    fixes = list(T.subs({x: 1, y: 1, z: 1})) == [1, 1, 1]
    J = T.jacobian([x, y, z]).subs({x: 1, y: 1, z: 1})
    lam = (m + sympy.sqrt(m * m + 4)) / 2
    ys = sorted(int(round(float(sympy.log(abs(sympy.N(mu, 40))) / sympy.log(lam)))) for mu in J.eigenvals(multiple=True))
    exact = all(abs(float(sympy.log(abs(sympy.N(mu, 40))) / sympy.log(lam)) - round(float(
        sympy.log(abs(sympy.N(mu, 40))) / sympy.log(lam)))) < 1e-20 for mu in J.eigenvals(multiple=True))
    show("C1 m = %d: preserves I, fixes (1, 1, 1), y = ln|mu| / ln lambda_m at the cone point (integral to 1e-20)" % m,
         (keeps, fixes, ys, exact), keeps and fixes and ys == [-2, 0, 2] and exact)

# C5 / C6
SLOPES = ['0', '1/20', '1/15', '1/14', '1/13', '1/12', '1/11', '1/10', '1/9', '1/8', '2/15', '1/7', '3/20', '2/13', '1/6',
          '2/11', '1/5', '3/14', '2/9', '3/13', '1/4', '4/15', '3/11', '2/7', '3/10', '4/13', '1/3', '7/20', '5/14',
          '4/11', '3/8', '5/13', '2/5', '5/12', '3/7', '4/9', '9/20', '5/11', '6/13', '7/15', '1/2']
CH = {"up": (1, -4), "down": (1, 1) if PLANT else (1, 2), "lep": (-3, 6)}
def dist(q):
    f = q - (q.numerator // q.denominator)
    return min(f, 1 - f)
def e23(a, qL, qR):
    return Fraction(1, 2) - (dist(2 * qL * a) + dist(2 * qR * a)) / 2
def fgcd(fs):
    den = reduce(lambda u, v: u * v // gcd(u, v), [f.denominator for f in fs])
    return Fraction(reduce(gcd, [int(f * den) for f in fs]), den)
one_dir = odd = 0
allpos = []
for s in SLOPES:
    a = Fraction(s)
    es = [e23(a, *CH[k]) for k in ("up", "down", "lep")]
    pos = [e for e in es if e > 0]
    allpos += pos
    if pos and len(set(pos)) == 1:
        one_dir += 1
    if pos:
        g = fgcd(pos)
        if all((e / g).denominator == 1 and (e / g).numerator % 2 == 1 for e in pos):
            odd += 1
g = fgcd(allpos)
one_unit = all((e / g).denominator == 1 and (e / g).numerator % 2 == 1 for e in allpos)
show("C5/C6 B1788's m2/m3 exponents on B1785's 41 slopes: lines with all positive exponents equal (one direction); lines "
     "whose positive exponents are odd multiples of their gcd; all 41 under one unit", (one_dir, odd, one_unit),
     (one_dir, odd, one_unit) == (5, 14, False))

# A: the golden chain
PHI = (1 + 5 ** 0.5) / 2
def chain(N):
    # bit i = 1 when label i is the identity; no two cyclically adjacent identities
    lin = np.array([0, 1], dtype=np.int64)            # length-1 strings
    for n in range(1, N):
        last = (lin >> (n - 1)) & 1
        ext0 = lin
        ext1 = lin[last == 0] | (np.int64(1) << n)
        lin = np.concatenate([ext0, ext1])
    good = ~(((lin & 1) == 1) & (((lin >> (N - 1)) & 1) == 1))
    st = np.sort(lin[good])
    mask = (np.int64(1) << N) - 1
    rots = [st]
    r = st
    for _ in range(N - 1):
        r = ((r >> 1) | ((r & 1) << (N - 1))) & mask
        rots.append(r)
    R = np.vstack(rots)
    rep = R.min(axis=0)
    reps, inv = np.unique(rep, return_inverse=True)
    dsz = np.bincount(inv)                             # orbit size of each representative
    rix = {int(v): i for i, v in enumerate(reps)}
    stmap = dict(zip(st.tolist(), rep.tolist()))
    rows, cols, vals = [], [], []
    a, b = PHI ** -2, PHI ** -1.5
    cdd = PHI ** -1
    for i_r, s in enumerate(reps.tolist()):
        for i in range(N):
            l, c, r_ = (s >> ((i - 1) % N)) & 1, (s >> i) & 1, (s >> ((i + 1) % N)) & 1
            if l == 1 and r_ == 1:                     # both neighbours identity: centre is tau, P = 1
                out = [(s, 1.0)]
            elif l == 1 or r_ == 1:
                out = []
            else:
                flip = s ^ (1 << i)
                if c == 1:
                    out = [(s, a), (flip, b)]
                else:
                    out = [(s, cdd), (flip, b)]
            for t, amp in out:
                j = rix[stmap[t]]
                rows.append(j); cols.append(i_r); vals.append(-amp * np.sqrt(dsz[i_r] / dsz[j]))
    H = sp.csr_matrix((vals, (rows, cols)), shape=(len(reps), len(reps)))
    H = (H + H.T) / 2
    Vd = np.array([bin(s).count("1") for s in reps.tolist()], dtype=float)
    w, v = spl.eigsh(H, k=4, which="SA")
    o = np.argsort(w); w, v = w[o], v[:, o]
    return len(st), len(reps), w, [abs(v[:, k] @ (Vd * v[:, 0])) for k in (1, 2)]
Ns = list(range(12, 31, 2))
data = [chain(N) for N in Ns]
hs = []
for k in range(2):
    A = np.array([[1, np.log(N), 1 / N, 1 / N ** 2] for N in Ns])
    yv = np.array([np.log(d[3][k]) for d in data])
    s = np.linalg.lstsq(A, yv, rcond=None)[0][1]
    hs.append((1 - s) / 2)
show("A the golden chain at N = 12..30 (states at N = 30, k = 0 representatives): h from the first and second excited "
     "k = 0 levels' matrix elements of V", (data[-1][0], data[-1][1], round(float(hs[0]), 4), round(float(hs[1]), 4)),
     abs(hs[0] - 0.1) < 0.01)
print("not decisive: the second level's h against 3/5: %.3f (the card records 0.509)" % hs[1])
sys.exit(0 if ok else 1)
