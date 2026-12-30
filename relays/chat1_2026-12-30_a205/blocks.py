"""A205, T1 to T3. The blocks H(j; a, b, c), exact where it can be, and tried on many shapes."""
import numpy as np, sympy as sp
from math import sqrt
rng = np.random.default_rng(205)
S = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
def spin(n):                       # spin j = n/2
    j = n/2; m = j-np.arange(n+1)
    up = np.diag(np.sqrt(np.maximum(j*(j+1)-m[1:]*(m[1:]+1), 0)), 1).astype(complex)
    return [(up+up.conj().T)/2, (up-up.conj().T)/2j, np.diag(m).astype(complex)]
JS = {n: spin(n) for n in range(0, 61)}
def H(n, a, b, c):
    J = JS[n]; w = (b*c, c*a, a*b)
    return (a*a+b*b+c*c)*np.eye(2*(n+1))+4*sum(w[i]*np.kron(J[i], S[i]) for i in range(3))
def levels(n, a, b, c): return np.linalg.eigvalsh(H(n, a, b, c))/(2*a*b*c)
# T1: published, block n+1 = N : d/2+N/d twice; d/2 +- sqrt(4 p q d^2+(p-q)^2)/d with p+q = N, p, q >= 1
bad = 0
for d in (0.3, 1, 2, 3.7, 4, 5.5, 9):
    for n in range(0, 12):
        N = n+1; pub = [d/2+N/d]*2
        for p in range(1, N): pub += [d/2+sqrt(4*p*(N-p)*d*d+(2*p-N)**2)/d, d/2-sqrt(4*p*(N-p)*d*d+(2*p-N)**2)/d]
        bad = max(bad, np.abs(np.sort(pub)-levels(n, 1, 1, d)).max())
print('T1 largest difference from the published list:', f'{bad:.1e}')
# T2, T3 exactly on the two halves (total spin k): compressions J_i s_i -> K_i^2/k - 1/2 (k = j+1/2), -K_i^2/(k+1) - 1/2 (k = j-1/2)
err = 0
for n in range(1, 9):
    J = JS[n]; K = [np.kron(J[i], np.eye(2))+np.kron(np.eye(n+1), S[i])/2 for i in range(3)]
    K2 = sum(k@k for k in K); ev, U = np.linalg.eigh(K2)
    for k, sign in ((n/2+.5, 1), (n/2-.5, -1)):
        V = U[:, np.abs(ev-k*(k+1)) < 1e-6]
        for i in range(3):
            L = V.conj().T@np.kron(J[i], S[i])@V; Ki2 = V.conj().T@K[i]@K[i]@V
            R = (Ki2/k if sign > 0 else -Ki2/(k+1))-np.eye(V.shape[1])/2
            err = max(err, np.abs(L-R).max())
print('   the two compressions hold up to:', f'{err:.1e}')
a, b, c, r = sp.symbols('a b c r', positive=True)
print('T2 least on the upper half >= a^2+b^2+c^2-2(ab+bc+ca)+4bc(k+1), with bc the least product; minus [4bc k+(a-b-c)^2] =',
      sp.expand(a**2+b**2+c**2-2*(a*b+b*c+c*a)+4*b*c*(r+1)-4*b*c*r-(a-b-c)**2))
u, v, w = sp.symbols('u v w', positive=True)
print('T3 2(ab+bc+ca)-a^2-b^2-c^2 with a=u^2..: ', sp.factor(2*(u*u*v*v+v*v*w*w+w*w*u*u)-u**4-v**4-w**4))
# trials
worst = 0; inside = 0; crossed_out = 0; tot_in = tot_out = 0; notone = 0
for t in range(6000):
    L = np.exp(rng.normal(0, rng.choice([.3, 1, 2]), 3)); s = np.sort(np.sqrt(L))[::-1]; tri = s[0] < s[1]+s[2]
    cr = 0
    for n in range(0, 25):
        neg = int((levels(n, *L) < 0).sum()); worst = max(worst, neg-n); cr += (n+1)*(n-neg)
    if tri: tot_in += 1; inside += cr != 0
    else: tot_out += 1; crossed_out += cr > 0
print('T2 most levels below nothing, less 2j, over 6000 shapes and 25 blocks:', worst)
print('T3 shapes with sqrt(a) < sqrt(b)+sqrt(c):', tot_in, 'with a crossed level:', inside, '; the others:', tot_out, 'with a crossed level:', crossed_out)
def count(L, nmax=60):
    return sum((n+1)*(n-int((levels(n, *L) < 0).sum())) for n in range(0, nmax))
print('counts, two alike (compare A204: 2, 2, 8, 20, 66):', [count((1, 1, d)) for d in (4.0001, 5, 6, 8, 10)])
print('counts, three unlike, a longest:', [(L, count(L)) for L in ((5, 1, 1.2), (7, 1, 1.3), (9, 1, 1.5), (10, 1, 2), (12, 1, 2), (14, 1, 2))])
