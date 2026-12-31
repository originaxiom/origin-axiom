# E1, E5: the counts of the two spaces and of what the folds leave alone; E6: the surgery on a circle, by its three conditions
import numpy as np, itertools
# E1. S = edge of V' x D^2, V' = one ball of six and 1 + g handles of index two. Counts of S: 1 at 0, 1+g at 2, 1+g at 5, 1 at 7. K: mod 2 counts 1, b, b, 1
for g in range(0, 5):
    print(f'E1 g = {g}: sum of counts of S {2+2*(1+g)}; K by surgery on g threads: b1 mod 2 at most {1+g}, sum at most {2+2*(1+g)}: Floyd kept', end='; ')
print('\n   number that a fold must give (Lefschetz): 1 + t - t - 1 = 0, and an odd closed space of three counts 0')
# what (conj, -1) leaves alone, on points by lot of the sphere bundle S(O(1)+R^2+R^2) over CP1: (z in S^3, v in C, x in R^2, y in R^2)/(z, v) ~ (lz, lv)
rng = np.random.default_rng(5); bad = 0; dims = []
def fixed_dim(z, v, x, y):                                  # is [conj z, conj v, x, -y] = [z, v, x, y]? and the dimension of the -1 part there
    # solve l z = conj z, l v = conj v, |l| = 1
    k = np.argmax(abs(z)); l = np.conj(z[k])/z[k]; return np.allclose(l*z, np.conj(z)) and np.allclose(l*v, np.conj(v)) and np.allclose(y, 0)
hits = 0
for _ in range(20000):
    z = rng.normal(size=2)+1j*rng.normal(size=2); z /= np.linalg.norm(z); w = rng.normal(size=6); w /= np.linalg.norm(w); hits += fixed_dim(z, w[0]+1j*w[1], w[2:4], w[4:])
for _ in range(2000):                                       # places built to be left alone: a phase times real things, y = 0
    a = np.exp(1j*rng.uniform(0, 6.28)); z = rng.normal(size=2); z = a*z/np.linalg.norm(z); w = rng.normal(size=3); w /= np.linalg.norm(w); bad += not fixed_dim(z, a*w[0], w[1:], np.zeros(2))
print('E1 places by lot left alone:', hits, 'of 20000; places (real up to a phase, y = 0) not left alone:', bad, 'of 2000; their number of directions: 1 + 3 - 1 = 3')
# round the circle of real lines: z = (cos t, sin t), t from 0 to pi, comes back as -z, so v -> -v, x -> x: the sphere of two is turned over once
print('   once round the real lines the sphere (v, x1, x2) comes back as diag(-1, 1, 1): turned over:', np.linalg.det(np.diag([-1, 1, 1])) < 0)
# E5. the group of N turns on the ball of four, (a, b) -> (ea, e^-1 b): leaves only the middle alone, every power short of N
for N in (2, 3, 5, 7): print(f'E5 N = {N}: least distance of any turn from leaving a direction alone: {min(abs(np.exp(2j*np.pi*m/N)-1) for m in range(1, N)):.3f}', end='; ')
print()
# E6. circle x sphere of d directions, size h of the circle and F of the sphere along s, going in: F' from -cos R to 0, h falling
def run(d, R, th=.6, sl=1.05):
    F, c, y, s, n = np.sin(R), np.cos(R), 0., 0., 0; low = [9e9]*3; lh = 0.
    while c > 0 and s < 5:
        A = (d-1)*(1-c*c)/F**2-c*y/F                           # room for F''/F
        if A <= 0 or y > 50*d: return None
        f2 = th*A; q = sl*d*max(f2, c*y/F)+.01*d; ds = 2e-4/d # q = -h''/h
        low = [min(low[0], q-d*f2), min(low[1], q-d*c*y/F), min(low[2], A-f2)]
        F += -c*ds; c -= f2*F*ds; lh -= y*ds; y += (q+y*y)*ds; s += ds; n += 1
    return s, y, np.exp(lh), F, low
for d in (8, 20, 60):
    for R in (0.3, 0.5, 0.7, 0.9, 1.2):
        r = run(d, R); print(f'E6 d = {d}, tube {R}:', 'no' if r is None else f'level sphere reached at s = {r[0]:.4f}, circle still {r[2]:.3f} of its size, slope over size {r[1]:.1f}; least of the three sources {min(r[4]):.3g}')
