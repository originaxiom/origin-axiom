"""[ADDED 2026-12-02, main, at chat1's A112 section 3] B1932's four edge points under each nearest-row tie of the canonical end's table (chat1's A112 section 3): at each point
outside the table's hull the end is read from its nearest table row, and three rows tie. For each choice of tied row at
each point (taking, at every point, the k-th tied row other than the committed one), F-bar is recomputed, swapped into a
copy of the committed grid, and the move-count read-out rerun with ergodic_t90's own words, threads and interpolation.
    python3 -B edge_ties.py  (about a minute)"""
import json, pathlib, sys, random, itertools
import numpy as np
V = pathlib.Path(__file__).resolve().parents[1]          # B1932's verification folder
sys.path.insert(0, str(V))
import fiber_grid_t90 as FT
import ergodic_t90 as ER
CR = FT.CR
XY, LM, L2 = np.asarray(CR.XY), np.asarray(CR.LM), np.asarray(CR.L2)
import tempfile
OUT = pathlib.Path(tempfile.mkdtemp())          # the swapped grids are scratch, not kept
G = json.loads((V / 'fiber_grid_t90.json').read_text())
EDGE = [(-0.5, 1.05), (-0.5, 1.625), (0.5, 1.05), (0.5, 1.625)]
orig_canon = CR.canon
alts = {}
for p in EDGE:
    d = np.hypot(XY[:, 0] - p[0], XY[:, 1] - p[1]); m = d.min()
    tied = [int(i) for i in np.where(np.abs(d - m) <= 1e-12 * max(1, m))[0]]
    committed = orig_canon(complex(*p))
    rows = []
    for i in tied:
        same = abs(LM[i] - committed['L_max']) < 1e-12 and abs(L2[i] - committed['L_2']) < 1e-12
        rows.append((i, same))
    print('tau', p, 'distance %.4f' % m, 'tied rows', [(i, tuple(float(c) for c in XY[i]), 'committed' if s else '') for i, s in rows])
    alts[p] = [i for i, s in rows if not s]
def fbar_with_row(p, i):
    CR.canon = lambda t: {'L_max': float(LM[i]), 'L_2': float(L2[i]), '_extrapolated': False}
    try:
        return FT.fbar_t90(complex(*p))
    finally:
        CR.canon = orig_canon
I1 = ER.build(V / 'fiber_grid_t90.json')
rng = random.Random(1924); words = []
while len(words) < 3000:
    w = "".join(rng.choice("LR") for _ in range(40))
    if "L" in w and "R" in w:
        words.append(w)
TH = [ER.thread(w) for w in words]
def readout(I):
    A = np.array([ER.interp(I, pts).mean(0) for pts, ell in TH]); wts = np.array([ell for pts, ell in TH])
    return (wts[:, None] * A).sum(0) / wts.sum()
R1 = readout(I1)
ref = json.loads((V / 'ergodic_t90.json').read_text())
se = np.array(ref['se_truncated']) / np.array(ref['R_truncated'])
nalt = max(len(v) for v in alts.values())
for k in range(nalt):
    G2 = json.loads(json.dumps(G)); worst = 0.0
    for g in G2:
        p = tuple(g['tau'])
        if p in alts and alts[p]:
            i = alts[p][min(k, len(alts[p]) - 1)]
            new = fbar_with_row(p, i)
            worst = max(worst, max(abs(np.array(new[key]) - np.array(g['F']['canon'][key])).max() / max(1e-300, abs(np.array(g['F']['canon'][key])).max()) for key in new))
            g['F']['canon'].update(new)
    p2 = OUT / ('fiber_grid_t90_alt%d.json' % k); p2.write_text(json.dumps(G2))
    R2 = readout(ER.build(p2))
    print('alternative %d: largest relative change of a swapped grid value %.3e' % (k, worst))
    for n, a, b, s in zip(ER.NAMES, R1, R2, se):
        print('   %-8s d ln (alternative - committed) %+.3e   (the read-out own relative sampling error %.1e)' % (n, np.log(b / a), s))
