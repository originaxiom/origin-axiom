#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0123 (fam3-v1-high-02; it refiles Q0096): a second computation in other
code, by other means. It imports nothing of the producer's and reads no file of theirs.

    python3 relays/chat1_2026-11-30_peer_q0123/q0123_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-30_peer_q0123/q0123_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-30_peer_q0123/q0123_check.py --plant P2   # one plant alone (P1-P6); exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. Its note on Q0096 (relays/claims/peer/PEER_Q0096.json) checked, in other code: |G_2| = 24;
K_3, K_4, K_5 elementary abelian of ranks 2, 2, 3; the largest W_6 eigenvalue on the mod-243 new modes is
5.67208641029; the mod-729 sectors 17 498 and 17 495; the 2I commutator counts; 8 pi^2 / sqrt 3 = 45.5857500621. It
listed as not checked the step ranks from k = 6 on, the Clifford words and the halving. It has not computed G_k for
k >= 6, nor W_6 on the mod-81 new modes.

THE DEFINITIONS USED: the card's, as this seat's masked copy shows them. On triples mod 3^k: C(x, y, z) = (y, z, x),
S(x, y, z) = (y, x, xy - z), L(x, y, z) = (x, z, xz - y), R(x, y, z) = (z, y, yz - x), X = C L C^-1 = (y, yz - x, z),
W_6 = L + R + X + L^-1 + R^-1 + X^-1. O_k = the orbit of (3, 3, 3) mod 3^k under C and S (the card's generators are
masked here; G_k = <C, S> = <L, R> is checked in P4). G_k = the group O_k's points are permuted by; K_k = the kernel of
G_k -> G_(k-1) (reduction mod 3^(k-1)). The fibre over q in O_(k-1) is the set of points of O_k reducing to q.

