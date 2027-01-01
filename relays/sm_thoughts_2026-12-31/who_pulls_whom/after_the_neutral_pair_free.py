"""As after_the_neutral_pair.py, but the neutral pair M . s is free to choose its shape in the box (EXPECT_AFTER_THE_NEUTRAL_PAIR.md; the first program had it on lines).
D^+ D = - lap + |M|^2 + sigma_j s_k d_j M_k on (function, step), all real; the three mirrors part it into eight tables, of which three and three are alike. Levels and waves are found whole, up to |k| = KC.
The shape of M is that which the first two terms of the loop choose (energy |grad M|^2 + |M|^4 - A |M|^2), its size and its sharpness A are then settled by the whole loop.
python3 after_the_neutral_pair_free.py check   the same as by lines, for an M on lines
python3 after_the_neutral_pair_free.py at L A,A,... [--kc=]   A: how sharp the shape is; its size is found"""
import itertools, sys, time
import numpy as np
from scipy.linalg import eigh
from scipy.special import expn
t0 = time.time(); opt = lambda k, d: next((a[len(k) + 3:] for a in sys.argv if a.startswith("--%s=" % k)), d); N = 64; x = 2 * np.pi * np.arange(N) / N; X = np.stack(np.meshgrid(x, x, x, indexing="ij")); VB = (2 * np.pi) ** 3
# the four states: nought and three turnings, in which every sigma_j s_k is real and every sigma_j is i times a real table
p = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]; I2 = np.eye(2); r = 1 / np.sqrt(2); up = np.array([[0, r, -r, 0], [-r, 0, 0, r], [1j * r, 0, 0, 1j * r], [0, r, r, 0]]).T; up = up * np.array([1, 1j, 1j, 1j])
SIG = [up.conj().T @ np.kron(a, I2) @ up for a in p]; SS = np.array([[(up.conj().T @ np.kron(a, b) @ up) for b in p] for a in p]); assert np.abs(SS.imag).max() < 1e-12 and max(np.abs(s.real).max() for s in SIG) < 1e-12; SS = SS.real; SIG = np.array([s.imag for s in SIG]); MIR = np.array([np.diag(SS[j, j]) for j in range(3)])      # the mirrors' signs on the four
k_ = np.fft.fftfreq(N, 1 / N); DK = [k_[:, None, None], k_[None, :, None], k_[None, None]]
fft = lambda f: np.fft.fftn(f, axes=(-3, -2, -1)); der = lambda f, j: np.fft.ifftn(1j * DK[j] * np.fft.fftn(f)).real

def basis(sec, KC):
    """waves of one table: for each of the four a parity in each direction; (state, k1, k2, k3)"""
    out = []
    for c in range(4):
        pr = [sec[j] * MIR[j][c] for j in range(3)]; ks = [range(0 if q > 0 else 1, int(KC) + 1) for q in pr]; out += [(c, *k) for k in itertools.product(*ks) if sum(a * a for a in k) <= KC ** 2]
    return np.array(out)
def element(Vh, L, R, sl, sr):
    """< L | V | R > for V given by its box sums Vh[c][c'] (or None), L and R waves, sl and sr the parity signs of their tables"""
    out = np.zeros((len(L), len(R)))
    for c in range(4):
        for d in range(4):
            if Vh[c][d] is None: continue
            i, j = np.nonzero(L[:, 0] == c)[0], np.nonzero(R[:, 0] == d)[0]; pl, pr = [sl[m] * MIR[m][c] for m in range(3)], [sr[m] * MIR[m][d] for m in range(3)]; a, b = L[i][:, None, 1:], R[j][None, :, 1:]; tot = np.zeros((len(i), len(j))); odd = sum(pl[m] != pr[m] for m in range(3)); H = (Vh[c][d] * 1j ** odd).real
            for s in itertools.product((1, -1), repeat=3):                                            # cos cos = (cos(a-b) + cos(a+b)) / 2 and so on
                sg = 1.
                for m in range(3): sg *= 1. if s[m] > 0 and pl[m] == pr[m] else (pl[m] if pl[m] == pr[m] else (1. if s[m] < 0 else (1. if pl[m] < 0 else -1.)))
                q = [(a[..., m] - s[m] * b[..., m]) % N for m in range(3)]; tot += sg * H[q[0], q[1], q[2]]
            nrm = lambda K: np.prod(np.where(K == 0, 1., 2.), axis=-1) ** .5; out[np.ix_(i, j)] = tot / 8 * nrm(L[i][:, 1:])[:, None] * nrm(R[j][:, 1:])[None] / N ** 3
    return out
