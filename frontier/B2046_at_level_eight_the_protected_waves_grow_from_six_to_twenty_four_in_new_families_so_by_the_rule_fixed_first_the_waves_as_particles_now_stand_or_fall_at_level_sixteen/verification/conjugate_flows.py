# Run from this folder: python3 conjugate_flows.py <a checkout of main with the builder's M141 patch applied>
# The census's lone waves with a flow (builder_m141/waves.json): is each cancelled by its conjugate bundle's flow? The
# conjugate is found by the character table (chi of the conjugate = chi at the inverse class); 2T's conjugation swaps
# 1' with 1'' and 2' with 2''. This is the fact behind the level-16 reading's resolution of the rule's third line.
import sys, os, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(sys.argv[1], 'scripts', 'waves')); sys.dont_write_bytecode = True
import bundles as BU
q = BU.Quotient(8); el = np.asarray(q.el); cls = np.asarray(q.cls)
idx = np.array([q.index(g) for g in el]); inv_idx = np.array([q.index(q.inverse(g)) for g in el])
inv_of = {}
for k in range(len(el)): inv_of.setdefault(int(cls[idx[k]]), int(cls[inv_idx[k]]))
assert len(inv_of) == len(q.dims)
conj = {}
for i in range(len(q.dims)):
    ca = np.array([q.chi[i][inv_of[c]] for c in range(len(q.dims))])
    js = [j for j in range(len(q.dims)) if np.abs(q.chi[j] - ca).max() < 1e-5]
    assert len(js) == 1, (i, js); conj[i] = js[0]
FC = {"1": "1", "1'": "1''", "1''": "1'", "2": "2", "2'": "2''", "2''": "2'", "3": "3"}
d = json.load(open(os.path.join(HERE, 'builder_m141', 'waves.json'))); flow = {}
for e in d['bundles']:
    if e['waves'] == 1 and e.get('flows') and abs(e['flows'][0]) > 1e-3: flow[(e['family'], e['number'])] = e['flows'][0]
worst, n = 0., 0
for (f, i), v in sorted(flow.items()):
    w = flow.get((FC[f], conj[i])); assert w is not None, ((f, i), 'its conjugate has no lone flow')
    worst = max(worst, abs(w + v)); n += 1
print('lone waves with a flow: %d; each cancelled by its conjugate bundle, |f + f_conj| <= %.1e' % (n, worst))
