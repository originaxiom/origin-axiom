# Waldspurger over K with the bundle's TRUE norm at each frequency m (Gram-weighted over parts): truenorm(m) = C N(m)^(1/2) L(E_K x alpha m, 1)
import os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _b in ('B2035', 'B2038', 'B2041', 'B2045'):
    sys.path.insert(0, glob.glob(os.path.normpath(os.path.join(HERE, '..', '..', _b + '_*', 'verification')))[0])
sys.path.insert(0, HERE)
import sys, json, math, numpy as np
from collections import defaultdict
pass
import fluxlib as FX
from fluxmat2 import bundle
from sw_test import load
D = FX.D; S = HERE + os.sep
J = json.load(open(S + 'wald_K.json')); L = {eval(k): v for k, v in J['L'].items()}; SQF = {eval(k): v for k, v in J['sqf'].items()}
ALPHAS = ['1', '-1', '2', '-2', 's3', '-s3', '2s3', '-2s3']
def nrm(m): a, b = m; return a*a - a*b + b*b
for f, i, fn, w in (("2''", 15, 'level4_digits_2pp_15.json', None), ("2'", 18, 'level4_digits_2p_18.json', None), ("3", 13, 'level4_digits2_3_13.json', 0), ("3", 13, 'level4_digits2_3_13.json', 1)):
    Rr, cut = bundle(f, i); Rr = {k: np.asarray(v, complex) for k, v in Rr.items()}; Lm = D.value(D.LONG, {**Rr, 'A': np.linalg.inv(Rr['a']), 'B': np.linalg.inv(Rr['b'])})
    _, V = np.linalg.eig(Rr['a'] + .314159*Lm); G = V.conj().T @ V
    Dd = load(fn, w); byk = defaultdict(dict)
    for j, Dj in Dd.items():
        for m, (c, e) in Dj.items(): byk[m][j] = c
    tn = {}
    for m, cs in byk.items():
        js = sorted(cs); cv = np.array([cs[j] for j in js]); tn[m] = float(np.real(cv.conj() @ G[np.ix_(js, js)] @ cv))
    top = max(tn.values()); ms = [m for m in tn if SQF.get(m) == 1 and 0 < nrm(m) <= 100]
    res = []
    for al in ALPHAS:
        pairs = [(m, tn[m] / top, math.sqrt(nrm(m)) * L[(m[0], m[1], al)]) for m in ms]
        zero_ok = sum((a < 1e-7) != (p < 1e-9) for m, a, p in pairs)
        rat = [a / p for m, a, p in pairs if p > 1e-9 and a > 1e-7]
        if not rat: continue
        mu = sum(rat) / len(rat); sp = max(abs(r / mu - 1) for r in rat)
        res.append((zero_ok, sp, al, len(rat), len(pairs)))
    res.sort()
    print('%s x %d%s: %d squarefree frequencies (N <= 100) | best alpha %-5s zero mismatches %d, ratio spread %.1e over %d nonzero | next %s (%d mismatches, %.1e)' % (
        f, i, '' if w is None else ' wave %d' % w, len(ms), res[0][2], res[0][0], res[0][1], res[0][3], res[1][2], res[1][0], res[1][1]))

# the triplet: ratios truenorm / (N^1/2 L_alpha) grouped by the local class of m (m mod 4O and m mod 3O), for alpha = +-sqrt-3
if __name__ == '__main__':
    for w, al in ((0, '-s3'), (1, 's3')):
        f, i, fn = "3", 13, 'level4_digits2_3_13.json'
        Rr, cut = bundle(f, i); Rr = {k: np.asarray(v, complex) for k, v in Rr.items()}; Lm = D.value(D.LONG, {**Rr, 'A': np.linalg.inv(Rr['a']), 'B': np.linalg.inv(Rr['b'])})
        _, V = np.linalg.eig(Rr['a'] + .314159*Lm); G = V.conj().T @ V
        Dd = load(fn, w); byk = defaultdict(dict)
        for j, Dj in Dd.items():
            for m, (c, e) in Dj.items(): byk[m][j] = c
        tn = {m: float(np.real(np.array([cs[j] for j in sorted(cs)]).conj() @ G[np.ix_(sorted(cs), sorted(cs))] @ np.array([cs[j] for j in sorted(cs)]))) for m, cs in byk.items()}
        rows = []
        for m in tn:
            if SQF.get(m) != 1 or not (0 < nrm(m) <= 100): continue
            p = math.sqrt(nrm(m)) * L[(m[0], m[1], al)]
            if p > 1e-9: rows.append(((m[0] % 4, m[1] % 4), ((m[0] - m[1]) % 3), m, tn[m] / p))     # m mod 4O; m mod sqrt-3 via w = 1
        base = min(r[3] for r in rows); groups = defaultdict(list)
        for c4, c3, m, r in rows: groups[(c4, c3)].append(r / base)
        print('triplet wave %d, alpha %s: ratio / smallest, by (m mod 4O, m mod sqrt-3):' % (w, al))
        for k in sorted(groups): print('   ', k, ' '.join('%.4f' % x for x in sorted(groups[k])))