CLASS = [((1, 1, 1), 1), ((1, 1, -1), 3), ((1, -1, -1), 3), ((-1, -1, -1), 1)]
class Room:
    def __init__(s, M, KC):
        s.M, s.KC = M, KC; dM = np.array([[der(M[k], j) for k in range(3)] for j in range(3)]); s.dM = dM; s.W = {}
        for sg in (1, -1): V = np.einsum("jkcd,jkxyz->cdxyz", SS, sg * dM); V[range(4), range(4)] += (M ** 2).sum(0); s.W[sg] = V
        s.lev = {}
    def hat(s, V): return [[fft(V[c, d]) if np.abs(V[c, d]).max() > 1e-11 else None for d in range(4)] for c in range(4)]
    def solve(s, sg, sec):
        if (sg, sec) not in s.lev: b = basis(sec, s.KC); H = element(s.hat(s.W[sg]), b, b, sec, sec); H[range(len(b)), range(len(b))] += (b[:, 1:] ** 2).sum(1); l, v = eigh(H, check_finite=False, overwrite_a=True, driver="evd"); s.lev[sg, sec] = (b, l, v)
        return s.lev[sg, sec]
    def levels(s): return [(m, s.solve(1, c)[1]) for c, m in CLASS]
e2, e3 = lambda a, L: L ** 2 * expn(2, np.maximum(a, 0) / L ** 2), lambda a, L: L ** 4 * expn(3, np.maximum(a, 0) / L ** 2)
VO = VB / 2
def asks(R, L, dMs):
    """for each way dM to change M: minus the slope of the loop, by the levels' own slopes; to be laid over the slope of the square"""
    out = []
    for dm in dMs:
        ddm = np.array([[der(dm[k], j) for k in range(3)] for j in range(3)]); V = np.einsum("jkcd,jkxyz->cdxyz", SS, ddm); V[range(4), range(4)] += 2 * (R.M * dm).sum(0); h = R.hat(V); g = 0
        for c, m in CLASS: b, l, v = R.solve(1, c); E = element(h, b, b, c, c); g += m * (e2(l, L) * np.einsum("im,im->m", v, E @ v)).sum()
        out.append(g / 8 / (2 * (R.M * dm).sum() * VB / N ** 3 / 2))
    return np.array(out)
