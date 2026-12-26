"""In how many letters is there matter that is its own opposite, with a hand and with sums that vanish, for each even number D of further dimensions? By matrices for the spins, by whole numbers for the letters; the theorems of B2116 are not used.
(a) the pairing C of the spins of D + 3 directions is built from gamma matrices: is C Gamma^M symmetric, and does the turn of the last three directions keep the law?  (b) the letters' pairing P of k with N - k has to be symmetric or not; can it be, with the turn's signs?  (c) sums: sum over what is left of hand x charge^p for all p that D asks for."""
import itertools
import numpy as np
from math import comb
X, Y, Z, E = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex)


def gammas(n):
    """n Hermitian matrices that anticommute, n odd; the last is the product of the others up to a phase."""
    k = (n - 1) // 2; out = []
    for j in range(k):
        for S in (X, Y):
            m = np.eye(1, dtype=complex)
            for i in range(k): m = np.kron(m, Z if i < j else S if i == j else E)
            out.append(m)
    m = np.eye(1, dtype=complex)
    for i in range(k): m = np.kron(m, Z)
    return out + [m]


def spins(D):
    """(is C Gamma symmetric, sign with which the turn of the last three directions takes the law through C)."""
    g = gammas(D + 3); d = g[0].shape[0]
    for eta in (1, -1):                                              # C with C g C^-1 = eta g^T: exists for one sign in an odd number of directions
        C = np.eye(d, dtype=complex); ok = False
        pick = [m for m in g if np.allclose(m.T, m)] if eta == 1 else [m for m in g if np.allclose(m.T, -m)]
        for ms in (pick, [m for m in g if not any(m is x for x in pick)]):
            C = np.eye(d, dtype=complex)
            for m in ms: C = C @ m
            if all(np.allclose(C @ m @ np.linalg.inv(C), eta * m.T) for m in g): ok = True; break
        if ok: break
    assert ok
    M = C @ g[0]; sym = np.allclose(M.T, M); assert sym or np.allclose(M.T, -M)
    for m in g: assert np.allclose((C @ m).T, (1 if sym else -1) * C @ m)
    t = 1j * g[-3] @ g[-2] @ g[-1]; assert np.allclose(t @ t, np.eye(d))
    turned = [t.T @ C @ m @ t for m in g]                             # the further directions stay, the three are turned over: the law asks +C m for the first and -C m for the last three, up to one sign
    s = 1 if np.allclose(turned[0], C @ g[0]) else -1
    assert all(np.allclose(turned[i], s * C @ g[i]) for i in range(D)) and all(np.allclose(turned[i], -s * C @ g[i]) for i in range(D, D + 3))
    return sym, s


def passes(N, D, sp):
    sym, s = sp
    want = not sym                                                    # the values anticommute, the own spin's pairing is antisymmetric: spins(sym) x own spin(-) x letters must be symmetric
    middle_ok = N % 2 == 1 or ((-1) ** ((N // 2) ** 2) == 1) == want   # k and N - k are different blocks unless k = N/2
    if not middle_ok: return False
    for turned in (0, 1):                                             # none of the letters turned, or all
        if s * ((-1) ** N if turned else 1) != 1: continue            # t_k t_(N-k) times the spins' sign
        hand = lambda k: (-1) ** k if turned else 1
        charges = [1] * (N - 1) + [-(N - 1)]                          # one charge of the force will do for each power, and two mixed ones below
        good = True
        for q in (charges, [1, -1] + [0] * (N - 2), list(range(1, N)) + [-sum(range(1, N))]):
            for p in range(D // 2 + 1, -1, -2):
                if sum(hand(k) * sum(sum(c) ** p for c in itertools.combinations(q, k)) for k in range(N + 1)): good = False
        if good: return True
    return False


if __name__ == '__main__':
    table = {}
    for D in range(2, 13, 2):
        sp = spins(D); table[D] = [N for N in range(2, 12) if passes(N, D, sp)]
        print('further dimensions %2d | letters that do, up to 11: %-18s | fewest %d | D/2 + 3 = %d' % (D, table[D], min(table[D]), D // 2 + 3))
    assert all(min(v) == D // 2 + 3 for D, v in table.items())
    print('and how many numbers of further dimensions, up to 12, does each number of letters leave?', {N: [D for D in table if N in table[D]] for N in range(3, 10)})
