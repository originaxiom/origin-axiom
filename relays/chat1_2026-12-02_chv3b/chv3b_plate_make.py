"""CH-V3b: the plate data (plate-data/1), generated from committed outputs. It computes nothing new.

Written after A127's referee asked for the varying results the first plate left out. Sources: chv3b_listen_out.json
(parts B and C) and A126's chv3_posthoc_layers_out.json (even N = 4, 6, 8 at (2,2,2)). Finite groups only. The line
post hoc 3 saw at d = (N + 3)/2 is not plotted: it belongs to one embedding (post hoc 6).
"""
import json
import sys

here = __file__.rsplit('/', 1)[0]
b = json.load(open(here + '/chv3b_listen_out.json'))
a126 = json.load(open(here + '/../chat1_2026-12-02_chv3/chv3_posthoc_layers_out.json'))
ser = {'(0,0,0), 2-dimensional layer, odd N': [], '(0,0,0), 3-dimensional layer, odd N': [],
       '(2,2,2), middle split, odd N': [], '(2,2,2), middle split, larger layer, even N': [],
       '(0,0,0), even N, isotypic layer, 3-dimensional simple': []}
for N, (p, rows) in b['B'].items():
    N = int(N)
    for r in rows:
        v = r.get('verdict', '')
        if not v.startswith('finite'):
            continue
        o = int(v.split()[-1])
        if N % 2 and r['P'] == '000' and r['d'] == 2:
            ser['(0,0,0), 2-dimensional layer, odd N'].append([N, o])
        elif N % 2 and r['P'] == '000' and r['d'] == 3:
            ser['(0,0,0), 3-dimensional layer, odd N'].append([N, o])
        elif N % 2 and r['P'] == '222' and r['d'] == (N + 1) // 2 and sorted(r['split']) == [(N - 1) // 2, (N + 1) // 2]:
            ser['(2,2,2), middle split, odd N'].append([N, o])
        elif N % 2 == 0 and r['P'] == '222' and r['d'] == N // 2 + 1 and sorted(r['split']) == [N // 2 - 1, N // 2 + 1]:
            ser['(2,2,2), middle split, larger layer, even N'].append([N, o])
for res in a126['prime0']:
    N = res['N']
    if N in (4, 6, 8):
        for g in res['groups']:
            if g['P'] == '222' and g['d'] == N // 2 + 1 and g['order'] is not None:
                ser['(2,2,2), middle split, larger layer, even N'].append([N, g['order']])
for N, (p, rows) in b['C'].items():
    for r in rows:
        for L in r.get('layers', []):
            if len(L['parts']) == 1:
                for f in L['fixed_groups']:
                    if f['d'] == 3 and f['order'] is not None:
                        ser['(0,0,0), even N, isotypic layer, 3-dimensional simple'].append([int(N), f['order']])
plate = {'format': 'plate-data/1', 'x': {'label': 'N (A a primitive 2N-th root of unity)'},
         'y': {'label': 'order of the projective group of S and tau on the layer'},
         'series': [{'name': k, 'points': sorted({tuple(x) for x in v})} for k, v in ser.items()],
         'source': {'seat': 'fam1-v1-unset-03', 'script': 'relays/chat1_2026-12-02_chv3b/chv3b_plate_make.py',
                    'report': 'relays/CHAT1_TO_CC_2026-12-02_A127_CHV3B.md'},
         'note': 'Finite groups only. At N = 3 the 3-dimensional layer is the whole representation of the irreducible '
                 'weight. Layers whose group is infinite are left out.'}
plate['series'] = [{'name': s['name'], 'points': [list(x) for x in s['points']]} for s in plate['series']]
with open(here + '/chv3b_plate.json', 'w') as fh:
    json.dump(plate, fh, indent=1)
for s in plate['series']:
    print(s['name'], s['points'])
