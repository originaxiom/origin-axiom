"""control for kernel_all.py: with the step made nothing the kernel must be all of the bendings (2); with a step that is no closed one, the relations of W are not kept"""
import sys, warnings; warnings.filterwarnings("ignore"); sys.argv = ["x", "FFFFFL"]
import kernel_all as K, mpmath as mp, itertools, numpy as np
G, m, M = K.sharp("FFFLFFLL"); gens, rels = G.generators(), G.relators(); cut = mp.mpf(10) ** -18; count = lambda d: sum(1 for x in d if x < cut)
for c in itertools.product((1, -1), repeat=2):
    if min(c) == 1: continue
    X = {g: y for g, y in zip(gens, c)}; X.update({g.upper(): X[g] for g in gens})
    if any(np.prod([X[z] for z in r]) < 0 for r in rels): continue
    b = count(K.sing(gens, rels, {g: X[g] * m[g] for g in m})) - 4
    if b != 2: continue
    cb = [X[g] - 1 for g in gens]
    for name, st in (("the closed step", (-cb[1], cb[0])), ("no step at all", (0, 0)), ("the step and a change of place beside it", (-cb[1] + .3 * cb[0], cb[0] + .3 * cb[1]))):
        s = {g: mp.mpf(v) / 2 for g, v in zip(gens, st)}; s.update({g.upper(): -X[g] * s[g] for g in gens}); w = {}
        for g in m:
            B = mp.matrix(8, 8)
            for i in range(4):
                for j in range(4): B[i, j] = m[g][i, j]; B[4 + i, j] = s[g] * m[g][i, j]; B[4 + i, 4 + j] = X[g] * m[g][i, j]
            w[g] = B
        off = max(max(abs(x) for x in (K.wordm(w, r) - mp.eye(8))) for r in rels); print("FFFLFFLL,", name, "| relations kept to", mp.nstr(off, 2), "| kernel", count(K.sing(gens, rels, w)) - 8 - b, flush=True)
