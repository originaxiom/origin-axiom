#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0179, the parts its definitions and main's frame fix. Standard library and mpmath; main's
extended-precision frame (B1940's frame_mp and its sources, written in beside this script as sm2_frame_kernel.py).

    python3 relays/claims/banking/code/sm2_Q0179_parts.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0179_parts.py --control  # the exponents fitted at y = 2, 3, 4: they must miss, exit 1

  * High in the cusp (main's frame, the canonical end): the exponents k with r ~ exp(-2 pi k y) fitted on Im tau = 60, 80, 100
    at Re tau = 1/10, up-S (1/10, 1/2) and down-S (1/5, 11/20) within 1e-3 (B1945's); the overlap moduli at Im tau = 100,
    (5/12, 5/12, 7/12) for W- and (7/12, 7/12, 5/12) for W+, within 1e-9.
  * At tau = i, e^(i pi/3) and (1 + i sqrt 5)/2, in main's frame: every m_1/m_3 of both sectors and both worlds above 3/100.
    The card's frame is its own variant (2 pi tilde-L_2 in the weight, its own Lame solver); this is main's, reported as such.
  * PSL(2, F_3) has order 12 and 4 subgroups of order 3, all conjugate (the card's 4 T-axes): exact.
Not recomputed: the card's eight countermodels in its own frame, the discriminant -15 coset Gram matrices (their
construction is not fully stated), the Z[omega] walk moments, the Hermitian-unitary determinant ratio 4.40.
Not defined on the card: a joint, 'joints removed', and why three listed options make a price.
"""
import sys, itertools
import mpmath as mp
import sm2_frame_kernel as K          # main's frame, written in beside this script

CONTROL = "--control" in sys.argv
ok = {}
W = {"W-": ["up|L_2|St", "down|L_2|S", "ckm|L_2|St|S"], "W+": ["up|L_2|S", "down|L_2|St", "ckm|L_2|S|St"]}
ys = [2, 3, 4] if CONTROL else [60, 80, 100]
Fy = {y: K.fbar(mp.mpf(1) / 10, y) for y in ys}
def slope(key, i):
    xs = [mp.mpf(y) for y in ys]; vs = [-mp.log(Fy[y][key][i]) / (2 * mp.pi) for y in ys]
    xm = sum(xs) / len(xs); vm = sum(vs) / len(vs)
    return sum((a - xm) * (b - vm) for a, b in zip(xs, vs)) / sum((a - xm) ** 2 for a in xs)
ex = {"up-S": (slope("up|L_2|S", 0), slope("up|L_2|S", 1)), "down-S": (slope("down|L_2|S", 0), slope("down|L_2|S", 1))}
want = {"up-S": (mp.mpf(1) / 10, mp.mpf(1) / 2), "down-S": (mp.mpf(1) / 5, mp.mpf(11) / 20)}
ok["exponents"] = all(abs(ex[s][i] - want[s][i]) < mp.mpf(10) ** -3 for s in ex for i in range(2))
top = Fy[ys[-1]]
lim = {"W-": [mp.mpf(5) / 12, mp.mpf(5) / 12, mp.mpf(7) / 12], "W+": [mp.mpf(7) / 12, mp.mpf(7) / 12, mp.mpf(5) / 12]}
ok["limits"] = all(abs(top[W[w][2]][i] - lim[w][i]) < mp.mpf(10) ** -9 for w in W for i in range(3))
pts = {"i": (0, 1), "rho": (mp.mpf(1) / 2, mp.sqrt(3) / 2), "Fricke apex": (mp.mpf(1) / 2, mp.sqrt(5) / 2)}
low = {}
for name, (x, y) in pts.items():
    f = K.fbar(x, y)
    low[name] = min(f[k][1] for k in ("up|L_2|St", "up|L_2|S", "down|L_2|S", "down|L_2|St"))
ok["no hierarchy"] = all(v > mp.mpf(3) / 100 for v in low.values())
# PSL(2, F_3): matrices mod 3 of det 1 modulo +-I; subgroups of order 3
els = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(3), repeat=4) if (a * d - b * c) % 3 == 1]
def key(m): return min(m, tuple(tuple((-x) % 3 for x in r) for r in m))
P = sorted({key(m) for m in els})
def mul(x, y): return key(tuple(tuple(sum(x[i][k] * y[k][j] for k in range(2)) % 3 for j in range(2)) for i in range(2)))
e = key(((1, 0), (0, 1)))
o3 = [g for g in P if g != e and mul(mul(g, g), g) == e]
subs = {frozenset({e, g, mul(g, g)}) for g in o3}
inv = lambda g: next(h for h in P if mul(g, h) == e)
conj = all(any(frozenset(mul(mul(h, x), inv(h)) for x in subs_a) == subs_b for h in P) for subs_a in subs for subs_b in subs)
ok["PSL(2,3)"] = len(P) == 12 and len(subs) == 4 and conj
print("exponents on Im tau = %s: up-S (%s, %s), down-S (%s, %s); limits at Im tau = %d within 1e-9: %s; lowest m1/m3 at i, rho, the Fricke apex:"
      " %s; PSL(2, F_3) order %d, %d subgroups of order 3, all conjugate %s" % (ys, mp.nstr(ex["up-S"][0], 6), mp.nstr(ex["up-S"][1], 6),
      mp.nstr(ex["down-S"][0], 6), mp.nstr(ex["down-S"][1], 6), ys[-1], ok["limits"], {k: mp.nstr(v, 4) for k, v in low.items()}, len(P), len(subs), conj))
print("DECISIVE: high in the cusp main's frame gives B1945's exponents up-S (1/10, 1/2), down-S (1/5, 11/20) within 1e-3: %s; and the overlap"
      " limits (5/12, 5/12, 7/12) for W-, (7/12, 7/12, 5/12) for W+ within 1e-9 at Im tau = 100: %s" % (ok["exponents"], ok["limits"]))
print("DECISIVE: in main's frame every m_1/m_3 exceeds 3/100 at i, e^(i pi/3) and (1 + i sqrt 5)/2: %s; PSL(2, F_3) has order 12 and four"
      " conjugate subgroups of order 3: %s" % (ok["no hierarchy"], ok["PSL(2,3)"]))
print("NOT RECOMPUTED: the eight countermodels in the card's own frame, the discriminant -15 Gram pair, the walk moments, the 4.40 ratio")
print("NOT DEFINED ON THE CARD: a joint, 'joints removed', and what makes three listed options a price")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: the cusp limits, exponents, hierarchy check and PSL(2, F_3) reproduce; the theorem rests on undefined joints and"
                      " the card's own frame" if good else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
