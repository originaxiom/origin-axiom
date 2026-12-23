"""B2042: the two non-Galois quadratic extensions of K = Q(sqrt-3) unramified outside 2 and 3 carry no Hecke character of the wave's type.
L = K(sqrt(+-sqrt-3)) = Q[x]/(x^4 + 3) and L = K(sqrt(+-2 sqrt-3)) = Q[x]/(x^4 + 12). Their fundamental units, from PARI/GP 2.15
(`bnfinit(x^4+3,1).fu`, `bnfinit(x^4+12,1).fu`): x^3/2 - x/2 + 1 and -3x^2/4 - 2x - 5/2. A character of infinity type (a, b) at the two
complex places, with a - b = +-1 (the type that gives a zero mode of the Dirac operator, B2040), must make the unit's phase
e1^a e2^b /|e1^a e2^b| a root of unity. Run: python3 units.py"""
import numpy as np
FIELDS = (("x^4 + 3", [1, 0, 0, 0, 3], lambda x: .5*x**3-.5*x+1), ("x^4 + 12", [1, 0, 0, 0, 12], lambda x: -.75*x**2-2*x-2.5))
def check(poly, unit, amax=40, qmax=48):
    r = np.roots(poly); e = [unit(z) for z in r if z.imag > 0]; f1, f2 = (np.angle(v)/np.pi for v in e); hits = []
    allroots = [unit(z) for z in r]; assert abs(abs(np.prod(allroots))-1) < 1e-9                     # a unit
    for a in range(-amax, amax+1):
        for b in (a-1, a+1):
            v = (a*f1+b*f2) % 2
            if any(abs(v*q-round(v*q)) < 1e-7 for q in range(1, qmax+1)): hits.append((a, b))
    return abs(e[0]), abs(e[1]), f1, f2, hits
if __name__ == "__main__":
    for name, poly, unit in FIELDS:
        m1, m2, f1, f2, hits = check(poly, unit); print("%s: |e1| = %.6f, |e2| = %.6f, phases/pi %.9f and %.9f; infinity types with |a| <= 40 that work: %s" % (name, m1, m2, f1, f2, hits or "none"))
