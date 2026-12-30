"""P-989: what the turn does in one field for directions and letters. No data.  1. gammas of 13 and 14 directions; 2. E8 by its 240 roots, every turn that keeps the known forces: three directions as they are carried, or the four motions, flat.
Families of one hand: the trace of the turn over the label beside the own spin.  python3 the_turn_in_one_field.py"""
import itertools
from fractions import Fraction as Q
from functools import reduce
import numpy as np
s0 = np.eye(2); s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; kron = lambda *m: reduce(np.kron, m); prod = lambda m: reduce(np.matmul, m); unit = lambda M: M / np.sqrt((M @ M)[0, 0] + 0j)
g = [kron(*([s[2]] * k + [s[j]] + [s0] * (6 - k))) for k in range(7) for j in (0, 1)]; hand = unit(prod(g)); hist, let = g[:4], g[4:]          # 14 directions: 0 the one along time at the point, 1 2 3 those that the turn turns over, then ten for the letters
swap = lambda M: "one hand into the other" if np.allclose(M @ hand, -hand @ M) else "keeps the hand" if np.allclose(M @ hand, hand @ M) else "?"
turn = lambda tc, tw: prod(hist[1:4] + (let[:6] if tc < 0 else []) + (let[6:] if tw < 0 else [])); print("14 directions, the turn with 1 or -1 on three letters and on two:", "; ".join("%+d %+d %s" % (tc, tw, swap(turn(tc, tw))) for tc in (1, -1) for tw in (1, -1)))
w, U = np.linalg.eigh((hand + hand.conj().T) / 2); V = U[:, w > .5]; g13 = [V.conj().T @ (1j * hist[0] @ m) @ V for m in hist[1:4] + let]; ten = unit(prod(g13[3:]))
assert all(np.allclose(a @ b + b @ a, 2 * (i == j) * np.eye(64)) for i, a in enumerate(g13) for j, b in enumerate(g13)); w, U = np.linalg.eigh((ten + ten.conj().T) / 2)
for t in (1, -1):
    T = unit(prod(g13[:3] + (g13[3:] if t < 0 else []))); a, b = [np.linalg.eigvals(U[:, w * e > 0].conj().T @ T @ U[:, w * e > 0]) for e in (1, -1)]; assert a.std() + b.std() < 1e-9
    print("13 directions, %+d on a letter: the turn is %+.0f on the sixteen and %+.0f on its opposite: %s" % (t, a.mean().real, b.mean().real, "a hand" if (a.mean() * b.mean()).real < 0 else "no hand"))
half = [tuple(Q(x, 2) for x in e) for e in itertools.product((1, -1), repeat=8) if np.prod(e) == 1]; roots = [tuple(Q(p if k == i else q if k == j else 0) for k in range(8)) for i, j in itertools.combinations(range(8), 2) for p in (1, -1) for q in (1, -1)] + half; assert len(roots) == 240
name = {(0, 0): "n", (2, 0): "u", (1, 1): "q", (0, 2): "e", (3, 1): "l", (2, 2): "d"}; kinds = ["q", "u", "e", "d", "l"]; dim = {"q": 6, "u": 3, "e": 1, "d": 3, "l": 2}
charge = lambda x: (tuple(y - sum(x[:3]) / 3 for y in x[:3]), tuple(y - sum(x[3:]) / 2 for y in x[3:]), sum(x[3:]) * 3 - sum(x[:3]) * 2)                    # colour, weak and the third force: what the known forces see of five letter places
table = {}
for x in itertools.product((Q(1, 2), Q(-1, 2)), repeat=5):
    cw = (sum(y < 0 for y in x[:3]), sum(y < 0 for y in x[3:]))
    if cw in name and name[cw] != "n": table[charge(x)] = (name[cw], 1); table[charge(tuple(-y for y in x))] = (name[cw], -1)
info = [(r, table.get(charge(r[3:]))) for r in roots]; assert len(table) == 30                                                                             # every root is named by what the forces see of it, and not by hand
def look(th):
    """th: the turn as eight numbers. Fermions are kept where the turn done twice is -1, the force's own fields where it is 1; where it is neither the field is cut"""
    net, cut, bend = dict.fromkeys(kinds, Q(0)), False, set()
    for r, k in info:
        p = sum(x * y for x, y in zip(th, r)) % 1; q = 2 * p % 1
        if q not in (0, Q(1, 2)): cut = True
        elif q == Q(1, 2) and k: net[k[0]] += Q(k[1] * (1 if p == Q(1, 4) else -1), 2 * dim[k[0]])
        elif p == Q(1, 2) and r[0].denominator == 1 and any(r[:3]) and any(r[3:]): bend.add("colour" if any(r[3:6]) else "weak")
    return tuple(net[k] for k in kinds), cut, tuple(sorted(bend))
twist = (Q(1),) + (Q(0),) * 7                                                                                                                                  # changes the sign of the 128 and of nothing else
def turns(four, step):
    for a in ([Q(1, 4), Q(3, 4)] if four else [Q(i, step) for i in range(step)]):
        for u, v, sg in itertools.product([Q(i, step) for i in range(step)], [Q(i, step) for i in range(step)], (0, 1)): yield tuple(x + sg * y for x, y in zip((a, a, a, u, u, u, v, v), twist))
for four in (False, True):
    seen = {}
    for th in turns(four, 8):
        n, cut, bend = look(th)
        if not cut and any(n): lead = next(x for x in n if x); key = (tuple(x if lead > 0 else -x for x in n), () if four else bend); seen[key] = seen.get(key, 0) + 1
    print("E8, %s: net families %s of every turn that done twice is nothing on the whole field, up to the name of the hand" % ("the four motions, flat" if four else "three directions as they are carried", " ".join(kinds)))
    for (n, bend), c in sorted(seen.items(), key=lambda x: (-len(set(x[0][0])) != -1, [-y for y in x[0][0]])): print("   %s  %-15s %s" % (" ".join("%3s" % y for y in n), "WHOLE" if len(set(n)) == 1 else "not whole", "" if four else "a letter with a direction stands as a bending: " + (", ".join(bend) or "none")))
cuts = {}
for th in (t for t in turns(False, 12) if t[3] == t[6]):
    n, cut, bend = look(th)
    if cut and n[0] and len(set(n)) == 1: key = (abs(n[0]), bend); cuts.setdefault(key, th)
print("If the turn done twice may be something, so that part of the field is cut away: whole families", "; ".join("%s, bendings %s" % (n, ", ".join(b) or "none") for n, b in cuts) or "none")
