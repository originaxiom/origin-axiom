"""B2148, by main, another way than the web seat's door.py and check.py.
1. The space near a saddle, with nothing there: a potential F on the quadric z0^2 - z1^2 - z2^2 - z3^2 = 1 that hears only
   s = |z0|^2 - |z1|^2 - |z2|^2 - |z3|^2 = cos w, (dF/dw)^3 = (3/2)(w - sin w cos w).  Nothing is there if det F_(i jbar) |z0|^2 is the same
   everywhere.  Here the second slopes are taken by number from F itself (an integral), and no formula for them is used.
2. Which sets of motions carry each place of a space to each other, and does one of them stretch?  For the saddle yes, always; for the flat
   and the round space no.  Asked of ad: is there an eigenvalue with a real part?
3. How fast the content of a ball grows: saddle against a power."""
import itertools, sys
import mpmath as mp, numpy as np
mp.mp.dps = 34; PLANT = 'plant' in sys.argv[1:]
power = mp.mpf(1)/2 if PLANT else mp.mpf(1)/3
P = lambda w: (mp.mpf(3)/2*(w - mp.sin(w)*mp.cos(w)))**power


def F(x):                                                    # x: six real numbers, z_k = x_(2k) + i x_(2k+1)
    z = [mp.mpc(x[2*k], x[2*k + 1]) for k in range(3)]; z0 = mp.sqrt(1 + sum(a*a for a in z))
    s = abs(z0)**2 - sum(abs(a)**2 for a in z); return mp.quad(P, [0, mp.acos(s)/2, mp.acos(s)]), abs(z0)**2


def hessian(x, h=mp.mpf('1e-6')):                            # fourth-order differences
    c = {1: mp.mpf(8)/12, -1: -mp.mpf(8)/12, 2: -mp.mpf(1)/12, -2: mp.mpf(1)/12}; H = mp.matrix(6, 6); mem = {}
    def f(st):
        if st not in mem: mem[st] = F([x[i] + h*st[i] for i in range(6)])[0]
        return mem[st]
    for i in range(6):
        for j in range(i, 6):
            t = mp.mpf(0)
            for a, ca in c.items():
                for b, cb in c.items(): st = [0]*6; st[i] += a; st[j] += b; t += ca*cb*f(tuple(st))
            H[i, j] = H[j, i] = t/h**2
    return H


def number(x):
    H = hessian(x); M = mp.matrix(3, 3)
    for i in range(3):
        for j in range(3): a, b, c, d = H[2*i, 2*j], H[2*i, 2*j + 1], H[2*i + 1, 2*j], H[2*i + 1, 2*j + 1]; M[i, j] = mp.mpc(a + d, b - c)/4
    return (mp.det(M)*F(x)[1]).real


pts = [[mp.mpf(v) for v in p] for p in (('0.1', '0.4', '-0.2', '0.1', '0.3', '-0.2'), ('0.5', '-0.3', '0.1', '0.5', '0', '0.2'), ('-0.3', '0.2', '0.4', '0.1', '0.2', '0.6'))]


def E(n, i, j, s): m = np.zeros((n, n)); m[i, j] = 1; m[j, i] = s; return m
def ad(x, B): A = np.array([b.flatten() for b in B]).T; return np.array([np.linalg.lstsq(A, (x@b - b@x).flatten(), rcond=None)[0] for b in B]).T
def closed(B): A = np.array([b.flatten() for b in B]); r = np.linalg.matrix_rank(A, 1e-9); return all(np.linalg.matrix_rank(np.vstack([A, (a@b - b@a).flatten()]), 1e-9) == r for a, b in itertools.combinations(B, 2))
def quiet(B, rng): return max(np.abs(np.linalg.eigvals(ad(sum(c*b for c, b in zip(rng.normal(size=len(B)), B)), B)).real).max() for _ in range(100))


def main():
    from multiprocessing import Pool
    with Pool(3) as p: v = p.map(number, pts)
    print('1 the number at three places:', [mp.nstr(abs(a), 9) for a in v], ' the same:', max(v) - min(v) < mp.mpf('1e-9'))
    K = [E(4, 0, i, 1) for i in (1, 2, 3)]; J = {(i, j): E(4, i, j, -1) for i, j in ((1, 2), (1, 3), (2, 3))}
    n1, n2 = K[0] + E(4, 1, 3, -1)*(1), K[1] + E(4, 2, 3, -1)
    if not closed([K[2], n1, n2]): n1, n2 = K[0] - E(4, 1, 3, -1), K[1] - E(4, 2, 3, -1)
    sets = {'stretch and two shears': [K[2], n1, n2], 'the same, turning by 2 on the way': [K[2] + 2*J[1, 2], n1, n2], 'with the turning beside': [K[2], J[1, 2], n1, n2], 'all motions of the saddle': K + list(J.values())}
    o = np.array([1., 0, 0, 0]); rng = np.random.default_rng(5)
    for name, B in sets.items():
        top = max(np.abs(np.linalg.eigvals(ad(B[0], B)).real)); print('2', name, ': closed', closed(B), '; every place to every other', np.linalg.matrix_rank(np.array([(b@o)[1:] for b in B])) == 3, '; stretches by', round(float(top), 6)); assert abs(top - 1) < 1e-9
    flat = [E(4, i, j, -1) for i, j in itertools.combinations(range(3), 2)] + [np.pad(np.eye(3)[:, [i]], ((0, 1), (3, 0))) for i in range(3)]; rnd = [E(4, i, j, -1) for i, j in itertools.combinations(range(4), 2)]
    print('2 flat space and round space, all their motions: no stretch:', quiet(flat, rng) < 1e-6, quiet(rnd, rng) < 1e-6)
    print('3 content of a ball of the saddle over the twelfth power of its radius, at 10, 20, 40, 80:', [mp.nstr(mp.pi*(mp.sinh(2*r) - 2*r)/mp.mpf(r)**12, 3) for r in (10, 20, 40, 80)])


if __name__ == '__main__': main()
