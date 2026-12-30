"""M184: which counts are kept, which can be made by gravity's twist or the force's, and does an uneven closed space make things of one hand on its way to an even one?   python3 what_is_left.py"""
import itertools
import numpy as np
import sympy as sp
# 1. a family: ten, five-bar, neutral; states of each; how many of each one twist of gravity and one of the force makes
states = {"ten": 10, "five-bar": 5, "neutral": 1}; gravity = sp.Matrix([1, 1, 1]); force = sp.Matrix([3, 1, 0]); n = sp.Matrix([10, 5, 1])
h1, h2 = sp.symbols("h1 h2"); q = sp.Matrix(sp.symbols("q10 q5 q1"))
eq = [2 * q[0] + h1, q[0] + q[1] + h2, q[1] + q[2] + h1, h1 + h2]                                                                       # u-weights ten ten five; d- and e-weights ten five-bar five-bar; the neutral ones' with the five; the two that give weight are opposites
sol = sp.solve(eq, [q[1], q[2], h1, h2], dict=True)[0]; L = sp.Matrix([1, sol[q[1]] / q[0], sol[q[2]] / q[0]])
print("1. counts that stay once there are weights: one, with", dict(zip(states, L)))
print("   gravity's twist makes of it", sum(L[i] * n[i] * gravity[i] for i in range(3)), "in a family, the force's twist", sum(L[i] * force[i] for i in range(3)), "; without the neutral one gravity's makes", sum(L[i] * n[i] * gravity[i] for i in range(2)))
print("   the neutral one's own weight changes it by", 2 * L[2], "; what each twist makes of matter as such:", sum(n[i] * gravity[i] for i in range(3)), "and", sum(force), "(so that count is not kept)")
# is it the only combination, and is it untouched by both, for whole families alone?
print("   other mixtures of the three that both twists leave at nothing:", [tuple(v) for v in sp.Matrix([[n[i] * gravity[i] for i in range(3)], list(force)]).nullspace()][0], "times any number")
# 2. waves of the plain spin that go through nought between an uneven closed space and the even one
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
def J(j):
    m = np.arange(j, -j - 1, -1); p = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1); return [(p + p.T) / 2 + 0j, (p - p.T) / 2j, np.diag(m) + 0j]
def crossed(a, top):
    k = sum(x * x for x in a) / (4 * a[0] * a[1] * a[2]); t = 0; last = 0
    for w in range(1, top + 1):
        j = w / 2; e = np.linalg.eigvalsh(sum(np.kron(s[i], J(j)[i]) / a[i] for i in range(3)) + k * np.eye(2 * (w + 1))); d = w - int(np.sum(e < -1e-9)); t += (w + 1) * d; last = d
    return t, last
def book(l): return sum(p + q for p in range(1, 400) for q in range(1, 400) if 16 * p * q * l * l + 4 * (p - q)**2 < l**4 - 1e-9)       # Hitchin 1974, one length stretched by l
print("2. one length stretched: waves gone through nought | the books' condition | the smooth part (l l - 1)^2 / 12")
for l in (3.9, 4.1, 6., 8.3, 10.7): t, last = crossed((1, 1, l), 60); print("   %-5s %6d %6d %10.1f   %s" % (l, t, book(l), (l * l - 1)**2 / 12, "all counted" if last == 0 else "more above"))
print("   three unlike lengths, as gravity leaves them:", {a: crossed(a, 60) for a in ((1., 1.5, 7.), (1., 2., 10.), (1., 3., 3.2), (1., 1., .2))})
print("   the same with the hand of space turned over: as many, the other way (the step goes to its opposite)")
