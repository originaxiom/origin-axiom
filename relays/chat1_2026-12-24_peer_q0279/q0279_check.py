#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0279 (fam3-v1-high-01; refiles Q0274): which orbits of <L, R> on (Z/N)^3, N = 9, 27, 49, 81, halve the
spectrum of the six-move operator. This seat's own code (numpy, scipy, python-flint); nothing of the producer's is read or run, nor any code of
B2013 to B2017.

    python3 relays/chat1_2026-12-24_peer_q0279/q0279_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-24_peer_q0279/q0279_check.py --control    # each plant in turn; exits 1 if all are caught

EXPLORED BEFORE THIS SCRIPT, and said so: the orbits and the traces up to the fourth, fifth or sixth power (the screen of step 1), so E1 and the 39
candidates of E3 were known; the exact step 2 had not been run.

THE METHOD. On an orbit, C splits the functions into the fixed ones (dimension d_0) and two parts of dimension d_1; f = d_0 - d_1 points are fixed by C.
  Step 1. P_m = 2^-m tr_0 W^m - tr_1 W^m, where tr_0 + 2 tr_1 = tr W^m and tr_0 - tr_1 = tr C W^m; both count the fixed points of the 6^m words, for
  every orbit at once over the whole cube. If S divides h, the P_m are the power sums of a monic integer polynomial q of degree f.
  Step 2. For the orbits left: if f = 0, q = 1; if f = 3, q is fixed by P_1, P_2, P_3. Then p_neu(2x) = 2^d_0 q(x) S(x) is tested modulo primes p = 1 mod 3
  below 2^62. One prime where it fails refutes it. To prove it, the primes' product must exceed twice the bound 14^d_0 on the coefficients.
  BY HAND: S has whole coefficients: they lie in Z[w], w a cube root of unity, and are real since W is symmetric.

