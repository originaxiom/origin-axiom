# The two-value law, exactly: r(m, pi) = c(m pi^2)/c(m) = u_pi * (A_pi + B_pi * (m/pi)_2), u_pi a phase of pi.
# pi normalised to pi = 1 mod 2 sqrt-3 (one associate). Exploratory (main, 2026-12-23), data-free.
import os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _b in ('B2035', 'B2038', 'B2041', 'B2045'):
    sys.path.insert(0, glob.glob(os.path.normpath(os.path.join(HERE, '..', '..', _b + '_*', 'verification')))[0])
sys.path.insert(0, HERE)
import json, cmath, math, itertools
from fractions import Fraction as F
pass
from sw_test import load, mul, norm
def residue_ring(pi):
    # O/pi as integers mod p for split p (pi = a + b w with p = N(pi) prime), else None
    p = norm(pi)
    for r in range(p):
        if (r*r + r + 1) % p == 0 and (pi[0] + pi[1]*r) % p == 0: return p, r
    return None
def sym(m, pi):
    p = norm(pi)
    R = residue_ring(pi) if all(p % q for q in range(2, int(p**.5)+1)) else None
    if R:
        p, r = R; x = (m[0] + m[1]*r) % p
        return 0 if x == 0 else (1 if pow(x, (p-1)//2, p) == 1 else -1)
    # inert rational prime q, pi = +-q, O/q = F_q[w]/(w^2+w+1): Euler criterion in F_{q^2}
    q = int(round(p ** .5)); 
    def m2(u, v): a, b = u; c, d = v; return ((a*c - b*d) % q, (a*d + b*c - b*d) % q)
    x = (m[0] % q, m[1] % q)
    if x == (0, 0): return 0
    e, acc, base = (q*q - 1)//2, (1, 0), x
    while e:
        if e & 1: acc = m2(acc, base)
        base = m2(base, base); e >>= 1
    return 1 if acc == (1, 0) else -1
def cnum(u): a, b = u; return complex(a - b/2, b*math.sqrt(3)/2)
def normalised(p_list):
    out = []
    for a, b in itertools.product(range(-15, 16), repeat=2):
        n = norm((a, b))
        if n in p_list:
            # pi = 1 mod 2: a odd, b even; pi = 1 mod sqrt-3: a + b*w with w = 1 mod sqrt-3 -> a + b = 1 mod 3
            if a % 2 == 1 and b % 2 == 0 and (a + b) % 3 == 1: out.append((a, b))
    return sorted(out, key=lambda u: (norm(u), u))
def run(name, D, P=(7, 13, 19, 25, 31, 37, 43), floor=0.02):
    print('==', name)
    res = {}
    for pi in normalised(P):
        p = norm(pi); sq = mul(pi, pi); z = cnum(pi); u = (z.conjugate() / abs(z))
        cls = {1: [], -1: []}
        for j, Dj in D.items():
            for m, (c, e) in Dj.items():
                s = sym(m, pi)
                if abs(c) < floor or s == 0: continue
                t = mul(m, sq)
                if t in Dj: cls[s].append(Dj[t][0] / c / u)
        if not (cls[1] or cls[-1]): continue
        line = 'N(pi) %3d pi %-9s' % (p, pi); vals = {}
        for s in (1, -1):
            v = cls[s]
            if v:
                mean = sum(v)/len(v); vals[s] = mean
                line += ' | (m/pi)=%+d: n %2d  r/u = %+8.4f %+.0ei  (spread %.0e)' % (s, len(v), mean.real, mean.imag, max(abs(x - mean) for x in v))
        if 1 in vals and -1 in vals:
            A, B = (vals[1] + vals[-1]) / 2, (vals[1] - vals[-1]) / 2
            line += '  => A %+.4f B %+.4f' % (A.real, B.real); res[pi] = (A.real, B.real)
        print(line)
    return res
if __name__ == '__main__':
    for f, w in (('level4_digits_2_9.json', None), ('level4_digits_2pp_2.json', None), ('level4_digits_2pp_15.json', None),
                 ('level4_digits_2p_18.json', None), ('level4_digits2_3_13.json', 0), ('level4_digits2_3_13.json', 1)):
        run('%s%s' % (f, '' if w is None else ' wave %d' % w), load(f, w))
