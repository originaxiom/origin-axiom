"""CH-V3d: a reading of committed outputs. Can the compact embeddings be stated by signs of quantum integers?

Written before it runs, after M116 (card CH-V3d: "if a pattern can be stated, state it and test it on N not yet run;
the quantum integers' signs are your idea to try"). It computes nothing about the object; it scores a fixed, finite
family of sign rules against the compactness data already committed:
- (0,0,0): A127's post hoc 6 (N = 5, 7, 9, 11; u prime to 12N), CH-V3c part F (N = 13, 15, 17) and CH-V3c post hoc 1
  (the embeddings with 3 | u);
- (2,2,2): CH-V3c part F (N = 5 to 13) and post hoc 1.
A layer of dimension d is "compact at u" (A = e(u/2N)) when none of 65 words had eigenvalues of different moduli.

THE FAMILY (fixed here, before scoring). With theta = pi u / N (q = A^2 = e(u/N)) or theta = pi u / (2N) (A itself),
the quantum integer [k] = sin(k theta) / sin(theta). A rule says: compact at u exactly when [k] > 0 for every k in a
window W. Windows:
  W = {1, ..., d + c} for c = -2, -1, 0, 1, 2;
  W = {N - d + 1 + c, ..., N + c'} for c, c' in {-1, 0, 1} (the weight's window at (0,0,0): radical d at m = N - d);
  W = {1, ..., 2d + c} for c = -3 to 1 (doubled);
  W = the odd k in {1, ..., 2d + c} for c = -3 to 1.
Each rule is scored on every (N, d, u) of each node, d >= 2. A rule that fits every row is reported; otherwise the best
rules and their misses are.
"""
import ast
import json
import math
import re
import sys

HERE = __file__.rsplit('/', 1)[0]


def load():
    data = {}
    # A127 post hoc 6 pattern lines (0,0,0), N = 5..11
    for line in open(HERE + '/../chat1_2026-12-02_chv3b/chv3b_posthoc_galois_run.txt'):
        m = re.match(r'\s+N=(\d+) d=(\d+): elliptic at u = (\[.*?\]); hyperbolic at u = (\[.*?\]);', line)
        if m:
            key = ('000', int(m.group(1)), int(m.group(2)))
            for u in ast.literal_eval(m.group(3)):
                data.setdefault(key, {})[u] = True
            for u in ast.literal_eval(m.group(4)):
                data.setdefault(key, {})[u] = False
    out = json.load(open(HERE + '/../chat1_2026-12-03_chv3c/chv3c_listen_out.json'))
    for r in out['F']:
        key = (r['node'], r['N'], r['d'])
        for u, ra, c, s in r['rows']:
            if ra is not None:
                data.setdefault(key, {})[u] = ra <= 1 + 1e-6
    for line in open(HERE + '/../chat1_2026-12-03_chv3c/chv3c_posthoc_u3_run.txt'):
        m = re.match(r'\s+(\d+) N=(\d+) d=(\d+): compact at (\[.*?\]); not at (\[.*?\]);', line)
        if m:
            key = (m.group(1), int(m.group(2)), int(m.group(3)))
            for u in ast.literal_eval(m.group(4)):
                data.setdefault(key, {})[u] = True
            for u in ast.literal_eval(m.group(5)):
                data.setdefault(key, {})[u] = False
    return data


def windows(N, d):
    out = {}
    for c in (-2, -1, 0, 1, 2):
        out['1..d%+d' % c] = list(range(1, d + c + 1))
    for c in (-1, 0, 1):
        for c2 in (-1, 0, 1):
            out['N-d+1%+d..N%+d' % (c, c2)] = list(range(N - d + 1 + c, N + c2 + 1))
    for c in (-3, -2, -1, 0, 1):
        out['1..2d%+d' % c] = list(range(1, 2 * d + c + 1))
        out['odd 1..2d%+d' % c] = list(range(1, 2 * d + c + 1, 2))
    return out


def rule(theta, W):
    s0 = math.sin(theta)
    return all(math.sin(k * theta) / s0 > 1e-9 for k in W)


def main():
    data = load()
    for node in ('000', '222'):
        rows = [(N, d, u, v) for (nd, N, d), us in data.items() if nd == node for u, v in us.items()]
        print('%s: %d rows (N, d, u) from %d layers' % (node, len(rows), len({(N, d) for N, d, u, v in rows})))
        scores = []
        names = None
        for qname, scale in (('q = A^2', 1.0), ('A', 0.5)):
            for wname in windows(17, 5):
                miss = []
                for N, d, u, v in rows:
                    W = windows(N, d)[wname]
                    pred = rule(math.pi * u * scale / N, W)
                    if pred != v:
                        miss.append((N, d, u, v))
                scores.append((len(miss), qname, wname, miss[:6]))
        scores.sort(key=lambda t: t[0])
        perfect = [s for s in scores if s[0] == 0]
        if perfect:
            for s in perfect:
                print('   FITS EVERY ROW: [k] > 0 for k in %s, with %s' % (s[2], s[1]))
        else:
            print('   no rule in the family fits every row; the best five:')
            for s in scores[:5]:
                print('     %d misses: k in %s, %s; first misses (N, d, u, compact) %s' % (s[0], s[2], s[1], s[3]))


if __name__ == '__main__':
    main()
