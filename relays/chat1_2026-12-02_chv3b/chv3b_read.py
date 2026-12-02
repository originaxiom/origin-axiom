"""CH-V3b: a reading of the run's committed output (chv3b_listen_out.json). It computes nothing new.

Written after the run, and committed before it is run on that output.
R1. Part B's verdict counted a word as differing between primes only when all three orders were finite. A word whose
    order is finite at one prime and beyond 9 million at another also differs (a finite order in characteristic 0 is
    kept modulo almost every prime). This re-reads every layer: 'differ' = the three values are not all equal and not
    all beyond 9 million.
R2. Part C: on each layer with four simple types, is exactly one type fixed by S, tau and T, with tau a 3-cycle and S
    and T transpositions on the other three?
R3. Part C: the groups on the simples of the isotypic layers, by N and d.
"""
import json
import sys

d = json.load(open(sys.argv[1]))
print('R1. Part B re-read (layers past the cap or not decided by the run)')
for N, (p, rows) in sorted(d['B'].items(), key=lambda kv: int(kv[0])):
    for r in rows:
        if 'words' not in r or not r.get('verdict', '').startswith('closure past'):
            continue
        dif = [nm for nm, v in r['words'].items() if len(set(map(str, v))) > 1]
        alln = [nm for nm, v in r['words'].items() if v == [None, None, None]]
        print('   N=%s %s d=%d: differing words %d of 5; all beyond 9 million %d of 5 -> %s'
              % (N, r['P'], r['d'], len(dif), len(alln), 'infinite' if dif else 'not decided'))
print('R2. Part C: layers with four simple types')
cnt = {}
for N, (p, rows) in sorted(d['C'].items(), key=lambda kv: int(kv[0])):
    for r in rows:
        for L in r.get('layers', []):
            if len(L['parts']) != 4:
                continue
            perm = L['perm']
            fixed = [i for i in range(4) if all(perm[g][i] == i for g in ('S', 'tau', 'T'))]
            ok = False
            if len(fixed) == 1:
                f = fixed[0]
                rest = [i for i in range(4) if i != f]
                tau3 = all(perm['tau'][i] != i for i in rest)
                transp = all(sum(1 for i in rest if perm[g][i] == i) == 1 for g in ('S', 'T'))
                ok = tau3 and transp
            key = (int(N), L['dim'], ok)
            cnt[key] = cnt.get(key, 0) + 1
for k in sorted(cnt):
    print('   N=%d layer dim %d: one type fixed, tau a 3-cycle, S and T transpositions on the rest: %s  x%d' % (
        k[0], k[1], k[2], cnt[k]))
print('R3. Part C: groups on the simples of the isotypic layers and on the fixed type of four-type layers')
seen = {}
for N, (p, rows) in sorted(d['C'].items(), key=lambda kv: int(kv[0])):
    for r in rows:
        for L in r.get('layers', []):
            kind = 'isotypic' if len(L['parts']) == 1 else 'four types'
            for f in L['fixed_groups']:
                k = (int(N), kind, f['d'], f['order'], f['T_order'], f['T_ss'])
                seen[k] = seen.get(k, 0) + 1
for k in sorted(seen, key=str):
    print('   N=%d %s: simple dim %d, projective order %s (None = past 100,000), T order %s, T semisimple %s  x%d'
          % (k + (seen[k],)))
