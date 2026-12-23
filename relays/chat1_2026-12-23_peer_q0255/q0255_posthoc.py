#!/usr/bin/env python3
"""Q0255, post hoc (after the referee of this seat's note; committed before it runs). The card's argument for all k says: "every
non-trivial character fiber chi != 1 of L_m satisfies chi(C(h)) != chi(h) and carries C as a shift matrix". The referee: false as printed.
  By hand: L_m / H_m is the plane d_0 + d_1 + d_2 = 0 in F_3^3 (the displacements at the point fixed by C), and C permutes the three
  coordinates. The plane contains (1, 1, 1), so C acts on it as 1 plus a nilpotent map, and fixes 2 of its 8 nontrivial characters.
  Tested here at m = 4, 5, 6, with K_m from q0255_check.py's tower:
  1. the displacements of K_m at (1, 1, 1) are that plane, and 2 of the 8 nontrivial characters are fixed by C;
  2. for these two, the trace of C on the chi-part of the functions on O_(3^m), (1/|K_m|) sum over h of conj chi(h) times the number of
     points fixed by "h, then C". If it is 0 the part still splits evenly under C, and the card's conclusion survives there.
  3. the cube of y = L^4 R^4 against three times its displacement at (1, 1, 1), modulo 81 (the referee's example).
    python3 relays/chat1_2026-12-23_peer_q0255/q0255_posthoc.py
"""
import itertools
import sys

import numpy as np

sys.dont_write_bytecode = True
import q0255_check as Q

w = np.exp(2j * np.pi / 3)
for m in (4, 5, 6):
    tw, *_ = Q.tower(m, full=False)
    P, _ = Q.orbit(m)
    lev = 3 ** (m - 2)
    basis = [e for _, _, e in tw.layer[m]]
    d = np.array([((Q.ev(e.table(), P) - P) % Q.M) // lev for e in basis]) % 3        # basis x points x 3
    o = int(np.flatnonzero((P == 1).all(1))[0])
    at = d[:, o]                                                                       # displacements at (1, 1, 1)
    plane = {tuple(np.array(c) @ at % 3) for c in itertools.product(range(3), repeat=len(basis))}
    want = {v for v in itertools.product(range(3), repeat=3) if sum(v) % 3 == 0}
    # characters of the plane: v -> w^(a.v), a modulo (1, 1, 1)
    chars = {}
    for a in itertools.product(range(3), repeat=3):
        chars.setdefault(tuple(int(np.dot(a, v)) % 3 for v in sorted(plane)), a)
    C = lambda v: (v[1], v[2], v[0])
    fixed = [a for t, a in chars.items() if any(t) and all((np.dot(a, C(v)) - np.dot(a, v)) % 3 == 0 for v in plane)]
    # points that "h, then C" can fix: C(p + lev d) = p, so p = C^-1 p modulo lev
    Ci = P[:, [2, 0, 1]]
    near = np.flatnonzero(((Ci - P) % lev == 0).all(1))
    need = ((Ci[near] - P[near]) % Q.M) // lev % 3
    tr = []
    for a in fixed:
        t = 0
        for c in itertools.product(range(3), repeat=len(basis)):
            h = np.tensordot(np.array(c), d[:, near], 1) % 3
            n = int((h == need).all(1).sum())
            if n:
                t += np.conj(w ** int(np.dot(a, np.array(c) @ at) % 3)) * n
        tr.append(abs(t) / 3 ** len(basis))
    print("m = %d: K_m has rank %d; the displacements at (1, 1, 1) are the plane: %s; nontrivial characters %d, fixed by C %d; traces of C on their parts are 0: %s" % (
        m, len(basis), plane == want, len(chars) - 1, len(fixed), all(x < 1e-9 for x in tr)))


def run(word, p, m):
    st = {"L": lambda x, y, z: (x, z, 3 * x * z - y), "R": lambda x, y, z: (z, y, 3 * y * z - x)}
    for t in word:
        p = tuple(v % m for v in st[t](*p))
    return p


y = "LLLLRRRR"
a = [(u - 1) % 81 for u in run(y, (1, 1, 1), 81)]
b = [(u - 1) % 81 for u in run(y * 3, (1, 1, 1), 81)]
print("y at (1, 1, 1) modulo 81: moves by %s, three times that %s, its cube moves by %s, difference %s" % (
    a, [3 * u % 81 for u in a], b, [(3 * u - v) % 81 for u, v in zip(a, b)]))
