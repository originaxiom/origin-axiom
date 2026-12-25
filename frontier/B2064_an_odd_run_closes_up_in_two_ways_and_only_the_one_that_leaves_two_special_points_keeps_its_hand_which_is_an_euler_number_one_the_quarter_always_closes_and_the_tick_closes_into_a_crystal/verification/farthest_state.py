"""Two small exact facts (main, 2026-12-24). No data.
A. Among all states of two records in SU(2), the commutator's trace k = x^2+y^2+z^2-xyz-2 runs over [-2, 2]; 2 is 'the two cancel'. Its least value -2 is taken at one state only, (0,0,0), the common point.
B. On the quarter road (L -> its lift in SU(2), swap -> i x its lift) an even run has a real trace, an odd one an imaginary trace, and the net hand is the sign of that imaginary part."""
import itertools, sys
import numpy as np, sympy as sp
x, y, z = sp.symbols('x y z', real=True)
k = x**2 + y**2 + z**2 - x*y*z - 2
print('A. k + 2 - [(z - xy/2)^2 + x^2 + y^2 (1 - x^2/4)] =', sp.expand(k + 2 - ((z - x*y/2)**2 + x**2 + y**2*(1 - x**2/4))), ': every term is >= 0 for |x| <= 2, and all vanish only at x = y = z = 0')
rng = np.random.default_rng(1); 
def su2():
    v = rng.normal(size=4); v /= np.linalg.norm(v); a = v[0] + 1j*v[1]; b = v[2] + 1j*v[3]; return np.array([[a, b], [-b.conjugate(), a.conjugate()]])
ks = [np.trace(a @ b @ a.conj().T @ b.conj().T).real for a, b in ((su2(), su2()) for _ in range(20000))]; print('   20000 random states: k from %.4f to %.4f' % (min(ks), max(ks)))
i = np.array([[1j, 0], [0, -1j]]); j = np.array([[0, 1], [-1, 0]], complex); print('   at the common point l =', (np.round((i @ j @ np.linalg.inv(i) @ np.linalg.inv(j)).real, 3) + 0.0).tolist(), '; so nothing there survives making l trivial')
# B
q1 = np.eye(2, dtype=complex); kq = i @ j
def lift(f):                                                        # u in SU(2) with u i u^-1 = f(i), u j u^-1 = f(j)
    A, B = f; M = np.vstack([np.kron(q1, A) - np.kron(i.T, q1), np.kron(q1, B) - np.kron(j.T, q1)])   # A u = u i  -> (1 x A - i^T x 1) vec u = 0
    _, s, v = np.linalg.svd(M); u = v[-1].conj().reshape(2, 2, order='F'); assert s[-1] < 1e-9 < s[-2]; return u / np.sqrt(np.linalg.det(u))
uL, uP = lift((i, i @ j)), lift((j, i)); XL, XP = uL, 1j * uP
print('B. swap twice on the doublet:', (np.round(XP @ XP, 6).real + 0.0).tolist(), ' determinant of the swap:', round(np.linalg.det(XP).real, 6), ' of L:', round(np.linalg.det(XL).real, 6))
sg = lambda v: 0 if abs(v) < 1e-9 else (1 if v > 0 else -1)
n = bad = none = 0; evenreal = True; seen = set()
for size in range(1, 13):
    for bits in itertools.product((0, 1), repeat=size):               # a run: size adds, a swap after some of them
        w = ''.join('L' + ('P' if t else '') for t in bits); X = q1
        for ch in w: X = X @ (XL if ch == 'L' else XP)
        tr = np.trace(X)
        if sum(bits) % 2 == 0: evenreal &= abs(tr.imag) < 1e-9; continue
        ev = np.angle(np.linalg.eigvals(X)) / (2*np.pi); S = sum(sg(np.sin(2*np.pi*t)) if abs(np.sin(2*np.pi*t)) > 1e-9 else 0 for t in ev)
        n += 1; bad += not (abs(tr.real) < 1e-9 and S == 2 * sg(tr.imag)); none += S == 0
print('   %d odd runs of up to 12 adds (words, not classes): exceptions to "hand = sign of the imaginary part of the trace": %d; without a hand (trace 0): %d; every even run has a real trace: %s' % (n, bad, none, evenreal))
