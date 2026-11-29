#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0066 (fam3-v1-high-02): a second computation in other code, by other means.

The card proves five things; this script checks two, the two its copy of the card states with their numbers:
  - the pro-3 step ranks d_k = dim_F3 ker(G_k -> G_(k-1)) = (2, 2, 3, 7, 7, 7, 12) for k = 3..9, here for k = 3, 4, 5
    only, by permutation-group orders (Schreier-Sims, sympy): at k = 6 the group acts on 52 488 points and the
    computation does not fit this machine's memory;
  - the odd-prime W_6 law, top non-trivial eigenvalue 2 sqrt(5 + 4 cos(pi/M)) on the cusp cone of half-order M, by this
    seat's own six-move walk on the largest orbit over the common point (as in its earlier peer check
    relays/chat1_2026-11-28_peer/slow_rate.py, rewritten here): M = p at mod p^3 for p = 3, 5, 7, 11, 13, and M = 9,
    25 at mod 81, 625. The card masks its five values of M in this seat's copy; these are this seat's reading.
It also checks the arithmetic |G_9| = 24 * 3^40 against the seven ranks. It imports nothing of the producer's and
reads no file of theirs.

THE DEFINITIONS USED. Scaled tower: O_{3^k} = the orbit of (1, 1, 1) mod 3^(k-1) on a1^2 + a2^2 + a3^2 = 3 a1 a2 a3 under
L_s(a) = (a1, a3, 3 a1 a3 - a2), R_s(a) = (a3, a2, 3 a2 a3 - a1) (the unscaled orbit of (3, 3, 3) mod 3^k, divided by
3); G_k = <L_s, R_s>. Six-move walk: L(x,y,z) = (x, z, xz - y), R(x,y,z) = (z, y, yz - x), X(x,y,z) = (y, yz - x, z)
and their inverses; the points over the common point are the readings with every coordinate 0 mod p on
x^2 + y^2 + z^2 - xyz = 0 mod p^k; the object is the largest orbit under L and R; W is the sum of the six moves'
push-forward matrices there, its top eigenvalue 6; the rate is its largest eigenvalue below 6.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if all of:
  Q1. |G_2| = 24 and d_3, d_4, d_5 = 2, 2, 3; and 2 + 2 + 3 + 7 + 7 + 7 + 12 = 40, so |G_9| = 24 * 3^40 follows from
      the card's ranks.
  Q2. Every move keeps the object at each level run, and the rate equals 2 sqrt(5 + 4 cos(pi/M)) within 1e-9 at
      M = 3, 5, 7, 11, 13 (mod 27, 125, 343, 1331, 2197) and M = 9, 25 (mod 81, 625).
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.

NOT CHECKED HERE: d_6 to d_9 and the degree-2 jets waking at k = 9; the character halving and the Clifford spans; the
17 498 modes at mod 729; the mod-81 ceiling freeze over mod 243 (its numbers are masked here); the Weyl and quartic
norms on X_omega; the overlap ceilings; the card's controls.

    python3 relays/chat1_2026-11-29_peer_q0066/q0066_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0066/q0066_check.py --control  # one input made wrong per part; exits 1
