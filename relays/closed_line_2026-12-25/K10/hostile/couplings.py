"""Hostile reading of K10, points 1 and 2: what the numbers in front do, and what a scalar in the five adds.  Uses only A, B and the angle (strengths.py).  No data.
A coupling without derivatives that treats its three waves alike is  P y0^3 + Q y0 r^2 + c, up to one factor.  The volume has P = 1/(3 sqrt3), Q = -1/(2 sqrt3); the trace of the
product, tr abc, has the same P and Q = +1/sqrt3.      python3 couplings.py"""
import numpy as np
from strengths import LIST, stationary, S3
VOL, TRP = (1/(3*S3), -1/(2*S3)), (1/(3*S3), 1/S3)
def invariants():
    """how many numbers, linear in each of three symmetric tensors, no turn of the frame changes"""
    B = [np.outer(*np.eye(3)[[i, j]]) for i in range(3) for j in range(i, 3)]; B = [(b + b.T)/(2 if np.trace(b) else 2**.5) for b in B]; I, rows = np.eye(6), []
    for g in ([[0, 1, 0], [-1, 0, 0], [0, 0, 0]], [[0, 0, 1], [0, 0, 0], [-1, 0, 0]]):
        g = np.array(g, float); M = np.array([[np.sum(x*(g @ y - y @ g)) for y in B] for x in B]); rows.append(np.kron(np.kron(M, I), I) + np.kron(np.kron(I, M), I) + np.kron(np.kron(I, I), M))
    return int((np.linalg.svd(np.concatenate(rows), compute_uv=False) < 1e-9).sum())
def tensor(A, B, d, P, Q):
    """the symmetric three-index form T with T(v, v, v) = the cubic"""
    T = np.zeros((3, 3, 3)); T[0, 0, 0] = P; C, S = A*np.cos(d), A*np.sin(d); c = {(1, 1, 1): C + B, (1, 1, 2): -S, (1, 2, 2): -C + B/3, (2, 2, 2): S}
    for i in (1, 2):
        for p in ((0, i, i), (i, 0, i), (i, i, 0)): T[p] = Q/3
    for i in range(1, 3):
        for j in range(1, 3):
            for k in range(1, 3): T[i, j, k] = c[tuple(sorted((i, j, k)))]
    return T
size = lambda T, v: np.linalg.svd(6*np.einsum('ijk,i->jk', T, v), compute_uv=False)
def returning(A, B, d, P, Q):
    out = []
    for t in stationary(A, B, d):
        k = A*np.cos(3*t + d) + B*np.cos(t)                                   # (3P - 2Q) z^2 - 3 k z + Q = 0 at r = 1
        for z in np.roots([3*P - 2*Q, -3*k, Q]):
            if abs(z.imag) < 1e-12 and z.real > 0: v = np.array([z.real, np.cos(t), np.sin(t)]); out.append(v/np.linalg.norm(v))
    return out
def show(s): return ' : '.join('%.2f' % (x/s[0]) for x in s)
def complex_ones(T, tries=400):
    """unit complex v with T(v, v, .) along the complex conjugate of v: what 'returns itself' has to mean if v may be multiplied by a phase"""
    R, out = np.random.default_rng(3), []
    for _ in range(tries):
        x = R.normal(size=6); x /= np.linalg.norm(x); lam = 0
        def F(x):
            v = x[:3] + 1j*x[3:6]; w = np.einsum('ijk,i,j->k', T, v, v)*6 - x[6]*v.conj(); return np.concatenate([w.real, w.imag, [x[:6] @ x[:6] - 1]])
        v = x[:3] + 1j*x[3:]; lam = abs(np.einsum('ijk,i,j,k', T, v, v, v))*6; x = np.append(x, lam)
        for _ in range(60):
            f = F(x); J = np.array([(F(x + 1e-6*e) - F(x - 1e-6*e))/2e-6 for e in np.eye(7)]).T; s = np.linalg.lstsq(J, -f, rcond=1e-9)[0]; x = x + s*min(1, .5/np.linalg.norm(s))
            if np.abs(s).max() < 1e-12: break
        if np.abs(F(x)).max() > 1e-9 or abs(x[6]) < 1e-6: continue
        v = x[:3] + 1j*x[3:6]; real = abs(abs(np.sum(v*v)) - 1) < 1e-6                 # one phase away from a real one
        if all(abs(abs(np.vdot(v, u[0])) - 1) > 1e-6 for u in out): out.append((v, real, size(T, v)))
    return out
