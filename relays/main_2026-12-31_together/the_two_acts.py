"""P10's pair, told in our own two acts: at the common point (B1984) the add and the exchange turn three directions; what the tick (add, then exchange) keeps against what the exchange keeps.
No measured number. `python3 the_two_acts.py` ; `python3 the_two_acts.py plant` takes the add in the place of the tick, and fails."""
import itertools, sys
import numpy as np
L = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]])     # (x, y, z) -> (x, z, x z - y), to first order at nought
P = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1]])      # (x, y, z) -> (y, x, z)
TICK = L @ P


def made(ms):
    S = {tuple(np.eye(3, dtype=int).ravel())}; new = [np.eye(3, dtype=int)]
    while new:
        k = []
        for a in new:
            for m in ms:
                b = a @ m; t = tuple(b.ravel())
                if t not in S: S.add(t); k.append(b)
        new = k
    return S


def shares(ring, exchange):
    """the one direction that the exchange tells from the two others, in the frame of the ring"""
    w, V = np.linalg.eigh(exchange.astype(float)); r = list(np.round(w)); v = V[:, next(i for i in range(3) if r.count(r[i]) == 1)]
    U = np.linalg.eig(ring.astype(complex))[1]; return tuple(sorted(round(float(abs(np.vdot(U[:, k], v)) ** 2), 6) for k in range(3)))


def main(ring=TICK):
    ok = shares(ring, P) == (0.166667, 0.166667, 0.666667); print("what the tick keeps against what the exchange keeps:", shares(ring, P), "sixth, sixth, two thirds:", ok)
    G = [np.array(t).reshape(3, 3) for t in made([L, P])]; print("the add and the exchange make", len(G), "motions,", len(G) // 2, "up to a sign")
    rings = [g for g in G if round(np.linalg.det(g)) == 1 and round(np.trace(g)) == 0]; ex = [g for g in G if round(np.linalg.det(g)) == 1 and round(np.trace(g)) == -1 and np.count_nonzero(g - np.diag(np.diag(g)))]
    seen = {}
    for a, b in itertools.product(rings, ex): seen.setdefault((len(made([a, b])), shares(a, b)), []).append(1)
    for k in sorted(seen): print("a ring and an exchange that make", k[0], "of the 24:", k[1], "on", len(seen[k]), "pairs")
    return ok and len(G) == 48 and sorted(seen) == [(6, (0.0, 0.5, 0.5)), (24, (0.166667, 0.166667, 0.666667))]


if __name__ == "__main__":
    ok = main(L if "plant" in sys.argv else TICK); print("exit", 0 if ok else 1); sys.exit(0 if ok else 1)
