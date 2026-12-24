"""Which phases can the moves' lifts at the common point take? L -> x u_L, P -> y u_P, R = P L P^-1, u in SU(2). The relations of GL(2, Z): the adds' own, L R^-1 L = R^-1 L R^-1; the full turn (L R^-1 L)^4 = 1; the swap twice, P P = 1; and P R P^-1 = L.
x, y in 48ths of a turn. First with the adds' own relation exact and the swap's square allowed a sign; then with a sign allowed there too."""
import itertools
import numpy as np
r = 2 ** -0.5; I = np.array([[1j, 0], [0, -1j]]); J = np.array([[0, 1], [-1, 0]], complex); K = I @ J; E = np.eye(2)
uP = (I + J) * r
def lift(ia, ib):
    for w in itertools.product((0, 1, -1), repeat=4):
        n = np.linalg.norm(w)
        if n: q = (w[0] * E + w[1] * I + w[2] * J + w[3] * K) / n
        if n and np.allclose(q @ I @ q.conj().T, ia) and np.allclose(q @ J @ q.conj().T, ib): return q
uL = lift(I, J @ I); assert np.allclose(uP @ I @ uP.conj().T, J) and np.allclose(uP @ J @ uP.conj().T, I)                  # L: a -> a, b -> b a;  P: a <-> b
e = lambda k: np.exp(2j * np.pi * k / 48); inv = np.linalg.inv; is_ = lambda M, c: np.allclose(M, c * E)
def signs(x, y):
    L, P = e(x) * uL, e(y) * uP; R = P @ L @ inv(P); T = L @ inv(R) @ L; braid = T @ inv(inv(R) @ L @ inv(R)); full = np.linalg.matrix_power(T, 4); sq = P @ P; back = P @ R @ inv(P) @ inv(L)
    f = lambda M: 1 if is_(M, 1) else -1 if is_(M, -1) else 0
    return f(braid), f(full), f(sq), f(back), T
def phase(x, y, n, s): return (n * x + s * y) % 48 / 48
S = lambda th, b: sum(int(np.sign(np.round(np.sin(2 * np.pi * (th + t * b)), 9))) for t in (1, -1))
def table(ok):
    out = {}
    for x, y in ok:
        L, P = e(x) * uL, e(y) * uP; runs = {'odd size': 0, 'even size': 0}; tot = dict(runs)
        for n in range(1, 8):
            for bits in itertools.product((0, 1), repeat=n):
                s = sum(bits)
                if s % 2 == 0: continue
                M = E
                for b in bits: M = M @ L @ (P if b else E)
                ev = np.angle(np.linalg.eigvals(M)) / (2 * np.pi); h = sum(int(np.sign(np.round(np.sin(2 * np.pi * t), 9))) for t in ev); k = 'odd size' if n % 2 else 'even size'; tot[k] += 1; runs[k] += h != 0
        out.setdefault((signs(x, y)[2], tuple('%d of %d' % (runs[k], tot[k]) for k in runs)), []).append((x, y))
    return out
grid = list(itertools.product(range(48), repeat=2)); A = [(x, y) for x, y in grid if (lambda s: s[0] == 1 and s[1] != 0 and s[2] != 0 and s[3] == 1)(signs(x, y))]
print('the adds\' own relation exact: %d pairs; phases of L in 48ths %s, of P %s' % (len(A), sorted({x for x, y in A}), sorted({y for x, y in A})))
for (sq, h), v in sorted(table(A).items()): print('   swap twice = %+d: runs with a hand, up to seven adds, odd and even size: %s; %d pairs' % (sq, h, len(v)))
B = [(x, y) for x, y in grid if (lambda s: 0 not in s[:3] and s[3] == 1)(signs(x, y))]
print('a sign allowed there too: %d pairs; phases of L %s, of P %s' % (len(B), sorted({x for x, y in B}), sorted({y for x, y in B})))
for (sq, h), v in sorted(table([p for p in B if p not in A]).items()): print('   the new ones, swap twice = %+d: hands on %s; %d pairs' % (sq, h, len(v)))
T = [(x, y) for x, y in grid if signs(x, y)[:4] == (1, 1, 1, 1)]
print('every relation exact, a true representation of GL(2, Z): %d pairs %s; the half turn (L R^-1 L)^2 is %s; the phase of a run with an odd number of swaps, up to seven adds: %s of a turn' % (len(T), T, sorted({1 if is_(signs(x, y)[4] @ signs(x, y)[4], 1) else -1 if is_(signs(x, y)[4] @ signs(x, y)[4], -1) else 0 for x, y in T}),
      sorted({phase(x, y, n, s) for x, y in T for n in range(1, 8) for s in range(1, n + 1, 2)})))
