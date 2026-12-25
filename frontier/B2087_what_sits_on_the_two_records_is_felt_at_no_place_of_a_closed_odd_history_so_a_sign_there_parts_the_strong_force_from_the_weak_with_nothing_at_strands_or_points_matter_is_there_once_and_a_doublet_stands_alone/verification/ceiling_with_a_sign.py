"""B2087, section 5: how many of the nineteen numbers a law fixes whatever its constants are, if the split is a sign on the records: 19 less a rank, before any loop (as in B2086).  Every term: the forces' own terms are alike for all of SU(5)
at every place, so one strength; the masses' are free, Q being another wave than u, d, e.  With a second rule, that the doublet's opposite takes a letter away (sm2): d and e alike.   python3 ceiling_with_a_sign.py"""
import sys
import numpy as np
B = (4.1, -19/6, -7.)
def seen(G, Yu, Yd, Ye, th, v, l):
    U, su, _ = np.linalg.svd(Yu); V, sd, _ = np.linalg.svd(Yd); se = np.linalg.svd(Ye)[1]; W = U.conj().T @ V
    J = np.imag(W[0, 1]*W[1, 2]*np.conj(W[0, 2])*np.conj(W[1, 1])); t = th + np.angle(np.linalg.det(Yu)) + np.angle(np.linalg.det(Yd))
    return np.array([*G, *np.log(su), *np.log(sd), *np.log(se), abs(W[0, 1]), abs(W[1, 2]), abs(W[0, 2]), J, np.sin(t), v, l])
def law(p, run, own):
    M = lambda k: (p[k:k + 9] + 1j*p[k + 9:k + 18]).reshape(3, 3); a, L, th, v, l = p[:5]; Yu, Yd = M(5), M(23); return seen(np.full(3, a) + (L*np.array(B) if run else 0), Yu, Yd, Yd.T if own else M(41), th, v, l)
def comes(run, own, n=59):
    r = 0
    for s in range(3): p = np.random.default_rng(s).normal(size=n); e = 1e-6; J = np.array([(law(p + e*u, run, own) - law(p - e*u, run, own))/(2*e) for u in np.eye(n)]); r = max(r, np.linalg.matrix_rank(J, tol=1e-5))
    return 19 - int(r)
if __name__ == '__main__':
    got = {(own, run): comes(run, own) for own in (False, True) for run in (False, True)}
    print('a sign on the records, every term that nothing forbids: %d come out at the size, %d with running' % (got[False, False], got[False, True])); print('the same, the lowest terms alone and d and e alike by a second rule: %d and %d' % (got[True, False], got[True, True]))
    ok = got == {(False, False): 2, (False, True): 1, (True, False): 5, (True, True): 4}; print('as stated' if ok else 'NOT as stated'); sys.exit(0 if ok else 1)
