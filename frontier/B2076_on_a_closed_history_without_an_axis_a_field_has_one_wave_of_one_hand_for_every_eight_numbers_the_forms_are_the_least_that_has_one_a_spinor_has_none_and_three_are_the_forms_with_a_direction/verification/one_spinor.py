"""Can one wave with spin have a hand on the closed space of an odd run? Near a special point the run's T is a turn by 1/(2n) with a mirror (n the order of the axis). On a spinor with a phase it is z s3 exp(i pi s3/(2n)),
and T^(2n) = 1 asks z^(2n) = -1. The point's share of the net number (left less right, right being where T acts by the opposite) is the average over the odd powers k of 2 tr(T^k)/det(1 - T^k), the even powers giving nothing.
On forms the like is tr over even less odd degrees. Exact by the closed sum in the text, here in numbers; and how a half-turn round a strand acts when done twice. No data."""
import numpy as np
def point(n, j, forms=False):
    z = np.exp(1j*np.pi*(2*j + 1)/(2*n)); a = np.pi/n; tot = 0
    for k in range(1, 2*n, 2):
        g = np.array([[np.cos(a*k), -np.sin(a*k), 0], [np.sin(a*k), np.cos(a*k), 0], [0, 0, -1]]); d = np.linalg.det(np.eye(3) - g)
        if forms: tr = np.linalg.det(np.eye(3) - g)                                    # sum of (-1)^p tr on p-forms
        else: s = np.diag([z*np.exp(1j*a/2), -z*np.exp(-1j*a/2)]); assert np.allclose(np.linalg.matrix_power(s, 2*n), np.eye(2)); tr = 2*np.trace(np.linalg.matrix_power(s, k))
        tot += tr/d
    return tot/(2*n)
vals = {}
for n in range(1, 13):
    v = [point(n, j) for j in range(2*n)]; assert all(abs(x.imag) < 1e-12 and abs(abs(x.real) - 0.25) < 1e-12 for x in v); vals[n] = sorted({round(float(x.real), 10) for x in v}); assert abs(point(n, 0, True) - 0.5) < 1e-12
print('one spinor, any phase: the share of a special point, for axes of order 1 to 12:', vals)
print('so two special points give 0 or +-1/2; a net number is whole, so it is 0. Forms: 1/2 at each point, and 1.')
two = sorted({round(a + b + c + d, 10) for a in (-.25, .25) for b in (-.25, .25) for c in (-.25, .25) for d in (-.25, .25)}); print('two spinors together, or one with a doublet: the whole numbers among', two, 'are', [x for x in two if x == int(x)])
turn = lambda a: np.diag([np.exp(1j*a/2), np.exp(-1j*a/2)]); h = turn(np.pi); assert np.allclose(h @ h, -np.eye(2))
print('a half-turn round a strand, done twice, on a spinor:', (h @ h).real[0, 0], '; on numbers that come back after one full turn: 1. So with h h = 1 a spinor needs a further phase s with s s = -1, a quarter')
ok = all(np.allclose((lambda m: m @ m)(s*h), np.eye(2)) == np.isclose(s*s, -1) for s in np.exp(2j*np.pi*np.arange(8)/8)); print('of the eighth roots of one just the two quarters do:', ok)
