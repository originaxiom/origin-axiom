"""What one round of an odd history h does to the ways of h h.  Expected: h leaves alone just its own ways (run2),
and the curved space's way goes to its mirror image (proof in the relay, by Mostow).  How many others do so I do not know.
And lrlrlr again, with more starts."""
import json
from by_numbers import *
rows = {json.loads(s)['ring']: json.loads(s) for s in open('run2_full.txt')}
g = solve('lrlrlr', 4000); print('lrlrlr, more starts:', len(g), 'exact', rows['lrlrlr']['others'])
sw = str.maketrans('lr', 'rl')
for w, r in rows.items():
    if not r['odd'] or len(w) > 5: continue
    body = w[:-1]; hh = body + body.translate(sw)          # w p w p = w w' with l and r exchanged in the second
    if len(set(hh)) < 2: continue
    # solve() gives v with second(first(v)) = v; the ways of first(second(.)) are first(v). The first run missed this.
    ways = [run(hh[:len(hh)//2], v) for v in solve(hh, 3000)]
    assert all(abs(run(hh, v)-v).max() < 1e-4 for v in ways)
    t = r['t']; f2 = None
    same = lambda u, v: abs(u-v).max() < 1e-5
    fix = sum(same(run(w, v), v) for v in ways); mir = sum(same(run(w, v), v.conj()) for v in ways)
    closed = all(any(same(run(w, v), u) for u in ways) for v in ways)
    print(f"{w:8s} twice = {hh:12s} ways {len(ways):3d}  left alone {fix:2d} (own ways {r['others']})  sent to the mirror image {mir:2d}  h keeps the list {closed}", flush=True)
