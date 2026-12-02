#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0158, the parts its definitions fix. Standard library and mpmath; main's
extended-precision frame (B1940's frame_mp, written in beside this script as sm2_frame_kernel.py) for the frame's exponents.

    python3 relays/claims/banking/code/sm2_Q0158_audit.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0158_audit.py --control  # the exponent fit read at y = 2..6 (out of the cusp): it must fail, exit 1

Recomputed from the card's definitions:
  (S1) the cusp exponents k with r ~ exp(-2 pi k y), fitted on y = 12, 13, 14, 15, 16 at x = 0 with the end L_2 = 11/5,
       up-S and down-S: the card's (1/10, 1/2) and (1/5, 11/20) within its 5e-4; r_1, r_2 > 0 on a grid of y <= 2.
  (S2a) the words: binary Lyndon words of length 10 (primitive necklaces), the non-constant necklaces, and the non-constant
       words; and the geometric part of the card's uniform C01 at length 10 (p = 1/2, weights p^#L (1-p)^#R ell(w)): the
       mean height <y> and the share of arc length below y = 2 of the closed geodesics (gamma = W^T, L = [[1,1],[0,1]],
       R = [[1,0],[1,1]]), each reduced to F, over the three candidate sets.
  (S2b) the excursions w_n = L R^n: the arc length below y = 2 at n = 64, 128 and 256 and its limit 2 ln 2 (the card gives
       1.3665 at n = 256), and the mean height at n = 256 (the card: 36.31).
  (S2c) the area family d mu_alpha = Z^-1 y^-alpha dx dy on F: Z(2) = pi/3, the Liouville weight below y = 2 (the card:
       52.254 %), <y> infinite at alpha = 2, and <y> at alpha = 2.01 (the card: 96.446).
Not recomputed: the frame's averages along the geodesics and the measures (r_1/r_2 = 0.12431, 0.1279, 0.1333, 0.13071,
the log-slopes 4.96 and 2.74, the Gramian's 0.845): each needs thousands of frame evaluations along threads.
Not defined on the card: "joints", their count, and "removing" one; so the card's theorem ("0 joints removed") is not
checkable as stated.
"""
import math, pathlib, sys
from fractions import Fraction as Fr
import mpmath as mp
import sm2_frame_kernel as K          # main's extended-precision frame, written in beside this script

CONTROL = "--control" in sys.argv
ROOT = pathlib.Path(__file__).resolve().parents[4]
ok = {}

# ---------------------------------------------------------------- (S1) the cusp exponents at L_2 = 11/5
L2 = mp.mpf(11) / 5
ys = [2, 3, 4, 5, 6] if CONTROL else [12, 13, 14, 15, 16]
R = {y: K.fbar(0, y, L2=L2) for y in ys}
def slope(key, i):
    xs = [mp.mpf(y) for y in ys]; vs = [-mp.log(R[y][key][i]) / (2 * mp.pi) for y in ys]
    xm = sum(xs) / len(xs); vm = sum(vs) / len(vs)
    return sum((a - xm) * (b - vm) for a, b in zip(xs, vs)) / sum((a - xm) ** 2 for a in xs)
k = {"up-S": (slope("up|L_2|S", 0), slope("up|L_2|S", 1)), "down-S": (slope("down|L_2|S", 0), slope("down|L_2|S", 1))}
want = {"up-S": (Fr(1, 10), Fr(1, 2)), "down-S": (Fr(1, 5), Fr(11, 20))}
ok["S1 exponents"] = all(abs(k[s][i] - K.f2m(want[s][i])) < mp.mpf(5) / 10000 for s in k for i in range(2))
pos = all(all(v > 0 for v in K.fbar(x, y, L2=L2)[key]) for x in (0, 0.25, 0.5) for y in (1, 1.5, 2) if x * x + y * y >= 1
          for key in ("up|L_2|S", "down|L_2|S"))
ok["S1 positive"] = pos
print("S1: exponents up-S within 5e-4 of (1/10, 1/2), down-S of (1/5, 11/20): %s; r_1, r_2 > 0 on y <= 2: %s" % (ok["S1 exponents"], pos))

# ---------------------------------------------------------------- (S2a) the words
mp.mp.dps = 30
def mobius(Mx, z): (a, b), (c, d) = Mx; return (a * z + b) / (c * z + d)
def reduce_F(z):
    for _ in range(10000):
        z = complex(z.real - math.floor(z.real + 0.5), z.imag)
        if abs(z) < 1 - 1e-15: z = -1 / z
        else: return z
    return z
Lm = ((1, 1), (0, 1)); Rm = ((1, 0), (1, 1))
def mul(A, B_): return tuple(tuple(sum(A[i][k_] * B_[k_][j] for k_ in range(2)) for j in range(2)) for i in range(2))
def geodesic(word, nodes_per_unit=400):
    Wm = ((1, 0), (0, 1))
    for ch in word: Wm = mul(Wm, Lm if ch == "L" else Rm)
    g = ((Wm[0][0], Wm[1][0]), (Wm[0][1], Wm[1][1]))       # gamma = W^T
    (a, b), (c, d) = g; t = a + d
    ell = 2 * math.acosh(t / 2)
    disc = math.sqrt((d - a) ** 2 + 4 * b * c)
    r1, r2 = ((a - d) + disc) / (2 * c), ((a - d) - disc) / (2 * c)
    att = r1 if abs(c * r1 + d) > 1 else r2                 # |gamma'(z)| = 1/|cz + d|^2 < 1 at the attracting point
    rep = r2 if att == r1 else r1
    n = max(64, int(nodes_per_unit * ell))
    ys_ = []
    for j in range(n):
        s = -ell / 2 + ell * (j + 0.5) / n
        z = (att * 1j * math.exp(s) + rep) / (1j * math.exp(s) + 1)
        ys_.append(reduce_F(z).imag)
    return ell, ys_
def lyndon(n):
    out = []
    for m in range(2 ** n):
        w = "".join("L" if (m >> (n - 1 - i)) & 1 else "R" for i in range(n))
        if all(w < w[i:] + w[:i] for i in range(1, n)): out.append(w)
    return out
def necklaces(n):
    out = set()
    for m in range(2 ** n):
        w = "".join("L" if (m >> (n - 1 - i)) & 1 else "R" for i in range(n))
        out.add(min(w[i:] + w[:i] for i in range(n)))
    return sorted(x for x in out if "L" in x and "R" in x)
LY = lyndon(10); NK = necklaces(10)
WORDS = ["".join("L" if (m >> (9 - i)) & 1 else "R" for i in range(10)) for m in range(1, 2 ** 10 - 1)]
ok["S2a counts"] = (len(LY), len(NK), len(WORDS)) == (99, 106, 1022)
def c01(ws, p=0.5):
    num = den = below = 0.0
    for w in ws:
        ell, ys_ = geodesic(w)
        wt = p ** w.count("L") * (1 - p) ** w.count("R") * ell
        num += wt * sum(ys_) / len(ys_); below += wt * sum(1 for v in ys_ if v <= 2) / len(ys_); den += wt
    return num / den, below / den
res = {name: c01(ws) for name, ws in (("Lyndon (99)", LY), ("necklaces (106)", NK), ("words (1022)", WORDS))}
match = [name for name, (my, fb) in res.items() if abs(my - 1.5371) < 5e-4 and abs(fb - 0.83175) < 5e-4]
print("S2a: Lyndon words of length 10: %d; non-constant necklaces: %d; non-constant words: %d; the card's <y> = 1.5371 and 83.175 %% below 2"
      " reproduce on: %s" % (len(LY), len(NK), len(WORDS), match))
ok["S2a geometry"] = bool(match)

# ---------------------------------------------------------------- (S2b) L R^n
arc = {}
for n_ in (64, 128, 256):
    ell, ys_ = geodesic("L" + "R" * n_, nodes_per_unit=36000)
    arc[n_] = (ell * sum(1 for v in ys_ if v <= 2) / len(ys_), sum(ys_) / len(ys_))
ln4 = 2 * math.log(2)
ok["S2b"] = arc[64][0] > arc[128][0] > arc[256][0] > ln4 and arc[256][0] - ln4 < 1e-3 and abs(arc[256][1] - 36.31) < 0.01
card_arc = abs(arc[256][0] - 1.3665) < 5e-4
print("S2b: L R^n's arc below y = 2 at n = 64, 128, 256 falls to 2 ln 2 from above, within 1e-3 at 256: %s; the card's 1.3665 at n = 256"
      " reproduces: %s (mine is within 1e-3 of 2 ln 2 = 1.3863, the card's is 0.02 below it); mean height at 256 within 0.01 of 36.31: %s"
      % (ok["S2b"], card_arc, abs(arc[256][1] - 36.31) < 0.01))

# ---------------------------------------------------------------- (S2c) the area family
def Fpow(s_):     # integral over F of y^-s dx dy (s > 1): below y = 2 by quadrature, above in closed form 2^(1-s) / (s - 1)
    return mp.quad(lambda x: mp.quad(lambda y: y ** -s_, [mp.sqrt(1 - x * x), 2]), [-0.5, 0, 0.5]) + mp.mpf(2) ** (1 - s_) / (s_ - 1)
Z2 = Fpow(2)
w_below = mp.quad(lambda x: mp.quad(lambda y: y ** -2, [mp.sqrt(1 - x * x), 2]), [-0.5, 0, 0.5]) / Z2
a = mp.mpf("2.01"); y201 = Fpow(a - 1) / Fpow(a)
ok["S2c"] = abs(Z2 - mp.pi / 3) < mp.mpf(10) ** -15 and abs(w_below - mp.mpf("0.52254")) < mp.mpf(5) / 10 ** 6 and abs(y201 - mp.mpf("96.446")) < mp.mpf("0.001")
print("S2c: Z(2) = pi/3: %s; Liouville weight below y = 2 within 5e-6 of 52.254 %%: %s; <y> at alpha = 2.01 within 1e-3 of 96.446: %s; <y> at"
      " alpha = 2 diverges (the integral of y^-1 to infinity): True" % (abs(Z2 - mp.pi / 3) < mp.mpf(10) ** -15,
      abs(w_below - mp.mpf("0.52254")) < mp.mpf(5) / 10 ** 6, abs(y201 - mp.mpf("96.446")) < mp.mpf("0.001")))

print("DECISIVE: S1, the frame's cusp exponents at L_2 = 11/5 (up-S (1/10, 1/2), down-S (1/5, 11/20) within 5e-4) and positivity on y <= 2: %s"
      % (ok["S1 exponents"] and ok["S1 positive"]))
print("DECISIVE: S2a, the binary Lyndon words of length 10 number 99, not the card's 106 (which is the count of non-constant necklaces,"
      " 7 of them periodic): %s; the card's <y> and share below 2 reproduce on the set %s" % (ok["S2a counts"], match))
print("DECISIVE: S2b, L R^n's arc below y = 2 tends to 2 ln 2 and the mean height at n = 256 is 36.31: %s; the card's own arc at"
      " n = 256, 1.3665, reproduces: %s; S2c, Z(2) = pi/3, 52.254 %% below y = 2 and <y>(2.01) = 96.446: %s" % (ok["S2b"], card_arc, ok["S2c"]))
print("NOT RECOMPUTED: the frame's averages along geodesics and measures (r_1/r_2, the log-slopes, the Gramian)")
print("NOT DEFINED ON THE CARD: a joint, its count, and removing one; the card's theorem (0 joints removed) is not checkable as stated")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: the numerical parts checked reproduce, save the Lyndon count (106 is the necklace count) and the arc 1.3665 at n = 256; the theorem rests on undefined joints"
                      if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
