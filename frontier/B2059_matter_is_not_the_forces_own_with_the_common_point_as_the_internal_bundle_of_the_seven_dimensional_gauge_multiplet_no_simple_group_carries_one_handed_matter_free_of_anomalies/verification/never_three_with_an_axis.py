"""B2059, the last section: E8, matter a part of the force, a closed odd history closed with an axis of order n. How many whole families, if the force is SU(5), whole or parted into the known three?
ONLY IF the inner doublet is the room's own spin; the common point is that with the least axis alone (sm3, M137; state_and_axis.py has it as it is).
1. The rule for the hand, made from the forms themselves: at a special point the k-th power of the turn is minus a turn round the axis; on the forms of all degrees its trace over what it leaves is
   det(1 - g)/|det(1 - g)|, and the hand is heard by the odd powers alone. A field with the phase x stands net only if x is a quarter or three quarters, whatever n is.
2. The count: five phases f of the letters' partners and a phase y beside, in steps of 1/4n; the two points have T and T l with T l T^-1 = l^-1, so one and the same square.
No measured number. python3 never_three_with_an_axis.py      with `plant` the two points need not have one square, and three come."""
import itertools, sys
from collections import defaultdict
import numpy as np
PLANT = "plant" in sys.argv


def share(x, n):
    """what one point gives, net, for a field with the phase x (T^2n is 1 or -1 on it): the mean over the odd powers"""
    tot = 0
    for k in range(1, 4 * n, 2):
        a = 2 * np.pi * k / n * (1 if n > 1 else 0); R = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]]); g = np.linalg.det(np.eye(3) + R)   # g = -R; it is never below nothing, and where it is nought the rest of it is two
        tot += (np.sign(g) if abs(g) > 1e-9 else 1) * (-1) ** ((k - 1) // 2) * np.exp(2j * np.pi * k * x) / (1j * 2 * n)
    return round(tot.real, 9) + 0.


def nets(f, y, N):
    s = lambda x: 1 if x % N == N // 4 else -1 if x % N == 3 * N // 4 else 0
    p = [f[i] + f[j] for i in range(5) for j in range(i)]
    return sum(s(a - y) for a in f), sum(s(a + 4 * y) for a in f), sum(s(a - 6 * y) for a in f), sum(s(q - 2 * y) for q in p), sum(s(q + 3 * y) for q in p)


def families(n):
    N = 4 * n; points = defaultdict(set)
    for y in range(N):
        for f in itertools.combinations_with_replacement(range(N), 5):
            if sum(f) % N == 0: points[None if PLANT else (tuple(sorted(2 * a % N for a in f)), 2 * y % N)].add(nets(f, y, N))
    out = set()
    for P in points.values():
        for a, b in itertools.product(P, P):
            t = [u + v for u, v in zip(a, b)]
            if len(set(t)) == 1 and t[0] % 2 == 0: out.add(t[0] // 2)
    return sorted(out)


def main():
    ok = True
    for n in (1, 2, 3, 4, 5, 6):
        r = {k: share(k / (4 * n), n) for k in range(4 * n)}; good = all(v == (1. if k == n else -1. if k == 3 * n else 0.) for k, v in r.items()); ok &= good
        print("axis of order %d: a field stands net only with a quarter (+) or three quarters (-): %s" % (n, good))
    for n in (1, 2, 3):
        r = families(n); ok &= {abs(x) for x in r} == {0, 1, 2, 4}; print("axis of order %d: whole families, net: %s" % (n, r))
    return ok


if __name__ == "__main__": ok = main(); print("exit", 0 if ok else 1); sys.exit(0 if ok else 1)
