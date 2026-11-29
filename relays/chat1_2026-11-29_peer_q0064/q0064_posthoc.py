#!/usr/bin/env python3
"""Post hoc, outside the verdict of PEER_Q0064: the odd-spin sector under a second reading.

q0064_check.py read the card's odd-spin sector as the functions odd under the one flip L^18, which is not central, so
that sector is not invariant (its P2 failed). The cold referee read of the note proposed a second reading, and gave
its value, before this script was written: the card says "spin flips", plural; L^18 and R^18 generate a Klein group V
of double sign changes, normal in G_81 and free on O_81; the spin-odd sector is the orthogonal complement of the
V-invariant functions (dimension 486), and the top of W_+ there is 1.9152981647, four times. This script recomputes
that in this seat's own code, reusing q0064_check.py's moves and orbit. It is a confirmation of a reading and a value
already known to this seat when it was written, not a test, and it leaves PEER_Q0064's verdict as it is.

THE CONDITION, written before this script was run (post hoc, as above). The second reading holds if and only if:
  H1. V = {1, L^18, R^18, L^18 R^18} on O_81 has four elements, each of order at most 2, closed under products, normal
      in G_81 (conjugation by L and by R maps V onto V), and free (no element but 1 fixes a point).
  H2. The complement of the V-invariant functions has dimension 486 and W_+ maps it into itself (defect below 1e-10);
      the largest eigenvalue modulus of W_+ there is 1.915298165 within 1e-8 and equals sqrt(mu_+) for the larger root
      of mu^2 - (1 + 4 cos(pi/9)) mu + 4 within 1e-8.
Information lines: that modulus's multiplicity there; the top on the V-invariant part; how L^18 and R^18 act on
coordinates.

    python3 relays/chat1_2026-11-29_peer_q0064/q0064_posthoc.py            # exits 0, prints the result
    python3 relays/chat1_2026-11-29_peer_q0064/q0064_posthoc.py --control  # L^9 in place of L^18; exits 1
"""
import math
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from q0064_check import Lm, Rm, orbit, perm, power  # noqa: E402  (this seat's own script, unchanged)

CONTROL = "--control" in sys.argv


def compose(p, q):
    """the permutation 'first q, then p' on point indices: i -> p[q[i]]."""
    return [p[q[i]] for i in range(len(q))]


def main():
    M = 81
    pts = orbit((3, 3, 3), [Lm, Rm], M)
    n = len(pts)
    Lp, Rp = perm(Lm, pts, M), perm(Rm, pts, M)
    a = power(Lp, 9 if CONTROL else 18)                 # wrong on purpose in the control: L^9 for L^18
    b = power(Rp, 18)
    e = list(range(n))
    ab = compose(a, b)
    V = [e, a, b, ab]
    keys = {tuple(g) for g in V}
    four = len(keys) == 4
    inv = all(tuple(compose(g, g)) == tuple(e) for g in V)
    closed = all(tuple(compose(g, h)) in keys for g in V for h in V)
    Linv = [0] * n
    Rinv = [0] * n
    for i in range(n):
        Linv[Lp[i]] = i
        Rinv[Rp[i]] = i
    normal = all(tuple(compose(compose(X, g), Xi)) in keys for X, Xi in ((Lp, Linv), (Rp, Rinv)) for g in V)
    free = all(g[i] != i for g in V[1:] for i in range(n))
    h1 = four and inv and closed and normal and free
    print("H1 V has %d elements, exponent 2 %s, closed %s, normal %s, free %s: %s"
          % (len(keys), inv, closed, normal, free, h1), flush=True)
    va, vb = pts[a[pts.index((3, 3, 3))]], pts[b[pts.index((3, 3, 3))]]
    print("  (information) L^18 (3, 3, 3) = %s, R^18 (3, 3, 3) = %s" % (va, vb), flush=True)
    if not h1:
        print("H2 not computed: V is not a free normal Klein group under this input")
        return 1 if CONTROL else 0
    # orbits of V and the character basis of the complement
    W = np.zeros((n, n))
    for i in range(n):
        W[i, Lp[i]] += 1
        W[i, Rp[i]] += 1
    seen, odd, even = set(), [], []
    chars = [(1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1)]   # values on (1, a, b, ab)
    for i in range(n):
        if i in seen:
            continue
        orb = [g[i] for g in V]
        seen |= set(orb)
        u = np.zeros(n)
        u[orb] = 0.5
        even.append(u)
        for c in chars:
            f = np.zeros(n)
            for j, s in zip(orb, c):
                f[j] = 0.5 * s
            odd.append(f)
    B, E = np.array(odd).T, np.array(even).T
    A = B.T @ W @ B
    defect = float(np.max(np.abs(W @ B - B @ A)))
    ev = np.abs(np.linalg.eigvals(A))
    top = float(ev.max())
    c = 1 + 4 * math.cos(math.pi / 9)
    mu = (c + math.sqrt(c * c - 16)) / 2
    mult = int(np.sum(np.abs(ev - math.sqrt(mu)) < 1e-8))
    topE = float(np.abs(np.linalg.eigvals(E.T @ W @ E)).max())
    h2 = B.shape[1] == 486 and defect < 1e-10 and abs(top - 1.915298165) < 1e-8 and abs(top - math.sqrt(mu)) < 1e-8
    print("H2 complement dimension %d, invariance defect %.1e, top modulus %.10f, sqrt(mu_+(pi/9)) %.10f: %s"
          % (B.shape[1], defect, top, math.sqrt(mu), h2), flush=True)
    print("  (information) multiplicity of that modulus there %d; top on the V-invariant part (dimension %d) %.10f"
          % (mult, E.shape[1], topE), flush=True)
    ok = h1 and h2
    print("POST HOC: the second reading holds (H1-H2): %s" % ok)
    if CONTROL:
        return 1 if not ok else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
