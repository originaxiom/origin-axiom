"""Main's own check of the builder's M148 (the protected count grows without bound along 2^k), with none of its code.
O = Z[w], w w = -1 - w, an element of O/N is a pair (x, y) for x + y w; matrices are arrays [..., 2, 2, 2]. No data.
 1. G at 4 has order 320 and holds -1; G at 8 has order 64 x 320, so it is the whole preimage (step 1, the finite part).
 2. In G at 4, every upper triangular matrix with corner +-(1 + 2w) has x + conj x = 2 modulo 4 (step 3, the case c' = 5c).
 3. At N = 8 and N = 16, over the whole group: T^c l^i, c = 1, 3, 5, 7, i = 0, 1, are in eight classes, each fixed by exactly 4N
    elements of G, and T^(c+8) l^i is conjugate to T^c l^i (steps 2 and 3).
 4. The sum rule of step 6 as a computation: from the classes alone, the matrix of the sums of n_r n_s, and S^2 = 2N.
    python3 count_check.py
"""
import itertools, time
import numpy as np

def mul(x, y, N):                                                    # O/N
    a, b, c, d = x[..., 0], x[..., 1], y[..., 0], y[..., 1]
    return np.stack([(a * c - b * d) % N, (a * d + b * c - b * d) % N], -1)
def mm(A, B, N):
    return np.stack([np.stack([(mul(A[..., i, 0, :], B[..., 0, j, :], N) + mul(A[..., i, 1, :], B[..., 1, j, :], N)) % N for j in (0, 1)], -2) for i in (0, 1)], -3)
def conj(A, N): return np.stack([(A[..., 0] - A[..., 1]) % N, (-A[..., 1]) % N], -1)
def inv(A, N):                                                       # determinant 1
    return np.stack([np.stack([A[..., 1, 1, :], (-A[..., 0, 1, :]) % N], -2), np.stack([(-A[..., 1, 0, :]) % N, A[..., 0, 0, :]], -2)], -3)
def key(A, N): return (A.reshape(A.shape[:-3] + (8,)).astype(np.int64) * (np.int64(N) ** np.arange(8))).sum(-1)
def mat(rows, N): return np.array(rows, dtype=np.int64) % N
one = [[[1, 0], [0, 0]], [[0, 0], [1, 0]]]; a_ = [[[1, 0], [1, 0]], [[0, 0], [1, 0]]]; b_ = [[[1, 0], [0, 0]], [[0, -1], [1, 0]]]
P_ = [[[1, 0], [1, 1]], [[0, 0], [1, 0]]]                            # T(z) = conj z + 1 + w

def group(N, by):
    """representatives modulo N of the elements of the group modulo `by`, by breadth-first words in a and b"""
    gens = [mat(a_, N), mat(b_, N)]; gens += [inv(g, N) for g in gens]
    found, front = [mat(one, N)[None]], mat(one, N)[None]; seen = key(front % by, by)
    while len(front):
        new = np.concatenate([mm(front, g, N) for g in gens]); k = key(new % by, by); k, i = np.unique(k, return_index=True)
        m = ~np.isin(k, seen); front = new[i[m]]; seen = np.union1d(seen, k[m]); found.append(front)
    return np.concatenate(found)

def whole(N):
    """the whole group modulo N = 8 or 16, the second as the first times the matrices 1 + 8Y that words reach"""
    G = group(N, 8)
    if N == 8: return G
    K = np.array([one] * 64, dtype=np.int64)
    for n, (p, q, r) in enumerate(itertools.product(itertools.product((0, 1), repeat=2), repeat=3)):
        Y = np.array([[p, q], [r, p]]); K[n] = (K[n] + 8 * Y * np.array([[1, 1], [1, 1]])[..., None]) % N
        K[n, 1, 1] = (np.array([1, 0]) - 8 * np.array(p)) % N
    return mm(G[:, None], K[None], N).reshape(-1, 2, 2, 2)

def main():
    t = time.time(); H, G8 = group(4, 4), group(8, 8); hk = np.sort(key(H, 4))
    minus = key(mat(one, 4) * -1 % 4, 4); assert (len(H), len(G8)) == (320, 20480) and minus in hk and np.isin(key(G8 % 4, 4), hk).all()
    print("1. |G at 4| = %d, holds -1; |G at 8| = %d = 64 x 320: the whole preimage" % (len(H), len(G8)))
    up = H[(H[:, 1, 0] == 0).all(-1)]; e, x = up[:, 0, 0], up[:, 0, 1]
    odd = (e[:, 1] == 2); tr = (2 * x[:, 0] - x[:, 1]) % 4
    print("2. upper triangular in G at 4: %d; corner +-(1 + 2w) modulo 4: %d, x + conj x modulo 4 on them: %s" % (len(up), odd.sum(), sorted(set(tr[odd].tolist()))))
    assert odd.sum() == 8 and set(tr[odd].tolist()) == {2} and all(tuple(v) in ((1, 2), (3, 2)) for v in e[odd].tolist())
    for N in (8, 16):
        G = whole(N); assert len(np.unique(key(G, N))) == len(G) == 20480 * (64 if N == 16 else 1) and np.isin(key(G % 4, 4), hk).all()
        a, b, P = mat(a_, N), mat(b_, N), mat(P_, N); A, B = inv(a, N), inv(b, N); l = mat(one, N)
        for g in (B, a, b, A, A, b, a, B): l = mm(l, g, N)
        assert (l == mat([[[-1, 0], [2, 4]], [[0, 0], [-1, 0]]], N)).all()                       # [[-1, 2 sqrt-3], [0, -1]], sqrt-3 = 1 + 2w
        def elem(c, i):                                                                        # the matrix of T^c l^i, c odd
            Y = P
            for _ in range((c - 1) // 2): Y = mm(a, Y, N)
            return mm(Y, conj(l, N), N) if i else Y
        gi = inv(conj(G, N), N); names = [(c, i) for c in range(1, 16, 2) for i in (0, 1)]; kk = {n: int(key(elem(*n), N)) for n in names}; cent = {}
        for c, i in names[:8]:
            k = key(mm(mm(G, elem(c, i), N), gi, N), N); hit = {n for n in names if (k == kk[n]).any()}
            assert hit == {(c, i), (c + 8, i)}, (c, i, hit); cent[c, i] = int((k == kk[c, i]).sum())
        assert set(cent.values()) == {4 * N}
        Cc = np.array([[(2 * cent[c, 0] + 2 * cent[c, 1]) / 2 if c == d else 0 for d in (1, 3, 5, 7)] for c in (1, 3, 5, 7)])   # sum over kept of F_c conj F_d
        E = np.array([[np.exp(-2j * np.pi * r * c / 8) / 8 for c in (1, 3, 5, 7)] for r in range(4)]); M = E @ Cc @ E.conj().T; v = np.array([1, 1, 1, -1])
        assert np.abs(M - np.eye(4) * N / 2).max() < 1e-9
        print("3, 4. N = %2d, over all %7d elements: eight classes, each fixed by %d = 4N; T^(c+8) l^i ~ T^c l^i; sum of n_r n_s = %.0f on the diagonal, 0 off it; sum of S^2 = %.0f = 2N" % (N, len(G), 4 * N, M[0, 0].real, (v @ M @ v).real))
    print("%.0f s" % (time.time() - t))

if __name__ == "__main__":
    main()
