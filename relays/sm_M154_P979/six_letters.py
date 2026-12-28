"""M154: the three families are signs on the two records, matter's label is the history's own spin; the force's sign, on the doublet of the five, is 11.  What gives mass is a five with a direction or without, and with a sign of its own or none: six kinds.  Which of its parts are light; which families it joins, two tens (matter anticommutes) and a ten with a five-bar; and how heavy they are at once, on a history that keeps all three signs.     python3 six_letters.py"""
import itertools, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "sm_thoughts_2026-12-24"), os.path.join(H, "..", "sm_M146_P952")]
from at_the_points import O, R, unit, sig, s2, eps2
run = "LFLFFFF"; X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); P, w = R.places(D, 16, 32, 7); w = w / w.sum(); E = O.frames(P); none, S3 = (0, 0), [(0, 1), (1, 0), (1, 1)]; force = (1, 1); add = lambda a, b: tuple((x + y) % 2 for x, y in zip(a, b)); step = {}
for chi in S3:
    assert O.after(run, chi) == chi; c = O.solve(D, chi, 0, 13)[0][:, :1]; f = np.einsum("pmj,pma->paj", O.field(D, c, P, 0, 1, 13), E); step[chi] = (f @ unit(f, w))[..., 0]
def matter(sign): f = step.get(sign); return np.einsum("ita,p->pta", sig[:, :, :], np.ones(len(P)))[:, :, :] * 0 + np.einsum("ta,p->pta", eps2, np.ones(len(P))) / 2 ** .5 if sign == none else np.einsum("pm,mts,sa->pta", f, s2, eps2) / 2 ** .5          # space's spin, own spin: the size, or a step
def light(direction, sign): return (sign != none) if direction else (sign == none)
def weight(q, u, direction, sign):
    """the two waves with what gives mass between them: own spins joined to its direction, or to nothing; space's spins to nothing"""
    A, B = matter(q), matter(u)
    if direction: return np.einsum("p,pta,ts,kab,pk,psb->", w, A, eps2, np.array([eps2 @ x for x in s2]), step[sign], B)
    return np.einsum("p,pta,ts,ab,psb->", w, A, eps2, eps2, B)
unit_w = abs(weight(none, force, True, force)); name = lambda s: "%d%d" % s if s != none else "none"
for direction, own in itertools.product((True, False), (none, (0, 1), (1, 0), (1, 1))):
    doublet, partner = add(force, own), own; ld, lp = light(direction, doublet), light(direction, partner); line = "%-12s own sign %-4s | doublet %s, coloured partner %s" % ("a direction," if direction else "no direction,", name(own), "light" if ld else "heavy", "LIGHT" if lp else "heavy")
    if ld:
        for what, same in (("two tens, or no count", 1), ("what a count adds", -1)):
            # change of places: time and space's spin together +, letters 'same', own spins + with a direction and - without; the families' table F has to make the whole change its sign as matter does
            lab = 1 if direction else -1; F = np.zeros((3, 3), complex); need = -1 * same * lab                      # F turned over = need F  (matter's change of sign: the whole is odd; time and spin give +)
            for i, a in enumerate(S3):
                for j, b in enumerate(S3):
                    if add(a, b) == own: F[i, j] = 1 if (i <= j or need > 0) else -1
            F = (F + need * F.T) / 2; M = np.array([[F[i, j] * weight(add(a, force), b, direction, doublet) for j, b in enumerate(S3)] for i, a in enumerate(S3)]) / unit_w; line += " | %s: %s" % (what, np.round(np.linalg.svd(M, compute_uv=False), 3) if np.abs(M).max() > 1e-9 else "nothing")
    print(line)
