"""What B2097's two theorems hang on (sm3's hostile reading, M57, made again by main with its own program).  Exact: signs, and matrices with entries 0, 1, -1, i, -i.
1. Asked only to leave the law of what moves standing, how free is the turn on the letters?  Asked besides to go with every turn of the letters' directions, or with their elements, one sign for all?
2. "Every letter over" and "none over" differ by the product of the letters' directions: is that a move of their own force?
3. Which of the things with a spin in all directions is its own opposite, for one, three, five or seven directions turned: alone; with the turned directions' own spin beside; and both if the opposite may treat the letters' directions with the other sign?
4. How many waves on three ticks: of the least thing, with the history's own spin beside, with a direction as well?
5. The first proof of theorem 2 with letters as mere names; the force that the letters' own turns leave.   python3 its_own_opposite.py"""
import itertools
import numpy as np
from one_spin import X, Y, Z, gammas, setting, eq
def commuting(gs, signs):
    """how many independent M with M g = s g M for all (g, s): the averaging map takes each unit matrix to a sum of unit matrices, and its rank is its trace, since done twice it is itself"""
    n = len(gs[0]); inv = [np.linalg.inv(g) for g in gs]; tr = 0
    for i in range(n):
        for j in range(n):
            M = np.zeros((n, n), complex); M[i, j] = 1
            for g, h, s in zip(gs, inv, signs): M = (M + s*g @ M @ h)/2
            tr += M[i, j]
    assert abs(tr.imag) < 1e-9 and abs(tr.real - round(tr.real)) < 1e-9; return int(round(tr.real))
def free(N, D=4):
    """ways to turn the three over: asked of the elements of the seven directions alone (with the three and against the four, or the other way round); to go besides with every turn of the letters' directions; to go besides against each of their elements"""
    far, near, let = setting(D, N); base = far + near; s = [-1]*len(far) + [1]*3; o = [-x for x in s]; turns = [let[i] @ let[i + 1] for i in range(2*N - 1)]; ones = [1]*len(turns)
    return commuting(base, s) + commuting(base, o), commuting(base + turns, s + ones) + commuting(base + turns, o + ones), commuting(base + let, s + [-1]*2*N)
def none_over(N, D=4):
    """T times the product of the letters' elements: does it leave every letter, and still turn the three over; and is that product half a turn in the plane of each letter, so a move of their own turns?"""
    far, near, let = setting(D, N); T = near[0] @ near[1] @ near[2]; W = np.eye(len(T), dtype=complex); half = W
    for g in let: W = W @ g
    for a in range(N): half = half @ (let[2*a] @ let[2*a + 1])
    S = T @ W; put = [(let[2*a] + 1j*let[2*a + 1])/2 for a in range(N)]; return all(eq(S @ p, p @ S) for p in put) and all(eq(S @ g, -g @ S) for g in far) and all(eq(S @ g, g @ S) for g in near) and eq(half, W)
def opposite_sign(sq, real, other=()):
    """elements given by their squares and by whether their matrix is its own conjugate (+1) or minus it (-1), an odd number of them.  B with B g* = s g B for all, -s for the other ones, is the product of those with one reality;
    the sign of B B* is the product of their realities and squares, times (-1)^(m (m - 1)/2)"""
    r = [-x if i in other else x for i, x in enumerate(real)]; out = set()
    for want in (1, -1):
        S = [i for i, x in enumerate(r) if x == want]; m = len(S); v = (-1)**(m*(m - 1)//2)
        for i in S: v *= sq[i]*real[i]
        out.add(v)
    return out
def thing(turned, N, D=4):
    """[alone, with the turned directions' own spin beside, and both with the other sign for the letters' directions]"""
    n = D + turned + 2*N; real = [1 if i % 2 == 0 else -1 for i in range(n - 1)] + [1]; sq = [1]*n; real[0], sq[0] = -1, -1              # the time: i times the first
    own = opposite_sign([1]*turned, [1 if i % 2 == 0 else -1 for i in range(turned - 1)] + [1]) if turned > 1 else {1}; (o,) = own; a, b = opposite_sign(sq, real), opposite_sign(sq, real, range(D + turned, n)); (x,), (y,) = a, b
    return x, x*o, y, y*o
def by_matrices(turned, N, D=4):
    """the same sign found in the matrices, for a check"""
    g = gammas(D + turned + 2*N); g[0] = 1j*g[0]; n = len(g[0]); rng = np.random.default_rng(3)
    for s in (1, -1):
        M = rng.integers(1, 9, (n, n)) + 0j
        for h in g: M = (M + s*np.linalg.inv(h) @ M @ h.conj())/2
        if np.abs(M).max() > 1e-6: q = M @ M.conj(); return int(np.sign(q[0, 0].real))
def waves():
    """three ticks: the flat space of the three half turns.  A thing has as many waves as constants that all its turns leave: the spin; the spin beside a spin; and a direction as well"""
    q = [1j*X, 1j*Y, 1j*Z]; rot = [np.diag([1 if i == a else -1 for i in range(3)]) for a in range(3)]; G = [(s*m, r) for s in (1, -1) for m, r in [(np.eye(2), np.eye(3))] + list(zip(q, rot))]; count = lambda ms: int(round((sum(np.trace(m) for m in ms)/len(ms)).real))
    return count([m for m, r in G]), count([np.kron(m, m) for m, r in G]), count([np.kron(np.kron(m, m), r) for m, r in G])
def names(N):
    """letters as names: T gives (-1)^p to a form of degree p and -1 for each of m letters, the opposite takes degree p to 3 - p and a product to the others.  For which m does T do the same to a thing and to its opposite?"""
    return [m for m in range(N + 1) if all((-1)**(p + sum(i < m for i in s)) == (-1)**(3 - p + sum(i < m for i in range(N) if i not in s)) for p in range(4) for r in range(N + 1) for s in itertools.combinations(range(N), r))]
if __name__ == '__main__':
    print('1. ways to turn the three over: asked of the seven alone, 4^N; to go with the turns of the letters\' directions; to go against their elements:', {N: free(N) for N in (1, 2)})
    print('2. T times the product of the letters\' directions leaves every letter and turns the three over, and that product is half a turn in each letter\'s plane:', {N: none_over(N) for N in range(1, 6)})
    assert all(thing(k, N)[0] == by_matrices(k, N) for k in (1, 3, 5) for N in (1, 2, 3)) and all(thing(3, N)[0] == by_matrices(3, N) for N in (4, 5))
    print('3. the opposite done twice, four further directions: alone; with the turned directions\' own spin beside; and the two if it treats the letters\' directions with the other sign')
    for k in (1, 3, 5, 7): print('   %d turned:' % k, {N: '%+d %+d %+d %+d' % thing(k, N) for N in range(1, 7)})
    print('4. waves on three ticks: the least thing %d, with the history\'s own spin beside %d, with a direction as well %d' % waves())
    print('   the letters\' own turns, five letters as ten directions: 45; with two more letters taken over, on six and four: %d + %d' % (6*5//2, 4*3//2))
    print('5. letters as names only, the turn lets the opposite through if it takes over:', {N: names(N) for N in range(1, 8)})
