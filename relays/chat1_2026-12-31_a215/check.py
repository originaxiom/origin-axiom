# A215, after the cold reading: its main points made again by a program of my own. Written and pushed before its run.
import numpy as np, sympy as sp
from scipy.integrate import quad
# 1. the own field of a place that fills a round sphere of two, radius R, thickness d, in flat seven: R^4 times the sum of cos(g)/dist^5
def own(R, d): return R**4*quad(lambda s: (1-s)/(2*R*R*s+d*d)**2.5, 0, 2, epsabs=0, epsrel=1e-10, limit=2000, points=[min(1.9, d*d/(2*R*R)*k) for k in (.1, 1, 10, 100) if d*d/(2*R*R)*k < 1.9])[0]
for R, d in ((1, .02), (1, .01), (2, .01), (3, .02)): print(f'1 R {R} d {d}: own field {own(R, d):.6f}; R^2/(3 d^3) - 1/(3 d) + 5/(24 R) = {R*R/(3*d**3)-1/(3*d)+5/24/R:.6f}; without the first two {own(R, d)-R*R/(3*d**3)+1/(3*d):.4f} against {5/24/R:.4f}')
O4, O6 = 8*np.pi**2/3, 16*np.pi**3/15                       # spheres of four and of six
# place of charge Q = 3 q O4 (far field 1 - q/r^3) and tension Q (books' tie), in units 1/(2 k^2): place Q 4 pi R^2; flux Q^2/2 * 8 pi^2 * (5/24)/R / (5 O6). The square needs flux = place/2
R3 = (0.5*8*np.pi**2*(5/24)/(5*O6))*(3*O4)/(2*np.pi); print('  the square needs R^3 =', round(R3, 4), 'q, R =', round(R3**(1/3), 3), 'q^(1/3); there 1 - q/R^3 =', round(1-1/R3, 3), ': below nothing')
# in general L^3 = 2 B/b: flux = place/2 with a free flux phi times stronger in energy than the own one: R^3 grows with phi
print('  R / q^(1/3) if the flux had more energy than the own one, times 1, 10, 1000:', [round((R3*k)**(1/3), 2) for k in (1, 10, 1000)])
# 2. A at or below nothing: u^3 (A - b u + B u^2)
for A in (0., -.1, -1.):
    r = np.roots([5, -8, 3*A]) if A else np.array([8/5]); r = [z.real for z in np.atleast_1d(r) if abs(z.imag) < 1e-12 and z.real > 1e-9]; V = lambda u: u**3*(A-2*u+u*u); fn = lambda z: V(z**-3)
    print('2 A =', A, [('valley' if fn(z*1.001)+fn(z*.999)-2*fn(z) > 0 else 'top', 'left over', round(V(u), 4)) for u in r for z in [u**(-1/3)]])
# 3. a round small sphere of three beside: scalar curving of K x (S^3 of size s): -6/L^2 + 6/s^2
print('3 K beside a small round sphere of three: curving above nothing for s < L')
# 4. shares: constant, places of two (power 4), curving
x, l, t = sp.symbols('x l t'); s = sp.solve([l+t+3-3*x, 3*l+4*t+15], [l, t], dict=True)[0]; b = sp.expand(12*s[l]+20*s[t]+90); print('4 constant', s[l], ', places that fill two', s[t], ', bend', b, ', valley for x <', sp.solve(b, x))
# 5. ours curved in space: growth while speeding up, n = 3, nothing there, open ours; start at the turn with share w of the space curving in H^2
def grow(n, w):
    lam = np.sqrt(2*(n+2)/n); tot = 0.
    for sg in (1, -1):
        ph, v, N = 0., 0., 0.; k0 = w/(1-w)/3; dt = 2e-4
        for i in range(20000000):
            VV = np.exp(-lam*ph); H = np.sqrt((v*v/2+VV)/3+k0*np.exp(-2*N))
            if v*v > VV or N < -12: break
            h = dt/H; v += sg*h*(-3*H*v+lam*VV); ph += sg*h*v; N += sg*dt
            if N > 25: break
        tot += abs(N)
    return np.exp(tot)
print('5 growth while ours speed up, n = 3, share of ours\' own curving at the turn 0, .5, .9, .99, .999:', [round(float(grow(3, w)), 1) for w in (0, .5, .9, .99, .999)])
