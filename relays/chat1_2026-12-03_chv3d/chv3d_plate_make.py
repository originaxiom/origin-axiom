"""CH-V3d: plate data (plate-data/1) from the committed run output; nothing new is computed.
x = N (the prime powers run); y = the number of irreducible pieces into which SL(2,Z) splits each layer of (2,2,2)'s
middle split (a layer whose action is irreducible counts 1)."""
import json
import sys

here = __file__.rsplit('/', 1)[0]
d = json.load(open(here + '/chv3d_listen_out.json'))
ser = {'top layer ((N-1)/2)': [], 'radical layer ((N+1)/2)': []}
for N, e in sorted(d['PP'].items(), key=lambda kv: int(kv[0])):
    for name, key in (('top', 'top layer ((N-1)/2)'), ('radical', 'radical layer ((N+1)/2)')):
        le = e.get(name)
        if le is None:
            continue
        n = len(le.get('pieces') or []) or (1 if le.get('action_irreducible') else None)
        if n is not None:
            ser[key].append([int(N), n])
plate = {'format': 'plate-data/1', 'x': {'label': 'N (prime powers 27, 49, 81, 125)'},
         'y': {'label': 'number of irreducible pieces of the SL(2,Z) action on the layer'},
         'series': [{'name': k, 'points': v} for k, v in ser.items()],
         'source': {'seat': 'fam1-v1-unset-03', 'script': 'relays/chat1_2026-12-03_chv3d/chv3d_plate_make.py',
                    'report': 'relays/CHAT1_TO_CC_2026-12-03_A130_CHV3D.md'},
         'note': 'The middle split at the node (2,2,2). Pieces found exactly over F_p and Norton-tested.'}
with open(here + '/chv3d_plate.json', 'w') as fh:
    json.dump(plate, fh, indent=1)
print(json.dumps(plate['series']))