def waves_of(shapes): return [sum(np.cos(a * X[0]) * np.cos(b * X[1]) * np.cos(c * X[2]) for a, b, c in set(itertools.permutations(f))) for f in shapes]
LIGHT, DARK = [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0)], [(1, 1, 1), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
def bumps(L, signs=(1, 1, 1, 1), widths=(.8, 1.2, 1.8, 2.8)):
    """D as heaps of several widths (in 1/L) on the four special points where a light half sits, and on the four others; with a sign at each"""
    heap = lambda pts, b: sum(s * np.exp(sum(np.cos(X[j] - np.pi * p[j]) - 1 for j in range(3)) * (L / b) ** 2) for s, p in zip(signs, pts)); return ([np.ones_like(X[0])] if sum(signs) else []) + [heap(LIGHT, b) for b in widths] + [heap(DARK, b) for b in widths[1:]]
def doublet(R, L, D, alike=True):
    """strongest pull on D(x) out of the given functions, all even in each direction"""
    if isinstance(D[0], tuple): D = waves_of(D)
    CLASS = [((1, 1, 1), 1), ((1, 1, -1), 3), ((1, -1, -1), 3), ((-1, -1, -1), 1)] if alike else [(c, 1) for c in itertools.product((1, -1), repeat=3)]
    n = len(D); Q = np.zeros((n, n)); G = np.array([[(a * b).sum() for b in D] for a in D]) * VB / N ** 3 / 2; light = np.zeros((n, n)); sh = np.array([np.pi] * 3); eyeV = lambda f: [[fft(f) if c == d else None for d in range(4)] for c in range(4)]
    for c, m in CLASS:
        for sg in (1, -1):                                                                           # even ones with M, odd ones with - M
            if np.prod(c) * -1 * sg < 0: continue
            b, l, v = R.solve(sg, c)
            for i in range(n):
                for j in range(i, n): q = m * (e2(l, L) * np.einsum("im,im->m", v, element(eyeV(D[i] * D[j]), b, b, c, c) @ v)).sum(); Q[i, j] += q; Q[j, i] += q * (i != j)
        o = tuple(-a for a in c)
        if np.prod(c) * -1 > 0:
            b, l, v = R.solve(1, c); b2, l2, v2 = R.solve(-1, o); df = l[:, None] - l2[None]; near = np.abs(df) < 1e-7; E1, E2 = e2(l, L), e2(l2, L); slope = expn(1, np.maximum(l, 1e-9) / L ** 2); F = np.where(near, slope[:, None], (E2[None] - E1[:, None]) / np.where(near, 1, df)); g = []
            for f in D: V = np.einsum("jcd,jxyz->cdxyz", SIG, np.array([der(f, j) for j in range(3)])); g.append(v.T @ element(R.hat(V), b, b2, c, o) @ v2)
            for i in range(n):
                for j in range(n): Q[i, j] -= m * (F * g[i] * g[j]).sum()
    Q /= 8; g, o = np.linalg.eigh(G / np.sqrt(np.outer(np.diag(G), np.diag(G)))); k = g > 1e-9; ci = (o[:, k] / np.sqrt(g[k])).T / np.sqrt(np.diag(G)); w, u = np.linalg.eigh(ci @ Q @ ci.T); return w[-1], ci.T @ u[:, -1], Q, G
def shape(A, n=24):
    """M of the first two terms, free, of greatest size one"""
    y = 2 * np.pi * np.arange(n) / n; Y = np.stack(np.meshgrid(y, y, y, indexing="ij")); k = np.fft.fftfreq(n, 1 / n); kk = k[:, None, None] ** 2 + k[None, :, None] ** 2 + k[None, None] ** 2; M = np.sqrt((A - 1) / 3.5) * np.sin(Y); dt = .5 / (1 + A)
    for _ in range(3000):
        new = np.fft.ifftn(fft(M + dt * (3 * A * M - 2 * (M ** 2).sum(0) * M)) / (1 + dt * (kk + 2 * A)), axes=(-3, -2, -1)).real; far = np.abs(new - M).max(); M = new
        if far < 1e-7 * np.abs(M).max(): break
    h = fft(M) / n ** 3; H = np.zeros((3, N, N, N), complex); ix = np.array([i % N for i in np.fft.fftfreq(n, 1 / n).astype(int)]); H[np.ix_(range(3), ix, ix, ix)] = np.where(np.abs(k[:, None, None]) + 0 * kk < n / 2, 1, 0) * h; return np.fft.ifftn(H * N ** 3, axes=(-3, -2, -1)).real
if __name__ == "__main__":
    import after_the_neutral_pair as P
    if sys.argv[1] == "check":
        L = 3.; b = np.array([1.685, .195, .026, .003]); R = Room(np.stack([sum(c * np.sin(n * X[j]) for c, n in zip(b, (1, 3, 5, 7))) for j in range(3)]), 9.); ln = P.Line(b); lv = np.sort(np.concatenate([np.repeat(l, m) for m, l in R.levels()])); S_ = np.array([1 / 9., .3, 2.]); u, v = ln.t(S_)
        print("heat of the levels   ", np.round([np.exp(-s * lv).sum() for s in S_], 4), "by lines", np.round(.5 * (u ** 3 - v ** 3), 4)); print("what M asks          ", asks(R, L, [np.stack([np.sin(n * X[j]) for j in range(3)]) for n in (1, 3)]), "by lines", P.needs([ln], L)[:2])
        sh = [(0, 0, 0), (1, 1, 1), (2, 0, 0)]; print("the doublet's pull    %.5f by lines %.5f (%.0f s)" % (doublet(R, L, sh)[0], P.doublet([ln], L, sh)[0], time.time() - t0))
    if sys.argv[1] == "at":
        L = float(sys.argv[2]); KC = float(opt("kc", str(round(2.7 * L, 1)))); tM = P.start(L); free = P.doublet([P.Line([0.])], L, [(0, 0, 0)])[0]; c = None
        print("L = %.1f, waves up to %.1f; without the neutral pair the doublet comes at %.3f; a D with a change of sign from point to point has then %.3f of its pull" % (L, KC, 1.5 * tM / free, tM / free), flush=True)
        for A in [float(a) for a in sys.argv[3].split(",")]:
            g, gp, gm = shape(A), shape(A * 1.05), shape(A * .95); dA = (gp / np.abs(gp).max() - gm / np.abs(gm).max()); c = max(.6, .93 - .17 * A / L ** 2.5) if c is None else c; f = []
            for it in range(8):                                                                    # the size at which size and sharpness ask for the same strength
                R = Room(c * g, KC); ta, tA = asks(R, L, [g, dA]); f.append((c, ta - tA))
                if abs(ta / tA - 1) < 1e-3: break
                c = c * (1.02 if ta < tA else .98) if len(f) < 2 else float(np.clip(f[-1][0] - f[-1][1] * (f[-1][0] - f[-2][0]) / (f[-1][1] - f[-2][1]), .8 * c, 1.25 * c))
            D = bumps(L); w0, u, Q, G = doublet(R, L, D); D0 = sum(a * d for a, d in zip(u, D)); lq = 0; lv = np.sort(np.concatenate([np.repeat(a, m) for m, a in R.levels()]))
            for s_ in itertools.product((1, -1), repeat=3):
                if np.prod(s_) > 0: continue
                b, l, v = R.solve(1, s_); z = v[:, l < .15 * np.sort(l)[1]]; o = element([[fft(D0) if i == j else None for j in range(4)] for i in range(4)], b, b, s_, s_); lq += ((z.T @ o @ z) ** 2).sum() * L ** 2 / 8      # the light halves' own part
            w1 = doublet(R, L, bumps(L, (1, 1, -1, -1)), alike=False)[0]; h_ = D0 / D0[0, 0, 0]
            print("A = %2.0f, size %.3f (%d rounds) | strength %.3f, %.3f of an endless room's | the doublet has %.3f of what it needs | greatest |M| %.2f L, light halves %.0e, first heavy wave %.2f L | the light halves by themselves %.2f of the pull | D half as wide as %.1f / L, at the other four points %.2f | with a change of sign from point to point %.3f of its pull (%.0f s)" % (A, c, it + 1, tM / ta, free / ta, w0 / ta / 1.5, np.sqrt((R.M ** 2).sum(0).max()) / L, lv[3], np.sqrt(lv[4]) / L, lq / (u @ Q @ u), L * x[np.argmax(h_[:, 0, 0] < .5)], h_[N // 2, N // 2, N // 2], w1 / w0, time.time() - t0), flush=True)
