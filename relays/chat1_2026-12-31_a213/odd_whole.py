# E8, E9
import numpy as np, sympy as sp
from functools import reduce
sx, sy, sz, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex); kr = lambda *a: reduce(np.kron, a)
G = [g for k in range(4) for g in (kr(*([sz]*k+[sx]+[I2]*(3-k))), kr(*([sz]*k+[sy]+[I2]*(3-k))))][:7]; one = np.eye(16)
# w(S) = w(W) w(L)^2 with w1(W) = x, w2(W) = x^2 (mirror twice minus one) or 0 (mirror twice nothing), mod 2
x = sp.symbols('x')
for name, w2 in (('W with mirror twice minus one', x**2), ('W with mirror twice nothing', 0)):
    for across, wE in (('two of the four turned over', (1+x)**2), ('none', sp.Integer(1)), ('all four', (1+x)**4)):
        p = sp.Poly(sp.expand((1+x+w2)*wE), x, modulus=2); c = lambda n: p.coeff_monomial(x**n) % 2
        print(f'{name}, {across}: w1 = {c(1)} x, w2 = {c(2)} x^2; half spins, mirror twice nothing: {c(2) == 0}; mirror twice minus one: {(c(2)+c(1)) % 2 == 0}')
# the odd turn at a special point: three of the history and j of the four; done twice on half spins, mirrors with square e
for e in (1, -1):
    g = [a if e == 1 else 1j*a for a in G]
    for j in range(5):
        m = reduce(np.matmul, g[:3+j]); s = (m@m)[0, 0].real
        for N in (2, 5):                                    # does it go with the N turns (planes 3,4 and 5,6 by opposite angles)?
            a = 2*np.pi/N; r = lambda p, q, t: np.cos(t/2)*one-np.sin(t/2)*G[p]@G[q]; U = r(3, 4, a)@r(5, 6, -a); mi = np.linalg.inv(m); W = m@U@mi
            ok = np.allclose(W, U); inv = np.allclose(W, np.linalg.inv(U))
            print(f'mirror twice {e:+d}, {3+j} mirrors: twice {s:+.0f}; the {N} turns', 'kept' if ok else 'turned round' if inv else 'changed', '; allowed' if s > 0 and (ok or inv) else '; no', end=' | ')
        print()
U = r(3, 4, 2*np.pi/5)@r(5, 6, -2*np.pi/5); print('five turns done five times on half spins: nothing:', np.allclose(np.linalg.matrix_power(U, 5), one) or 'minus one' if np.allclose(np.linalg.matrix_power(U, 5), -one) else np.allclose(np.linalg.matrix_power(U, 5), one))
