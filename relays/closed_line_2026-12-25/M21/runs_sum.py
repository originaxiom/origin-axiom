"""M21. The sum over runs of one letter, as an operator on functions of x from 0 to 1:  (L f)(x) = sum over k from 1 on of z^k (x + k)^(-2 s) f(1/(x + k)).  z is the weight of a letter, s the weight of the size:
a closed history of n letters and size L counts z^n e^(-s L), an odd one with a plus or a minus. For |z| < 1 the sum is a sum; for z = 1 and s on the middle line it is not, and it is gone on with by Hurwitz' zeta."""
from math import factorial
import numpy as np
N = 26; t = np.cos(np.pi*(np.arange(N) + .5)/N); X = (t + 1)/2; B = (-1)**np.arange(N)*np.sin(np.pi*(np.arange(N) + .5)/N)                 # Chebyshev places and their weights
def basis(u):
    """values at u of the N functions that are one at one place and nought at the others"""
    u = np.atleast_1d(u)[:, None]; d = u - X[None]; hit = np.abs(d) < 1e-15; d[hit] = 1; w = B/d; out = w/w.sum(1, keepdims=True); r = hit.any(1); out[r] = hit[r]; return out
J = 10; V = (np.cos(np.pi*(np.arange(J) + .5)/J) + 1)/2/41                                                                              # near nought the same functions by their first ten powers
P = np.linalg.solve(np.vander(V*41, J, increasing=True), basis(V))*(41.**np.arange(J))[:, None]
def L(s, z=1., K=None):
    s = complex(s); a = abs(z); K = K or (int(np.ceil(np.log(1e-17)/np.log(a))) + 5 if a < .9999 else 40); k = np.arange(1, K + 1); M = np.zeros((N, N), dtype=complex)
    for i, x in enumerate(X): M[i] = ((z**k)*(x + k)**(-2*s)) @ basis(1/(x + k))
    if a >= .9999:                                                                                                                    # the rest, from K + 1 on, by powers
        for i, x in enumerate(X):
            q = x + K + 1; tail = np.array([em(2*s + m, q) for m in range(J)]); M[i] += tail @ P
    return M
def em(e, q):
    """Hurwitz' zeta at e, q for a large q, by Euler and Maclaurin; it is there for every e but one"""
    n = [1/6, -1/30, 1/42, -1/30, 5/66, -691/2730, 7/6]; r = q**(1 - e)/(e - 1) + q**(-e)/2; poch = e
    for j, bn in enumerate(n, 1): r += bn/factorial(2*j)*poch*q**(-e - 2*j + 1); poch = poch*(e + 2*j - 1)*(e + 2*j)
    return r
def det(s, sign, z=1.): return np.linalg.det(np.eye(N) - sign*L(s, z))
def root(s0, sign, z=1., steps=40):
    """a zero of the determinant near s0, by the secant rule"""
    a, b = complex(s0), complex(s0) + 1e-3*(1 + 1j); fa, fb = det(a, sign, z), det(b, sign, z)
    for _ in range(steps):
        if abs(fb - fa) < 1e-300: break
        c = b - fb*(b - a)/(fb - fa); a, fa, b = b, fb, c; fb = det(b, sign, z)
        if abs(b - a) < 1e-12: break
    return b
if __name__ == '__main__':
    ref = {1: (13.77975, 17.73856, 19.42348), -1: (9.53370, 12.17301, 14.35851, 16.13807, 16.64426, 18.18092, 19.48471)}; print('chance at s = 1, plus: %.1e' % abs(det(1.0000001, 1)))
    for sg in (1, -1): print('sign %+d: %s' % (sg, '  '.join('%.5f (off the middle line %.0e)' % (abs(v.imag), abs(v.real - .5)) for v in [root(.5 + 1j*r, sg) for r in ref[sg]])))
