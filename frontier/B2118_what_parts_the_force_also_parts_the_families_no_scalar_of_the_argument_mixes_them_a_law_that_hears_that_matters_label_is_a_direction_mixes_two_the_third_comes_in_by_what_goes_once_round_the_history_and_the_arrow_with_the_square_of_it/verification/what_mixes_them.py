"""What can mix the three families on three ticks? Main's second computation of sm3's five pages (B2118); by other code and by another road, neither sm3's nor the SM seat's programs opened. Data-free.
Light matter on three ticks is a constant form times a label that the two records leave alone together. Two letters of the five carry the sign, so Q and L carry it and u, d, e do not.
Without it (u, d, e): dx_j e_j. With it, the axis being step 1 (Q, L): vol e_1, dx_3 e_2, dx_2 e_3. The doublet carries it and sits on dx_1.
--control takes the sign off the force's heavy waves; then the loop is nothing and the program says so and ends with 1."""
import itertools, math, sys
from fractions import Fraction as Q
import numpy as np
CONTROL = '--control' in sys.argv; rng = np.random.default_rng(7)

print('1. the history of three ticks and the two ways to turn it over')
# motions of space as (diagonal of signs, shift): a, b are screws; a turn-over is minus one, or minus one after a shift that the screws keep
a, b = ((-1, 1, -1), (Q(-1, 2), Q(1, 2), Q(0))), ((-1, -1, 1), (Q(0), Q(-1, 2), Q(-1, 2)))
mul = lambda g, h: (tuple(x * y for x, y in zip(g[0], h[0])), tuple(s * t + u for s, t, u in zip(g[0], h[1], g[1])))
T = ((-1, -1, -1), (Q(0),) * 3); mod1 = lambda g: (g[0], tuple(x % 1 for x in g[1]))
def slides(T, a, b):
    out = {}
    for g in (a, b, mul(a, b)):
        m = mod1(mul(T, g)); k = m[0].index(-1); assert m[0].count(-1) == 1; along = [i for i in range(3) if i != k and m[1][i] != 0]; assert len(along) == 1 and m[1][along[0]] == Q(1, 2); out[k + 1] = along[0] + 1
    return out
one = slides(T, a, b); swap23 = lambda g: (tuple(g[0][i] for i in (0, 2, 1)), tuple(g[1][i] for i in (0, 2, 1))); two = slides(swap23(T), swap23(a), swap23(b))
print('   the mirror across step k slides along step:', one, '| after a quarter turn about step 1:', two)
nxt = one; assert sorted(nxt.values()) == [1, 2, 3] and all(nxt[k] != two[k] for k in (1, 2, 3))

print('2. what one way round by a mirror does to a step: the sum over all ways, in closed form')
def tsum(N):                                                  # 2 Re sum 1/z^2 over z = (m + 1/2) + i n, summed over squares, plus nothing: with the lattice a square the order does no harm once each square is whole
    m = np.arange(-N, N) + 0.5; n = np.arange(-N, N + 1); z = m[:, None] + 1j * n[None, :]; w = np.ones(n.size); w[0] = w[-1] = 0.5
    return 2 * float(((1 / z**2).real * w[None, :]).sum())
closed = math.gamma(0.25)**4 / (4 * math.pi); t = tsum(1500); print('   t = %.6f by the sum (3000 x 3000), Gamma(1/4)^4/(4 pi) = %.6f' % (t, closed)); assert abs(t - closed) < 2e-5

