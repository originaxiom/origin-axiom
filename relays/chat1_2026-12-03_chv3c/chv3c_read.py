"""CH-V3c: a reading of committed outputs (part F of chv3c_listen_out.json and chv3c_posthoc_u3_run.txt). Nothing new
is computed. For each layer: the embeddings A = e(u/2N) (u prime to 2N, 1 <= u < 2N) at which it is compact, merged
from both; their count against phi(2N); and whether u and 2N - u (complex-conjugate embeddings) always agree.
"""
import ast
import json
import math
import re
import sys

out = json.load(open(sys.argv[1]))
comp = {}
for r in out['F']:
    key = (r['node'], r['N'], r['d'])
    comp[key] = {u: (ra is not None and ra <= 1 + 1e-6) for u, ra, c, s in r['rows'] if ra is not None}
for line in open(sys.argv[2]):
    m = re.match(r'\s+(\d+) N=(\d+) d=(\d+): compact at (\[.*?\]); not at (\[.*?\]);', line)
    if not m:
        continue
    key = (m.group(1), int(m.group(2)), int(m.group(3)))
    for u in ast.literal_eval(m.group(4)):
        comp.setdefault(key, {})[u] = True
    for u in ast.literal_eval(m.group(5)):
        comp.setdefault(key, {})[u] = False
bad_conj = 0
for (node, N, d) in sorted(comp):
    c = comp[(node, N, d)]
    allu = [u for u in range(1, 2 * N) if math.gcd(u, 2 * N) == 1]
    have = [u for u in allu if u in c]
    conj = [u for u in have if (2 * N - u) in c and c[u] != c[2 * N - u]]
    bad_conj += len(conj)
    yes = sorted(u for u in have if c[u])
    print('%s N=%d d=%d: compact at %d of %d embeddings%s: %s%s' % (
        node, N, d, len(yes), len(allu), '' if len(have) == len(allu) else ' (only %d surveyed)' % len(have), yes,
        '' if not conj else '; CONJUGATES DISAGREE at %s' % conj))
print('pairs u, 2N - u that disagree: %d' % bad_conj)
