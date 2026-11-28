#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): the census part of card Q0026 that a banking seat can recompute: surjections of the <= 6-tetrahedron
one-cusped census groups (and m000) onto D_5 and BD_5, the obstruction to lifting, its even torsion, and the BD_5 surjections
whose peripheral image is cyclic of order 4. numpy, sympy and the standard library; the presentations and peripheral curves
are my own extraction with SnapPy 3.3.2, frozen in sm2_Q0026_census.json beside this script.

    python3 relays/claims/banking/code/sm2_Q0026_dihedral.py            # the counts
    python3 relays/claims/banking/code/sm2_Q0026_dihedral.py --control  # BD_5 built with j^2 = 1 (that is, D_5 again): counts must move

D_5 = {r^a s^e}, BD_5 = {r^a j^e} with r^a j^e r^b j^f = r^(a + (-1)^e b) j^(e+f) (e mod 2, respectively mod 4: j^2 central).
"""
import itertools, json, pathlib, sys
import numpy as np
import sympy as sp

CONTROL = "--control" in sys.argv
DATA = json.loads((pathlib.Path(__file__).resolve().parent / "sm2_Q0026_census.json").read_text())["manifolds"]
def group(emod):
    els = [(a, e) for e in range(emod) for a in range(5)]
    idx = {g: i for i, g in enumerate(els)}
    mul = lambda g, h: ((g[0] + (-1) ** g[1] * h[0]) % 5, (g[1] + h[1]) % emod)
    T = np.array([[idx[mul(g, h)] for h in els] for g in els], dtype=np.int64)
    inv = np.array([int(np.where(T[i] == 0)[0][0]) for i in range(len(els))], dtype=np.int64)
    order = [next(k for k in range(1, 50) if pow_(T, i, k) == 0) for i in range(len(els))]
    return T, inv, order
def pow_(T, i, k):
    x = 0
    for _ in range(k): x = int(T[x, i])
    return x
D5 = group(2)
BD5 = group(2 if CONTROL else 4)
def word(T, inv, imgs, w):
    cur = np.zeros(len(imgs[0]), dtype=np.int64)
    for ch in w:
        k = ord(ch.lower()) - 97
        cur = T[cur, imgs[k] if ch.islower() else inv[imgs[k]]]
    return cur
def gen_size(T, gens):
    S = set(gens) | {0}; fr = list(S)
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = int(T[a, g])
                if b not in S: S.add(b); nx.append(b)
        fr = nx
    return len(S)
def surj(G, m):
    T, inv, order = G; n = len(T); g = len(m["gens"])
    grids = np.meshgrid(*([np.arange(n)] * g), indexing="ij")
    imgs = [x.ravel() for x in grids]
    ok = np.ones(len(imgs[0]), dtype=bool)
    for w in m["rels"]: ok &= word(T, inv, imgs, w) == 0
    out = []
    for t in np.where(ok)[0]:
        im = [int(x[t]) for x in imgs]
        if gen_size(T, im) == n: out.append(im)
    return out
def periph_c4(G, m, homs):
    T, inv, order = G
    for im in homs:
        arr = [np.array([x]) for x in im]
        pm, pl = (int(word(T, inv, arr, w)[0]) for w in m["periph"])
        sub = gen_size(T, [pm, pl])
        if sub == 4 and any(order[x] == 4 for x in (pm, pl)): return True        # cyclic of order 4
    return False
def h1(m):
    g = len(m["gens"])
    E = sp.Matrix([[sum(1 if c == chr(97 + k) else -1 if c == chr(65 + k) else 0 for c in w) for k in range(g)] for w in m["rels"]])
    if E.shape[0] == 0: return [0] * g
    from sympy.matrices.normalforms import smith_normal_form
    S = smith_normal_form(E, domain=sp.ZZ)
    d = [abs(S[i, i]) for i in range(min(S.shape))]
    return [x for x in d if x != 1] + [0] * (g - sum(1 for x in d if x != 0))
res = {}
for m in DATA:
    hd = surj(D5, m); hb = surj(BD5, m)
    res[m["name"]] = (len(hd) > 0, len(hb) > 0, len(hb) > 0 and periph_c4(BD5, m, hb), len(m["gens"]), h1(m))
ori = [m["name"] for m in DATA if m["name"] != "m000"]
d5 = [n for n in ori if res[n][0]]; bd5 = [n for n in ori if res[n][1]]
obst = [n for n in d5 if not res[n][1]]
even = [n for n in obst if any(t != 0 and t % 2 == 0 for t in res[n][4])]
c4 = [n for n in ori if res[n][2]]
c4_2 = [n for n in c4 if res[n][3] == 2]
print("   census %d orientable + m000" % len(ori))
print("DECISIVE: onto D_5 %d; onto BD_5 %d; D_5 but not BD_5 %d, of which with even torsion in H_1 %d" % (len(d5), len(bd5), len(obst), len(even)))
print("DECISIVE: BD_5 with peripheral image cyclic of order 4: %d (%d two-generator, %d three-generator); m004 %s" % (len(c4), len(c4_2), len(c4) - len(c4_2), res["m004"][:3]))
print("DECISIVE: m003 (D_5, BD_5) = %s, m000 (D_5, BD_5) = %s" % (res["m003"][:2], res["m000"][:2]))
print("NOT COMPUTED: the parabolic SL(2, F_25) representations, F_25 gluing and the 128- and 248-locks (57, 38, 19, 10, 6); "
      "the universal classification over the 480 bases and 160 pairs")
ok = (len(d5), len(bd5), len(obst), len(even), len(c4), len(c4_2)) == (431, 280, 151, 151, 163, 145) and \
     res["m003"][:2] == (False, False) and res["m000"][:2] == (False, False) and not CONTROL
print("RESULT: the D_5 / BD_5 census %s; the card is not decidable as filed" % ("holds" if ok else "does not come out as the card says"))
sys.exit(0 if ok else 1)
