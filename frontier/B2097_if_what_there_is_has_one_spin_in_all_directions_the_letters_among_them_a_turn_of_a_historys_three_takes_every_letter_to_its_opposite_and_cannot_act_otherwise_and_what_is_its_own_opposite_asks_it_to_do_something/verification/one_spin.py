"""One spin in all directions: D further ones, one of them a time; three of a history; two for each of N letters.  What does the turn of the history's three do to the letters?
Clifford's elements are products of Pauli's, so that every entry is 0, 1, -1, i or -i and all is exact.  A letter is put in by half of (its first element + i its second), and taken away by the other half.
1. The turn: what takes the three elements to their opposites and leaves the others, up to the sign that a turn over has on a spin, is the product of the three, and up to a number nothing else.  What it does to a product of k letters.
2. A thing that is its own opposite: is there one with a spin in all directions?  Then the turn is fixed up to a sign.  Done twice, with half a turn in m' planes of letters besides: for which m' is it nothing, and how many letters does it take over then?
3. The changes of places, as this line has them.   python3 one_spin.py"""
import itertools
import numpy as np
X, Y, Z, I = (np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]], [[1, 0], [0, 1]]))
def kron(ms):
    out = np.ones((1, 1), complex)
    for m in ms: out = np.kron(out, m)
    return out
def gammas(n):
    k = n//2; g = []
    for j in range(k): g += [kron([Z]*j + [X] + [I]*(k - j - 1)), kron([Z]*j + [Y] + [I]*(k - j - 1))]
    return g + [kron([Z]*k)]
def setting(D, N): g = gammas(D + 3 + 2*N); return [1j*g[0]] + g[1:D], [g[D], g[D + 1], g[-1]], g[D + 2:D + 2 + 2*N]          # the time has square -1
eq = lambda A, B: np.array_equal(np.round(2*A), np.round(2*B)); number = lambda M: eq(M, M[0, 0]*np.eye(len(M)))
def average(gs, M):
    for g in gs: M = (M + g @ M @ np.linalg.inv(g))/2
    return M
def opposite(gs):
    """B with B g* = s g B for all elements, s one sign: the map v -> B v* that the spin allows; its square B B* is a number"""
    n = len(gs[0]); rng = np.random.default_rng(2)
    for s in (1, -1):
        M = rng.integers(1, 9, (n, n)) + 0j
        for g in gs: M = (M + s*np.linalg.inv(g) @ M @ g.conj())/2
        if np.abs(M).max() > 1e-6: M = M/M.flat[np.abs(M).argmax()]; q = M @ M.conj(); return M, s, int(round((q[0, 0]/abs(q[0, 0])).real))
def own_opposite(D, N):
    """(is there a real thing, the turn done twice on it with nothing besides)"""
    far, near, let = setting(D, N); B, s, sq = opposite(far + near + let); T = near[0] @ near[1] @ near[2]; t = 1 if np.allclose(T @ B, B @ T.conj()) else -1; assert np.allclose(T @ B, t*B @ T.conj())
    return sq == 1, int(round((T @ T)[0, 0].real))*t                                                   # if T goes with the opposite only as i T, its square turns
def changes(N, D4=True):
    """forms with a direction and N letters: T does (-1)^(p + 1) to degree p and (-1)^(letters turned) to a product; the opposite takes p to 3 - p and the letters to the others; four divides D"""
    good = []
    for m in range(N + 1):
        stand = {(p, s) for p in range(4) for r in range(N + 1) for s in itertools.combinations(range(N), r) if (-1)**(p + 1)*(-1)**sum(i < m for i in s) == 1}
        if all((3 - p, tuple(i for i in range(N) if i not in s)) in stand for p, s in stand): good.append(m)
    return good
if __name__ == '__main__':
    for D, N in ((4, 5), (4, 3), (4, 4), (2, 5), (6, 2)):
        far, near, let = setting(D, N); T = near[0] @ near[1] @ near[2]; put = [(let[2*a] + 1j*let[2*a + 1])/2 for a in range(N)]; others = far + let
        turns = all(eq(T @ g, -g @ T) for g in others) and all(eq(T @ g, g @ T) for g in near); alone = number(average(others + near, np.random.default_rng(1).integers(1, 9, T.shape) + 0j))
        flat = np.eye(len(T))
        for g in let: flat = flat @ g
        hand = np.eye(len(T))
        for g in far: hand = hand @ g
        print('%d further, 3, %d letters: the product of the three turns them over: %s; nothing else does, up to a number: %s; every letter goes to its opposite: %s; so (-1)^k on k letters, times the hand of the further directions: %s' % (D, N, turns, alone, all(eq(T @ p, -p @ T) for p in put), number(T @ np.linalg.inv(hand @ flat))))
    print('things that are their own opposite, with a spin in all directions; the turn done twice, with nothing besides; and how many letters it may take over in all, so that done twice it is nothing:')
    for D in (4, 8):
        for N in range(1, 7 if D == 4 else 5):
            real, sq = own_opposite(D, N); print('   %d further, %d letters: %s' % (D, N, 'no such thing' if not real else 'done twice %+d; letters taken over: %s' % (sq, [N - m for m in range(N, -1, -1) if sq*(-1)**m == 1])))
    print('changes of places, four or eight further directions: the turn lets the opposite through if it takes over:', {N: changes(N) for N in (3, 4, 5, 6, 7)})
