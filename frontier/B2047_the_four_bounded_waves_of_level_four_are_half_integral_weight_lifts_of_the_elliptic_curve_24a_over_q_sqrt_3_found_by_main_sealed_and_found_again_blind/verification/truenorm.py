# agy-002's M103 claim: with the bundle's true (unitary) norm, |V c(kappa)|^2 at each frequency is an integer multiple of the smallest.
import os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _b in ('B2035', 'B2038', 'B2041', 'B2045'):
    sys.path.insert(0, glob.glob(os.path.normpath(os.path.join(HERE, '..', '..', _b + '_*', 'verification')))[0])
sys.path.insert(0, HERE)
import sys, glob, json, numpy as np
from fractions import Fraction as F
from collections import defaultdict
pass
import fluxlib as FX
from fluxmat2 import bundle
from sw_test import load
D = FX.D
for f, i, fn in (("2''", 15, 'level4_digits_2pp_15.json'), ("2'", 18, 'level4_digits_2p_18.json')):
    Rr, cut = bundle(f, i); Rr = {k: np.asarray(v, complex) for k, v in Rr.items()}; Lm = D.value(D.LONG, {**Rr, 'A': np.linalg.inv(Rr['a']), 'B': np.linalg.inv(Rr['b'])})
    _, V = np.linalg.eig(Rr['a'] + .314159*Lm); G = V.conj().T @ V
    print('%s x %d: ||V^H V - I|| = %.4f' % (f, i, np.linalg.norm(G - np.eye(len(G)))))
    Dd = load(fn)                       # part -> {m: (c, err)}
    byk = defaultdict(dict)
    for j, Dj in Dd.items():
        for m, (c, e) in Dj.items(): byk[m][j] = c
    rows = []
    for m, cs in byk.items():
        js = sorted(cs); cv = np.array([cs[j] for j in js]); true = float(np.real(cv.conj() @ G[np.ix_(js, js)] @ cv)); naive = float(np.sum(np.abs(cv)**2))
        a, b = m; nrm = a*a - a*b + b*b; rows.append((nrm, m, true, naive))
    rows.sort(); base_t = next(r[2] for r in rows if r[0] == 1); base_n = next(r[3] for r in rows if r[0] == 1)
    agg = defaultdict(list)
    for nrm, m, t, n in rows:
        if nrm <= 140: agg[nrm].append((t/base_t, n/base_n))
    line = []
    for nrm in sorted(agg):
        ts = [x[0] for x in agg[nrm]]; ns = [x[1] for x in agg[nrm]]
        line.append('%d: true %s | naive %s' % (nrm, '/'.join('%.3f' % x for x in sorted(set(round(v, 3) for v in ts))), '/'.join('%.2f' % x for x in sorted(set(round(v, 2) for v in ns)))))
    print('  4*norm: true-norm ratios | naive ratios'); [print('   ', l) for l in line[:24]]