THE METHOD for the step ranks. For a random word g in C, C^-1, S (fixed seed), n = the order of g's image in G_(k-1)
(the lcm of its cycle lengths on O_(k-1)), and g^n is in K_k. If g^n moves every point of a fibre by the same vector
3^(k-1) d, d in (Z/3)^3, then d, read over one point per fibre, is a homomorphism from the samples' group into a
GF(3)-space, and the samples generate an elementary abelian 3-group whose rank is the GF(3)-rank of those vectors. The
elements g^n over all g generate K_k (an element of K_k is its own g^n with n = 1), so the sampled rank is a lower
bound on rank K_k, exact; equality is supported, not proved, by saturation: sampling stops after 12 samples in a row
without an increase (at most 120).

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if P1 to P6
all hold:
  P1. |O_k| = 8 * 9^(k-2) for k = 2, ..., 8.
  P2. For k = 3, ..., 8, every sample g^n acts on each fibre as one translation, and the sampled GF(3)-ranks are
      2, 2, 3, 7, 7, 7 (the card's step ranks for k = 3 to 8), each saturated.
  P3. |G_k| = 24 * 3^(2, 4, 7) for k = 3, 4, 5 and |G_2| = 24, exactly (Schreier-Sims), consistent with P2's ranks.
  P4. As maps on O_k (k = 3, ..., 8): R = S C and L = S C^-1 (C acting first), C = (L^-1 R)^2 and S = R C^-1, so
      <C, S> = <L, R>; L^12 is trivial on O_3 (mod 27) and not on O_4 (it lies in K_4); L^4 R^4 is trivial on O_2
      (mod 9) and not on O_3 (it lies in K_3).
  P5. The mod-81 ceiling freeze, this seat's reading of a masked statement: on O_5 (mod 243) the largest eigenvalue of
      W_6 on the functions orthogonal to those pulled back from O_4 equals, within 1e-9, the largest on O_4's functions
      orthogonal to those pulled back from O_3, and both are below 6.
  P6. Arithmetic only: the largest of the three printed g_{4,+} values over the smallest is 6.81626354298 within 1e-10
      (the single-surface ratio, its indices masked here).
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines: the rank after each sample; the image orders; the two ceilings; the time per level.

PRIOR, by hand, before the run: P1 holds (Q0096's mod-729 count, 52 488 = 8 * 9^4); P2 at k = 3, 4, 5 as found on Q0096,
unknown above; P3 as on Q0096 and Q0111; P4 holds (R = S C and L = S C^-1 by substitution); P5 unknown; P6 holds.

NOT CHECKED HERE: k = 9 (38 million points; the step rank 12, |G_9| = 24 * 3^40, the two non-affine degree-2 fields);
the Hensel-jet charts, the frozen certificates and the SLP; Phi and the Clifford decomposition L_m = H_m (+) <...>
(masked); the halving test on the 2I leaves (its factor masked); jk_v3_comm; the graphene law on the odd-prime cones;
the X_omega integrals and the collar bound; the card's controls.
"""
import math
import random
import sys
import time

import numpy as np

PLANTS = {"P1", "P2", "P3", "P4", "P5", "P6"}
if "--control" in sys.argv:
    PLANT = set(PLANTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
KMAX = 8


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- the maps, vectorised on coordinate arrays
def C_(x, y, z, M):
    return y, z, x


def Ci_(x, y, z, M):
    return z, x, y


def S_(x, y, z, M):
    return y, x, (x * y - z) % M


def L_(x, y, z, M):
    if "P4" in PLANT:
        return z, y, (y * z - x) % M                      # wrong on purpose (P4): L read as R (run 1's plant, L's sign,
        #                                                   left the orbit and raised a traceback)
    return x, z, (x * z - y) % M


def R_(x, y, z, M):
    return z, y, (y * z - x) % M


GENS = {"C": C_, "Ci": Ci_, "S": S_}


class Level:
    def __init__(self, k, start=(3, 3, 3), gens=("C", "Ci", "S")):
        self.k = k
        M = 3 ** k
        self.M = M
        s = np.array([[v % M for v in start]], dtype=np.int64)
        seen = self.enc(s[:, 0], s[:, 1], s[:, 2])
        fx, fy, fz = s[:, 0], s[:, 1], s[:, 2]
        while len(fx):
            nx, ny, nz = [], [], []
            for g in gens:
                a, b, c = GENS[g](fx, fy, fz, M)
                nx.append(a)
                ny.append(b)
                nz.append(c)
            nx, ny, nz = np.concatenate(nx), np.concatenate(ny), np.concatenate(nz)
            codes = np.unique(self.enc(nx, ny, nz))
            new = np.setdiff1d(codes, seen, assume_unique=True)
            seen = np.union1d(seen, new)
            fx, fy, fz = self.dec(new)
        self.codes = seen
        self.x, self.y, self.z = self.dec(seen)
        self.n = len(seen)

    def enc(self, x, y, z):
        M = self.M
        return (x * M + y) * M + z

    def dec(self, c):
        M = self.M
        return c // (M * M), (c // M) % M, c % M

    def index(self, x, y, z):
        c = self.enc(x, y, z)
        i = np.searchsorted(self.codes, c)
        assert np.all(i < self.n) and np.all(self.codes[np.minimum(i, self.n - 1)] == c), "left the orbit"
        return i

    def perm(self, f):
        a, b, c = f(self.x, self.y, self.z, self.M)
        return self.index(a, b, c)


def compose(*perms):
    """the permutation of applying perms[0], then perms[1], ..."""
    out = perms[0]
    for p in perms[1:]:
        out = p[out]
    return out


def ppow(P, e):
    n = len(P)
    out = np.arange(n)
    base = P.copy()
    while e:
        if e & 1:
            out = base[out]
        base = base[base]
        e >>= 1
    return out


def cycle_lcm(Q):
    n = len(Q)
    seen = np.zeros(n, dtype=bool)
    lens = set()
    for i in range(n):
        if not seen[i]:
            L = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = Q[j]
                L += 1
            lens.add(L)
    out = 1
    for L in lens:
        out = out * L // math.gcd(out, L)
    return out


def group_order(lv):
    from sympy.combinatorics import Permutation, PermutationGroup
    g2 = "C" if "P3" in PLANT else "S"                   # wrong on purpose (P3): C and C
    return PermutationGroup([Permutation(list(map(int, lv.perm(C_)))),
                             Permutation(list(map(int, lv.perm(GENS[g2]))))]).order()


def gf3_reduce(basis, v):
    """reduce v (int8, mod 3) by the echelon basis [(pivot, row)]; return the reduced vector."""
    v = v.copy()
    for piv, row in basis:
        c = v[piv]
        if c:
            v = (v - c * row) % 3
    return v


def gf3_add(basis, v):
    v = gf3_reduce(basis, v)
    nz = np.nonzero(v)[0]
    if len(nz) == 0:
        return False
    piv = nz[0]
    inv = 1 if v[piv] == 1 else 2
    v = (v * inv) % 3
    for i, (p, row) in enumerate(basis):
        c = row[piv]
        if c:
            basis[i] = (p, (row - c * v) % 3)
    basis.append((piv, v.astype(np.int8)))
    return True


def kernel_rank(lv, lo, rng, log):
    """sampled GF(3)-rank of K_k on lv (level k) over lo (level k-1)."""
    M, Mlo = lv.M, lo.M
    proj = lo.index(lv.x % Mlo, lv.y % Mlo, lv.z % Mlo)
    rep = np.full(lo.n, -1, dtype=np.int64)
    rep[proj[::-1]] = np.arange(lv.n)[::-1]
    assert np.all(rep >= 0)
    gp = {g: lv.perm(f) for g, f in GENS.items()}
    basis, since, samples, transl_ok, orders = [], 0, 0, True, []
    step = 3 ** (lv.k - 1)
    while since < 12 and samples < 120:
        word = [rng.choice(("C", "Ci", "S")) for _ in range(rng.randint(20, 60))]
        P = compose(*[gp[g] for g in word])
        Q = np.empty(lo.n, dtype=np.int64)
        Q[proj] = proj[P]
        n = cycle_lcm(Q)
        if "P2" in PLANT:
            n = max(1, n // 3) if n % 3 == 0 else n * 2   # wrong on purpose (P2): not the image's order
        orders.append(n)
        K = ppow(P, n)
        if not np.array_equal(proj[K], proj):
            transl_ok = False
            samples += 1
            since += 1
            continue
        d = []
        for a, b in ((lv.x[K], lv.x), (lv.y[K], lv.y), (lv.z[K], lv.z)):
            diff = (a - b) % M
            assert np.all(diff % step == 0)
            d.append((diff // step) % 3)
        d = np.stack(d, axis=1)
        if not np.array_equal(d, d[rep[proj]]):
            transl_ok = False
        vec = d[rep].reshape(-1).astype(np.int8)
        grew = gf3_add(basis, vec)
        samples += 1
        since = 0 if grew else since + 1
    log.append((lv.k, samples, len(basis), sorted(set(orders))[:8]))
    return len(basis), transl_ok


def W6(lv, wrong_x=False):
    import scipy.sparse as sps
    n = lv.n

    def X_(x, y, z, M):
        if wrong_x:
            return (x * y - z) % M, y, x                     # wrong on purpose (P5): X = C^-1 L C
        return y, (y * z - x) % M, z
    rows, cols = [], []
    for f in (L_, R_, X_):
        P = lv.perm(f)
        rows += [P, np.arange(n)]
        cols += [np.arange(n), P]
    W = sps.csr_matrix((np.ones(sum(len(r) for r in rows)), (np.concatenate(rows), np.concatenate(cols))),
                       shape=(n, n))
    return W


def new_top(lv, lo, wrong_x=False):
    import scipy.sparse as sps
    from scipy.sparse.linalg import eigsh
    W = W6(lv, wrong_x)
    proj = lo.index(lv.x % lo.M, lv.y % lo.M, lv.z % lo.M)
    sizes = np.bincount(proj, minlength=lo.n).astype(float)
    Pm = sps.csr_matrix((1.0 / sizes[proj], (np.arange(lv.n), proj)), shape=(lv.n, lo.n))
    Bm = sps.csr_matrix((np.ones(lv.n), (proj, np.arange(lv.n))), shape=(lo.n, lv.n))
    Pull = Pm @ Bm                                            # the average over each fibre
    I = sps.identity(lv.n, format="csr")
    Pc = I - Pull
    A = Pc @ W @ Pc
    vals = eigsh(A.astype(float), k=4, which="LA", return_eigenvectors=False, tol=1e-13)
    return float(max(vals))


def main():
    t0 = time.time()
    res = {}
    levels = {}
    sizes = {}
    for k in range(2, KMAX + 1):
        levels[k] = Level(k)
        sizes[k] = levels[k].n
    if "P1" in PLANT:
        sizes = {k: Level(k, gens=("C", "Ci")).n for k in range(2, KMAX + 1)}   # wrong on purpose (P1): S left out
    res["P1"] = all(sizes[k] == 8 * 9 ** (k - 2) for k in sizes)
    say("P1 |O_k| for k = 2..8: %s: %s" % ([sizes[k] for k in sorted(sizes)], res["P1"]))
    rng = random.Random(20261130)
    log = []
    ranks, transl = {}, True
    for k in range(3, KMAX + 1):
        t = time.time()
        r, ok = kernel_rank(levels[k], levels[k - 1], rng, log)
        ranks[k], transl = r, transl and ok
        print("  k = %d: |O| = %d, sampled rank %d after %d samples (image orders seen %s), translations %s, %.1f s"
              % (k, levels[k].n, r, log[-1][1], log[-1][3], ok, time.time() - t), flush=True)
    want = {3: 2, 4: 2, 5: 3, 6: 7, 7: 7, 8: 7}
    res["P2"] = bool(transl and all(ranks[k] == want[k] for k in want))
    say("P2 kernel samples act as fibre translations %s; sampled GF(3)-ranks for k = 3..8: %s (the card's %s): %s"
        % (transl, [ranks[k] for k in sorted(ranks)], [want[k] for k in sorted(want)], res["P2"]))
    orders = {k: group_order(levels[k]) for k in (2, 3, 4, 5)}
    cum = {2: 0}
    for k in (3, 4, 5):
        cum[k] = cum[k - 1] + ranks[k]
    res["P3"] = orders[2] == 24 and all(orders[k] == 24 * 3 ** e for k, e in ((3, 2), (4, 4), (5, 7)))
    res["P3"] = res["P3"] and all(orders[k] == 24 * 3 ** cum[k] for k in (3, 4, 5))
    say("P3 |G_k| for k = 2..5: %s (24 * 3^%s from P2's ranks): %s" % ([orders[k] for k in (2, 3, 4, 5)],
                                                                     [cum[k] for k in (2, 3, 4, 5)], res["P3"]))
    ok4 = True
    for k in range(3, KMAX + 1):
        lv = levels[k]
        c, ci, s = lv.perm(C_), lv.perm(Ci_), lv.perm(S_)
        l, r = lv.perm(L_), lv.perm(R_)
        linv = np.empty_like(l)
        linv[l] = np.arange(lv.n)
        ok4 = ok4 and np.array_equal(r, compose(c, s)) and np.array_equal(l, compose(ci, s))
        ok4 = ok4 and np.array_equal(c, ppow(compose(r, linv), 2)) and np.array_equal(s, compose(ci, r))
    lv3, lv4, lv2 = levels[3], levels[4], levels[2]

    def word_perm(lv, word):
        p = {"L": lv.perm(L_), "R": lv.perm(R_)}
        return compose(*[p[w] for w in word])
    l12_3 = word_perm(lv3, "L" * 12)
    l12_4 = word_perm(lv4, "L" * 12)
    y_2 = word_perm(lv2, "RRRRLLLL")
    y_3 = word_perm(lv3, "RRRRLLLL")
    idn = np.arange
    memb = (np.array_equal(l12_3, idn(lv3.n)) and not np.array_equal(l12_4, idn(lv4.n))
            and np.array_equal(y_2, idn(lv2.n)) and not np.array_equal(y_3, idn(lv3.n)))
    res["P4"] = bool(ok4 and memb)
    say("P4 R = S C, L = S C^-1, C = (L^-1 R)^2, S = R C^-1 on O_3..O_8 %s; L^12 in K_4 and L^4 R^4 in K_3 %s: %s"
        % (bool(ok4), memb, res["P4"]))
    top5 = new_top(levels[5], levels[4], wrong_x=("P5" in PLANT))
    top4 = new_top(levels[4], levels[3])
    res["P5"] = abs(top5 - top4) < 1e-9 and top5 < 6 and top4 < 6
    say("P5 the new-mode ceilings: mod 243 over mod 81 %.11f, mod 81 over mod 27 %.11f; frozen and below 6: %s"
        % (top5, top4, res["P5"]))
    g4 = [8.08974769971, 50.2550169851, 55.1418523174]
    if "P6" in PLANT:
        g4 = [8.08974796971, 50.2550169851, 55.1418523174]      # wrong on purpose (P6): two digits swapped
    ratio = max(g4) / min(g4)
    res["P6"] = abs(ratio - 6.81626354298) < 1e-10
    say("P6 (arithmetic only) max/min of the printed g_{4,+} = %.11f against 6.81626354298: %s" % (ratio, res["P6"]))
    print("  total %.1f s" % (time.time() - t0), flush=True)
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (P1-P6): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
