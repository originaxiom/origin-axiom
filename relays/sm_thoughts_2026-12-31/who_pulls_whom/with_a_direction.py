"""Section 11 of WHO_PULLS_WHOM: clouds that are tables. The greatest pull of P -> sum g A P A (Q with u) against P -> sum g A P A^T (Q with Q), and whether the tightest table of the
first is positive. Tables at random; no room in it.   python3 with_a_direction.py      --control: g of both signs"""
import sys
import numpy as np
rng = np.random.default_rng(11); BAD = "--control" in sys.argv; over, notpos, close, N = 0, 0, 0., 4000
for k in range(N):
    n = rng.integers(3, 7); A = rng.normal(size=(n, 3, 3)) + 1j * rng.normal(size=(n, 3, 3)); A = A + A.conj().transpose(0, 2, 1); A[0] = np.eye(3) * rng.uniform(.5, 3); g = rng.exponential(size=n) * (rng.choice([1, -1], size=n) if BAD else 1)
    if k % 2: A[:, 0, 1:] = A[:, 1:, 0] = 0                                             # as in our rooms: one family, and two, that never mix
    one = sum(c * np.kron(a, a.T) for c, a in zip(g, A)); two = sum(c * np.kron(a, a) for c, a in zip(g, A))            # on tables written as lines: A P A, and A P A^T
    w, v = np.linalg.eigh(one); w2 = np.linalg.eigvalsh(two)[-1]; over += w2 > w[-1] * (1 + 1e-9) + (1e-9 if BAD else 0); close = max(close, w2 / w[-1]) if w[-1] > 0 else close
    P = v[:, -1].reshape(3, 3); P = P * np.exp(-1j * np.angle(np.trace(P))); P = (P + P.conj().T) / 2; e = np.linalg.eigvalsh(P); notpos += e[0] < -1e-8 and w[-1] - w[-2] > 1e-6
print("%s%d draws: two Q pulled more than Q with u in %d; the tightest table of Q with u not positive in %d; the nearest that two Q come: %.4f" % ("control, g of both signs: " if BAD else "", N, over, notpos, close)); sys.exit(1 if over or notpos else 0)
