# A213, after the cold reading: its main points made again by a program of my own. Written and pushed before its run.
import numpy as np, sympy as sp
from functools import reduce
sx, sy, sz, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex); kr = lambda *a: reduce(np.kron, a)
G = [g for k in range(4) for g in (kr(*([sz]*k+[sx]+[I2]*(3-k))), kr(*([sz]*k+[sy]+[I2]*(3-k))))][:7]; one = np.eye(16)
# 1. S from E = j times L + (4 - j) plain over W with w1 = x, w2 = x^2
x = sp.symbols('x')
for j in range(5):
    p = sp.Poly(sp.expand((1+x+x**2)*(1+x)**j), x, modulus=2); c = lambda n: int(p.coeff_monomial(x**n) % 2)
    print(f'1 E with {j} times L: whole {"odd" if c(1) else "keeps left and right"}, w2 = {c(2)} x^2, half spins: mirror twice nothing {c(2) == 0}, mirror twice minus one {(c(2)+c(1)) % 2 == 0}')
# 2. a charge that the fold turns over: psi -> w C conj(psi) e^(ia). C with C conj(G) C^-1 = G or -G, found by solving
def conj_matrix(s):
    M = np.vstack([np.kron(np.eye(16), s*g)-np.kron(np.conj(g).T, np.eye(16)) for g in G]); u, sv, vh = np.linalg.svd(M); return vh[-1].conj().reshape(16, 16).T if sv[-1] < 1e-9 else None
w = reduce(np.matmul, G[3:7])
for s in (1, -1):
    C = conj_matrix(s)
    if C is None: continue
    C = C/np.sqrt(abs((C@np.conj(C).T)[0, 0])); sq = [(w@C*np.exp(1j*a))@np.conj(w@C*np.exp(1j*a)) for a in (0, 1, 2, 3)]
    print('2 fold with the charge turned over: the square is the same for every phase:', all(np.allclose(q, sq[0]) for q in sq), '; it is', 'plus' if np.allclose(sq[0], one) else 'minus' if np.allclose(sq[0], -one) else 'other', 'one; so the phase can run to pi and take the sign')
# 3. special points: T = -1 on the three, two of the four over; what T g^j leaves alone (N turns by (e, e^-1) on two planes)
for N in (2, 3, 4, 5, 6, 7):
    n = []
    for j in range(N):
        e = np.exp(2j*np.pi*j/N); ev = [-e, np.conj(e)]; n.append(2*sum(abs(v-1) < 1e-9 for v in ev))
    m = [2 for j in range(N)]                                # one mirror in each plane: (a, b) -> (conj a, conj b): every T g^j is a mirror in each plane
    print(f'3 N = {N}: directions across left alone by T g^j, two of the four over: {n}; one mirror in each plane: {m}')
print('  number of special points: edges are odd planes RP^2 with count 1 each, and the counts of an edge add up to an even number: so even')
# 4. the join: the handle h^2 = 1 - (r0/r)^(d-1), dr^2/h^2 + (b h)^2 da^2 + r^2 (sphere of d), b = 2 r0/(d-1)
r, r0, d = sp.symbols('r r0 d', positive=True); H = 1-(r0/r)**(d-1)          # g = dr^2/H + H (b da)^2 + r^2
Rrr = sp.simplify(-sp.diff(H, r, 2)/2-d*sp.diff(H, r)/(2*r)); Rs = sp.simplify((d-1)*(1-H)/r**2-sp.diff(H, r)/r)
print('4 sources of the handle: along r and round the circle', Rrr, ', along the sphere', Rs, '; slope of b h at the middle:', sp.simplify(sp.limit(2*r0/(d-1)*sp.diff(H, r)/2, r, r0)))
def largest(R, D): return 2*np.sin(R)**(1+2/(D-1))*np.cos(R)/(D-1)
print('  largest circle that a tube of size R (sphere of size one) takes, d = 5:', [(R, round(float(largest(R, 5)), 4)) for R in (.05, .1, .3, .5, .7, 1.2)])
# 5. the program space.py again with a share near one
def run(D, R, th, sl):
    F, c, y, s = np.sin(R), np.cos(R), 0., 0.; ok = True
    while c > 0:
        A = (D-1)*(1-c*c)/F**2-c*y/F
        if A <= 0 or y*F > 200: return False
        f2 = th*A; q = sl*max(D*f2, D*c*y/F)+1e-3; ds = 2e-4*F/D; F += -c*ds; c -= f2*F*ds; y += (q+y*y)*ds
    return True
print('5 level sphere reached, d = 5, share .6 / .9 / .97:', {R: [run(5, R, th, 1+.01) for th in (.6, .9, .97)] for R in (.3, .5, .7, .9, 1.2)})
