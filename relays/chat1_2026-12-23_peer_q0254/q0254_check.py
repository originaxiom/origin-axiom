#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0254 (fam3-v1-high-02; refiles Q0099): the Weil module of SL(2, F_5), its even exterior
algebra, the up and the down/lepton contractions, and the level scan. This seat's own code; nothing of the producer's, its
referee's or the banking seats' was read or run. Data-free.

    python3 relays/chat1_2026-12-23_peer_q0254/q0254_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-23_peer_q0254/q0254_check.py --control    # each plant in turn; exits 1 if all are caught

METHOD. Everything is done twice: in complex numbers, and exactly modulo a prime (the first above 10^6 that is
1 modulo 5; printed), where zeta_5 is a residue. The exterior powers are matrices of minors.
BY HAND. A perfect group has no nontrivial character, so det = 1; then epsilon is invariant and the fourth exterior power is the
dual, so both contractions are invariant under all of SL(5), not only under SL(2, F_5).

THE CONDITION, written before the first run. The card holds where this seat checks it iff, for r = 1 and 2 where r enters:
  N1. SL(2, F_5) has 120 elements and equals the group its commutators generate; the matrices T_r, S_r give a representation of it
      (M(g) M(s) = M(g s) for all g and both generators), injective, of determinant 1.
  N2. rho(-1) is e_x -> e_(-x), with eigenspaces of dimensions 3 and 2; 6Y = (1 - 5P)/2 gives the card's charges on the 16, and the
      sums of 6Y and of its cube are 0.
  N3. None of the 1000 triples from 5 + 5* has 6Y = 0. (By hand: modulo 5 the charges are 3 on 5 and 2 on 5*, and no sum of three
      is 0.)
  N4. C_up and C_down, as the card writes them, are invariant under all 120 elements, to 1e-12 and exactly modulo the prime; with
      the Higgs in V_- (6Y = 3), or in the fourth power at 6Y = -3, only triples of total charge 0 occur.
  N5. The Gram matrices, summed over the partner and the Higgs components, have ranks 3, 3, 2 on u^c, d^c, L.
  N6. The levels from 2 to 120 that meet the card's three demands are 30, 60, 90, 120, and SL(2, Z/30) has 17280 elements (counted).
THIS SEAT'S OWN QUESTION, with its expectation (not part of the verdict on the card):
  N7. How many contractions with 6Y = 0 does SL(2, F_5) allow by itself? Expected, from 2 x 2 = 1 + 3 and V_+ the other 3: on
      10 x 10 x 5, 6 (the standard model's group: 5); on 10 x 5* x 5*, 4 (4). In the channels with a doublet Higgs: one for up (in
      each order), one for down, one for the lepton, so the finite group fixes each of the three but not down against lepton.
      With one Higgs direction instead of both the ranks are 3, 3, 1.