if __name__ == '__main__':
    print('1. Numbers that can be made of three symmetric tensors, linear in each and without derivatives: %d.  tr a tr b tr c; tr a tr bc and the two like it; tr abc.' % invariants())
    g, ring = np.array([1., 0, 0]), lambda P, Q: np.array([(Q/(3*Q - 3*P))**.5, (1 - Q/(3*Q - 3*P))**.5, 0])
    print('2. The same histories, two couplings (sizes against the largest)'); print('   %-46s %-22s %s' % ('', 'the volume', 'the trace of the product'))
    zero = [tensor(0, 0, 0, *X) for X in (VOL, TRP)]; print('   %-46s %-22s %s' % ('along g, every history', *(show(size(T, g)) for T in zero))); print('   %-46s %-22s %s' % ('the ring where c = 0 (five ticks, seven ticks)', *(show(size(T, ring(*X))) for T, X in zip(zero, (VOL, TRP)))))
    for run, A, B, d in LIST[:3]:
        a, b = ([show(size(tensor(A, B, d, *X), v)) for v in sorted(returning(A, B, d, *X), key=lambda v: -v[0])] for X in (VOL, TRP)); print('   %-46s %s\n   %-46s %s' % (run + ', beside g: the volume', ' | '.join(sorted(set(a), key=a.index)), '     the trace of the product', ' | '.join(sorted(set(b), key=b.index))))
    x = np.array([1., 2, 3]); D = np.abs(np.linalg.eigvalsh(np.array([[0, x[2], x[1]], [x[2], 0, x[0]], [x[1], x[0], 0]]))); print('   three ticks, the scalar along the edges as 1 : 2 : 3    the volume %s    the trace of the product %s' % (show(np.sort(D)[::-1]), show(x[::-1])))
    print('   The numbers in front alone set the ratio along g: with P and Q it is |3 P| : |Q| : |Q|, anything.')
    w = max(abs(6*(np.linalg.eigvalsh(np.einsum('ijk,i->jk', tensor(A, B, d, *X), v)) - (X[0] - X[1]/3)*v[0])).min() for r, A, B, d in LIST for X in (VOL, TRP) for v in returning(A, B, d, *X))
    print('   Along every direction beside g one of the three is (6 P - 2 Q) y0, to 1e-9: %s.  For the volume that is sqrt3 y0, the largest or the next; for the trace of the product it is 0.' % (w < 1e-9))
    run, A, B, d = LIST[1]; T = tensor(A, B, d, *VOL); C = complex_ones(T); print('3. If the scalar stands in a five it is complex.  %s, the volume: directions that return themselves up to a phase: %d real, and at least %d that no phase makes real' % (run, sum(c[1] for c in C), sum(not c[1] for c in C)))
    for s in sorted({show(c[2]) for c in C if not c[1]}, reverse=True): print('      strengths along those that are not real: %s' % s)
    R = np.random.default_rng(5); v = R.normal(size=3); w = v + 1j*R.normal(size=3); J = lambda v: abs(np.linalg.det((lambda H, K: H @ K - K @ H)(*(m @ m.conj().T for m in (np.einsum('ijk,i->jk', 6*T, v), np.einsum('ijk,i->jk', 6*T, v.conj()))))))
    print('   up kind with v, down kind with its conjugate: the number that tells matter from its opposite (the determinant of the commutator) is 0 for a real v: %s; for a v drawn at random it is not: %s' % (J(v/np.linalg.norm(v)) < 1e-12, J(w/np.linalg.norm(w)) > 1e-4))
