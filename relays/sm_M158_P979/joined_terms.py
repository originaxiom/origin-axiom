"""M158: the light waves as matter's plain motion gives them (sm3's half (a)); the term that gives mass with every joining that hears only the turn of all together (half (b) gone), its numbers drawn at random.  What is left: one heavy u-kind, the long relation, the relation of the products?  Waves of real histories.     python3 joined_terms.py"""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", "sm_thoughts_2026-12-24"), os.path.join(H, "..", "sm_M146_P952")]
from at_the_points import O, R, unit, s2, eps2, sig, BASE
rng = np.random.default_rng(158); eps = np.zeros((3, 3, 3))
for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)): eps[a, b, c], eps[b, a, c] = 1, -1
def kron(*x):
    r = np.eye(1)
    for m in x: r = np.kron(r, m)
    return r
S = [np.array(x, complex) / 2 for x in s2]; V = [-1j * eps[a] for a in range(3)]; I2, I3 = np.eye(2), np.eye(3); ALL = [kron(s, I2, I3) + kron(I2, s, I3) + kron(I2, I2, v) for s, v in zip(S, V)]           # on (space spin, own spin, direction), 12
LABEL = sum(m @ m for m in (kron(I2, s, I3) + kron(I2, I2, v) for s, v in zip(S, V)))          # own spin and direction together, squared: 3/4 or 15/4
G = sum((lambda m: m.conj().T @ m)(kron(A, np.eye(12), I3) + kron(np.eye(12), A, I3) + kron(np.eye(12), np.eye(12), v)) for A, v in zip(ALL, V)); w, U = np.linalg.eigh(G); JOINT = U[:, w < 1e-9].conj().reshape(12, 12, 3, -1)          # conjugate: the waves are put in as they are, T A B phi, and not as their opposites
def draw(two_tens, joined=True):
    if joined: B = JOINT + JOINT.transpose(1, 0, 2, 3) if two_tens else JOINT
    else:                                                                                            # half (b) kept: the space spins joined to nothing, the label's four forms
        B = np.stack([np.einsum("ts,kaibj->taisbjk", eps2, np.array(BASE)[:, f]).reshape(12, 12, 3) for f in range(4)], -1); B = B + B.transpose(1, 0, 2, 3) if two_tens else B
    n = B.shape[3]; return np.einsum("abkn,n->abk", B, rng.normal(size=n) + 1j * rng.normal(size=n)), np.linalg.matrix_rank(B.reshape(-1, n), tol=1e-8)
def table(T, A, B, phi, w): return np.einsum("p,paq,abk,pk,pbu->qu", w, A, T, phi, B, optimize=True)
def long_one(Mu, Md, Me):
    """P_l(k1)/P_m(k1) against P_l(k2)/P_m(k2); k: where the heavy u-kind's shares over (x - m) add up to nothing (WITH_THE_NEUTRALS.md, section 1)"""
    u = np.linalg.svd(Mu)[0][:, 0]; v, x, _ = np.linalg.svd(Md); m = x ** 2; l = np.linalg.svd(Me, compute_uv=False) ** 2; t = np.abs(u.conj() @ v) ** 2; k = np.roots(sum(t[i] * np.poly([m[j] for j in range(3) if j != i]) for i in range(3))); f = [np.prod(z - l) / np.prod(z - m) for z in k]; return abs(f[0] / f[1] - 1), np.sum(np.abs(np.log(m / l))) / 3
if __name__ == "__main__": print("joinings of a ten with a five-bar that hear only the turn of all together: %d; of two tens: %d; with half (b): %d and %d" % (draw(False)[1], draw(True)[1], draw(False, False)[1], draw(True, False)[1]))
for run, chi in (("LFLFFFF", (0, 1)), ("LLFLFFFF", (0, 1)), ("FFFFFL", (1, 1))) if __name__ == "__main__" else ():
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); P, w = R.places(D, 12, 24, 6); w = w / w.sum(); F = O.frames(P); bend = lambda c: (lambda f: f @ unit(f, w))(np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, 15)[0][:, :2], P, 3, 2, 15), F, F)); up = lambda T: np.einsum("pmiq,mta->ptaiq", T, sig) / 2 ** .5; s = np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, 15)[0][:, :1], P, 0, 1, 15), F); phi = (s @ unit(s, w))[..., 0]
    size = np.einsum("ita,p->ptai", sig, np.ones(len(P))) / 6 ** .5; st = np.einsum("pm,mts,isu,ua->ptai", phi, s2, s2, eps2) / 6 ** .5; Q, N = (np.concatenate([a[..., None], up(b)], -1).reshape(len(P), 12, 3) for a, b in ((st, bend(chi)), (size, bend((0, 0)))))      # with the sign: step, two bendings; without: size, two bendings
    for joined in (True, False):
        r = []
        for _ in range(60):
            Tu, Td = draw(True, joined)[0], draw(False, joined)[0]; Mu, Md, Me = table(Tu, Q, N, phi, w), table(Td, Q, N, phi, w), table(Td, N, Q, phi, w); big = max(np.abs(Md).max(), np.abs(Me).max()); mu = np.linalg.svd(Mu, compute_uv=False); l, apart = long_one(Mu, Md, Me); off = long_one(Mu, Md, Me + .1 * big * (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))))[0]; r.append((mu[1] / mu[0], max(np.abs(Md[1:, 0]).max(), np.abs(Me[0, 1:]).max()) / big, l, abs(np.linalg.det(Md) / np.linalg.det(Me)), apart, off))
        r = np.array(r); print("%-9s %d%d | %-34s | second u-kind over the first at most %.0e | size with a bending at most %.0e | the long relation off by %.0e (middle), %.0e (nine in ten); control, a tenth of anything added to the e-table: %.1f | product of d over product of e, squared: %.2f to %.2f | the partners differ by a factor of %.1f in the middle" % (run, *chi, "every joining, half (b) gone" if joined else "space spins to nothing, (b) kept", r[:, 0].max(), r[:, 1].max(), *np.quantile(r[:, 2], (.5, .9)), np.median(r[:, 5]), *np.quantile(r[:, 3] ** 2, (.1, .9)), np.exp(np.median(r[:, 4]) / 2)))
