"""M12: a closed odd history as words and nothing else. Records a, b; the run psi, made of L: a -> a, b -> b a and of the swap P: a <-> b; T with T x T^-1 = psi(x) and T T = 1. No space, no length.
The ladder 1, 2, 2, 1: the start; the steps a, b; the rules psi psi(x) = x; and the relation between the rules, psi psi(l) = l for l = a b a^-1 b^-1, which holds in the free words. What the words do on
V is read from differences of words (Fox). For each run and V: d d = 0, T goes with d, what stands on each rung (T leaving it alone), and the net, beside (tr V(T) + tr V(T l))/2. Exact, modulo a prime.
    python3 ladder.py [planted]        with an argument T takes l to l, a planted error that must be caught. No data."""
import itertools, sys
import numpy as np
PLANT = len(sys.argv) > 1 and sys.argv[1] == 'planted'
def after(run, A, B, p):
    """rho o psi, and the matrix of psi's word differences under rho, one move at a time; the run is read from the left as m1 o m2 o ..."""
    n = len(A); I = np.eye(n, dtype=np.int64); Z = 0*I; J = np.eye(2*n, dtype=np.int64)
    for m in run:
        if m == 'L': j = np.block([[I, Z], [B, I]]); A, B = A, B @ A % p                 # d(b a)/db = 1, d(b a)/da = b
        else: j = np.block([[Z, I], [I, Z]]); A, B = B, A
        J = j @ J % p
    return A, B, J
def reduce(M, p):
    M = M.copy() % p; piv = []
    for c in range(M.shape[1]):
        r = len(piv); k = np.nonzero(M[r:, c])[0]
        if not len(k): continue
        k = k[0] + r; M[[r, k]] = M[[k, r]]; M[r] = M[r]*pow(int(M[r, c]), -1, p) % p; o = np.nonzero(M[:, c])[0]; o = o[o != r]; M[o] = (M[o] - np.outer(M[o, c], M[r])) % p; piv.append(c)
        if len(piv) == M.shape[0]: break
    return M, piv
def null(M, p):
    R, piv = reduce(M, p); free = [c for c in range(M.shape[1]) if c not in piv]; K = np.zeros((M.shape[1], len(free)), dtype=np.int64)
    for i, c in enumerate(free):
        K[c, i] = 1
        for r, q in enumerate(piv): K[q, i] = -R[r, c] % p
    return K
def solve(K, Y, p):
    """X with K X = Y"""
    n = K.shape[1]; R, piv = reduce(np.hstack([K, Y]), p); assert piv == list(range(n)), 'T leads out of what stands'; return R[:n, n:]
def power(J, k, p, Ti):
    """T^k on the steps, with V(T) put back in: that is the word differences of psi^k alone, since T^(2n) = 1 on V"""
    n = len(Ti); t = np.kron(np.eye(2, dtype=np.int64), Ti) @ J % p; r = np.eye(2*n, dtype=np.int64)
    for _ in range(k): r = r @ t % p
    return r
def small(net, p): return net if net < p//2 else net - p
def inverse(A, p, order=5040):
    r, b, e = np.eye(len(A), dtype=np.int64), A, order - 1
    while e: r = r @ b % p if e & 1 else r; b = b @ b % p; e >>= 1
    return r
