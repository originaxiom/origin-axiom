"""M119: the mass that points somewhere. Exact matrices (0, 1, -1, i, -i); zeros of an arrow field on three ticks; the turned spaces of even dimension. No data. python3 arrow.py"""
import itertools
from fractions import Fraction as F
import numpy as np
s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]; I2 = np.eye(2); k = lambda *m: (lambda r: [r := np.kron(r, x) for x in m[1:]][-1] if len(m) > 1 else r)(m[0])
g4 = [k(s[0], I2), k(s[1], s[0]), k(s[1], s[1]), k(s[1], s[2])]; g5 = g4[0] @ g4[1] @ g4[2] @ g4[3]; g5 = g5 / (1 if np.allclose(g5 @ g5, np.eye(4)) else 1j)          # four wide directions, lengths all plus
G = [k(g, I2) for g in g4] + [k(g5, x) for x in s]; one = np.eye(8); eq = np.allclose
print("1. seven gammas:", all(eq(G[a] @ G[b] + G[b] @ G[a], 2 * (a == b) * one) for a in range(7) for b in range(7)), "| the turn on the spin in all seven alone, the product of three, done twice is", "minus one" if eq((G[4] @ G[5] @ G[6]) @ (G[4] @ G[5] @ G[6]), -one) else "one")
Gm = [k(g, I2) for g in G]; S = [k(one, x) for x in s]; T = 1j * Gm[4] @ Gm[5] @ Gm[6]; hand = k(g5, I2, I2); t = 1 if eq(T, hand) else -1 if eq(T, -hand) else 0
print("2. with the history's own spin: the turn is the wide four's hand, up to a sign:", t != 0, "| done twice it is one:", eq(T @ T, np.eye(16)), "| it goes with the three gammas:", all(eq(T @ g, g @ T) for g in Gm[4:]), "and against the four:", all(eq(T @ g, -g @ T) for g in Gm[:4]), "| so the law, with y to -y, changes its sign as a whole")
print("   a mass then changes its sign against the law when it is the same at y and -y, and keeps it when it is an arrow s.n with n(-y) = -n(y), since T leaves the s alone:", all(eq(T @ x, x @ T) for x in S), "| the arrow's mass goes with every gamma, so it makes everything heavy where n is not nothing:", all(eq(x @ g, g @ x) for x in S for g in Gm))
# where n = +y or -y: what is left solves (gamma_i -+ s_i) c = 0 for i = 1, 2, 3
for sign in (1, -1):
    M = np.vstack([Gm[4 + i] - sign * S[i] for i in range(3)]); u, w, vh = np.linalg.svd(M); N = vh[(w > 1e-9).sum():].conj().T; h = np.real(np.diag(N.conj().T @ hand @ N)); print("3. at a zero n = %sy: %d numbers are left, one wave of one hand (%+d); they are alone under the common turns of both spins: %s" % ("+" if sign > 0 else "-", N.shape[1], round(h[0]), all(eq((Gm[4 + i] @ Gm[4 + j] * .5 + S[i] @ S[j] * .5) @ N, 0) for i in range(3) for j in range(i))))
# 4. three ticks: the crystal Pbca, the arrow field (sin 4 pi x, sin 4 pi y, sin 4 pi z), its zeros with their signs
h = F(1, 2); ops = [((1, 1, 1), (0, 0, 0)), ((-1, -1, 1), (h, 0, h)), ((-1, 1, -1), (0, h, h)), ((1, -1, -1), (h, h, 0))]; ops += [(tuple(-a for a in r), tuple(-x for x in v)) for r, v in ops]; act = lambda o, p: tuple((a * x + v) % 1 for a, x, v in zip(o[0], p, o[1]))
pts, forms, direction, sp = set(itertools.product([F(i, 4) for i in range(4)], repeat=3)), 0, 0, []
while pts:
    p = min(pts); orb = {act(o, p) for o in ops}; pts -= orb; ind = (-1) ** int(sum(4 * x for x in p)); stab = [o for o in ops if act(o, p) == p]; inv = any(o[0] == (-1, -1, -1) for o in stab)
    if inv: sp.append(ind); forms += ind == -1; direction -= 3 * (ind == 1)                                    # the turn is the hand on forms, minus the hand with a direction; the hand at a zero is minus its sign
    else: assert len(stab) == 1; forms -= ind; direction -= 3 * ind
print("4. on three ticks: signs of the arrow field at the two special points %s; hands left over in all: forms %d, with a direction %d" % (sp, forms, direction))
# 5. the spaces that are turned over as a whole, spheres with opposite places made one: the Dirac spectrum there is (-1)^j (j + n/2), 2^(n/2) C(n + j - 1, j) times; its sum of signs is 2^(n/2) (1 + 1)^(-n)
for n in (2, 4, 6, 8): xi = F(2 ** (n // 2), 2 ** n) / 2; print("5. turned sphere of %d dimensions, the spin in all seven alone: one state's phase is one part in %d of a whole turn%s" % (n, xi.denominator, "; sixteen states: %s of a turn, thirty-two: %s | on a history with two special points, if both count alike: fifteen states %s of a turn, sixteen: %s" % (16 * xi, 32 * xi, 2 * 15 * xi, 2 * 16 * xi) if n == 8 else ""))
# 6. the turn's sign on a label: a direction of the history is taken over, a wide one is not; the net number is half the sum over the two points. And the changes that move a wide place: forms of degree 0 and 3 stand, with the sign (-1)^(degree + letters)
net = lambda label: F(1, 2) * 2 * label; print("6. net number of families, if the direction beside is one of the history: %d; if it is one of the wide four, each: %+d (a family with a wide direction, the other hand)" % (net(-1) * 3, net(1)))
wide = [(p, c) for p in (0, 3) for n in range(6) for c in itertools.combinations(range(5), n) if (p + n) % 2 == 0]; print("   changes that move a wide place and would stand: %d, of them without a charge under SU(5): %d" % (len(wide), sum(len(c) in (0, 5) for p, c in wide)))
