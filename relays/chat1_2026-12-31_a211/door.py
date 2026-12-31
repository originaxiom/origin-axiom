import mpmath as mp, numpy as np, itertools, random
mp.mp.dps = 40; random.seed(3)
# H1. potential F(s), s = |z0|^2 - |z1|^2 - |z2|^2 - |z3|^2, z0 = sqrt(1 + z1^2 + z2^2 + z3^2) on the quadric; F' by w: P(w)
P = lambda w: (mp.mpf(3)/2*(w-mp.sin(w)*mp.cos(w)))**(mp.mpf(1)/3)
def hess(z, P=P):                               # F_{i jbar} in the coordinates z1, z2, z3, exactly from F(s): F' s_ij + F'' s_i s_jbar
    z0 = mp.sqrt(1+sum(a*a for a in z)); s = (z0*mp.conj(z0)-sum(a*mp.conj(a) for a in z)).real
    w = mp.acos(s); Fs = lambda t: -P(mp.acos(t))/mp.sqrt(1-t*t)      # dF/ds, dw/ds = -1/sin w
    d1 = Fs(s); d2 = mp.diff(Fs, s); si = [z[i]/z0*mp.conj(z0)-mp.conj(z[i]) for i in range(3)]
    M = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3): M[i, j] = d1*(z[i]*mp.conj(z[j])/(z0*mp.conj(z0))-(i == j))+d2*si[i]*mp.conj(si[j])
    return M, z0, w
def vol(z, P=P): M, z0, w = hess(z, P); return (mp.det(M)*z0*mp.conj(z0)).real, w, M
pts = []
while len(pts) < 6:
    z = [mp.mpc(random.gauss(0, .6), random.gauss(0, .5)) for _ in range(3)]
    try:
        v, w, M = vol(z)
        if .1 < w < 3: pts.append(z)
    except Exception: pass
print('H1 det F_(i jbar) |z0|^2 at places by lot (the same number everywhere = nothing there):', [mp.nstr(vol(z)[0], 25) for z in pts[:3]], '; spread', mp.nstr(max(vol(z)[0] for z in pts)-min(vol(z)[0] for z in pts), 3))
print('   lengths positive:', all(min(mp.eigh(vol(z)[2])[0]) > 0 for z in pts), '; control, power 1/2 for 1/3: spread', mp.nstr(max(vol(z, lambda w: P(w)**1.5)[0] for z in pts)-min(vol(z, lambda w: P(w)**1.5)[0] for z in pts), 3))
print('   w, the history\'s rods (along, across, in units of the middle), the three beside (outward step for dw, round):')
r0 = None
for w in ('0.001', '0.5', '1', '2', '2.8', '3.1', '3.14'):
    w = mp.mpf(w); z = [mp.mpc(0, mp.sin(w/2)), mp.mpf(0), mp.mpf(0)]; M, z0, _ = hess(z); L = lambda v: mp.sqrt((sum(v[i]*M[i, j]*mp.conj(v[j]) for i in range(3) for j in range(3))).real)
    a, b = L([z0, 0, 0]), L([0, z0, 0]); c, d = L([mp.mpc(0, mp.cos(w/2)/2), 0, 0]), L([0, z[0], 0]); r0 = r0 or (a, b)
    print('    ', mp.nstr(w, 4), mp.nstr(a/r0[0], 6), mp.nstr(b/r0[1], 6), '   ', mp.nstr(c, 6), mp.nstr(d, 6))
step = lambda w: mp.sqrt(((mp.cos(w/2)/2)**2*hess([mp.mpc(0, mp.sin(w/2)), mp.mpf(0), mp.mpf(0)])[0][0, 0]).real)
print('   way from the history to w = pi:', mp.nstr(mp.quad(step, [mp.mpf('1e-8'), 1, 3, mp.pi-mp.mpf('1e-8')]), 8), '; the history\'s rod in the middle:', mp.nstr(r0[1], 8))
# H2. so(3,1): boosts K, turnings J. Sets of motions that carry each place of the saddle to each other; eigenvalues of ad
def E(i, j, s): m = np.zeros((4, 4)); m[i, j] = 1; m[j, i] = s; return m
K = [E(0, i, 1) for i in (1, 2, 3)]; Jr = [E(2, 3, -1), E(3, 1, -1), E(1, 2, -1)]; so = K+Jr
def ad(x, B): A = np.array([b.flatten() for b in B]).T; return np.array([np.linalg.lstsq(A, (x@b-b@x).flatten(), rcond=None)[0] for b in B]).T
n1, n2 = K[0]-Jr[1]*1, K[1]+Jr[0]*1                         # candidates for the shears belonging to the boost K3
best = min(((s1, s2) for s1 in (1, -1) for s2 in (1, -1)), key=lambda t: np.abs((K[0]+t[0]*Jr[1])@(K[1]+t[1]*Jr[0])-(K[1]+t[1]*Jr[0])@(K[0]+t[0]*Jr[1])).max())
n1, n2 = K[0]+best[0]*Jr[1], K[1]+best[1]*Jr[0]; print('H2 the two shears commute:', np.allclose(n1@n2, n2@n1))
for t in (0, .7, 3): B = [K[2]+t*Jr[2], n1, n2]; o = np.array([(b@np.array([1, 0, 0, 0]))[1:] for b in B]); print(f'   stretch + {t} turn + shears: carries each place to each: {np.linalg.matrix_rank(o) == 3}; eigenvalues of ad of the first:', np.round(np.linalg.eigvals(ad(B[0], B)), 3))
rng = np.random.default_rng(1); mx = 0
for k in (3, 4, 6):                                          # motions of flat k directions: ad has no real part, ever
    T = [np.pad(E(i, j, -1)[:0], 0) for i in range(0) for j in range(0)]
    gens = []
    for i, j in itertools.combinations(range(k), 2): m = np.zeros((k+1, k+1)); m[i, j] = 1; m[j, i] = -1; gens.append(m)
    for i in range(k): m = np.zeros((k+1, k+1)); m[i, k] = 1; gens.append(m)
    for _ in range(200): x = sum(c*g for c, g in zip(rng.normal(size=len(gens)), gens)); mx = max(mx, np.abs(np.linalg.eigvals(ad(x, gens)).real).max())
print('   motions of a flat space, 600 by lot: largest real part of an eigenvalue of ad', f'{mx:.0e}')
# H4. eleven gammas
from functools import reduce
sx, sy, sz, I2 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2, dtype=complex); kr = lambda *a: reduce(np.kron, a)
G = [m for k in range(5) for m in (kr(*([sz]*k+[sx]+[I2]*(4-k))), kr(*([sz]*k+[sy]+[I2]*(4-k))))]+[kr(sz, sz, sz, sz, sz)]
pr = lambda s: reduce(np.matmul, [G[i] for i in s]); one = np.eye(32); H, N, z = (0, 1, 2), (3, 4, 5), (6,)
fold, turn = pr(N+z), pr(H+z)
print('H4 fold (three beside + line) twice', '+1' if np.allclose(fold@fold, one) else '-1', '; odd turn with the line twice', '+1' if np.allclose(turn@turn, one) else '-1', '; the two on half spins', 'commute' if np.allclose(fold@turn, turn@fold) else 'anticommute' if np.allclose(fold@turn, -turn@fold) else '?')
for name, s in (('odd turn alone, three', H), ('with the three beside, six', H+N), ('with all, seven', H+N+z)): m = pr(s); print('  ', name, 'twice', '+1' if np.allclose(m@m, one) else '-1', '; with the fold', 'commutes' if np.allclose(fold@m, m@fold) else 'anticommutes')
