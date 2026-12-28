"""M153, 1: the three families are signs on the two records and matter's label is the history's own spin alone.  How many terms has a law without differences with matter twice and what gives mass once, for two tens and for a ten with a five-bar, when matter anticommutes; what gives mass with a direction beside (label), or on a step (space); label and space apart, or joined?   And the same for the reading by directions.   Then t, the three steps together, on a history that keeps all three signs.      python3 if_signs.py"""
import os, sys, itertools
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "sm_thoughts_2026-12-24"), os.path.join(H, "..", "sm_M146_P952")]
import one_alone as O
s2, lev = np.array(O.s2) / 2, O.lev; one = -1j * lev; I2, I3 = np.eye(2), np.eye(3); kr = np.kron
def count(label, where, joined, change):
    """terms K[k, a, b], a and b = (space's spin, label), k the direction of what gives mass; heard by nobody's turn; change = +1, -1: how K does under a change of places; 0: any"""
    n = label[0].shape[0]; S = [kr(x, np.eye(n)) for x in s2]; J = [kr(I2, x) for x in label]; m = 2 * n; gens = []
    for a in range(3):
        if joined: gens.append((S[a] + J[a], one[a]))
        elif where == "label": gens += [(S[a], 0 * one[a]), (J[a], one[a])]
        else: gens += [(S[a], one[a]), (J[a], 0 * one[a])]
    rows = [kr(I3, kr(g.T, np.eye(m)) + kr(np.eye(m), g.T)) + kr(o.T, np.eye(m * m)) for g, o in gens]
    if change: sw = np.zeros((m * m, m * m)); [sw.__setitem__((i * m + j, j * m + i), 1.) for i in range(m) for j in range(m)]; rows.append(kr(I3, np.eye(m * m) - change * sw))
    return int((np.linalg.eigvalsh(sum(r.conj().T @ r for r in rows)) < 1e-9).sum())
half, both = list(s2), [kr(x, I3) + kr(I2, y) for x, y in zip(s2, one)]
print("number of terms. In time and the three directions matter's pairing changes its sign, matter anticommutes: so space's spin with label has to stay as it is times what the letters (and the families' signs, alike on both) do: + for two tens and for a ten with a five-bar without a count; - for what a count adds")
for nm, lab in (("three signs, label 1/2", half), ("three directions, label 1/2 + 3/2", both)):
    for where in ("label", "space"):
        for joined in (False, True): print("   %-34s what gives mass %-22s %-28s two tens, or no count: %d | what a count adds: %d" % (nm + ",", "with a direction beside," if where == "label" else "on a step,", "label and space joined:" if joined else "label and space apart:", count(lab, where, joined, 1), count(lab, where, joined, -1)))
from at_the_points import R, tab, unit, sig
def three(run, lmax=13):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); P, w = R.places(D, 16, 32, 7); w = w / w.sum(); E = O.frames(P); W = {}
    for chi in ((0, 1), (1, 0), (1, 1)):
        if O.after(run, chi) != chi: return None
        s, q, _ = O.solve(D, chi, 0, lmax); f = np.einsum("pmj,pma->paj", O.field(D, s[:, :1], P, 0, 1, lmax), E); W[chi] = (f @ unit(f, w))[..., 0]
    a, b, c = W.values(); return float(np.einsum("p,ijk,pi,pj,pk->", w, lev, a, b, c))
sg2 = np.array(O.s2); K = np.array([O.FORMS(e) for e in I3]); st = lambda f: np.einsum("pm,mts,isu,ua->ptai", f, sg2, sg2, O.eps2) / 6 ** .5; e = np.eye(3); sz = np.einsum("ita->tai", np.array([x @ O.eps2 for x in sg2]))[None] / 6 ** .5; one_ = np.ones(1); c0 = np.array([1., .3, .7, -.4]); A = abs(tab(st(e[2:3])[..., None], sz[..., None], e[2:3], c0, one_)[0, 0]); B = abs(tab(st(e[0:1])[..., None], st(e[1:2])[..., None], e[2:3], c0, one_)[0, 0]); print("three unit steps square to one another give %.3f of size with step" % (B / A))
for run in ("LFLFFFF", "LFLFLF", "FFFFFL", "LLFLLFLF"):
    r = three(run); print("   %-9s %s" % (run, "does not keep all three signs" if r is None else "t = %.3f of size with step" % (abs(r) * B / A)))
