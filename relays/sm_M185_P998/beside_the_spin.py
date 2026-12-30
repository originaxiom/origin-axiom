"""M185: what stands beside the spin turns along with space (as main has it), on every closed history up to ten adds.  Own programs, nothing taken from B2137.   python3 beside_the_spin.py"""
import itertools
import numpy as np
from scipy.linalg import expm
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; half = [x / 2 for x in s]
one = [np.array(m, complex) for m in ([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]], [[0, 0, 1j], [0, 0, 0], [-1j, 0, 0]], [[0, -1j, 0], [1j, 0, 0], [0, 0, 0]])]
both = [np.kron(h, np.eye(3)) + np.kron(np.eye(2), o) for h, o in zip(half, one)]; LABEL = {"nothing": [np.zeros((1, 1), complex)] * 3, "a direction": one, "own spin": half, "own spin and direction": both}
def law(w, T): return sum(w[i] * np.kron(s[i], np.eye(len(T[0]))) @ (np.kron(half[i], np.eye(len(T[0]))) + np.kron(np.eye(2), T[i])) for i in range(3))      # the spin's law on a closed space: w the frame's turning along each direction
def turn(d, T, hand): w = [1., 1., 1.]; w[d] = -1.; return expm(1j * hand * np.pi / 2 * law(w, T))                                       # one length large: its square summed over the turn is pi
def rhythm(ks):
    """which direction is large at each turn, and where the three have gone, from the powers alone"""
    ks = list(ks); u = None; x = 0.
    for k in reversed(ks * 40): x = k + (1 / x if x else 0)
    u = x; i, j, k = 0, 1, 2; who = []
    for _ in range(sum(ks)):
        who.append(i)
        if u >= 2: u -= 1; i, j, k = j, i, k
        else: u = 1 / (u - 1); i, j, k = j, k, i
    return who, (i, j, k)
def lays(perm, T):                                                                                                                        # all proper turnings that lay the three on their new names, on spin and label together
    out = []
    for sg in itertools.product((1, -1), repeat=3):
        R = np.zeros((3, 3))
        for a in range(3): R[perm[a], a] = sg[a]
        if np.linalg.det(R) < 0: continue
        th = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))
        if th < 1e-9: n = np.array([0, 0, 1.])
        elif th > np.pi - 1e-6: w, v = np.linalg.eigh(R); n = v[:, -1]
        else: n = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]]) / (2 * np.sin(th))
        U = expm(-1j * th * sum(n[a] * (np.kron(half[a], np.eye(len(T[0]))) + np.kron(np.eye(2), T[a])) for a in range(3))); out += [U, -U]
    return out
def back(ks, T):
    who, perm = rhythm(ks); r = []
    for hand in (1, -1):
        U = np.eye(2 * len(T[0]), dtype=complex)
        for d in who: U = turn(d, T, hand) @ U
        r.append([int(np.sum(abs(np.linalg.eigvals(np.linalg.inv(S) @ U) - 1) < 1e-6)) for S in lays(perm, T)])
    return r
def parts(n):
    if n == 0: yield ()
    for k in range(1, n + 1):
        for rest in parts(n - k): yield (k,) + rest
words = [ks for n in range(1, 11) for ks in parts(n) if min(ks[i:] + ks[:i] for i in range(len(ks))) == ks and rhythm(ks)[0]]
print("closed histories up to ten adds:", len(words)); store = {}
for nm, T in LABEL.items():
    c = {ks: back(ks, T) for ks in words}; store[nm] = c
    print("%-24s comes back on %3d of %d; most of one hand %d; the two hands unlike on %d; on every way of laying at least one: %s" % (nm, sum(max(a) > 0 for a, b in c.values()), len(words), max(max(a) for a, b in c.values()), sum(sorted(a) != sorted(b) for a, b in c.values()), all(min(max(x, y) for x, y in zip(a[::2], a[1::2])) > 0 for a, b in c.values())))
print("main's twelve, one hand, over all ways of laying:")
for ks in ([1], [2], [3], [4], [2, 1, 1], [1, 2, 2], [3, 1, 1], [2, 2, 1, 1, 1], [1, 2], [2, 2]): print("  ", ks, {nm: sorted(set(back(tuple(ks), T)[0])) for nm, T in LABEL.items()})
# the reason: a state that no turning of the frame can move, whatever the three lengths do
for nm, T in LABEL.items():
    tot = [np.kron(half[i], np.eye(len(T[0]))) + np.kron(np.eye(2), T[i]) for i in range(3)]; N = np.vstack(tot); sv = np.linalg.svd(N)[1]; still = N.shape[1] - int(np.sum(sv > 1e-9))
    rng = np.random.default_rng(2); v = np.linalg.svd(N)[2].conj().T[:, N.shape[1] - still:] if still else None
    print("   %-24s states with spin and label together nothing: %d%s" % (nm, still, "; moved by the law, at ten random shapes, by %.0e" % max(np.abs(law(rng.normal(size=3), T) @ v).max() for _ in range(10)) if still else ""))
