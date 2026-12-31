"""WHO_PULLS_WHOM, section 3: the waves of matter laid in, with three families told apart by the three signs of two records, in made-up closed rooms (points joined at random, a sign for each record on each join).
A letter of the two carries one of the signs, sigma. Is the doublet, over all pairs of families, tighter than its coloured partner, and which families pair?   python3 who_lies_alike.py      --control: only a Q with the u of its own family may pair"""
import sys
import numpy as np
OWN = "--control" in sys.argv; rng = np.random.default_rng(23); N = 24; S = [(1, 0), (0, 1), (1, 1)]; sigma = (1, 0); plus = lambda s, t: ((s[0] + t[0]) % 2, (s[1] + t[1]) % 2)
def room():
    W = np.triu(rng.random((N, N)) * (rng.random((N, N)) < .2), 1); W[np.arange(N - 1), np.arange(1, N)] += .3; P = rng.integers(0, 2, (2, N, N))
    def law(t): H = -W * (-1.) ** (t[0] * P[0] + t[1] * P[1]); H = H + H.T; return H + np.diag((W + W.T).sum(1))
    return {t: law(t) for t in [(0, 0)] + S}
def contest(R, m):
    low = {t: np.linalg.eigh(H)[1][:, 0] for t, H in R.items()}; G0, G = (np.linalg.inv(R[t] + m * np.eye(N)) for t in ((0, 0), sigma)); Q = [low[plus(s, sigma)] for s in S]; u = [low[s] for s in S]; e = u
    J = lambda x, y: x ** 2 @ G0 @ y ** 2; f = [a * b for a, b in zip(u, Q)]; K = lambda i, j: f[i] @ G @ f[j]; D = np.zeros((9, 9)); at = lambda i, j: 3 * i + j
    for i in range(3):
        for j in range(3): D[at(i, j), at(i, j)] += 14 / 5 * J(Q[i], u[j]); D[at(i, j), at(j, i)] += 2 * K(i, j)
    if OWN: D = D[np.ix_([0, 4, 8], [0, 4, 8])]
    two = [(i, j) for i in range(3) for j in range(i, 3)]; T = np.zeros((15, 15))
    for a, (i, j) in enumerate(two):
        T[a, a] = 14 / 5 * J(Q[i], Q[j])
        for p, q in {(i, j), (j, i)}: T[a, 6 + at(p, q)] = T[6 + at(p, q), a] = (2 * np.sqrt(2) if i == j else 2) * K(p, q)
    for i in range(3):
        for j in range(3): T[6 + at(i, j), 6 + at(i, j)] = 4 / 5 * J(u[i], e[j])
    w, v = np.linalg.eigh(D); return w[-1], np.linalg.eigvalsh(T)[-1], v[:, -1]
good = True; rooms = [room() for _ in range(300)]
for m in (1e-4, 1e-2, 1e-1, 1.):
    win = cross = 0
    for R in rooms:
        d, t, v = contest(R, m); win += d > t
        if not OWN: cross += v[3 * 1 + 2] ** 2 + v[3 * 2 + 1] ** 2 > .9
    if m == 1e-4: good = win == len(rooms)
    print("at a square of the motion of %-6g the doublet is tighter than its coloured partner in %3d of %d rooms%s" % (m, win, len(rooms), "" if OWN else " | in %3d the pair is Q of the one with u of the other of the two families whose own sign is not sigma" % cross))
print("so where the wave without weight leads, the doublet always wins:", "yes" if good else "no"); sys.exit(0 if good else 1)
