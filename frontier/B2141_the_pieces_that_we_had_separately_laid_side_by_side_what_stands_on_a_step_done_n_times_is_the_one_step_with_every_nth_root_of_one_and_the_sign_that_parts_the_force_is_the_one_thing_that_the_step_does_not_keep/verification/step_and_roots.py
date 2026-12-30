"""Once, twice, three times.  Lists for the flat box (places, steps, faces, bodies) that go with the three screws, the turn x -> -x and the step of order three x1 -> x2 -> x3 -> x1.
What stands on the run done three times, sorted by the phase that the step gives it.  Exact modulo a prime with a cube root of one.  No length, no data.   python3 step_and_roots.py"""
import itertools, numpy as np
P = 1000003                                   # 3 divides P - 1
W = next(pow(g, (P - 1) // 3, P) for g in range(2, 50) if pow(g, (P - 1) // 3, P) != 1); assert pow(W, 3, P) == 1 != W
def rank(M):
    M = M.copy() % P; r = 0
    for c in range(M.shape[1]):
        k = np.nonzero(M[r:, c])[0]
        if len(k) == 0: continue
        k = k[0] + r; M[[r, k]] = M[[k, r]]; M[r] = M[r] * pow(int(M[r, c]), P - 2, P) % P; o = np.nonzero(M[:, c])[0]; o = o[o != r]; M[o] = (M[o] - np.outer(M[o, c], M[r])) % P; r += 1
        if r == len(M): break
    return r
def setup(n, off):
    """cells with coordinates in units of 1/(2n); a move is (permutation, signs, shifts in halves of the box)"""
    pts = [tuple(2 * k + off for k in p) for p in itertools.product(range(n), repeat=3)]; C = {d: [(p, D) for D in itertools.combinations(range(3), d) for p in pts] for d in range(4)}; I = {d: {c: i for i, c in enumerate(C[d])} for d in C}
    def go(cell, m):
        perm, sg, sh = m; p, D = cell; q = [0] * 3
        for i in range(3): q[perm[i]] = (sg[i] * p[i] + sh[perm[i]] * n - (2 if sg[i] < 0 and i in D else 0)) % (2 * n)
        im = [perm[i] for i in D]; s = int(np.prod([sg[i] for i in D])) if D else 1; s *= (-1) ** sum(im[a] > im[b] for a in range(len(im)) for b in range(a + 1, len(im))); return (tuple(q), tuple(sorted(im))), s
    def diff(d):
        M = np.zeros((len(C[d + 1]), len(C[d])), dtype=np.int64)
        for r, (p, D) in enumerate(C[d + 1]):
            for j, i in enumerate(D):
                E = tuple(k for k in D if k != i); q = list(p); q[i] = (q[i] + 2) % (2 * n); M[r, I[d][(tuple(q), E)]] += (-1) ** j; M[r, I[d][(p, E)]] -= (-1) ** j
        return M
    return C, I, go, [diff(d) for d in range(3)]
E3 = (0, 1, 2); SCREWS = [(E3, (1, -1, -1), (1, 1, 0)), (E3, (-1, 1, -1), (0, 1, 1)), (E3, (-1, -1, 1), (1, 0, 1))]; TURN = (E3, (-1, -1, -1), (0, 0, 0)); STEP = ((1, 2, 0), (1, 1, 1), (0, 0, 0))
def light(n, off, direction, moves):
    """moves: list of (move, factor); dimension of what goes with them, and what of it is light, by degree"""
    C, I, go, D = setup(n, off); m = 3 if direction else 1; B = []
    for d in range(4):
        N = len(C[d]) * m; rows = []
        for mv, fac in moves:
            A = np.zeros((N, N), dtype=np.int64)
            for c, cell in enumerate(C[d]):
                e, s = go(cell, mv)
                for v in range(m): A[I[d][e] * m + (mv[0][v] if direction else 0), c * m + v] = s * (mv[1][v] if direction else 1) * fac % P
            rows.append((A - np.eye(N, dtype=np.int64)) % P)
        M = np.vstack(rows); R = M % P; piv = []; r = 0                                                  # kernel
        for c in range(N):
            k = np.nonzero(R[r:, c])[0]
            if len(k) == 0: continue
            k = k[0] + r; R[[r, k]] = R[[k, r]]; R[r] = R[r] * pow(int(R[r, c]), P - 2, P) % P; o = np.nonzero(R[:, c])[0]; o = o[o != r]; R[o] = (R[o] - np.outer(R[o, c], R[r])) % P; piv.append(c); r += 1
        free = [c for c in range(N) if c not in set(piv)]; K = np.zeros((N, len(free)), dtype=np.int64)
        for j, f in enumerate(free): K[f, j] = 1; K[piv, j] = (-R[:len(piv), f]) % P
        B.append(K)
    dims = [b.shape[1] for b in B]; rk = [rank(np.kron(D[d], np.eye(m, dtype=np.int64)) @ B[d] % P) if dims[d] else 0 for d in range(3)]
    return dims, [dims[d] - (rk[d] if d < 3 else 0) - (rk[d - 1] if d else 0) for d in range(4)]
if __name__ == "__main__":
    S = [(s, 1) for s in SCREWS]
    for off, what in ((0, "points are places"), (1, "points are middles")):
        for dr in (False, True):
            print("%s, %s" % (what, "with a direction" if dr else "plain")); print("   three times, turn    :", light(2, off, dr, S + [(TURN, 1)]))
            for k in range(3): print("   once, phase w^%d, turn :" % k, light(2, off, dr, S + [(TURN, 1), (STEP, pow(W, k, P))]))
            print("   the turn with a minus :", light(2, off, dr, S + [(TURN, P - 1)]), " (the other of the two that the run done an even number of times holds)")
    g, s = SCREWS[0], STEP; print("the step carries screw 1 into screw", [i + 1 for i in range(3) if tuple(SCREWS[i][1]) == tuple(np.array(g[1])[[s[0].index(j) for j in range(3)]])], "so a sign that is plus on one and minus on two is carried into another sign")