def ladder(run, A, B, T, p, n=1, order=5040):
    """T^(2n) = 1. Gives what stands on the four rungs, the net, and the two traces' mean."""
    d = len(A); I = np.eye(d, dtype=np.int64); A1, B1, J = after(run, A, B, p); Ti = np.linalg.matrix_power(T, 1); Ti = I
    for _ in range(2*n - 1): Ti = Ti @ T % p
    assert (Ti @ T % p == I).all() and (T @ A @ Ti % p == A1).all() and (T @ B @ Ti % p == B1).all(), 'V is not kept'
    Ai, Bi = inverse(A, p, order), inverse(B, p, order); l = A @ B % p @ Ai % p @ Bi % p; assert (A @ Ai % p == I).all() and (B @ Bi % p == I).all()
    J2 = after(run*(2*n), A, B, p)[2]; d0 = np.vstack([A - I, B - I]) % p; d1 = (J2 - np.eye(2*d, dtype=np.int64)) % p
    d2 = np.hstack([I - A @ B % p @ Ai, A - l]) % p                                       # l = a b a^-1 b^-1: dl/da = 1 - a b a^-1, dl/db = a - l
    odd = run.count('P') % 2; t = [Ti, np.kron(np.eye(2, dtype=np.int64), Ti) @ J % p]; t.append(t[1]); li = B @ A % p @ Bi % p @ Ai % p
    t.append((-Ti @ li if odd and not PLANT else Ti) % p); ds = [d0, d1, d2]
    ok = not (d1 @ d0 % p).any() and not (d2 @ d1 % p).any() and all((ds[k] @ t[k] % p == t[k + 1] @ ds[k] % p).all() for k in range(3))
    # T done 2n times is not nothing on the steps and the rules, only up to a difference: J2 - 1 is d1 itself. So T is read on what stands: its trace there, for every power.
    ok &= not ((power(J, 2*n, p, Ti) - np.eye(2*d, dtype=np.int64) - d1) % p).any()
    K = [null(ds[k], p) for k in range(3)] + [np.eye(d, dtype=np.int64)]; dims = [K[0].shape[1]] + [K[k].shape[1] - (len(t[k - 1]) - K[k - 1].shape[1]) for k in (1, 2, 3)]; tr = [0]*4; pw = [np.eye(len(x), dtype=np.int64) for x in t]
    for _ in range(2*n):
        on = [int(np.trace(solve(K[k], pw[k] @ K[k] % p, p))) if K[k].shape[1] else 0 for k in range(4)]; whole = [int(np.trace(x)) for x in pw]
        for k in range(4): tr[k] += on[k] - (whole[k - 1] - on[k - 1] if k else 0)
        pw = [x @ y % p for x, y in zip(pw, t)]
    h = tuple(small(x*pow(2*n, -1, p) % p, p) for x in tr); ok &= all(0 <= h[k] <= dims[k] for k in range(4))
    s, y = 0, I                                                                           # the mean over all powers of T, odd ones only
    for k in range(2*n):
        if k % 2 and odd: s += int(np.trace(y)) + int(np.trace(y @ l % p))
        y = y @ T % p
    return ok, h, h[0] - h[1] + h[2] - h[3], s*pow(2*n, -1, p) % p
def runs(most):
    """runs with one to seven ticks F = L P and further L's, one of each up to turning round, up to so many letters F, L"""
    out = []
    for n in range(1, most + 1):
        for w in itertools.product('FL', repeat=n):
            w = ''.join(w)
            if w.count('F') and w == min(w[i:] + w[:i] for i in range(n)): out.append(w)
    return out
