"""a second family of rows, L^k F L F L F F F: signs that the turn keeps, and the shapes for k = 2, 3, ... from k = 1 on (random steps about a guess, then the 40-digit sharpening and the cell with all its tests)"""
import sys, json, itertools, time
sys.path[:0] = ["..", "../../sm_M136_B2122"]
import numpy as np, one_alone as O, shapes_of_rows as S, cell_sharp as C
from pairs import told
TAIL = sys.argv[1]; first = json.loads(sys.argv[2]) if len(sys.argv) > 2 else None; top = 5
for k in range(1, 7): r = "L" * k + TAIL; print(k, r, "trace", O.trace(r), "signs that the turn keeps", ["%d%d" % c for c in told(r)[0]], "by no reversal", ["%d%d" % c for c in told(r)[1]])
def ring(x):
    '''length + i turning of the ring that the add leaves alone, the turning between 0 and 180 degrees; tr = +-2 cosh(half of it)'''
    l = 2 * np.arccosh(x / 2 + 0j); l = l if l.real > 0 else -l; l = l if abs(l.imag) <= np.pi else l - 2j * np.pi * np.sign(l.imag); return l if l.imag > 0 else l.conjugate()
S.ring = ring
X = {}; sg = {}; r = "L" + TAIL; x, sg[1] = O.FOUND[r]; X[1], _ = O.polish(r, np.array(x), sg[1]); t0 = time.time(); c1 = 2j * np.pi / S.ring(S.at_the_end(1, X[1])[0]) - 1; print("ring of k = 1:", S.ring(S.at_the_end(1, X[1])[0]), "c =", c1)
for k in range(2, top + 1):
    run = "L" * k + TAIL; c = lambda q: 2j * np.pi / S.ring(S.at_the_end(q, X[q])[0]) - q; cc = c(k - 1) + ((c(k - 1) - c(k - 2)) * .5 if k > 2 else 0); lam = 2j * np.pi / (k + cc); E2 = S.at_the_end(k - 1, X[k - 1]); a = 2 * np.cosh(lam / 2); a = min((a, -a, a.conjugate(), -a.conjugate()), key=lambda z: abs(z - E2[0]))
    if k > 2: E1 = S.at_the_end(k - 2, X[k - 2]); u = lambda q, d: 1 / (q + d) ** 2; w = (u(k, cc) - u(k - 1, c(k - 1))) / (u(k - 2, c(k - 2)) - u(k - 1, c(k - 1))); guess = np.array((a, E2[1] + w * (E1[1] - E2[1]), E2[2] + w * (E1[2] - E2[2])))
    else: guess = np.array((a, E2[1], E2[2]))
    rng = np.random.default_rng(k); D = None
    for i in range(1200):
        if time.time() - t0 > 95: break
        e = guess + (0 if i < 4 else min(.0015 * i, .35) * (rng.normal(size=3) + 1j * rng.normal(size=3))); s = list(itertools.product((1, -1), repeat=2))[i % 4]
        try: Y, off = O.polish(run, np.array(S.at_the_start(k, e)), s)
        except Exception: continue
        if off > 1e-8 or np.abs(np.array(S.at_the_end(k, Y)) - guess).max() > .8: continue
        try: D = C.cell(run, Y, s, 4.8, short=3.2, say=lambda *a, **q: None)
        except Exception: D = None
        if D: break
    if not D: print(k, "not found"); break
    X[k], sg[k] = np.array(D["X"]), s; l = S.ring(S.at_the_end(k, X[k])[0]); print("k = %d: ring %.5f, %.2f degrees, c = %s, volume %.3f, walls fit to %.0e, radius %.2f (try %d)" % (k, l.real, np.degrees(l.imag), np.round(2j * np.pi / l - k, 3), O.volume(D, 300000)[0], O.pairs_well(D), D["radius"], i), flush=True); json.dump([[[float(z.real), float(z.imag)] for z in X[k]], [int(v) for v in sg[k]]], open("shape_%s.json" % run, "w"))
