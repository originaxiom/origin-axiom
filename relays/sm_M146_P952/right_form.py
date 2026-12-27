"""M146, second question: tables of the right form whose masses lie far apart, and a term added to both. How often does a RIGHT table then look like a no (one light e-kind above its d-kind, the other below, each by a factor or more)?
The term once as any three by three table, the same to both (B2126, section 3); once as the two special points can bring it: nothing in the corner, the same block to both, the row of each table by a number of its own.     python3 right_form.py"""
import numpy as np
rng = np.random.default_rng(147); K = 20000
def draw():
    """the light two: a block C of the bendings; the heavy one: the row of the closed step. Squares of nothing: masses"""
    c = np.stack([10 ** rng.uniform(-3.5, -2.5, K), 10 ** rng.uniform(-2, -1.2, K)], 1); r = lambda: (lambda t: np.stack([np.stack([np.cos(t), -np.sin(t)], 1), np.stack([np.sin(t), np.cos(t)], 1)], 1))(rng.uniform(0, 2 * np.pi, K)); C = r() @ (c[:, :, None] * r()); ph = lambda: np.exp(2j * np.pi * rng.uniform(size=K)); t = rng.uniform(0, 2 * np.pi, K); p = np.stack([np.cos(t), np.sin(t)], 1); ad, ae = (rng.uniform(.05, 1.5, K) for _ in range(2)); return C, p, ad, ae, ph
def tables(C, p, a, b, g, a2, corner_d=0, corner_e=0):
    D, E = np.zeros((K, 3, 3), complex), np.zeros((K, 3, 3), complex); D[:, 0, 0] = a; D[:, 0, 1:] = b; D[:, 1:, 1:] = C; E[:, 0, 0] = a2; E[:, 1:, 0] = g; E[:, 1:, 1:] = -C.transpose(0, 2, 1); return D, E
sv = lambda M: np.sort(np.linalg.svd(M, compute_uv=False), 1)
C, p, ad, ae, ph = draw(); z = lambda *n: (rng.normal(size=(K,) + n) + 1j * rng.normal(size=(K,) + n)) / 2 ** .5
row_d, row_e = np.cos(ad) * ph(), np.cos(ae) * ph(); a, a2 = np.sin(ad) * ph(), np.sin(ae) * ph(); D0, E0 = tables(C, p, a, row_d[:, None] * p, row_e[:, None] * p, a2); light = sv(D0)[:, 0]
def no(D, E, f):
    m, l = sv(D), sv(E); x, y = np.log(l[:, 0] / m[:, 0]), np.log(l[:, 1] / m[:, 1]); return ((x * y < 0) & (np.minimum(np.abs(x), np.abs(y)) > np.log(f))).mean() * 1000
print("right tables, far apart, nothing added: looks like a no by more than one in a hundred: %.1f in a thousand" % no(D0, E0, 1.01))
print("the term over the lightest d-kind | any table, the same to both: looks like a no by more than 1.1, by more than 1.5 | of the points' form (turned rows, the same block): by more than 1.1, by more than 1.5")
G, k0, kd, ke, KK = z(3, 3), z(), z(2), z(2), z(2, 2)
for h in (.1, .3, 1., 3., 10., 30., 100.):
    H = h * light[:, None, None]; D1, E1 = D0 + H * G, E0 - H * G.transpose(0, 2, 1); hh = h * light[:, None]; D2, E2 = tables(C + H * KK, p, a + hh[:, 0] * k0, row_d[:, None] * p + hh * kd, row_e[:, None] * p + hh * ke, a2 + hh[:, 0] * k0); print("   %6.1f (in the middle %.4f of the heaviest) | %5.0f %5.0f | %5.1f %5.1f in a thousand" % (h, np.median(h * light), no(D1, E1, 1.1), no(D1, E1, 1.5), no(D2, E2, 1.1), no(D2, E2, 1.5)))
print("the points' term over the heaviest, for all alike:")
for h in (.003, .01, .03, .1, .3):
    D2, E2 = tables(C + h * np.median(light) * KK, p, a + h * k0, row_d[:, None] * p + h * kd, row_e[:, None] * p + h * ke, a2 + h * k0); D3, E3 = tables(C + h * KK, p, a + h * k0, row_d[:, None] * p + h * kd, row_e[:, None] * p + h * ke, a2 + h * k0); print("   %.3f | rows alone %5.1f %5.1f %5.1f | the same block besides, of that size %5.1f %5.1f %5.1f in a thousand (by more than 1.1, 1.2, 1.5)" % (h, *(no(D2, E2, f) for f in (1.1, 1.2, 1.5)), *(no(D3, E3, f) for f in (1.1, 1.2, 1.5))))
