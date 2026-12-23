# Waldspurger over K = Q(sqrt-3): |c(m)|^2 = C_part * N(m)^(1/2) * L(E_K twisted by alpha*m, 1), E = 24a, alpha in the 8 classes <-1, 2, sqrt-3>.
# Stage 1 (this run): all four family waves, squarefree m with N(m) <= NMAX, every alpha; prints the best alpha per part.
import os, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__))
for _b in ('B2035', 'B2038', 'B2041', 'B2045'):
    sys.path.insert(0, glob.glob(os.path.normpath(os.path.join(HERE, '..', '..', _b + '_*', 'verification')))[0])
sys.path.insert(0, HERE)
import json, math, subprocess, sys, os, itertools
pass
from sw_test import load
S = HERE + os.sep
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 160
WAVES = (('level4_digits_2pp_15.json', None), ('level4_digits_2p_18.json', None), ('level4_digits2_3_13.json', 0), ('level4_digits2_3_13.json', 1))
ALPHAS = {'1': (1, 0), '-1': (-1, 0), '2': (2, 0), '-2': (-2, 0), 's3': (1, 2), '-s3': (-1, -2), '2s3': (2, 4), '-2s3': (-2, -4)}   # a + b w, sqrt-3 = 1 + 2w
def mul(u, v): a, b = u; c, d = v; return (a*c - b*d, a*d + b*c - b*d)
def norm(u): a, b = u; return a*a - a*b + b*b
data = {}; need = set()
for f, w in WAVES:
    D = load(f, w)
    for j, Dj in D.items():
        rows = [(m, abs(c)**2, e) for m, (c, e) in Dj.items() if 0 < norm(m) <= NMAX]
        data[(f, w, j)] = rows
        for m, _, _ in rows: need.add(m)
need = sorted(need, key=lambda m: (norm(m), m))
# gp: squarefree test and the L-values of all twists alpha*m
gp = ['default(parisize, 8*10^8);', 'default(nbthreads, 3);', 'default(realprecision, 20);', 'K = nfinit(y^2+y+1);',
      'tw(b) = ellinit([0, -b, 0, -4*b^2, 4*b^3], K);',
      'sqf(b) = my(F = idealfactor(K, b)); if(#F~ == 0, 1, vecmax(F[,2]) <= 1);']
for m in need:
    gp.append('print("SQF %d %d ", sqf(%d + %d*y));' % (m[0], m[1], m[0], m[1]))
    for name, al in ALPHAS.items():
        b = mul(al, m); gp.append('print("L %d %d %s ", lfun(tw(%d + %d*y), 1));' % (m[0], m[1], name, b[0], b[1]))
gp.append('quit;')
open(S + 'wald_K.gp', 'w').write('\n'.join(gp))
print('frequencies', len(need), 'L-values', len(need) * len(ALPHAS)); sys.stdout.flush()
with open(S + 'wald_K_out.txt', 'w') as fo: subprocess.run(['nice', '-n', '10', 'gp', '-q', S + 'wald_K.gp'], stdin=subprocess.DEVNULL, stdout=fo, stderr=subprocess.DEVNULL)
out = open(S + 'wald_K_out.txt').read()
sqf, L = {}, {}
for line in out.split('\n'):
    p = line.split()
    if not p: continue
    if p[0] == 'SQF': sqf[(int(p[1]), int(p[2]))] = int(p[3])
    if p[0] == 'L': L[(int(p[1]), int(p[2]), p[3])] = float(p[4].replace(' E', 'e')) if 'E' in p[4] else float(p[4])
json.dump({'sqf': {str(k): v for k, v in sqf.items()}, 'L': {str(k): v for k, v in L.items()}}, open(S + 'wald_K.json', 'w'))
for key, rows in sorted(data.items(), key=lambda kv: (kv[0][0], str(kv[0][1]), kv[0][2])):
    rows = [(m, c2, e) for m, c2, e in rows if sqf.get(m) == 1]
    if len(rows) < 3: continue
    best = []
    for name in ALPHAS:
        pred = [(m, c2, math.sqrt(norm(m)) * L[(m[0], m[1], name)]) for m, c2, e in rows]
        zero_ok = all((c2 < 1e-6 * max(r[1] for r in pred)) == (p < 1e-9) for m, c2, p in pred)
        ratios = [c2 / p for m, c2, p in pred if p > 1e-9]
        if not ratios: continue
        mean = sum(ratios) / len(ratios); spread = max(abs(r / mean - 1) for r in ratios)
        best.append((not zero_ok, spread, name, len(ratios), len(pred) - len(ratios)))
    best.sort()
    b = best[0]
    print('%-28s part %2d: %2d squarefree m | best alpha %-5s zeros %s, nonzero %d, ratio spread %.1e | next: %s %.1e (zeros %s)' % (
        key[0] + ('' if key[1] is None else ' w%d' % key[1]), key[2], len(rows), b[2], 'match' if not b[0] else 'FAIL', b[3], b[1],
        best[1][2], best[1][1], 'match' if not best[1][0] else 'fail'))
