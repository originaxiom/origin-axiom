"""WHAT_THE_FORCE_CANNOT_GIVE.md, sections 4 and 5: a scalar that is made as matter is, letters with a direction of the history beside. Three ticks, the sign that two letters carry. What of it stands, may it touch matter, and which tables of masses does the law allow? No data. python3 a_letter_with_a_direction.py"""
import itertools
import numpy as np
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; one = np.eye(2, dtype=complex); eps = np.array([[0, 1], [-1, 0]], complex); A = 0                 # the sign on the records is that of the first direction
chi = [(1, -1, -1), (-1, 1, -1), (-1, -1, 1)]; mulc = lambda x, y: tuple(i * j for i, j in zip(x, y)); triv = (1, 1, 1)
print("scalars that are functions: k letters, with a direction or with nothing beside; the turn takes a letter to minus itself and a direction too, and has no sign of its own on the field")
for k in range(6):
    for name, labels, t in (("nothing", [triv], 1), ("a direction", chi, -1)):
        if t * (-1) ** k != 1: continue
        left = {}
        for P in itertools.combinations(range(5), k):
            c, w = sum(x < 3 for x in P), sum(x > 2 for x in P); sg = chi[A] if w % 2 else triv
            for l in labels:
                if mulc(l, sg) == triv: left[(c, w)] = left.get((c, w), 0) + 1
        print("  %d letter%s beside: %-12s stand: %s" % (k, "s," if k != 1 else ", ", name, ", ".join("%d with %d coloured and %d weak" % (n, c, w) for (c, w), n in sorted(left.items())) or "none"))
# light matter: direction i, and a wave X in (spin along the history) x (own spin), written as X eps; without the sign X = sigma_i, with it the product with sigma_A
wave = lambda i, sign: s[i] @ (s[A] if sign else one) @ eps
lev = lambda a, b, c: (a - b) * (b - c) * (c - a) / 2
def coupling(c, M, i, N, j, k):
    """the four ways in which two pieces of matter with directions i, j and a scalar with direction k can meet for a mass in all seven directions, if the law hears no turn of space and none of the own spin with the directions"""
    f = lambda K: complex(np.einsum("ab,cd,ac,bd->", M, N, eps, K))
    return f(eps) * lev(i, j, k) if c == 0 else {1: f(s[k] @ eps) * (i == j), 2: f(s[j] @ eps) * (i == k), 3: f(s[i] @ eps) * (j == k)}[c]
def table(c, left, right, tens): return np.array([[coupling(c, wave(i, left), i, wave(j, right), j, A) + (coupling(c, wave(j, right), j, wave(i, left), i, A) if tens else 0) for j in range(3)] for i in range(3)])
U, D, E = [table(c, 1, 0, True) for c in range(4)], [table(c, 1, 0, False) for c in range(4)], [table(c, 0, 1, False) for c in range(4)]      # Q with u: a ten with a ten, both orders; Q with d; e with L
rk = lambda T: np.linalg.matrix_rank(np.array([x.ravel() for x in T]), tol=1e-9); print("numbers that the law leaves: u-kind %d, d- and e-kinds together %d" % (rk(U), rk([np.concatenate([x, y]) for x, y in zip(D, E)])))
show = lambda T: "; ".join(" ".join("%3s" % ("0" if abs(z) < 1e-9 else "%g" % z.real) for z in r) for r in T); print("the table of the u-kind, up to one number: [%s]" % show(U[2] / 2))
rng = np.random.default_rng(5); z = lambda n: rng.normal(size=n) + 1j * rng.normal(size=n); sv = lambda M: np.linalg.svd(M, compute_uv=False); com = same = spread = 0
for _ in range(500):
    b = z(4); Md, Me = sum(x * y for x, y in zip(b, D)), sum(x * y for x, y in zip(b, E)); H, K = U[2] @ U[2].conj().T, Md @ Md.conj().T; com = max(com, np.abs(H @ K - K @ H).max() / np.abs(H @ K).max()); same = max(same, np.abs(sv(Md) - sv(Me)).max()); spread += min(sv(Md)[0] / sv(Md)[1], sv(Md)[1] / sv(Md)[2]) > 1.05
print("whatever the numbers are (500 tries): masses of the u-kind %s; the d- and the e-kinds have the same three (off by %.0e); three different ones in %d of 500; what the two tables leave when undone in turn: %.0e" % (np.round(sv(U[2]) / sv(U[2])[0], 6) + 0., same, spread, com))
Pq = np.array([[1, 0, 0], [0, 0, -1], [0, -1, 0]]); print("why: the quarter turn about the doublet's direction, 2 to -3 and 3 to -2, goes with every table:", all(np.allclose(Pq @ T @ Pq, T) for T in U + D))