"""
import math
import sys

import numpy as np
import scipy.sparse as sps
from scipy.sparse.linalg import eigsh
from sympy.combinatorics import Permutation, PermutationGroup

CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- Q1: the scaled tower's group orders
def orbit(start, moves, M):
    S, fr = {start}, [start]
    while fr:
        new = []
        for v in fr:
            for f in moves:
                w = f(v, M)
                if w not in S:
                    S.add(w)
                    new.append(w)
        fr = new
    return sorted(S)


def Ls(v, M):
    return (v[0], v[2], (3 * v[0] * v[2] - v[1]) % M)


def Rs(v, M):
    return (v[2], v[1], (3 * v[1] * v[2] - v[0]) % M)


def group_order(k):
    M = 3 ** (k - 1)
    pts = orbit((1 % M, 1 % M, 1 % M), [Ls, Rs], M)
    idx = {v: i for i, v in enumerate(pts)}
    gens = [Ls, Ls] if CONTROL else [Ls, Rs]            # wrong on purpose in the control: R left out
    G = PermutationGroup([Permutation([idx[f(v, M)] for v in pts]) for f in gens])
    return len(pts), G.order()


def q1():
    orders = {k: group_order(k) for k in (2, 3, 4, 5)}
    for k in (2, 3, 4, 5):
        print("  G_%d: %d points, order %d" % (k, orders[k][0], orders[k][1]), flush=True)
    d = []
    for k in (3, 4, 5):
        q, e = orders[k][1] // orders[k - 1][1], 0
        while q % 3 == 0:
            q //= 3
            e += 1
        d.append(e if q == 1 else None)
    s = 2 + 2 + 3 + 7 + 7 + 7 + 12
    ok = orders[2][1] == 24 and d == [2, 2, 3] and s == 40
    say("Q1 |G_2| = %d; d_3, d_4, d_5 = %s; the seven ranks sum to %d; as the card says: %s"
        % (orders[2][1], d, s, ok))
    return ok


# ---------------------------------------------------------------- Q2: the six-move rate
def moves(N):
    mv = [lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N),
          lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
          lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]),
          lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]),
          lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
          lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2])]
    return mv[:5] if CONTROL else mv                    # wrong on purpose in the control: X^-1 left out


def rate(p, k):
    N = p ** k
    m = np.arange(0, N, p, dtype=np.int64)
    x, y, z = np.meshgrid(m, m, m, indexing="ij")
    on = (x * x + y * y + z * z - x * y * z) % N == 0
    pts = list(zip(x[on].tolist(), y[on].tolist(), z[on].tolist()))
    mv = moves(N)
    seen, best = set(), []
    for v in pts:
        if v in seen:
            continue
        orb, st = {v}, [v]
        while st:
            u = st.pop()
            for f in mv[:2]:
                w = f(u)
                if w not in orb:
                    orb.add(w)
                    st.append(w)
        seen |= orb
        if len(orb) > len(best):
            best = sorted(orb)
    idx = {v: i for i, v in enumerate(best)}
    if any(f(v) not in idx for v in best for f in mv):
        return N, len(best), None
    rows, cols = [], []
    for v in best:
        for f in mv:
            rows.append(idx[f(v)])
            cols.append(idx[v])
    n = len(best)
    W = sps.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(n, n))
    if n <= 2500:
        ev = np.linalg.eigvalsh(((W + W.T) / 2).toarray())
    else:
        ev = eigsh((W + W.T) / 2, k=8, which="LA", tol=1e-13, return_eigenvectors=False,
                   v0=np.ones(n) / math.sqrt(n) + 1e-3 * np.cos(np.arange(n)))
    ev = np.sort(ev)[::-1]
    sym = abs(W - W.T).sum() == 0
    below = max(e for e in ev if e < len(mv) - 1e-9)
    return N, n, (float(ev[0]), float(below), sym)


def q2():
    ok = True
    for p, k, M in ((3, 3, 3), (5, 3, 5), (7, 3, 7), (11, 3, 11), (13, 3, 13), (3, 4, 9), (5, 4, 25)):
        N, n, r = rate(p, k)
        law = 2 * math.sqrt(5 + 4 * math.cos(math.pi / M))
        if r is None:
            ok = False
            print("  mod %d: a move leaves the object of %d points" % (N, n), flush=True)
            continue
        good = abs(r[1] - law) < 1e-9 and abs(r[0] - 6) < 1e-9 and r[2]
        ok = ok and good
        print("  mod %d: object %d points, top %.9f, rate %.9f, law at M = %d %.9f, symmetric %s: %s"
              % (N, n, r[0], r[1], M, law, r[2], good), flush=True)
    say("Q2 the rate equals 2 sqrt(5 + 4 cos(pi/M)) at M = 3, 5, 7, 11, 13, 9, 25 within 1e-9: %s" % ok)
    return ok


def main():
    r = {"Q1": q1(), "Q2": q2()}
    if CONTROL:
        caught = not any(r.values())
        print("CONTROL: the checks %s the errors made on purpose (Q1 and Q2 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (Q1-Q2): %s; failing: %s"
        % (all(r.values()), [k for k, v in r.items() if not v]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
