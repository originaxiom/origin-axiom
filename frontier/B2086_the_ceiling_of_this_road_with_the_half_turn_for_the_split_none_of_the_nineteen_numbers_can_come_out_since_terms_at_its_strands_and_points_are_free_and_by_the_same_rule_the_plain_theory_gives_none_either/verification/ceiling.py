"""B2086: how many of the nineteen numbers of the Standard Model are fixed by a law, whatever its constants are: 19 less the rank of (the nineteen, as functions of the constants), at a random place.  No measured value is used.
Laws: the plain theory SU(5) with three copies and one five, lowest terms alone; the same with every term, its split carried by a field in the 24 that may go into any of them; a closed history with the half-turn,
nothing at its strands and points, with three free copies, and with three waves coupled by one real symmetric tensor; and what cubic terms on one strand can do.   python3 ceiling.py"""
import sys
import numpy as np
NAMES = ['g1', 'g2', 'g3', 'mu', 'mc', 'mt', 'md', 'ms', 'mb', 'me', 'mmu', 'mtau', 'V12', 'V23', 'V13', 'J', 'theta', 'v', 'lambda']
B = (4.1, -19/6, -7.)
def seen(G, Yu, Yd, Ye, th, v, l):
    """the nineteen: three strengths, nine masses, four of mixing, theta, the Higgs's two"""
    U, su, _ = np.linalg.svd(Yu); V, sd, _ = np.linalg.svd(Yd); se = np.linalg.svd(Ye)[1]; W = U.conj().T @ V
    J = np.imag(W[0, 1]*W[1, 2]*np.conj(W[0, 2])*np.conj(W[1, 1])); t = th + np.angle(np.linalg.det(Yu)) + np.angle(np.linalg.det(Yd))
    return np.array([*G, *np.log(np.abs(su[::-1])), *np.log(np.abs(sd[::-1])), *np.log(np.abs(se[::-1])), abs(W[0, 1]), abs(W[1, 2]), abs(W[0, 2]), J, np.sin(t), v, l])
class Take:
    def __init__(s, p): s.p, s.k = p, 0
    def r(s, n=1): x = s.p[s.k:s.k + n]; s.k += n; return x if n > 1 else x[0]
    def m(s): return (s.r(9) + 1j*s.r(9)).reshape(3, 3)
sym = lambda M: M + M.T
def plain(p, run, every=False):
    t = Take(p); Yu, Yd, a, L, th, v, l = sym(t.m()), t.m(), t.r(), t.r(), t.r(), t.r(), t.r(); G = np.full(3, a); Ye = Yd.T
    if every: c = t.r(2); G = G + c[0]*np.array([-1, -3, 2]) + c[1]*np.array([1, 0, 0]); Yu = Yu + t.m(); Yd, Ye = Yd + t.m(), Ye + t.m()       # tr(24 F F) and (tr 24 F)^2 in the forces' own terms, the 24 once in the masses'
    return seen(G + (L*np.array(B) if run else 0), Yu, Yd, Ye, th, v, l)
def halfturn(p, run, waves):
    t = Take(p); a, L, th, v, l = t.r(), t.r(), t.r(), t.r(), t.r(); G = np.full(3, a) + (L*np.array(B) if run else 0)
    if waves: k = t.r(6); C = np.array([[.31, .52, -.24], [.52, -1.07, .43], [-.24, .43, 2.2]]); Yu, Yd, Ye = [(k[2*i] + 1j*k[2*i + 1])*C for i in range(3)]        # one fixed tensor, three strengths: d and e apart, since matter comes twice
    else: Yu, Yd, Ye = t.m(), t.m(), t.m()
    return seen(G, Yu, Yd, Ye, th, v, l)
def free(law, n, **k):
    """rank, the largest of a few places; the mixing at a point where it is nothing is counted apart"""
    best = np.zeros(19, bool), 0
    for s in range(3):
        p = np.random.default_rng(s).normal(size=n); e = 1e-6; J = np.array([(law(p + e*u, **k) - law(p - e*u, **k))/(2*e) for u in np.eye(n)]); r = np.linalg.matrix_rank(J, tol=1e-5)
        if r > best[1]: best = np.abs(J).max(0) > 1e-5, r
    return best[1], [NAMES[i] for i in range(19) if not best[0][i]]
def invariants(A, B_, C):
    """cubic invariants of three symmetric tensors under turns about the axis 0 and mirrors through it; what the half-turn about the axis takes to its opposite is nothing on the strand"""
    f = lambda S: (S[0, 0], S[1, 1] + S[2, 2], np.array([(S[1, 1] - S[2, 2])/2, S[1, 2]])); (a, b, d), (a1, b1, d1), (a2, b2, d2) = f(A), f(B_), f(C)
    return np.array([x*y*z for x in (a, b) for y in (a1, b1) for z in (a2, b2)] + [x*(d1 @ d2) for x in (a, b)] + [y*(d @ d2) for y in (a1, b1)] + [z*(d @ d1) for z in (a2, b2)])
def strand(w, H):
    """the 3 x 3 matrices that the couplings on one strand can make: how many couplings, and the rank; w[I][s], H[s] tensors along the strand"""
    M = np.array([[sum(invariants(w[I][s], w[J][s], H[s]) for s in range(len(H))) for J in range(3)] for I in range(3)]).reshape(9, -1); return M.shape[1], int(np.linalg.matrix_rank(M, tol=1e-9))
def bent(rng):
    S = rng.normal(size=(3, 3)); S = S + S.T; S[0, 1] = S[1, 0] = S[0, 2] = S[2, 0] = 0; S[0, 0] = -(S[1, 1] + S[2, 2]); return S
LAWS = [('the plain theory, lowest terms alone', plain, 41, dict()), ('the plain theory, every term, a field of 24 carries its split', plain, 97, dict(every=True)), ('a history with the half-turn, nothing on strands and points, three free copies', halfturn, 59, dict(waves=False)), ('the same, three waves and one fixed real tensor for all couplings', halfturn, 11, dict(waves=True))]
if __name__ == '__main__':
    got = {}
    for name, law, n, k in LAWS:
        for run in (False, True): r, still = free(law, n, run=run, **k); got[name, run] = 19 - r; print('%-82s %-22s free %2d of 19, so %2d come out%s' % (name, 'with running,' if run else 'at the size,', r, 19 - r, '; without any change: ' + ', '.join(still) if still else ''))
    rng = np.random.default_rng(4); n = 20; w = [[np.eye(3)]*n] + [[bent(rng) for _ in range(n)] for _ in range(2)]; s1 = strand(w, [bent(rng) for _ in range(n)]); s2 = strand([[np.diag(e)] for e in np.eye(3)], [np.diag([.3, 1.1, -.7])])
    print('cubic terms on one strand, one kind of mass: %d couplings; the 3 x 3 matrices they make have rank %d of 9 (a size and two bendings that vary along the strand), and %d of 9 on three ticks (three waves the same everywhere)' % (s1[0], s1[1], s2[1]))
    ok = [got[LAWS[0][0], r] for r in (False, True)] == [5, 4] and [got[LAWS[1][0], r] for r in (False, True)] == [0, 0] and [got[LAWS[2][0], r] for r in (False, True)] == [2, 1] and [got[LAWS[3][0], r] for r in (False, True)] == [12, 11] and s1 == (14, 9) and s2 == (14, 9)
    print('as stated' if ok else 'NOT as stated'); sys.exit(0 if ok else 1)
