# Shimura-Waldspurger discriminator on the level-4 waves (main, 2026-12-23; exploratory, data-free).
# GL(2)-type eigenform: c(m pi^2)/c(m) is the same for every m prime to pi.
# Metaplectic (half-integral) type: it takes two values, by the quadratic symbol (m/pi).
import os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _b in ('B2035', 'B2038', 'B2041', 'B2045'):
    sys.path.insert(0, glob.glob(os.path.normpath(os.path.join(HERE, '..', '..', _b + '_*', 'verification')))[0])
sys.path.insert(0, HERE)
import json, sys, cmath, math
from fractions import Fraction as F
A = os.path.join(HERE, 'data') + os.sep
def load(f, wave=None):
    d = json.load(open(A + f)); rows = d['rows'] if wave is None else d['waves'][wave]
    D = {}
    for r in rows:
        x, y = F(r['x']), F(r['y']); a, b = 2*x + 2*y, 4*y        # m = 2 kappa = a + b w, w = (-1+sqrt-3)/2
        assert a.denominator == 1 and b.denominator == 1
        D.setdefault(r['part'], {})[(int(a), int(b))] = (complex(*r['c']), r['differs'])
    return D
def mul(u, v):  # (a + b w)(c + d w), w^2 = -1 - w
    a, b = u; c, d = v; return (a*c - b*d, a*d + b*c - b*d)
def norm(u): a, b = u; return a*a - a*b + b*b
def primes(P):
    out = []
    for p in P:
        for a in range(-12, 13):
            for b in range(-12, 13):
                if norm((a, b)) == p: out.append((a, b))
    # one per associate class and per conjugate: normalise pi = 1 mod 2 (a odd, b even), sign +
    reps = {}
    for (a, b) in out:
        if a % 2 == 1 and b % 2 == 0:
            key = None
            sq = mul((a, b), (a, b)); reps.setdefault((p_of := norm((a, b)), sq), (a, b))
    return reps
def mod_pi(m, pi, p):
    # residue of m in O/pi = F_p: w = r with r^2 + r + 1 = 0 mod p and pi(r) = 0
    for r in range(p):
        if (r*r + r + 1) % p == 0 and (pi[0] + pi[1]*r) % p == 0:
            return (m[0] + m[1]*r) % p
    raise ValueError
def leg(x, p): x %= p; return 0 if x == 0 else (1 if pow(x, (p-1)//2, p) == 1 else -1)
def run(name, D, P=(7, 13, 19, 31, 37, 43), floor=0.02):
    print('==', name)
    reps = primes(P)
    for (p, sq), pi in sorted(reps.items()):
        by = {1: [], -1: []}
        for j, Dj in D.items():
            for m, (c, e) in Dj.items():
                if abs(c) < floor or mod_pi(m, pi, p) == 0: continue
                t = mul(m, sq)
                if t in Dj and abs(Dj[t][0]) > 1e-9:
                    by[leg(mod_pi(m, pi, p), p)].append((Dj[t][0] / c, j, m, abs(c), Dj[t][1]))
        line = 'p %2d pi %-8s' % (p, pi)
        for s in (1, -1):
            v = by[s]
            if not v: line += ' | (m/pi)=%+d: none' % s; continue
            vals = [z for z, *_ in v]; mean = sum(vals) / len(vals)
            spread = max(abs(z - mean) for z in vals)
            line += ' | (m/pi)=%+d: n %2d mean %8.3f%+8.3fi spread %.3f' % (s, len(v), mean.real, mean.imag, spread)
        print(line)
    return
if __name__ == '__main__':
    for f, w in (('level4_digits_2_9.json', None), ('level4_digits_2pp_15.json', None), ('level4_digits_2p_18.json', None),
                 ('level4_digits2_3_13.json', 0), ('level4_digits2_3_13.json', 1)):
        run('%s%s' % (f, '' if w is None else ' wave %d' % w), load(f, w))
