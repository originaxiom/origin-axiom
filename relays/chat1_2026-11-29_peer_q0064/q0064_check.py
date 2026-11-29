#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0064 (fam3-v1-high-02): a second computation in other code, by other means.

The card's effect line is masked in this seat's copy, but its definitions line is not, and it states the numbers the
card stands on. This script checks those it can reach in its own code: the group and torus on O_81, the spin flip, the
odd-spin rate 1.915298165, the Euler cross product, and the mod-243 new rate 1.5218737 below it. Permutation groups by
sympy, spectra by numpy and scipy. It imports nothing of the producer's and reads no file of theirs.

THE DEFINITIONS USED (the card's definitions line). O_81 = the orbit of (3, 3, 3) mod 81 under L(x,y,z) = (x, z, xz - y)
and R(x,y,z) = (z, y, yz - x); G_81 = <L, R> on it; the torus <L^2, R^2>; the spin flip L^18, which sends (3, 3, 3) to
(3, -3, -3). W_+ = L + R as an operator on functions. This seat's readings, where the card's words leave room:
  - the odd-spin sector is {f : f o L^18 = -f}, and "odd_spin_lam_star" is the largest modulus of an eigenvalue of W_+
    on it; the card places it at phi_9 = pi/9 of its Bloch family, whose quadratic factor is
    mu^2 - (1 + 4 cos phi) mu + 4 with mu = lambda^2;
  - "mod243_new_lam" is the largest modulus of an eigenvalue of W_+ on the functions on O_243 whose averages over the
    fibers of O_243 -> O_81 vanish (the modes new at mod 243).

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if all of:
  P1. O_81 has 648 points and |G_81| = 1944; <L^2, R^2> is abelian, normal in G_81, of order 324, and is Z/18 x Z/18
      (L^2 and R^2 of order 18, meeting only in the identity); L^18 sends (3, 3, 3) to (3, -3, -3) mod 81.
  P2. L^18 is central in G_81; the largest eigenvalue modulus of W_+ on the odd-spin sector is 1.915298165 within 1e-8
      and equals sqrt(mu_+) for the larger root mu_+ of mu^2 - (1 + 4 cos(pi/9)) mu + 4, within 1e-8.
  P3. V_3 = (1/2) grad(x^2 + y^2 + z^2) x grad(xyz) vanishes at all eight points of (+-1)^3.
  P4. The largest eigenvalue modulus of W_+ on the modes new at mod 243 is 1.5218737 within 1e-6, and below
      1.9152982.
  Any one failing is a fault in the card as this seat reads it, or in this seat's reading; the note says which.

THE FIRST RUN, AND WHAT CHANGED AFTER IT (post hoc; the condition is unchanged). The first run, at commit 62453c170
(output q0064_out_run1.txt), found P1 and P3 true and P2 false: L^18 is not central in G_81 (it fails to commute with
R), so this seat's reading of the odd-spin sector does not give an invariant subspace, and the largest modulus there
came out 1.6092232339. It then stopped in P4: the iterative eigensolver did not converge on the non-normal operator, a
fault of this script's. P4 now builds an orthonormal basis of the new modes, fiber by fiber, and takes the eigenvalues
of W_+ there densely; its condition is unchanged. P2 is judged as first written. A line P2* is added, post hoc and
outside the verdict: whether 1.9152981647 occurs at all as an eigenvalue modulus of W_+ on l^2(O_81). The second run,
at commit 3ecc3883f (q0064_out_run2.txt), stopped with a NameError in that added line, a fault of this script's (the
array it read was never assigned); it is assigned now.