THE CONDITION (the categories are the card's). The card holds where this seat checks it iff:
  E1. The cube has 24, 118, 149 and 489 orbits for N = 9, 27, 49, 81; at N = 81, 63 of them have more than 2400 points.
  E2. At N = 9 no orbit halves; at N = 27 exactly three do, those of (3, 3, 3) and (3, 3, 12) in category (a) and of (3, 3, 15) in (a'); at N = 49 none. So every other
      orbit at 27 and 49, the card's 41 among them, is in (c).
  E3. At N = 81 exactly the card's 18: six of 648 points in (a) on the leaves 0 and 54, three of 648 on 27 and nine of 216 on 9, 36, 63 in (a'), with the card's
      points; none in the strict (b); so 471 in (c), 408 of them of at most 2400 points.
  E4. Every coordinate of the 18 is divisible by 3; 15 lie off the leaf 0; the nine of 216 points reduce modulo 27 to orbits of 24 points on the leaf 9, which are in (c).
PLANTS: x^2 - 4 for x^2 - 9 (E2); the screen alone, without step 2 (E3); a wrong move, z -> x z - y + 1 (E1); the charged part's characteristic polynomial taken with
w = 1 (E3).
NOT CHECKED: which 41 orbits B2017 left open (its code is closed to this seat; here all are done); the card's code, control, countercheck and seals.
"""
import sys
import time

import flint
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

DEPTH = {9: 6, 27: 5, 49: 4, 81: 4}


class Cube:
    def __init__(s, N, wrong=0):
        s.N, n = N, N ** 3
        s.n = n
        i = s.i = np.arange(n, dtype=np.int64)
        x, y, z = i // (N * N), (i // N) % N, i % N
        s.xyz = np.stack([x, y, z], 1)
        c = lambda a, b, d: (((a % N) * N + b % N) * N + d % N).astype(np.int32)
        L, R = c(x, z, x * z - y + wrong), c(z, y, y * z - x)
        s.C, ci = c(y, z, x), c(z, x, y)
        s.leaf = (x * x + y * y + z * z - x * y * z) % N
        s.num, s.lab = connected_components(coo_matrix((np.ones(2 * n, np.int8), (np.r_[i, i], np.r_[L, R])), shape=(n, n)), directed=False)
        s.size = np.bincount(s.lab)
        s.f = np.bincount(s.lab[s.C == i], minlength=s.num)
        s.ops = [o.astype(np.int32) for g in (L, R) for o in (g, s.C[g[ci]], ci[g[s.C]])]
        s.first = np.array([np.flatnonzero(s.lab == o)[0] for o in range(s.num)]) if s.num < 2000 else None

    def rep(s, o):
        return tuple(int(v) for v in s.xyz[s.first[o]])

    def traces(s):
        """tr_0 W^m and tr_1 W^m for every orbit, m = 0 to DEPTH, by the fixed points of all words"""
        M = DEPTH[s.N]
        a, b = np.zeros((M + 1, s.num), np.int64), np.zeros((M + 1, s.num), np.int64)

        def rec(p, d):
            a[d] += np.bincount(s.lab[p == s.i], minlength=s.num)
            b[d] += np.bincount(s.lab[p == s.C], minlength=s.num)            # W is symmetric, so C and C^-1 give the same trace
            if d < M:
                for g in s.ops:
                    rec(g[p], d + 1)
        rec(s.i.astype(np.int32), 0)
        t0 = a + 2 * b
        assert not (t0 % 3).any()
        return t0 // 3, t0 // 3 - b


def screen(t0, t1, o, f):
    """False if the numbers P_m cannot be the power sums of a monic integer polynomial of degree f; else its coefficients so far"""
    e = [1]
    ps = []
    for m in range(1, len(t0)):
        x = int(t0[m, o]) - 2 ** m * int(t1[m, o])
        if x % 2 ** m:
            return False
        ps.append(x // 2 ** m)
        s = sum((-1) ** (i - 1) * e[m - i] * ps[i - 1] for i in range(1, m + 1))
        if s % m:
            return False
        e.append(s // m)
        if m > f and e[m]:
            return False
    return e[:f + 1]


def primes(k):
    out, n = [], (1 << 62) - 1
    while len(out) < k:
        n -= 2
        if n % 3 == 1 and flint.fmpz(n).is_prime():
            out.append(n)
    return out


PR = primes(16)


def cube_root(p):
    a = 2
    while pow(a, (p - 1) // 3, p) == 1:
        a += 1
    return pow(a, (p - 1) // 3, p)


def halves(Q, o, q, trivial=False):
    """is p_neu(2x) = 2^d_0 q(x) S(x)? q: its coefficients, highest first. Returns (answer, number of primes used, bits needed)"""
    pts = np.flatnonzero(Q.lab == o)
    pos = {int(v): a for a, v in enumerate(pts)}
    cl, sh, orb = {}, {}, []
    for v in map(int, pts):
        if v in cl:
            continue
        w, a = v, 0
        while w not in cl:
            cl[w], sh[w] = len(orb), a
            w, a = int(Q.C[w]), a + 1
        orb.append((v, a))
    d0 = len(orb)
    three = [k for k, (_, a) in enumerate(orb) if a == 3]
    at = {k: j for j, k in enumerate(three)}
    d1 = len(three)
    img = [[int(g[v]) for g in Q.ops] for v, _ in orb]
    bits = 1 + d0 * 14 .bit_length()
    used, prod = 0, 1
    for p in PR:
        w = 1 if trivial else cube_root(p)
        pw = (1, w, w * w % p)
        A = [0] * (d0 * d0)
        B = [0] * (d1 * d1)
        for k in range(d0):
            for x in img[k]:
                A[k * d0 + cl[x]] += 1
                if k in at and cl[x] in at:
                    B[at[k] * d1 + at[cl[x]]] += pw[sh[x]]
        pn = flint.nmod_mat(d0, d0, A, p).charpoly()
        S = flint.nmod_mat(d1, d1, [b % p for b in B], p).charpoly()
        two = flint.nmod_poly([0, 2], p)
        left = pn(two)
        right = S * flint.nmod_poly([c % p for c in q[::-1]], p) * pow(2, d0, p)
        used += 1
        prod *= p
        if left != right:
            return False, used, bits
        if prod.bit_length() > bits + 1:
            return True, used, bits
    raise AssertionError("not enough primes")


def census(N, wrong=0, qa=None, trivial=False):
    Q = Cube(N, wrong)
    t0, t1 = Q.traces()
    cand = []
    for o in range(Q.num):
        if Q.size[o] == Q.f[o]:
            continue                                                         # d_1 = 0: category (c) by the card's definition
        e = screen(t0, t1, o, int(Q.f[o]))
        if e:
            cand.append((o, [(-1) ** i * c for i, c in enumerate(e)]))
    out = {"a": [], "a'": [], "b": []}
    used = []
    for o, q in cand:
        assert len(q) == Q.f[o] + 1
        if qa and q == [1, 0, -9, 0]:
            q = qa
        yes, n, bits = halves(Q, o, q, trivial)
        if yes:
            out["a'" if q == [1] else "a" if q == [1, 0, -9, 0] else "b"].append(o)
            used.append((n, bits))
    return Q, [o for o, _ in cand], out, used


CARD = {"a": [((3, 3, 3), 0), ((3, 3, 30), 0), ((3, 3, 33), 0), ((3, 3, 12), 54), ((3, 3, 24), 54), ((3, 3, 39), 54)],
        "a'": [((3, 3, 15), 27), ((3, 3, 21), 27), ((3, 3, 42), 27), ((3, 9, 9), 9), ((9, 9, 24), 9), ((9, 9, 30), 9), ((6, 9, 9), 36), ((9, 9, 21), 36), ((9, 9, 33), 36),
               ((9, 9, 12), 63), ((9, 9, 15), 63), ((9, 9, 39), 63)]}


def same(Q, orbs, want):
    """are these orbits those of the card's points, on the card's leaves?"""
    got = sorted(orbs)
    at = lambda p: (p[0] * Q.N + p[1]) * Q.N + p[2]
    return got == sorted(int(Q.lab[at(p)]) for p, _ in want) and all(Q.leaf[at(p)] == k for p, k in want) and len(set(got)) == len(want)


def e2(r9, r27, r49):
    none = {"a": [], "a'": [], "b": []}
    return bool(r9[2] == none and r49[2] == none and not r27[2]["b"] and same(r27[0], r27[2]["a"], [((3, 3, 3), 0), ((3, 3, 12), 0)]) and same(r27[0], r27[2]["a'"], [((3, 3, 15), 0)]))


def e3(r):
    Q, _, out, _ = r
    ok = not out["b"] and same(Q, out["a"], CARD["a"]) and same(Q, out["a'"], CARD["a'"])
    size = lambda k: sorted(int(Q.size[o]) for o in out[k])
    n = sum(map(len, out.values()))
    small = int((Q.size <= 2400).sum()) - n
    return bool(ok and size("a") == [648] * 6 and size("a'") == [216] * 9 + [648] * 3 and Q.num - n == 471 and small == 408), (Q.num - n, small)


def e4(r81, r27):
    Q, _, out, _ = r81
    P, _, o27, _ = r27
    all18 = out["a"] + out["a'"]
    core = all((Q.xyz[Q.lab == o] % 3 == 0).all() for o in all18)
    off = sum(int(Q.leaf[Q.first[o]]) != 0 for o in all18)
    red = set()
    for o in out["a'"]:
        if Q.size[o] == 216:
            x = Q.xyz[Q.lab == o] % 27
            red |= {(o, int(k)) for k in P.lab[(x[:, 0] * 27 + x[:, 1]) * 27 + x[:, 2]]}
    halving = sum(o27.values(), [])
    ok = len({o for o, _ in red}) == 9 and len(red) == 9 and all(P.size[k] == 24 and P.leaf[P.first[k]] == 9 and k not in halving for _, k in red)
    return bool(core and off == 15 and ok), (core, off, len({k for _, k in red}))


def main():
    t = time.time()
    if "--control" in sys.argv:
        r27 = census(27, qa=[1, 0, -4, 0])
        r9, r49, r81 = census(9), census(49), census(81, trivial=True)
        q81 = census(81)
        loose = {"a": [o for o in q81[1] if q81[0].f[o] == 3], "a'": [o for o in q81[1] if q81[0].f[o] == 0], "b": []}
        got = {"x^2 - 4": not e2(r9, r27, r49), "the screen alone": not e3((q81[0], q81[1], loose, []))[0], "a wrong move": Cube(27, 1).num != 118, "w = 1": not e3(r81)[0]}
        print("CONTROL: each planted fault fails its line:", all(got.values()), got)
        return 1 if all(got.values()) else 0
    R = {N: census(N) for N in (9, 27, 49, 81)}
    nums = [R[N][0].num for N in (9, 27, 49, 81)]
    big = int((R[81][0].size > 2400).sum())
    a3, a4 = e3(R[81]), e4(R[81], R[27])
    for N in R:
        Q, cand, out, used = R[N]
        print("  report: N = %d: %d orbits, %d left by the screen, halving:" % (N, Q.num, len(cand)), {k: [Q.rep(o) for o in v] for k, v in out.items()})
        if used:
            print("  report:    primes used and bits needed, at most:", max(used))
    print("  report: N = 81: in (c), and of these with at most 2400 points:", a3[1], "| in the core, off the leaf 0, orbits modulo 27 below the nine:", a4[1])
    print("  time: %d s" % (time.time() - t), file=sys.stderr)
    r = {"E1": nums == [24, 118, 149, 489] and big == 63, "E2": e2(R[9], R[27], R[49]), "E3": a3[0], "E4": a4[0]}
    for k, v in r.items():
        print("DECISIVE: %s holds: %s" % (k, bool(v)))
    print("DECISIVE: VERDICT: the card holds where this seat checks it (E1 to E4): %s" % all(r.values()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
