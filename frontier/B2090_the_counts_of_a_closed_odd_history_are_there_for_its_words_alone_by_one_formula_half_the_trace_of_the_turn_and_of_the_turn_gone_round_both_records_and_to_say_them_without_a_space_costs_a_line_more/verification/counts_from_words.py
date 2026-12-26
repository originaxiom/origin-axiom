"""A closed odd history as words and nothing else: two records a, b, a run H of adds (L: b to b a) and swaps (P), a turn T with T x T^-1 = H(x), and T done twice is nothing.  No space, no field, no length.
Four rungs: a start; two steps, a and b; two rules, H H (x) = x; one relation between the rules, H H (l) = l for l = a b a^-1 b^-1, which is so in the free words.  The words act on some numbers V.
What stands on a rung is what the difference takes to nothing and is no difference itself; here how much of it T leaves alone.  Claim: even rungs less odd ones = (tr V(T) + tr V(T l))/2 for an odd run, 0 for an even one.
Whole numbers modulo a prime.   python3 counts_from_words.py"""
import itertools
import numpy as np
P = 1000003
def rref(M):
    M = M.copy() % P; piv = []
    for c in range(M.shape[1]):
        k = np.nonzero(M[len(piv):, c])[0]
        if len(k):
            r = len(piv); k = k[0] + r; M[[r, k]] = M[[k, r]]; M[r] = M[r]*pow(int(M[r, c]), -1, P) % P; o = [i for i in range(len(M)) if i != r and M[i, c]]; M[o] = (M[o] - np.outer(M[o, c], M[r])) % P; piv.append(c)
        if len(piv) == len(M): break
    return M, piv
def kernel(M):
    R, piv = rref(M); free = [c for c in range(M.shape[1]) if c not in piv]; K = np.zeros((M.shape[1], len(free)), dtype=np.int64)
    for i, c in enumerate(free): K[c, i] = 1; K[piv, i] = -R[:len(piv), c] % P
    return K
def trace_on(K, t):
    """the trace of t on the space spanned by the columns of K, which t keeps"""
    if not K.shape[1]: return 0
    R, piv = rref(np.hstack([K, t @ K % P])); assert piv == list(range(K.shape[1])); return int(np.trace(R[:K.shape[1], K.shape[1]:])) % P
def small(n): n %= P; return n if n < P//2 else n - P
def words(run, A, B):
    """what a and b become under the run, and the differences of the words by a and b, with the words acting"""
    n = len(A); I = np.eye(n, dtype=np.int64); Z = 0*I; J = np.eye(2*n, dtype=np.int64)
    for m in run:
        j, A, B = (np.block([[I, Z], [B, I]]), A, B @ A % P) if m == 'L' else (np.block([[Z, I], [I, Z]]), B, A); J = j @ J % P
    return A, B, J
def inv(M):
    n = len(M); R, piv = rref(np.hstack([M % P, np.eye(n, dtype=np.int64)])); assert piv == list(range(n)); return R[:, n:]
def ladder(run, A, B, T):
    """how much stands on each rung and is left alone by T; the net; the half sum of the traces.  None if V is not kept"""
    n = len(A); I = np.eye(n, dtype=np.int64); A1, B1, J = words(run, A, B)
    if ((T @ T - I) % P).any() or ((T @ A - A1 @ T) % P).any() or ((T @ B - B1 @ T) % P).any(): return None
    l = A @ B % P @ inv(A) % P @ inv(B) % P; J2 = words(run*2, A, B)[2]; odd = run.count('P') % 2; two = np.kron(np.eye(2, dtype=np.int64), T)
    d = [np.vstack([A - I, B - I]) % P, (J2 - np.eye(2*n, dtype=np.int64)) % P, np.hstack([I - A @ B % P @ inv(A), A - l]) % P]; t = [T % P, two @ J % P, two @ J % P, (-(T @ inv(l)) if odd else T) % P]
    assert not (d[1] @ d[0] % P).any() and not (d[2] @ d[1] % P).any() and all(not ((d[k] @ t[k] - t[k + 1] @ d[k]) % P).any() for k in range(3))
    K = [kernel(d[k]) for k in range(3)] + [np.eye(n, dtype=np.int64)]; rank = [0] + [len(t[k]) - K[k].shape[1] for k in range(3)]; on = [trace_on(K[k], t[k]) for k in range(4)]; whole = [int(np.trace(x)) for x in t]
    left = [small(((K[k].shape[1] - rank[k]) + on[k] - (whole[k - 1] - on[k - 1] if k else 0))*pow(2, -1, P)) for k in range(4)]
    return tuple(left), left[0] - left[1] + left[2] - left[3], small((int(np.trace(T)) + int(np.trace(T @ l)))*pow(2, -1, P)) if odd else 0
def runs(most, odd=1): return [w for k in range(1, most + 1) for w in map(''.join, itertools.product('LP', repeat=k)) if w.count('P') % 2 == odd and w.count('P') and 'L' in w and 'PP' not in w + w[0] and w == min(w[i:] + w[:i] for i in range(k))]
one = np.array([[1]], dtype=np.int64)
if __name__ == '__main__':
    odd, even = runs(9), runs(8, 0); r = [ladder(w, one, one, one) for w in odd]; print('one number that nothing touches: %d odd runs, on the rungs %s; %d even runs, net %s' % (len(odd), sorted({x[0] for x in r}), len(even), sorted({ladder(w, one, one, one)[1] for w in even})))
    n = off = 0; where = set()
    for w in odd:
        for p, q in itertools.product(range(6), repeat=2):                                         # 5 to the power (P - 1)/6 is a sixth root of one modulo P
            z = pow(5, (P - 1)//6, P); x = ladder(w, np.array([[pow(z, p, P)]]), np.array([[pow(z, q, P)]]), one) if p or q else None
            if x: n += 1; off += x[1] != x[2] or x[1] != 1; where.add(x[0])
    print('phases of order up to six that a run keeps: %d cases, %d against; on the rungs %s' % (n, off, sorted(where)))
    s = {w: ladder(w, np.diag([1, -1, -1]), np.diag([-1, 1, -1]), -np.eye(3, dtype=np.int64)) for w in odd}; kept = {w: x for w, x in s.items() if x}
    print('the three signs that two records can carry, turned round by T: kept by %s: %s' % (sorted(kept), sorted(set(kept.values()))))
    f = {w: ladder(w, np.diag([1, 1, -1, -1]), np.diag([1, -1, 1, -1]), np.diag([1, -1, -1, -1])) for w in kept}; print('one time and three directions there:', sorted(set(f.values())))
    m = bad = 0
    for w in runs(6):
        for a, b in itertools.product(itertools.permutations(range(3)), repeat=2):
            A, B = (np.eye(3, dtype=np.int64)[list(x)] for x in (a, b))
            for t in itertools.permutations(range(3)):
                for sg in (1, -1):
                    x = ladder(w, A, B, sg*np.eye(3, dtype=np.int64)[list(t)])
                    if x: m += 1; bad += x[1] != x[2]
    print('every way of moving three things about, T with either sign, odd runs of up to six letters: %d cases, %d against the formula' % (m, bad))