print('3. the loop: a wave of the force given off by one leg, taken up by the other, once round by a mirror')
X, Y, Z, E = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex)
k3 = lambda *m: np.kron(np.kron(m[0], m[1]), m[2]); g = [k3(X, E, E), k3(Y, E, E), k3(Z, X, E), k3(Z, Y, E), k3(Z, Z, X), k3(Z, Z, Y), k3(Z, Z, Z)]          # seven that anticommute; the first three are the history's
assert all(np.allclose(p @ q + q @ p, 2 * (i == j) * np.eye(8)) for i, p in enumerate(g) for j, q in enumerate(g))
def loop(term, signs):
    out = np.zeros((8, 8), complex)
    for k in (1, 2, 3):                                        # mirror across step k: nothing across it, -t along the slide, +t beside
        s = [0.0] * 3; s[nxt[k] - 1] = -closed; s[({1, 2, 3} - {k, nxt[k]}).pop() - 1] = closed
        inner = sum(s[i] * g[i] @ term @ g[i] for i in range(3))
        out += signs[k - 1] * sum((-1 if A == k - 1 else 1) * g[A] @ inner @ g[A] for A in range(7))                  # the force's wave comes back with its part across the mirror turned round
    return out
axis = 1; signs = (1, 1, 1) if CONTROL else tuple(1 if k == axis else -1 for k in (1, 2, 3)); res = {}
for name, terms in (('no step', [np.eye(8)] * 3), ('one step', g[:3]), ('two steps', [g[1] @ g[2], g[2] @ g[0], g[0] @ g[1]]), ('three', [g[0] @ g[1] @ g[2]] * 3)):
    row = []
    for m in terms:
        o = loop(m, signs); c = (np.trace(m.conj().T @ o) / np.trace(m.conj().T @ m)).real; assert np.allclose(o, c * m, atol=1e-9); row.append(c / closed)
    res[name] = [float(round(x, 9) + 0.0) for x in row]; print('   %-9s in units of t, for steps 1 (the axis), 2, 3: %s' % (name, res[name]))
if CONTROL: print('CONTROL: without the sign on the heavy waves the loop is nothing:', all(abs(x) < 1e-9 for v in res.values() for x in v)); sys.exit(1)
assert res['no step'] == res['three'] == [0, 0, 0] and [abs(x) for x in res['one step']] == [0, 12, 12] and [abs(x) for x in res['two steps']] == [0, 20, 20]
assert res['one step'][1] == -res['one step'][2] and res['two steps'][1] == -res['two steps'][2] and res['one step'][1] * res['two steps'][1] < 0

print('4. how strongly, by letters: the twelve waves that carry the sign, between the two legs of a doublet of the five')
C5 = {'10': Q(18, 5), '5bar': Q(12, 5), '5': Q(12, 5)}; C = lambda c3, c2, y: Q(c3) + Q(c2) + Q(3, 5) * Q(y)**2
F43, F34 = Q(4, 3), Q(3, 4); SM = {'Q': ('10', C(F43, F34, Q(1, 6))), 'u': ('10', C(F43, 0, Q(2, 3))), 'e': ('10', C(0, 0, 1)), 'd': ('5bar', C(F43, 0, Q(1, 3))), 'L': ('5bar', C(0, F34, Q(1, 2))), 'H': ('5', C(0, F34, Q(1, 2)))}
own = {k: C5[r] - c for k, (r, c) in SM.items()}; between = {k: (own['H'] - own[l] - own[r]) / 2 for k, l, r in (('d', 'Q', 'd'), ('u', 'Q', 'u'), ('e', 'L', 'e'))}
print('   on one leg alone:', {k: str(v) for k, v in own.items()}, '| between the legs:', {k: str(v) for k, v in between.items()}); assert [between[k] for k in 'due'] == [Q(-1, 2), Q(-1), Q(-3, 2)]

