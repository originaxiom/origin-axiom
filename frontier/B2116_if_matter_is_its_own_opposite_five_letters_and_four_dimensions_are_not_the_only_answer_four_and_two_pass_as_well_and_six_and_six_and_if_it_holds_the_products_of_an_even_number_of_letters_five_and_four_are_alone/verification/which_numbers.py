"""N letters, all alike, and D further dimensions with a time, D even; three more directions, those of a history, which a turn takes over. One field of matter: a spin in all D + 3 directions, the history's own spin beside, a direction of
the history, and all products of the letters. It is its own opposite: a pairing P of k letters with the N - k others joins it to itself. For which N and D is there such a field, a turn that is nothing when done twice and
does the same to every letter, and nothing wrong with the sums?
  (1) the law has to be there: with C the pairing of spins in D + 3 directions, C G_M x (own spin, antisymmetric) x (direction, symmetric) x P has to be symmetric, for the field's values anticommute;
  (2) the turn has to leave the law alone;
  (3) the sums: degree D/2 + 1 and every second one below it down to nought, over what is left, hand by hand.
Everything by matrices for the spins, and by whole numbers for the letters.     python3 which_numbers.py"""
import itertools
import numpy as np
X, Y, Z, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex)


def gammas(d):
    """d odd: d matrices that anticommute, each with the square one"""
    G, n = [], (d - 1) // 2
    for k in range(n):
        for s in (X, Y):
            m = np.eye(1)
            for j in range(n): m = np.kron(m, Z if j < k else s if j == k else I2)
            G.append(m)
    m = np.eye(1)
    for j in range(n): m = np.kron(m, Z)
    return G + [m]


def pairing(d):
    """(C, sigma, s): the matrix with C G C^-1 = sigma G^T for all d matrices, and its own symmetry C^T = s C; for odd d there is one sign sigma only"""
    G = gammas(d); n = len(G[0]); sym = [np.allclose(g, g.T) for g in G]
    for sigma in (1, -1):
        for keep in (True, False):                                                         # C is the product of those that are symmetric, or of the others
            C = np.eye(n, dtype=complex)
            for g, y in zip(G, sym):
                if y == keep: C = C @ g
            if all(np.allclose(C @ g, sigma * g.T @ C) for g in G): return C, sigma, (1 if np.allclose(C.T, C) else -1), G
    raise AssertionError(d)


def spins(D):
    """what the spins say: (the symmetry of C G_M, what the turn does to C G_mu, the turn being i times the product of the last three, so that it is nothing when done twice)"""
    C, sigma, s, G = pairing(D + 3); T = 1j * G[-3] @ G[-2] @ G[-1]; n = len(T); assert np.allclose(T @ T, np.eye(n)); m = [C @ g for g in G]; y = 1 if np.allclose(m[0].T, m[0]) else -1; assert all(np.allclose(q.T, y * q) for q in m)
    t = 1 if np.allclose(T.T @ m[0] @ T, m[0]) else -1; assert all(np.allclose(T.T @ q @ T, t * q) for q in m[:-3]) and all(np.allclose(T.T @ q @ T, -t * q) for q in m[-3:]); return y, t


def middle(N):
    """N even: whether the products of N/2 letters pair with one another symmetrically (+1) or not (-1); the others pair two by two and can be made to do either"""
    a, b = range(N // 2), range(N // 2, N); sign = lambda p: (-1) ** sum(p[i] > p[j] for i in range(N) for j in range(i + 1, N)); return sign((*a, *b)) * sign((*b, *a))


def sums(N, turned, D):
    """for charges of the letters that add up to nothing: the sums over what is left, one hand less the other, of the powers D/2 + 1, D/2 - 1, ... down to 0 or 1; True if all are nothing. A field that is its own opposite is counted whole, and halved"""
    for q in ([1] * (N - 1) + [1 - N], [2, -1, -1] + [0] * (N - 3), [3, 1, -4] + [0] * (N - 3), list(range(N - 1)) + [-sum(range(N - 1))]):
        for p in range(D // 2 + 1, -1, -2):
            if sum((-1) ** (len(s) * turned) * sum(s) ** p for k in range(N + 1) for s in itertools.combinations(q, k)): return False
    return True


def fields(N, D):
    """the turns that a field with N letters in D dimensions can have: 0 leaves every letter, 1 takes every letter over"""
    y, t = spins(D)
    if N % 2 == 0 and -y * middle(N) != 1: return []                                      # the own spin brings the -1
    return [u for u in (0, 1) if t * (-1) ** (N * u) == 1]


def table(most=9, dims=range(2, 15, 2)):
    return {N: [D for D in dims if any(sums(N, u, D) for u in fields(N, D))] for N in range(3, most + 1)}


def even_half(most=9, dims=range(2, 15, 2)):
    """the other reading: matter is the products of an even number of letters, freely, all of one hand. Where four divides D that is a hand only if they and their opposites are not the same charges; the sums as before"""
    out = {}
    for N in range(3, most + 1):
        products = lambda q: [sum(s) for k in range(0, N + 1, 2) for s in itertools.combinations(q, k)]; q = [3 ** k for k in range(N - 1)]; w = sorted(products(q + [-sum(q)])); hand = w != sorted(-v for v in w)
        tries = ([1] * (N - 1) + [1 - N], [2, -1, -1] + [0] * (N - 3), list(range(N - 1)) + [-sum(range(N - 1))]); sound = lambda D: not any(sum(v ** p for v in products(q)) for q in tries for p in range(D // 2 + 1, -1, -2))
        out[N] = [D for D in dims if (hand or D % 4) and sound(D)]
    return out


if __name__ == "__main__":
    print("further dimensions | C G symmetric (+) or not | the turn leaves the law alone if t_k t_(N-k) is"); [print("%18d | %s | %s" % (D, "+" if spins(D)[0] > 0 else "-", "+" if spins(D)[1] > 0 else "-")) for D in range(2, 15, 2)]
    print("letters | in how many further dimensions there is such a field, and nothing wrong with its sums"); [print("%7d | %s" % (N, ", ".join(map(str, v)) or "none")) for N, v in table().items()]
    print("if matter is instead the products of an even number of letters, freely:"); [print("%7d | %s" % (N, ", ".join(map(str, v)) or "none")) for N, v in even_half().items()]