moves = lambda w: w.replace('F', 'LP')
if __name__ == '__main__':
    from sympy import primerange
    P0 = 1000003; one = np.array([[1]]); bad = 0; R = runs(8)
    odd = [w for w in R if w.count('F') % 2]; even = [w for w in R if not w.count('F') % 2]
    a = [ladder(moves(w), one, one, one, P0) for w in odd]; b = [ladder(moves(w), one, one, one, P0) for w in even]; bad += sum(not x[0] or x[1] != (1, 0, 0, 0) or x[2] != x[3] for x in a) + sum(not x[0] or x[2] != 0 for x in b)
    print('one number, nothing done to it: %d odd runs, on the four rungs stands %s; %d even runs, net %s' % (len(a), sorted({x[1] for x in a}), len(b), sorted({x[2] for x in b})))
    c = [ladder(moves(w), one, one, one, P0, n) for w in odd[:40] for n in (2, 3, 4, 5)]; bad += sum(not x[0] or x[1] != (1, 0, 0, 0) or small(x[3], P0) != 1 for x in c); print('the same with T to the power 4, 6, 8, 10 nothing: %d cases, stands %s' % (len(c), sorted({x[1] for x in c})))
    nets, rungs, count = set(), set(), 0                                                  # every phase on the records that the run keeps
    for w in odd:
        h = np.eye(2, dtype=object)
        for m in moves(w): h = (np.array([[1, 0], [1, 1]], dtype=object) if m == 'L' else np.array([[0, 1], [1, 0]], dtype=object)) @ h
        t = abs(int(h[0, 0] + h[1, 1]))
        if t > 60: continue
        p = next(q for q in primerange(10**6, 10**7) if (q - 1) % t == 0); g = next(pow(x, (p - 1)//t, p) for x in range(2, 999) if all(pow(pow(x, (p - 1)//t, p), t//f, p) != 1 for f in range(2, t + 1) if t % f == 0)) if t > 1 else 1
        for i in range(t):
            for j in range(t):
                if any((int(h[r, 0])*i + int(h[r, 1])*j - (i, j)[r]) % t for r in (0, 1)): continue
                x = ladder(moves(w), np.array([[pow(g, i, p)]]), np.array([[pow(g, j, p)]]), one, p, 1, t); count += 1; bad += not x[0] or x[2] != 1 or x[3] != 1; nets.add(x[2]); rungs.add(((i, j) != (0, 0), x[1]))
    print('every phase on the records that the run keeps: %d on %d runs; net %s; stands without a phase %s, with one %s' % (count, len(odd), sorted(nets), sorted(r for s, r in rungs if not s), sorted(r for s, r in rungs if s)))
    three = [np.array(x) for x in itertools.product((1, -1), repeat=2) if x != (1, 1)]; n3 = {}
    for w in odd:                                                                         # the three signs of two records, with T as -1 times the way it exchanges them
        A, B = np.diag([x[0] for x in three]), np.diag([x[1] for x in three]); A1, B1, _ = after(moves(w), A, B, P0); T = np.zeros((3, 3), dtype=np.int64)
        for i in range(3):
            for j in range(3): T[i, j] = -int((A1[i, i] - A[j, j]) % P0 == 0 and (B1[i, i] - B[j, j]) % P0 == 0)
        if (T @ T != np.eye(3)).any(): n3.setdefault('turned by a third: T T is not nothing on them', []).append(None); continue
        x = ladder(moves(w), A, B, T, P0, 1, 2); bad += not x[0] or x[2] != small(x[3], P0); n3.setdefault(('left alone' if (T == -np.eye(3)).all() else 'two exchanged'), []).append((x[2], x[1]))
    for k, v in sorted(n3.items()): print('the three signs of two records, T as -1: %-46s %3d runs %s' % (k, len(v), sorted({str(y) for y in v if y})))
    S4 = [np.eye(4, dtype=np.int64)[list(q)] for q in itertools.permutations(range(4))]; seen, k4 = set(), 0      # every way the words can move four things about
    for w in [x for x in odd if len(x) <= 6]:
        for A in S4:
            for B in S4:
                A1, B1, _ = after(moves(w), A, B, P0)
                for T in S4:
                    if (T @ T == S4[0]).all() and (T @ A == A1 @ T).all() and (T @ B == B1 @ T).all():
                        for sign in (1, -1): x = ladder(moves(w), A, B, sign*T, P0, 1, 12); k4 += 1; bad += not x[0] or x[2] != small(x[3], P0); seen.add(x[2])
    print('every way in which the words move four things about, with T and with -T: %d on the odd runs of up to six letters; nets %s, each as the formula has it' % (k4, sorted(seen)))
    print('DECISIVE: the ladder is one, T goes with it, and the net is (tr V(T) + tr V(T l))/2 in every case: %s' % ('yes' if not bad else 'NO, %d fail' % bad)); sys.exit(0 if not bad else 1)