"""
import itertools
import sys

import numpy as np

F = range(5)
mul = lambda g, h: tuple((g[2 * i] * h[j] + g[2 * i + 1] * h[2 + j]) % 5 for i in (0, 1) for j in (0, 1))
inv = lambda g: (g[3], -g[1] % 5, -g[2] % 5, g[0])
G5 = [g for g in itertools.product(F, repeat=4) if (g[0] * g[3] - g[1] * g[2]) % 5 == 1]


def prime():
    n = 1000001
    while not all(n % k for k in range(2, 1100)):
        n += 5
    return n


PR = prime()
ZP = next(z for z in (pow(a, (PR - 1) // 5, PR) for a in range(2, 50)) if z != 1)


class Ring:
    """complex numbers, or residues modulo PR"""

    def __init__(s, exact):
        s.exact = exact
        s.z = [pow(ZP, k, PR) for k in F] if exact else [np.exp(2j * np.pi * k / 5) for k in F]

    def red(s, A):
        return A % PR if s.exact else A

    def zero(s, A):
        return not (A % PR).any() if s.exact else bool(np.abs(A).max() < 1e-12)

    def dot(s, A, B):
        return s.red(A @ B)

    def weil(s, r, plant=None):
        k = (lambda e: s.z[e % 5])
        g = sum(k(3 * r * b * b) for b in F)
        gi = pow(int(g) % PR, -1, PR) if s.exact else 1 / g
        T = np.array([[k(3 * r * x * x) if x == y else 0 for y in F] for x in F])
        S = np.array([[gi * k(-r * x * y) for y in F] for x in F])
        if plant == "gauss":
            S = -S
        gens = {(1, 1, 0, 1): s.red(T), (0, 4, 1, 0): s.red(S)}
        rep, todo = {(1, 0, 0, 1): np.eye(5, dtype=int if s.exact else complex)}, [(1, 0, 0, 1)]
        for g in todo:
            for h, M in gens.items():
                e = mul(g, h)
                if e not in rep:
                    rep[e] = s.dot(rep[g], M)
                    todo.append(e)
        hom = all(s.zero(s.dot(rep[g], M) - rep[mul(g, h)]) for g in rep for h, M in gens.items())
        return rep, hom

    def ext(s, M, k):
        B = list(itertools.combinations(F, k))
        out = np.zeros((len(B), len(B)), dtype=object if s.exact else complex)
        for i, a in enumerate(B):
            for j, b in enumerate(B):
                t = 0
                for p in itertools.permutations(range(k)):
                    v = sign(p)
                    for m in range(k):
                        v = v * M[a[m], b[p[m]]]
                        v = v % PR if s.exact else v
                    t += v
                out[i, j] = t
        return s.red(out.astype(int) if s.exact else out)


def sign(p):
    if len(set(p)) < len(p):
        return 0
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))


B2, B4 = list(itertools.combinations(F, 2)), list(itertools.combinations(F, 4))
C_UP = np.array([[[sign(a + b + (h,)) for h in F] for b in B2] for a in B2])
IOTA = np.array([[sign((k,) + b) for b in B4] for k in F])
C_DN = np.array([[[IOTA[p, n] * IOTA[q, m] - IOTA[q, n] * IOTA[p, m] for n in range(5)] for m in range(5)] for p, q in B2])


def run(plant=None):
    r = {}
    H, todo = {(1, 0, 0, 1)}, [(1, 0, 0, 1)]
    com = {mul(mul(g, h), mul(inv(g), inv(h))) for g in G5 for h in G5}
    for g in todo:
        for c in com:
            e = mul(g, c)
            if e not in H:
                H.add(e)
                todo.append(e)
    n1, n4, keep = len(G5) == len(H) == 120, True, {}
    c_up = C_UP.copy()
    if plant == "tensor":
        c_up[0, 7, 4] = -c_up[0, 7, 4]
    for q in (1, 2):
        for ring in (Ring(False), Ring(True)):
            rep, hom = ring.weil(q, plant)
            one = {k for k, M in rep.items() if ring.zero(M - np.eye(5, dtype=int))}
            n1 &= hom and len(rep) == 120 and one == {(1, 0, 0, 1)}
            E5 = [ring.ext(M, 5)[0, 0] for M in rep.values()]
            n1 &= ring.zero(np.array(E5) - 1)
            if plant == "gauss":
                continue
            for M in rep.values():
                X2, X4 = ring.ext(M, 2), ring.ext(M, 4)
                f = lambda T, A, B, C: ring.red(np.einsum("abh,hk->abk", ring.red(np.einsum("abh,bj->ajh", ring.red(np.einsum("abh,ai->ibh", T, A)), B)), C))
                n4 &= ring.zero(f(c_up, X2, X2, M) - c_up) and ring.zero(f(C_DN, X2, X4, X4) - C_DN)
            if not ring.exact:
                keep[q] = rep
    r["N1"] = bool(n1)
    if plant == "gauss":
        return r
    P = np.array([[int((x + y) % 5 == 0) for y in F] for x in F])
    w, U = np.linalg.eigh(P.astype(float))
    Uv = U[:, ::-1]                                                          # V_+ first (three columns), then V_-
    y5 = np.array([-2, -2, -2, 3, 3]) if plant != "charge" else np.array([-2, -2, -2, 3, 2])
    y2, y4 = np.array([y5[list(b)].sum() for b in B2]), np.array([y5[list(b)].sum() for b in B4])
    all16 = np.concatenate([[0], y2, y4])
    cnt = {int(v): int((all16 == v).sum()) for v in set(all16.tolist())}
    r["N2"] = bool(all(np.abs(keep[q][(4, 0, 0, 4)] - P).max() < 1e-12 for q in keep) and np.allclose(sorted(w), [-1, -1, 1, 1, 1]) and
                   cnt == {-4: 3, -3: 2, 0: 1, 1: 6, 2: 3, 6: 1} and all16.sum() == 0 and (all16 ** 3).sum() == 0)
    ten = np.concatenate([y5, -y5])
    r["N3"] = sum(int(a + b + c == 0) for a in ten for b in ten for c in ten) == 0
    # the tensors in the eigenbasis of P: every nonzero entry must have total charge 0
    fl = Ring(False)
    D = Uv.astype(complex)
    X2, X4 = fl.ext(D, 2), fl.ext(D, 4)
    up = np.einsum("abh,ai,bj,hk->ijk", C_UP, X2, X2, D)
    dn = np.einsum("abc,ai,bj,ck->ijk", C_DN, X2, X4, X4)
    qu = y2[:, None, None] + y2[None, :, None] + y5[None, None, :]
    qd = y2[:, None, None] + y4[None, :, None] + y4[None, None, :]
    r["N4"] = bool(n4 and np.abs(up[qu != 0]).max() < 1e-12 and np.abs(dn[qd != 0]).max() < 1e-12)
    rk = lambda T: int(np.linalg.matrix_rank(np.einsum("iab,jab->ij", T.conj(), T), tol=1e-9))
    hu, hd = np.flatnonzero(y5 == 3), np.flatnonzero(y4 == -3)
    uc, dc, L = np.flatnonzero(y2 == -4), np.flatnonzero(y4 == 2), np.flatnonzero(y4 == -3)
    ranks = lambda a, b: [rk(up[uc][:, :, a]), rk(np.moveaxis(dn, 1, 0)[dc][:, :, b]), rk(np.moveaxis(dn, 1, 0)[L][:, :, b])]
    r["N5"] = ranks(hu, hd) == [3, 3, 2]
    ok = []
    isp = lambda n: n > 1 and all(n % k for k in range(2, int(n ** .5) + 1))
    for N in range(2, 121):
        two = sum(1 for a in range(N) for b in range(N) if (a, b) != (0, 0) and 2 * a % N == 0 and 2 * b % N == 0) if N < 61 else (3 if N % 2 == 0 else 0)
        odd = [p for p in range(3, N + 1, 2) if N % p == 0 and isp(p)]       # SL(2, F_p) is perfect exactly for p > 3 (known)
        if two == 3 and any(p == 3 for p in odd) and any(p > 3 and ((p + 1) // 2, (p - 1) // 2) == (3, 2) for p in odd):
            ok.append(N)
    n30 = sum(1 for a in range(30) for b in range(30) for c in range(30) for d in range(30) if (a * d - b * c) % 30 == 1)
    r["N6"] = ok == [30, 60, 90, 120] and n30 == 17280
    # N7: invariants of SL(2, F_5) in each charge channel, by characters
    out = {}
    for q, rep in keep.items():
        blk = {1: {}, 2: {}, 4: {}}
        for M in rep.values():
            Md = np.linalg.inv(D) @ M @ D
            for k, (y, X) in {1: (y5, Md), 2: (y2, fl.ext(Md, 2)), 4: (y4, fl.ext(Md, 4))}.items():
                for v in set(y.tolist()):
                    i = np.flatnonzero(y == v)
                    blk[k].setdefault(v, []).append(np.trace(X[np.ix_(i, i)]))
        num = lambda ks: {t: int(round((sum(a * b * c for a, b, c in zip(*[blk[k][v] for k, v in zip(ks, t)])) / 120).real))
                          for t in itertools.product(*[sorted(blk[k]) for k in ks]) if sum(t) == 0}
        out[q] = (num((2, 2, 1)), num((2, 4, 4)))
    n7 = all(sum(u.values()) == 6 and sum(d.values()) == 4 and u[(-4, 1, 3)] == u[(1, -4, 3)] == 1 and d[(1, 2, -3)] == d[(6, -3, -3)] == 1
             for u, d in out.values()) and ranks(hu[:1], hd[:1]) == [3, 3, 1]
    r["N7"] = bool(n7)
    if plant is None:
        print("  report: prime %d; invariants by charges, up %s ; down/lepton %s ; the same for r = 2: %s ; ranks with one Higgs direction %s" % (
            PR, out[1][0], out[1][1], out[1] == out[2], ranks(hu[:1], hd[:1])))
    return r


def main():
    if "--control" in sys.argv:
        got = {p: not run(p)[k] for p, k in (("gauss", "N1"), ("charge", "N2"), ("tensor", "N4"))}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    r = run()
    for k, v in r.items():
        print("DECISIVE: %s holds: %s" % (k, v))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (N1 to N6): %s; this seat's own question (N7) as expected: %s" % (
        all(r["N%d" % k] for k in range(1, 7)), r["N7"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
