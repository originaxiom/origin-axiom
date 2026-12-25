"""Do the three waves of one hand stand in a ring that the tick turns? (SM seat, after B2076, on P-904.) Whole numbers and polynomials only. No value is compared with a measured one. python3 ring.py"""
import itertools
import numpy as np
import sympy as sp
# 1. the tick on the three directions, from the records alone: at the common point a, b are half-turns i, j; the tick does a -> ba, b -> a; its turn R takes i, j to what they become, and the closing map is minus R
def qm(x, y): a, b, c, d = x; e, f, g, h = y; return np.array([a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e])
i, j = np.array([0, 1, 0, 0]), np.array([0, 0, 1, 0]); c1, c2 = qm(j, i)[1:], i[1:]; R = np.array([c1, c2, np.cross(c1, c2)]).T; ONE = np.eye(3, dtype=int); tick = -R
V4 = [np.diag(d) for d in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]; G = [s * g for g in V4 for s in (1, -1)]                                  # what closes on three ticks: the records' half-turns, and T = minus one
cube = tick @ tick @ tick; print("1. the tick's cube on the directions is minus one:", (cube == -ONE).all(), "| it takes direction 1, 2, 3 to", [int(np.argmax(np.abs(tick[:, k]))) + 1 for k in range(3)], "| undone, to", [int(np.argmax(np.abs(tick.T[:, k]))) + 1 for k in range(3)])
det = lambda g: round(np.linalg.det(g))
def chi(l, g):
    """the character of the piece l at a proper turn, by 1 x l = (l + 1) + l + (l - 1)"""
    t, a, b = int(np.trace(g)), 1, int(np.trace(g))
    if l == 0: return 1
    for k in range(1, l): a, b = b, t * b - b - a
    return b
def pair(l, g): return (chi(l, det(g) * g) + chi(l + 1, det(g) * g)) * (1 - det(g))                                                                     # left half less right half of the kind (l, l + 1): x -> -x is one on the left and minus one on the right
forms = lambda g: int(sum(e * np.trace(m) for e, m in ((1, np.eye(1)), (-1, g), (1, det(g) * g), (-1, det(g) * np.eye(1)))))                            # 0-, 1-, 2-, 3-forms
kinds = {"the forms": forms, "three copies of the forms": lambda g: 3 * forms(g), "the forms with a direction": lambda g: forms(g) * int(np.trace(g)), "(1, 2)": lambda g: pair(1, g), "(2, 3)": lambda g: pair(2, g)}
def onring(f): return [sum(f(np.linalg.matrix_power(tick, k) @ g) for g in G) / 8 for k in range(3)]                                                      # the trace of the tick's k-th power on the waves that stand
print("2. on three ticks: net waves, and the trace of the tick and of two ticks on them (a ring of three: n, 0, 0; plain copies: n, n, n)")
for name, f in kinds.items(): print("   %-28s" % name, onring(f))
# 3. the three waves of the forms with a direction themselves: dx_k with e_k
E = [np.kron(ONE[k], ONE[k]) for k in range(3)]; tt = np.kron(tick, tick); M = np.array([[int(E[r] @ tt @ E[s]) for s in range(3)] for r in range(3)]); print("3. they stand:", all((np.kron(g, g) @ e == e).all() for g in G for e in E), "| the tick on them:", M.tolist(), "| undone:", np.round(np.linalg.inv(M)).astype(int).tolist(), "| once round is one:", (np.linalg.matrix_power(M, 3) == ONE).all())
# 4. what tells a history from its reverse on a ring: one mass by the place, one that passes a copy to the next
l = sp.symbols("l1:4", real=True); x, y = sp.symbols("x y", real=True); c = x + sp.I * y; S = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]]); A = sp.diag(*l); B = c * S + sp.conjugate(c) * S.T
d3 = sp.factor(sp.expand((A * A * B * A * B * B).trace() - (B * B * A * B * A * A).trace())); im = sp.expand(sp.im(sp.expand(c ** 3))); want = 2 * sp.I * (l[0] - l[1]) * (l[1] - l[2]) * (l[2] - l[0]) * im
print("4. three in a ring: the least trace that tells is", "+" if sp.expand(d3 - want) == 0 else "-" if sp.expand(d3 + want) == 0 else "NOT", "2i (l1 - l2)(l2 - l3)(l3 - l1) Im(c c c)")
A2 = sp.diag(*l[:2]); B2 = sp.Matrix([[0, sp.conjugate(c)], [c, 0]]); bad = [w for n in range(1, 9) for w in itertools.product((0, 1), repeat=n) if sp.expand(sp.prod([[A2, B2][g] for g in w], start=sp.eye(2)).trace() - sp.prod([[A2, B2][g] for g in w[::-1]], start=sp.eye(2)).trace()) != 0]
print("   two, there and back: words to length 8 that tell:", len(bad))