print('5. the tables of the families, for laws taken at random')
# a law at a place that hears nothing but a turn of everything together: the table M(j, k), j the wave of Q, k the wave of u (or d), is an invariant of their forms, their labels and the doublet's step
e = np.eye(3); vol = 'vol'
left = [(None, e[0]), (e[2], e[1]), (e[1], e[2])]; right = [(e[j], e[j]) for j in range(3)]; h = e[0]; eps = np.zeros((3, 3, 3))
for p in itertools.permutations(range(3)): eps[p] = np.linalg.det(np.eye(3)[list(p)])
def terms(x, l, y, r, h):                                       # all joint invariants that are linear in each: x, l the form and label of Q's wave (x is None for the volume), y, r those of the other, h the doublet's step
    if x is None: V = [l, y, r, h]; return [V[a0] @ V[b0] * (V[c0] @ V[d0]) for (a0, b0), (c0, d0) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))]
    V = [x, l, y, r, h]; out = []
    for i, j in itertools.combinations(range(5), 2): u = [n for n in range(5) if n not in (i, j)]; out.append((V[i] @ V[j]) * np.einsum('abc,a,b,c', eps, *[V[n] for n in u]))
    return out
def table(hears):
    cv, cs = rng.normal(size=3) + 1j * rng.normal(size=3), rng.normal(size=10) + 1j * rng.normal(size=10); M = np.zeros((3, 3), complex)
    if not hears: cv = np.array([0, cv[1], 0]); keep = [n for n, ij in enumerate(itertools.combinations(range(5), 2)) if ij == (1, 3)]; cs = np.array([c if n in keep else 0 for n, c in enumerate(cs)])   # the label joined with the label and with nothing else
    for j, (x, l) in enumerate(left):
        for k, (y, r) in enumerate(right): v = terms(x, l, y, r, h); M[j, k] = np.dot(cv if x is None else cs, v)
    return M
S = np.array([[1, 0, 0], [0, 1, -1], [0, 1, 1]]) / np.array([1, 2**.5, 2**.5])[:, None]
Mix = lambda M: M @ M.conj().T
for hears in (False, True):
    U, W = Mix(table(hears)), Mix(table(hears)); off = max(abs(U[0, 1]), abs(U[0, 2]), abs(U[1, 2])); r = [S @ A @ S.T for A in (U, W)]; alone = max(abs(A[2, i]) for A in r for i in (0, 1)); two = min(abs(A[0, 1]) for A in r)
    print('   the law %s the label: between unlike families %.1e; for Q in the frame axis, difference, sum: the third with the others %.1e, the first two %.1e' % ('hears' if hears else 'does not hear', off, alone, two))
    if hears: assert alone < 1e-12 < 1e-3 < two
    else: assert off < 1e-12

print('   on a curved history that is its own reverse: the reversal gives back the size and one bending as they are and turns the other bending over; with the sign the step (either way), one bending, and one bending turned over')
for step in (1, -1):
    L3, R3 = np.array([step, 1, -1]), np.array([1, 1, -1]); ok = (np.outer(L3, R3) * step) == 1; lone = [(j, k) for j in range(3) for k in range(3) if ok[j, k] and ok[j].sum() == 1 and ok[:, k].sum() == 1]; assert ok.sum() == 5 and len(lone) == 1
    print('   the step %s: what a law can join' % ('stays' if step == 1 else 'is turned over'), ok.astype(int).tolist(), '| alone: bending %d with bending %d' % (lone[0][0], lone[0][1]))
print('6. the arrow: the determinant of what two tables leave when undone in turn')
J = lambda A, B: abs(np.linalg.det(A @ B - B @ A))
def power(kind):
    U0, D0, xu, xd = table(True), table(True), rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)), rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); y = []
    P = np.diag([0, 1.0, -1.0])
    for q in (1e-3, 1e-4): du, dd = (q * xu, q * xd) if kind == 'chance' else (q * P @ U0, 2 * q * P @ D0); y.append(J(Mix(U0 + du), Mix(D0 + dd)))
    return math.log(y[0] / y[1]) / math.log(10)
pw = {k: [power(k) for _ in range(5)] for k in ('chance', 'loop')}; print('   without anything added: %.1e; with something of the size q it goes like q to the power' % J(Mix(table(True)), Mix(table(True))), {k: ['%.2f' % x for x in v] for k, v in pw.items()})
assert all(abs(x - 2) < 0.05 for v in pw.values() for x in v)