NOT CHECKED HERE: the hexagonal Bloch determinant identity for all phi (its 6 x 6 operator is not defined in this
seat's copy) and its unification over five moduli; the honeycomb bijection; the Euler collapse of the (LR)^k quotients
and the growth at p = 5, 7; the Markoff flow (4s + 6)/(s + 6); the real circulant locking and the (P, T) splitting;
the card's controls.

    python3 relays/chat1_2026-11-29_peer_q0064/q0064_check.py            # the check; exits 0, prints the verdict
    python3 relays/chat1_2026-11-29_peer_q0064/q0064_check.py --control  # one input made wrong per part; exits 1
"""
import math
import sys

import numpy as np
import scipy.sparse as sps
import sympy as sp
from scipy.sparse.linalg import eigs
from sympy.combinatorics import Permutation, PermutationGroup

CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


def Lm(v, M):
    return (v[0], v[2], (v[0] * v[2] - v[1]) % M)


def Rm(v, M):
    return (v[2], v[1], (v[1] * v[2] - v[0]) % M)


def LRm(v, M):
    return Lm(Rm(v, M), M)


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


def perm(f, pts, M):
    idx = {v: i for i, v in enumerate(pts)}
    return [idx[f(v, M)] for v in pts]


def power(p, k):
    n = len(p)
    out = list(range(n))
    for _ in range(k):
        out = [p[i] for i in out]
    return out


def p1_p2():
    M = 81
    second = LRm if CONTROL else Rm                     # wrong on purpose in the control: L R in place of R
    pts = orbit((3, 3, 3), [Lm, second], M)
    idx = {v: i for i, v in enumerate(pts)}
    Lp, Rp = perm(Lm, pts, M), perm(second, pts, M)
    G = PermutationGroup([Permutation(Lp), Permutation(Rp)])
    L2, R2 = Permutation(power(Lp, 2)), Permutation(power(Rp, 2))
    T = PermutationGroup([L2, R2])
    abelian = L2 * R2 == R2 * L2
    normal = T.is_normal(G)
    oL, oR = L2.order(), R2.order()
    meet = {tuple((L2 ** a).array_form) for a in range(oL)} & {tuple((R2 ** b).array_form) for b in range(oR)}
    flip = power(Lp, 18)
    img = pts[flip[idx[(3, 3, 3)]]]
    ok1 = len(pts) == 648 and G.order() == 1944 and abelian and normal and T.order() == 324 and oL == 18 and \
        oR == 18 and len(meet) == 1 and img == (3, M - 3, M - 3)
    say("P1 %d points, |G_81| = %d; torus abelian %s, normal %s, order %d, generators of orders %d, %d meeting in %d; "
        "L^18 (3, 3, 3) = %s; as the card says: %s" % (len(pts), G.order(), abelian, normal, T.order(), oL, oR,
                                                       len(meet), img, ok1))
    # P2: the odd-spin sector
    k = 9 if CONTROL else 18                            # wrong on purpose in the control: L^9 as the flip
    sig = power(Lp, k)
    central = all(sig[Lp[i]] == Lp[sig[i]] and sig[Rp[i]] == Rp[sig[i]] for i in range(len(pts)))
    n = len(pts)
    W = np.zeros((n, n))
    for i in range(n):
        W[i, Lp[i]] += 1                                 # (W f)(v) = f(L v) + f(R v)
        W[i, Rp[i]] += 1
    seen, basis = set(), []
    for i in range(n):
        if i in seen:
            continue
        j = sig[i]
        seen |= {i, j}
        if j != i:
            b = np.zeros(n)
            b[i], b[j] = 1 / math.sqrt(2), -1 / math.sqrt(2)
            basis.append(b)
    B = np.array(basis).T
    A = B.T @ W @ B
    lam = max(abs(np.linalg.eigvals(A))) if basis else 0.0
    c = 1 + 4 * math.cos(math.pi / 9)
    mu = (c + math.sqrt(c * c - 16)) / 2
    ok2 = central and abs(lam - 1.915298165) < 1e-8 and abs(lam - math.sqrt(mu)) < 1e-8
    full = np.abs(np.linalg.eigvals(W))
    hits = int(np.sum(np.abs(full - math.sqrt(mu)) < 1e-8))
    say("P2* (post hoc, not in the condition) on all of l^2(O_81): largest eigenvalue modulus of W_+ %.10f; moduli "
        "within 1e-8 of 1.9152981647: %d" % (max(full), hits))
    say("P2 the flip is central: %s; largest eigenvalue modulus on the odd-spin sector %.10f (dimension %d), "
        "sqrt(mu_+(pi/9)) = %.10f; as the card says: %s" % (central, lam, len(basis), math.sqrt(mu), ok2))
    return ok1, ok2


def p3():
    x, y, z = sp.symbols("x y z")
    g1 = sp.Matrix([x, y, z])
    g2 = sp.Matrix([y * z, x * z, x * y])
    V = g1.cross(g2)
    vals = [V.subs({x: a, y: b, z: c}) for a in (1, -1) for b in (1, -1) for c in (1, -1)]
    ok = all(v == sp.zeros(3, 1) for v in vals)
    say("P3 V_3 vanishes at all eight points of (+-1)^3: %s" % ok)
    return ok


def p4():
    M, Mlow = 243, (27 if CONTROL else 81)              # wrong on purpose in the control: fibers over O_27
    pts = orbit((3, 3, 3), [Lm, Rm], M)
    n = len(pts)
    Lp, Rp = perm(Lm, pts, M), perm(Rm, pts, M)
    low = sorted({(v[0] % Mlow, v[1] % Mlow, v[2] % Mlow) for v in pts})
    lidx = {u: i for i, u in enumerate(low)}
    fib = np.array([lidx[(v[0] % Mlow, v[1] % Mlow, v[2] % Mlow)] for v in pts])
    sizes = np.bincount(fib, minlength=len(low)).astype(float)
    rows = np.concatenate([np.arange(n), np.arange(n)])
    cols = np.concatenate([np.array(Lp), np.array(Rp)])
    W = sps.csr_matrix((np.ones(2 * n), (rows, cols)), shape=(n, n))

    # an orthonormal basis of the new modes, fiber by fiber (contrasts), and W in it, densely
    cols_b, vals_b, rows_b, col = [], [], [], 0
    members = {}
    for i, fb in enumerate(fib):
        members.setdefault(fb, []).append(i)
    for fb, mem in members.items():
        m = len(mem)
        for t in range(1, m):                          # Helmert contrast t: the first t points against point t
            w = 1 / math.sqrt(t * (t + 1))
            for u in mem[:t]:
                rows_b.append(u)
                cols_b.append(col)
                vals_b.append(w)
            rows_b.append(mem[t])
            cols_b.append(col)
            vals_b.append(-t * w)
            col += 1
    B = sps.csr_matrix((vals_b, (rows_b, cols_b)), shape=(n, col))
    A = (B.T @ (W @ B)).toarray()
    ev = np.linalg.eigvals(A)
    lam = max(abs(ev))
    ok = abs(lam - 1.5218737) < 1e-6 and lam < 1.9152982
    say("P4 O_243: %d points over %d; largest eigenvalue modulus on the new modes %.8f; below 1.9152982: %s; as the "
        "card says: %s" % (n, len(low), lam, lam < 1.9152982, ok))
    return ok


def main():
    a, b = p1_p2()
    r = {"P1": a, "P2": b, "P3": p3(), "P4": p4()}
    if CONTROL:     # P3 takes no input and carries no planted error
        caught = not r["P1"] and not r["P2"] and not r["P4"]
        print("CONTROL: the checks %s the errors made on purpose (P1, P2, P4 each fail: %s)"
              % ("caught" if caught else "MISSED", caught))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (P1-P4): %s; failing: %s"
        % (all(r.values()), [k for k, v in r.items() if not v]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
