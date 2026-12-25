"""K1, first computation: how often must the tick be done to be nothing (register row P-908).

G = < A, B, T | T A T^-1 = B A, T B T^-1 = A >,  G_k = G / << T^k >>,  k = 1 .. 12.   Exact; no data.

What this file does, with nothing but the standard library (fractions, itertools):
  1. Todd-Coxeter coset enumeration written out here: the order of G_k and the number of cosets of < T > for
     k = 1, 2, 3, 4, 5, 7. Each finished table is then read again by a separate routine that knows nothing of the
     enumeration: every letter is a permutation and every relator closes at every coset. That reading shows that
     G_k acts on that many points, so the number is not too large; that it is not too small rests on the
     enumeration (GAP gives the same numbers, explore_gap_out.txt).
  2. A model of each finite G_k of the same order in which the relations hold, which names the group.
  3. For k = 6, 8, 10, 12 a certificate that G_k is infinite: a transitive action on N points (N = 6, 10, 11, 6) given
     by two permutations, in which the stabiliser of a point has a homomorphism onto the integers. The check: the
     relators hold on the points; a whole-number weight on the edges of the coset graph sums to 0 round every relator
     at every point and does not sum to 0 round one closed path at the base point. The weight is found here by exact
     elimination and then tested by itself.
  4. The kernel of G_k -> Z/k rewritten on the transversal 1, T, .., T^(k-1) (Reidemeister-Schreier): it is the
     Fibonacci group F(2, k), relator by relator.
  5. The abelianisation of F(2, k) against det(M^k - 1), M = [[1, 1], [1, 0]].
  6. All homomorphisms between G_3 and G_4, and from G_6 into G_3, G_4 and the symmetric group on five things.
  7. The crystal's motions (B2064) obey the relations of G_6; G_2 and G_4 as groups of turns of the three-sphere.

The lines the result rests on are printed with "DECISIVE:" in front. run(plant=...) puts in one deliberate error for
control.py ("certificate": in the action for k = 8 two images of B are exchanged; "table": in the finished table of
G_7 two images of T are exchanged). Without a plant the script exits 0 only if every check passed.
"""
import itertools
import sys
from fractions import Fraction
from math import gcd

LETTERS = "ABT"                                   # a capital is a generator, the small letter its inverse


def inv(word):
    return word[::-1].swapcase()


def relators(k):
    """the three relators of G_k as words: T A T^-1 (B A)^-1, T B T^-1 A^-1, T^k"""
    return ["TAtab", "TBta", "T" * k]


# ---------------------------------------------------------------------------------------------------------------
# Todd-Coxeter (the HLT strategy: every relator is traced at every coset in turn, gaps are filled with new cosets)
# ---------------------------------------------------------------------------------------------------------------

def column(letter):
    """column of a letter in a coset table: A, a, B, b, T, t -> 0 .. 5"""
    return 2 * LETTERS.index(letter.upper()) + (0 if letter.isupper() else 1)


class Enumeration:
    def __init__(self, rels, subgroup, limit):
        self.rels = [[column(c) for c in r] for r in rels]
        self.sub = [[column(c) for c in w] for w in subgroup]
        self.ncol = 2 * len(LETTERS)
        self.tab = [[-1] * self.ncol]
        self.par = [0]
        self.limit = limit
        self.overflow = False

    def find(self, c):
        while self.par[c] != c:
            self.par[c] = self.par[self.par[c]]
            c = self.par[c]
        return c

    def define(self, c, x):
        d = len(self.tab)
        if d >= self.limit:
            self.overflow = True
            return -1
        self.tab.append([-1] * self.ncol)
        self.par.append(d)
        self.tab[c][x] = d
        self.tab[d][x ^ 1] = c
        return d

    def merge(self, a, b, queue):
        a, b = self.find(a), self.find(b)
        if a != b:
            lo, hi = min(a, b), max(a, b)
            self.par[hi] = lo
            queue.append(hi)

    def coincidence(self, a, b):
        queue = []
        self.merge(a, b, queue)
        i = 0
        while i < len(queue):
            e = queue[i]
            i += 1
            for x in range(self.ncol):
                d = self.tab[e][x]
                if d == -1:
                    continue
                self.tab[e][x] = -1
                if self.tab[d][x ^ 1] == e:
                    self.tab[d][x ^ 1] = -1
                m, v = self.find(e), self.find(d)
                if self.tab[m][x] != -1:
                    self.merge(v, self.tab[m][x], queue)
                elif self.tab[v][x ^ 1] != -1:
                    self.merge(m, self.tab[v][x ^ 1], queue)
                else:
                    self.tab[m][x] = v
                    self.tab[v][x ^ 1] = m

    def trace(self, c, word):
        """trace a word round coset c from both ends; fill gaps with new cosets; close the last gap"""
        f, i, b, j = c, 0, c, len(word) - 1
        while True:
            while i <= j and self.tab[f][word[i]] != -1:
                f = self.tab[f][word[i]]
                i += 1
            if i > j:
                if f != b:
                    self.coincidence(f, b)
                return
            while j >= i and self.tab[b][word[j] ^ 1] != -1:
                b = self.tab[b][word[j] ^ 1]
                j -= 1
            if j < i:
                self.coincidence(f, b)
                return
            if j == i:
                self.tab[f][word[i]] = b
                self.tab[b][word[i] ^ 1] = f
                return
            if self.define(f, word[i]) == -1:
                return

    def run(self):
        for w in self.sub:
            self.trace(0, w)
        c = 0
        while c < len(self.tab) and not self.overflow:
            if self.par[c] == c:
                for w in self.rels:
                    self.trace(c, w)
                    if self.par[c] != c or self.overflow:
                        break
                if self.par[c] == c and not self.overflow:
                    for x in range(self.ncol):
                        if self.tab[c][x] == -1:
                            if self.define(c, x) == -1:
                                break
            c += 1
        if self.overflow:
            return None
        live = [c for c in range(len(self.tab)) if self.par[c] == c]
        # number the cosets again in the order a breadth-first walk from coset 0 meets them
        order, seen = [0], {0: 0}
        for c in order:
            for x in range(self.ncol):
                d = self.find(self.tab[c][x])
                if d not in seen:
                    seen[d] = len(order)
                    order.append(d)
        if len(order) != len(live):
            return None
        return [[seen[self.find(self.tab[c][x])] for x in range(self.ncol)] for c in order]


def enumerate_cosets(rels, subgroup=(), limit=20000):
    """the finished coset table (rows: cosets, columns: A a B b T t), or None if it did not close below the limit"""
    return Enumeration(rels, list(subgroup), limit).run()


def table_is_sound(table, rels, subgroup=()):
    """read a finished table without the enumeration: letters are permutations inverse to each other, the points hang
    together, every relator closes at every point, the subgroup's words fix point 0"""
    n = len(table)
    if n == 0 or any(len(row) != 2 * len(LETTERS) for row in table):
        return False
    for x in range(0, 2 * len(LETTERS), 2):
        if sorted(row[x] for row in table) != list(range(n)):
            return False
        if any(table[table[c][x]][x + 1] != c for c in range(n)):
            return False
    reach, todo = {0}, [0]
    while todo:
        c = todo.pop()
        for d in table[c]:
            if d not in reach:
                reach.add(d)
                todo.append(d)
    if len(reach) != n:
        return False

    def end(c, word):
        for ch in word:
            c = table[c][column(ch)]
        return c
    if any(end(c, r) != c for r in rels for c in range(n)):
        return False
    return all(end(0, w) == 0 for w in subgroup)


# ---------------------------------------------------------------------------------------------------------------
# permutations and small finite groups (a permutation is a tuple p with p[i] the image of i; words act on the right)
# ---------------------------------------------------------------------------------------------------------------

def mul(p, q):
    """first p, then q"""
    return tuple(q[i] for i in p)


def pinv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def perm_of(word, gen):
    n = len(next(iter(gen.values())))
    p = tuple(range(n))
    for ch in word:
        p = mul(p, gen[ch] if ch.isupper() else pinv(gen[ch.upper()]))
    return p


def closure(gens):
    """all elements of the group the permutations generate"""
    n = len(gens[0])
    e = tuple(range(n))
    seen, todo = {e}, [e]
    while todo:
        p = todo.pop()
        for g in gens:
            q = mul(p, g)
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


def order_of(p):
    e, q, n = tuple(range(len(p))), p, 1
    while q != e:
        q, n = mul(q, p), n + 1
    return n


def conjugates(p, gens):
    seen, todo = {p}, [p]
    while todo:
        q = todo.pop()
        for g in gens:
            r = mul(mul(pinv(g), q), g)
            if r not in seen:
                seen.add(r)
                todo.append(r)
    return seen


def regular(table):
    """the three letters as permutations of the cosets"""
    return {L: tuple(row[column(L)] for row in table) for L in LETTERS}


def homomorphisms(rels, elements, identity, times, inverse):
    """all (a, b, t) in a finite group with the relators satisfied; t and b are free, a = t b t^-1 by the second"""
    out = []
    for b in elements:
        for t in elements:
            a = times(times(t, b), inverse(t))
            img = {"A": a, "B": b, "T": t}
            ok = True
            for r in rels:
                g = identity
                for ch in r:
                    g = times(g, img[ch] if ch.isupper() else inverse(img[ch.upper()]))
                if g != identity:
                    ok = False
                    break
            if ok:
                out.append((a, b, t))
    return out


# ---------------------------------------------------------------------------------------------------------------
# exact linear algebra on small whole-number matrices
# ---------------------------------------------------------------------------------------------------------------

def nullspace(rows, ncols):
    """a basis of { v : M v = 0 } with whole-number entries, and the rank of M"""
    m = [[Fraction(x) for x in r] for r in rows]
    pivots, r = [], 0
    for c in range(ncols):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        d = m[r][c]
        m[r] = [x / d for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        pivots.append(c)
        r += 1
    basis = []
    for c in range(ncols):
        if c in pivots:
            continue
        v = [Fraction(0)] * ncols
        v[c] = Fraction(1)
        for i, pc in enumerate(pivots):
            v[pc] = -m[i][c]
        den = 1
        for x in v:
            den = den * x.denominator // gcd(den, x.denominator)
        w = [int(x * den) for x in v]
        g = 0
        for x in w:
            g = gcd(g, abs(x))
        basis.append([x // g for x in w])
    return basis, r


def smith(rows):
    """the nonzero invariant factors of a whole-number matrix, each dividing the next"""
    m = [list(r) for r in rows]
    out = []
    while m and m[0]:
        best = None
        for i, row in enumerate(m):
            for j, x in enumerate(row):
                if x and (best is None or abs(x) < abs(m[best[0]][best[1]])):
                    best = (i, j)
        if best is None:
            break
        i, j = best
        m[0], m[i] = m[i], m[0]
        for row in m:
            row[0], row[j] = row[j], row[0]
        while True:
            p = m[0][0]
            dirty = False
            for i in range(1, len(m)):
                q = m[i][0] // p
                if q:
                    m[i] = [x - q * y for x, y in zip(m[i], m[0])]
                if m[i][0]:
                    m[0], m[i] = m[i], m[0]
                    dirty = True
                    break
            if dirty:
                continue
            for j in range(1, len(m[0])):
                q = m[0][j] // p
                if q:
                    for row in m:
                        row[j] -= q * row[0]
                if m[0][j]:
                    for row in m:
                        row[0], row[j] = row[j], row[0]
                    dirty = True
                    break
            if dirty:
                continue
            bad = next(((i, j) for i in range(1, len(m)) for j in range(1, len(m[0])) if m[i][j] % p), None)
            if bad is None:
                break
            m[0] = [x + y for x, y in zip(m[0], m[bad[0]])]
        out.append(abs(m[0][0]))
        m = [row[1:] for row in m[1:]]
    return out


# ---------------------------------------------------------------------------------------------------------------
# certificates that G_k is infinite (part 3 of the run)
# ---------------------------------------------------------------------------------------------------------------
# For each k: the images of the points 0 .. N-1 under B and under T. A is T B T^-1. Found with GAP's low-index
# search (explore_gap.g, and printed in explore_gap_out.txt); nothing of GAP is used to check them.
CERTIFICATES = {
    6: ([1, 0, 2, 5, 4, 3], [2, 4, 5, 0, 3, 1]),
    8: ([3, 5, 6, 2, 0, 8, 4, 1, 9, 7], [5, 8, 1, 9, 7, 2, 0, 6, 4, 3]),
    10: ([3, 6, 9, 10, 0, 8, 4, 1, 7, 5, 2], [0, 3, 4, 7, 9, 10, 1, 5, 6, 8, 2]),
    12: ([1, 0, 2, 5, 4, 3], [2, 4, 5, 0, 3, 1]),           # the action of G_6: T^6 = 1 gives T^12 = 1
}


def certificate_check(k, perm_b, perm_t, rels):
    """returns None if the action is not one of G_k, else a dict with the index, the first Betti number of the point
    stabiliser, the torsion of its abelianisation, a closed path at point 0 and its weight"""
    n = len(perm_b)
    if sorted(perm_b) != list(range(n)) or sorted(perm_t) != list(range(n)) or len(perm_t) != n:
        return None
    pb, pt = tuple(perm_b), tuple(perm_t)
    gen = {"B": pb, "T": pt}
    gen["A"] = mul(mul(pt, pb), pinv(pt))            # the word T B T^-1 acting on the right: first T, then B, then T^-1
    step = lambda c, ch: gen[ch][c] if ch.isupper() else pinv(gen[ch.upper()])[c]
    for r in rels:                                    # the relators close at every point
        for c in range(n):
            d = c
            for ch in r:
                d = step(d, ch)
            if d != c:
                return None
    tree, order = {0: ""}, [0]                        # a spanning tree of the coset graph, as words from point 0
    for c in order:
        for L in LETTERS:
            d = gen[L][c]
            if d not in tree:
                tree[d] = tree[c] + L
                order.append(d)
    if len(order) != n:
        return None
    edge = lambda c, L: 3 * c + LETTERS.index(L)      # the edge from c by the letter L

    def chain(c, word):
        """the edges a word passes from point c, with signs, and the point where it ends"""
        v = [0] * (3 * n)
        for ch in word:
            if ch.isupper():
                v[edge(c, ch)] += 1
                c = gen[ch][c]
            else:
                c = pinv(gen[ch.upper()])[c]
                v[edge(c, ch.upper())] -= 1
        return v, c
    rows = [chain(c, r)[0] for r in rels for c in range(n)]
    basis, rank = nullspace(rows, 3 * n)
    betti = len(basis) - (n - 1)                      # weights that close on relators, less those that come from points
    torsion = [d for d in smith(rows) if d > 1]
    found = None
    for w in basis:                                   # a weight and a closed path on which it is not 0
        if any(sum(x * y for x, y in zip(row, w)) != 0 for row in rows):
            return None
        for c in range(n):
            for L in LETTERS:
                loop = tree[c] + L + inv(tree[gen[L][c]])
                v, endp = chain(0, loop)
                if endp != 0:
                    return None
                value = sum(x * y for x, y in zip(v, w))
                if value != 0 and (found is None or len(loop) < len(found[0])):
                    found = (loop, abs(value), w)
    return {"index": n, "betti": betti, "torsion": torsion, "loop": found, "rank": rank, "A": gen["A"]}


# ---------------------------------------------------------------------------------------------------------------
# models of the finite groups (part 2 of the run)
# ---------------------------------------------------------------------------------------------------------------

def affine_models(k, p):
    """B: x -> x + 1 and T: x -> s x on Z/p, words acting on the right. Yields (s, r, order of the group) for every s
    at which the relators of G_k hold; r is the number with A = B^r"""
    e = tuple(range(p))
    for s in range(1, p):
        pb = tuple((x + 1) % p for x in range(p))
        pt = tuple(s * x % p for x in range(p))
        gen = {"B": pb, "T": pt}
        gen["A"] = mul(mul(pt, pb), pinv(pt))
        if all(perm_of(r, gen) == e for r in relators(k)):
            yield s, gen["A"][0], len(closure([pb, pt])), gen


def sl23():
    """the 24 matrices of determinant 1 over Z/3 as tuples (a, b, c, d)"""
    return [m for m in itertools.product(range(3), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % 3 == 1]


def mat_mul3(m, n):
    return ((m[0] * n[0] + m[1] * n[2]) % 3, (m[0] * n[1] + m[1] * n[3]) % 3,
            (m[2] * n[0] + m[3] * n[2]) % 3, (m[2] * n[1] + m[3] * n[3]) % 3)


def mat_inv3(m):
    return (m[3] % 3, -m[1] % 3, -m[2] % 3, m[0] % 3)


def generated(seed, times, identity):
    seen, todo = {identity}, [identity]
    while todo:
        g = todo.pop()
        for s in seed:
            h = times(g, s)
            if h not in seen:
                seen.add(h)
                todo.append(h)
    return seen


def qmul(p, q):
    """quaternions (w, x, y, z) = w + x i + y j + z k"""
    return (p[0] * q[0] - p[1] * q[1] - p[2] * q[2] - p[3] * q[3], p[0] * q[1] + p[1] * q[0] + p[2] * q[3] - p[3] * q[2],
            p[0] * q[2] - p[1] * q[3] + p[2] * q[0] + p[3] * q[1], p[0] * q[3] + p[1] * q[2] - p[2] * q[1] + p[3] * q[0])


def qinv(p):                                         # for a quaternion of length 1
    return (p[0], -p[1], -p[2], -p[3])


H = Fraction(1, 2)
Q1, QI, QJ, QK = (Fraction(1), 0, 0, 0), (Fraction(0), 1, 0, 0), (Fraction(0), 0, 1, 0), (Fraction(0), 0, 0, 1)
QU = (H, H, H, H)                                    # U = (1 + i + j + k) / 2: U i U^-1 = j, U j U^-1 = k


def word_value(word, img, times, inverse, identity):
    g = identity
    for ch in word:
        g = times(g, img[ch] if ch.isupper() else inverse(img[ch.upper()]))
    return g


# ---------------------------------------------------------------------------------------------------------------
# the kernel of G_k -> Z/k is the Fibonacci group (parts 4 and 5 of the run)
# ---------------------------------------------------------------------------------------------------------------

def fibonacci_kernel(k):
    """Reidemeister-Schreier on the transversal 1, T, .., T^(k-1) of the kernel of A, B -> 0, T -> 1. The generators
    are u_i = T^i A T^-i, v_i = T^i B T^-i and t = T^k. True if the relators, read at every coset, say: t = 1,
    u_i = v_(i+1), and v_(i+2) = v_i v_(i+1), indices modulo k, and nothing else."""
    def rewrite(i, word):
        out = []
        for ch in word:
            if ch == "T":
                if i == k - 1:
                    out.append(("t", 0, 1))
                i = (i + 1) % k
            elif ch == "t":
                i = (i - 1) % k
                if i == k - 1:
                    out.append(("t", 0, -1))
            else:
                out.append(("u" if ch in "Aa" else "v", i, 1 if ch.isupper() else -1))
        return out, i
    r1, r2, r3 = relators(k)
    for i in range(k):
        w, end = rewrite(i, r3)                       # T^k at coset i: the one letter t
        if end != i or w != [("t", 0, 1)]:
            return False
        w, end = rewrite(i, r2)                       # T B T^-1 A^-1 at coset i, with t = 1: v_(i+1) u_i^-1
        w = [x for x in w if x[0] != "t"]
        if end != i or w != [("v", (i + 1) % k, 1), ("u", i, -1)]:
            return False
        w, end = rewrite(i, r1)                       # T A T^-1 A^-1 B^-1 at coset i: u_(i+1) u_i^-1 v_i^-1
        w = [x for x in w if x[0] != "t"]
        if end != i or w != [("u", (i + 1) % k, 1), ("u", i, -1), ("v", i, -1)]:
            return False
        # with u_i = v_(i+1): v_(i+2) v_(i+1)^-1 v_i^-1 = 1, that is v_(i+2) = v_i v_(i+1)
    return True


def fib_matrix(k):
    """M^k - 1 for M = [[1, 1], [1, 0]]"""
    a, b, c, d = 1, 0, 0, 1
    for _ in range(k):
        a, b, c, d = a + b, a, c + d, c
    return [[a - 1, b], [c, d - 1]]


# ---------------------------------------------------------------------------------------------------------------
# motions of flat space (the three of B2064's crystal_group.py, taken as data) and turns of the sphere (part 7)
# ---------------------------------------------------------------------------------------------------------------

def aff_mul(p, q):
    """first q, then p: a motion is (matrix, shift), x -> matrix x + shift"""
    m = tuple(tuple(sum(p[0][i][l] * q[0][l][j] for l in range(3)) for j in range(3)) for i in range(3))
    v = tuple(sum(p[0][i][l] * q[1][l] for l in range(3)) + p[1][i] for i in range(3))
    return (m, v)


def aff_inv(p):
    m = tuple(tuple(p[0][j][i] for j in range(3)) for i in range(3))          # the matrices are orthogonal
    v = tuple(-sum(m[i][l] * p[1][l] for l in range(3)) for i in range(3))
    return (m, v)


AFF_ID = (((1, 0, 0), (0, 1, 0), (0, 0, 1)), (0, 0, 0))
MOTIONS = {"A": (((-1, 0, 0), (0, -1, 0), (0, 0, 1)), (0, -H, -H)),            # (x, y, z) -> (-x, -y - 1/2, z - 1/2)
           "B": (((-1, 0, 0), (0, 1, 0), (0, 0, -1)), (-H, H, 0)),             # (x, y, z) -> (-x - 1/2, y + 1/2, -z)
           "T": (((0, 0, 1), (1, 0, 0), (0, -1, 0)), (0, 0, 0))}               # (x, y, z) -> (z, x, -y)


def cycles(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i not in seen:
            n, j = 0, i
            while j not in seen:
                seen.add(j)
                j = p[j]
                n += 1
            out.append(n)
    return sorted(out)


def sign(p):
    return -1 if sum(n - 1 for n in cycles(p)) % 2 else 1


# ---------------------------------------------------------------------------------------------------------------
# the run
# ---------------------------------------------------------------------------------------------------------------
FINITE = (1, 2, 3, 4, 5, 7)
ORDERS = {1: 1, 2: 2, 3: 24, 4: 20, 5: 55, 7: 203}             # the result; also what PLAN.md expected before the run
COSETS = {1: 1, 2: 1, 3: 8, 4: 5, 5: 11, 7: 29}


def run(plant=None, out=print):
    """prints the result; returns the dictionary of what came out and whether every check passed"""
    good = True
    got = {}

    def check(flag, text):
        nonlocal good
        if not flag:
            good = False
            out("   FAILED: " + text)
        return flag

    out("K1 first computation. G = < A, B, T | T A T^-1 = B A, T B T^-1 = A >, G_k = G / << T^k >>.")
    if plant:
        out("PLANTED ERROR: %s" % plant)
    out("")
    out("1. The finite ones, by coset enumeration (the table over 1 and the table over < T >, each read again)")
    fin = {}
    for k in FINITE:
        rels = relators(k)
        full = enumerate_cosets(rels, (), 3000000)
        over = enumerate_cosets(rels, ("T",), 3000000)
        if full is None or over is None:
            check(False, "k = %d: the enumeration did not close below 3000000 cosets" % k)
            continue
        if plant == "table" and k == 7:              # the planted error of control.py's second mode:
            col = column("T")                        # in the finished table over 1, two images of T are exchanged
            full[0][col], full[1][col] = full[1][col], full[0][col]
        sound = table_is_sound(full, rels) and table_is_sound(over, rels, ("T",))
        if not check(sound, "k = %d: a finished table is not a sound table; nothing is taken from it" % k):
            continue
        gen = regular(full)
        gens = [gen[L] for L in LETTERS]
        tord = order_of(gen["T"])
        conj = len(conjugates(gen["T"], gens))
        loop = perm_of("ABab", gen)
        central = all(mul(loop, g) == mul(g, loop) for g in gens)
        fin[k] = {"order": len(full), "cosets": len(over), "tord": tord, "conj": conj, "gen": gen, "over": over,
                  "loop": order_of(loop)}
        out("   k = %d: order %d; T has order %d; cosets of < T >: %d; conjugates of T: %d; centraliser of T of order %d;"
            " l = A B A^-1 B^-1 has order %d%s" % (k, len(full), tord, len(over), conj, len(full) // conj, order_of(loop),
                                                  " and commutes with everything" if central and order_of(loop) > 1 else ""))
        check(len(full) == len(over) * tord and tord == k, "k = %d: order, cosets and the order of T do not fit" % k)
    orders = [fin[k]["order"] if k in fin else None for k in FINITE]
    cosets = [fin[k]["cosets"] if k in fin else None for k in FINITE]
    conjs = [fin[k]["conj"] if k in fin else None for k in FINITE]
    got["orders"], got["cosets"], got["conjugates"] = orders, cosets, conjs
    if check(orders == [ORDERS[k] for k in FINITE], "the orders are not 1, 2, 24, 20, 55, 203"):
        out("DECISIVE: the orders of G_k at k = 1, 2, 3, 4, 5, 7 are %s" % ", ".join(map(str, orders)))
    if check(cosets == [COSETS[k] for k in FINITE], "the cosets of < T > are not 1, 1, 8, 5, 11, 29"):
        out("DECISIVE: the cosets of < T > number %s and the conjugates of T number %s"
            % (", ".join(map(str, cosets)), ", ".join(map(str, conjs))))
    if 7 in fin and check(fin[7]["order"] == 203, "k = 7"):
        out("DECISIVE: at k = 7 the group is finite, of order 203 = 29 * 7, with 29 cosets of < T >")

    out("")
    out("2. Which groups they are (a model of the same order in which the relators hold)")
    rels3 = relators(3)
    homs = homomorphisms(rels3, sl23(), (1, 0, 0, 1), mat_mul3, mat_inv3)
    onto = [h for h in homs if len(generated(h, mat_mul3, (1, 0, 0, 1))) == 24]
    out("   k = 3: %d homomorphisms G_3 -> SL(2, 3), %d of them onto; both groups have 24 elements" % (len(homs), len(onto)))
    got["g3_is_sl23"] = check(len(onto) > 0 and 3 in fin and fin[3]["order"] == 24, "G_3 is not SL(2, 3)")
    # the unit quaternions: a = B -> i, b = A -> j (the common point), T -> -U with U i U^-1 = j, U j U^-1 = i j
    minus_u = tuple(-x for x in QU)
    img = {"A": QJ, "B": QI, "T": minus_u}
    lifts = (qmul(qmul(QU, QI), qinv(QU)) == QJ and qmul(qmul(QU, QJ), qinv(QU)) == qmul(QI, QJ))
    holds = all(word_value(r, img, qmul, qinv, Q1) == Q1 for r in rels3)
    units = generated([QI, QJ, minus_u], qmul, Q1)
    out("   k = 3: a = B -> i, b = A -> j, T -> -(1 + i + j + k)/2: lifts the tick: %s; relators hold: %s; the group has %d"
        " elements; twice the real part of U is %s" % (lifts, holds, len(units), 2 * QU[0]))
    got["doublet"] = check(lifts and holds and len(units) == 24, "the common point does not carry G_3")
    orders_u = {}
    for name, u in (("U", QU), ("-U", minus_u)):
        g, n = u, 1
        while g != Q1:
            g, n = qmul(g, u), n + 1
        orders_u[name] = n
    out("   the common point with T -> U or -U: U has order %d, -U has order %d; so it goes over to G_k exactly when 3"
        " divides k (as a doublet of determinant 1)" % (orders_u["U"], orders_u["-U"]))
    got["u_orders"] = (orders_u["U"], orders_u["-U"])
    check(got["u_orders"] == (6, 3), "the orders of U and -U")
    struct = {}
    for k, p in ((4, 5), (5, 11), (7, 29)):
        models = list(affine_models(k, p))
        if check(len(models) == 1 and k in fin and models[0][2] == fin[k]["order"] == p * k, "k = %d: no affine model" % k):
            s, r, n, gen = models[0]
            struct[k] = (p, r)
            out("   k = %d: B: x -> x + 1, T: x -> %d x on Z/%d (acting on the right) obey the relators and give %d"
                " elements: G_%d = Z/%d : Z/%d with T B T^-1 = B^%d; r = %d has r^2 = r + 1 and order %d modulo %d"
                % (k, s, p, n, k, p, k, r, r, next(e for e in range(1, p) if pow(r, e, p) == 1), p))
            check((r * r - r - 1) % p == 0 and pow(r, k, p) == 1, "k = %d: r" % k)
            if k == 4:
                got["minus"] = (s * s) % p == p - 1
                out("          and T T is x -> %d x = -x on Z/5: %s" % (s * s % p, got["minus"]))
                check(got["minus"], "T T is not x -> -x at k = 4")
    got["structure"] = struct
    if check(got["g3_is_sl23"] and struct == {4: (5, 3), 5: (11, 4), 7: (29, 24)}, "the structures"):
        out("DECISIVE: G_1 = 1, G_2 = Z/2, G_3 = SL(2,3), G_4 = Z/5 : Z/4, G_5 = Z/11 : Z/5, G_7 = Z/29 : Z/7"
            " (T B T^-1 = B^3, B^4, B^24)")

    out("")
    out("3. The infinite ones: an action on N points whose point stabiliser maps onto the integers")
    inf = {}
    for k in sorted(CERTIFICATES):
        pb, pt = CERTIFICATES[k]
        if plant == "certificate" and k == 8:        # the planted error of control.py: two images of B exchanged
            pb = list(pb)
            pb[0], pb[1] = pb[1], pb[0]
        c = certificate_check(k, pb, pt, relators(k))
        if c is None or c["betti"] < 1 or c["loop"] is None:
            check(False, "k = %d: the certificate is refused (the relators do not hold on the points, or no weight)" % k)
            continue
        inf[k] = c
        loop, value, _ = c["loop"]
        out("   k = %d: N = %d; B = %s; T = %s" % (k, c["index"], list(pb), list(pt)))
        out("          relators hold at every point; the stabiliser of point 0 has abelianisation Z^%d + %s; the closed"
            " path %s at point 0 has weight %d" % (c["betti"], c["torsion"] or "0", loop, value))
        out("DECISIVE: G_%d is infinite: a subgroup of index %d maps onto the integers" % (k, c["index"]))
    got["infinite"] = sorted(inf)
    got["certificates"] = {k: (inf[k]["index"], inf[k]["betti"], inf[k]["torsion"]) for k in inf}
    check(sorted(inf) == [6, 8, 10, 12], "a certificate at 6, 8, 10 or 12 is missing")
    out("   G_k maps onto G_d when d divides k (T^d = 1 gives T^k = 1). So G_k is infinite whenever 6, 8 or 10 divides k.")
    out("   k = 9 and k = 11: no certificate is given here (none was found; see search_odd_out.txt). Nothing is claimed.")

    out("")
    out("4. The kernel of G_k -> Z/k (A, B -> 0, T -> 1), rewritten on the transversal 1, T, .., T^(k-1)")
    fib = [k for k in range(1, 13) if fibonacci_kernel(k)]
    got["fibonacci"] = fib
    if check(fib == list(range(1, 13)), "the kernel is not the Fibonacci group at some k"):
        out("DECISIVE: for k = 1 .. 12 the kernel is < v_0 .. v_(k-1) | v_i v_(i+1) = v_(i+2) > = F(2, k), v_i = T^i B T^-i;"
            " so G_k = F(2, k) : Z/k")

    # a number of the record (B1414, B1415: the homomorphisms of F(2, 6) to the quaternion group of 8 elements)
    q8 = sorted(generated([QI, QJ], qmul, Q1))
    pairs = onto8 = 0
    for x1 in q8:
        for x2 in q8:
            seq = [x1, x2]
            for _ in range(6):
                seq.append(qmul(seq[-2], seq[-1]))
            if seq[6] == x1 and seq[7] == x2:
                pairs += 1
                onto8 += len(generated([x1, x2], qmul, Q1)) == 8
    got["q8"] = (pairs, onto8)
    out("   beside the record (B1414): F(2, 6) has %d homomorphisms to the quaternion group of 8 elements, %d of them onto"
        % (pairs, onto8))
    check(got["q8"] == (64, 24), "the record's 64 and 24")

    out("")
    out("5. The abelianisation of F(2, k) against det(M^k - 1), M = [[1, 1], [1, 0]]")
    ab = {}
    for k in range(1, 13):
        m = fib_matrix(k)
        det = abs(m[0][0] * m[1][1] - m[0][1] * m[1][0])
        factors = [d for d in smith(m) if d > 1]
        ab[k] = (det, factors)
        size = ("has %d elements" % (fin[k]["order"] // k)) if k in fin else ("is infinite" if k in inf else "is left open")
        if k in fin:
            verdict = "the same" if fin[k]["order"] // k == det else "larger"
        else:
            verdict = "larger" if k in inf else "not decided here"
        prod = 1
        for d in factors:
            prod *= d
        check(prod == det, "k = %d: invariant factors" % k)
        out("   k = %2d: |det| = %3d, F(2, k) made abelian = %s; F(2, k) %s: %s"
            % (k, det, " x ".join("Z/%d" % d for d in factors) or "1", size, verdict))
    got["abelian"] = ab
    larger = [k for k in range(1, 13) if (k in fin and fin[k]["order"] // k != ab[k][0]) or k in inf]
    got["larger"] = larger
    if check(larger == [3, 6, 8, 10, 12], "where the group is larger"):
        out("DECISIVE: |det(M^k - 1)| = %s for k = 1 .. 12; F(2, k) is larger than that at k = 3 (8 against 4) and at"
            " k = 6, 8, 10, 12 (infinite)" % ", ".join(str(ab[k][0]) for k in range(1, 13)))

    out("")
    out("6. Homomorphisms between the answers at 3, 4 and 6")
    if all(k in fin for k in (3, 4)):
        e3, e4 = closure([fin[3]["gen"][L] for L in LETTERS]), closure([fin[4]["gen"][L] for L in LETTERS])
        id3, id4 = tuple(range(24)), tuple(range(20))
        table = {}
        for name, rels, elements, ident, target in (("G_3 -> G_4", relators(3), e4, id4, 4), ("G_4 -> G_3", relators(4), e3, id3, 3),
                                                    ("G_6 -> G_3", relators(6), e3, id3, 3), ("G_6 -> G_4", relators(6), e4, id4, 4)):
            hs = homomorphisms(rels, elements, ident, mul, pinv)
            size_of = [len(closure(list(h))) for h in hs]
            sizes = sorted(set(size_of))
            tords = sorted({order_of(h[2]) for h in hs})
            same = sum(1 for h in hs if h[2] == fin[target]["gen"]["T"])
            onto = sum(1 for n in size_of if n == len(elements))
            same_onto = sum(1 for h, n in zip(hs, size_of) if h[2] == fin[target]["gen"]["T"] and n == len(elements))
            table[name] = (len(hs), sizes, tords, same)
            got.setdefault("onto", {})[name] = (onto, same_onto)
            out("   %s: %d homomorphism%s, %d onto; images of order %s; T goes to elements of order %s; %d send T to T,"
                " %d of these onto" % (name, len(hs), "" if len(hs) == 1 else "s", onto, sizes, tords, same, same_onto))
        got["homs"] = table
        check(table["G_3 -> G_4"] == (1, [1], [1], 0), "G_3 -> G_4")
        check(table["G_4 -> G_3"][1] == [1, 2, 4] and table["G_4 -> G_3"][3] == 0, "G_4 -> G_3")
        check(table["G_6 -> G_3"][1][-1] == 24 and table["G_6 -> G_3"][3] > 0, "G_6 -> G_3")
        check(table["G_6 -> G_4"][1] == [1, 2] and table["G_6 -> G_4"][3] == 0, "G_6 -> G_4")
        # five things: every action of G_6 on five points
        s5 = list(itertools.permutations(range(5)))
        hs = homomorphisms(relators(6), s5, tuple(range(5)), mul, pinv)
        trans = 0
        for h in hs:
            orbit, todo = {0}, [0]
            while todo:
                c = todo.pop()
                for g in h:
                    if g[c] not in orbit:
                        orbit.add(g[c])
                        todo.append(g[c])
            trans += len(orbit) == 5
        got["five"] = (len(hs), trans)
        out("   G_6 -> the symmetric group on five things: %d homomorphisms, %d of them with one orbit" % (len(hs), trans))
        check(trans == 0, "G_6 acts on five things with one orbit")
        # G_3 x G_4 inside the permutations of 24 + 20 points, generated by (A, A), (B, B), (T, T)
        both = [fin[3]["gen"][L] + tuple(24 + x for x in fin[4]["gen"][L]) for L in LETTERS]
        prod = closure(both)
        got["product"] = (len(prod), order_of(both[2]))
        out("   the image of G in G_3 x G_4 has %d elements of %d; T has order %d there" % (len(prod), 24 * 20, order_of(both[2])))
        # quotients of G_3 and of G_4
        def quotient_orders(gens):
            g = closure(gens)
            normal = {frozenset(closure(list(conjugates(x, gens)))) for x in g}
            grew = True
            while grew:
                grew = False
                for n1 in list(normal):
                    for n2 in list(normal):
                        j = frozenset(closure(list(n1 | n2)))
                        if j not in normal:
                            normal.add(j)
                            grew = True
            return sorted({len(g) // len(n) for n in normal})
        q3 = quotient_orders([fin[3]["gen"][L] for L in LETTERS])
        q4 = quotient_orders([fin[4]["gen"][L] for L in LETTERS])
        got["quotients"] = (q3, q4)
        out("   orders of the quotients of G_3: %s; of G_4: %s; in common: %s" % (q3, q4, sorted(set(q3) & set(q4))))
        if check(got["product"] == (480, 12) and sorted(set(q3) & set(q4)) == [1] and table["G_6 -> G_4"][1] == [1, 2]
                 and table["G_3 -> G_4"][0] == 1 and trans == 0, "the fit"):
            out("DECISIVE: G_3 and G_4 have no common quotient but 1 and no homomorphism G_3 -> G_4 but the trivial one;"
                " G_6 -> G_4 has images of order 1 and 2 only; G_6 has no action on five things with one orbit;"
                " G maps onto G_3 x G_4 (480 elements), where T has order 12")
    out("   T has order exactly k in G_k (it maps to 1 in Z/k). So a homomorphism G_j -> G_k that sends T to T exists"
        " exactly when k divides j: among 3, 4, 6 only G_6 -> G_3.")

    out("")
    out("7. Spaces")
    ok6 = all(word_value(r, MOTIONS, aff_mul, aff_inv, AFF_ID) == AFF_ID for r in relators(6))
    t, n = MOTIONS["T"], 1
    while t != AFF_ID:
        t, n = aff_mul(t, MOTIONS["T"]), n + 1
    t3 = aff_mul(MOTIONS["T"], aff_mul(MOTIONS["T"], MOTIONS["T"]))
    aa = aff_mul(MOTIONS["A"], MOTIONS["A"])
    out("   k = 6: the three motions of B2064 obey the relators: %s; T has order %d; T^3 is x -> -x: %s; A A is the shift"
        " by %s, of infinite order" % (ok6, n, t3 == (((-1, 0, 0), (0, -1, 0), (0, 0, -1)), (0, 0, 0)), [int(x) for x in aa[1]]))
    got["motions"] = check(ok6 and n == 6 and aa[0] == AFF_ID[0] and aa[1] == (0, 0, -1), "the motions")
    fixed = []
    for m in range(4):                                # conjugates of T by (A A)^m fix (0, 0, -m): infinitely many
        s = AFF_ID
        for _ in range(m):
            s = aff_mul(s, aa)
        c = aff_mul(aff_mul(s, MOTIONS["T"]), aff_inv(s))
        p = (0, 0, -m)
        fixed.append(tuple(sum(c[0][i][l] * p[l] for l in range(3)) + c[1][i] for i in range(3)) == p)
    ll = word_value("ABab", MOTIONS, aff_mul, aff_inv, AFF_ID)
    out("   k = 6: l = A B A^-1 B^-1 is the shift by %s" % [int(x) for x in ll[1]])
    check(ll[0] == AFF_ID[0], "l in the crystal")
    got["l_shift"] = [int(x) for x in ll[1]]
    tm = MOTIONS["T"][0]
    d = [[(1 if i == j else 0) - tm[i][j] for j in range(3)] for i in range(3)]
    det = (d[0][0] * (d[1][1] * d[2][2] - d[1][2] * d[2][1]) - d[0][1] * (d[1][0] * d[2][2] - d[1][2] * d[2][0])
           + d[0][2] * (d[1][0] * d[2][1] - d[1][1] * d[2][0]))
    out("   k = 6: the conjugate of T by the m-th power of A A fixes (0, 0, -m): %s for m = 0 .. 3; it fixes one point"
        " only (det(1 - T) = %d); so T has infinitely many conjugates in G_6, and in G_12" % (all(fixed), det))
    check(all(fixed) and det != 0, "conjugates in the crystal")
    # how the answer at 3 sits under the crystal: G_3 = G_6 / << T^3 >>, and T^3 is the point reflection in the origin
    radius = 2
    seen, todo = {AFF_ID}, [AFF_ID]
    steps = [MOTIONS[L] for L in LETTERS] + [aff_inv(MOTIONS[L]) for L in LETTERS]
    while todo:
        g = todo.pop()
        for st in steps:
            h = aff_mul(g, st)
            if h not in seen and all(abs(x) <= radius + 1 for x in h[1]):
                seen.add(h)
                todo.append(h)
    stay = sum(1 for g in seen if g[1] == (0, 0, 0))
    pts = sorted({tuple(int(2 * x) for x in g[1]) for g in seen if all(abs(x) <= radius for x in g[1])})   # in half cells
    box = [q for q in itertools.product(range(-2 * radius, 2 * radius + 1), repeat=3) if sum(q) % 2 == 0]
    lattice = smith([[a - b for a, b in zip(q1, q2)] for q1 in pts for q2 in pts[:4]])     # the shifts 2 (p - q)
    def classes(same):
        reps = []
        for q in pts:
            if not any(same(q, r) for r in reps):
                reps.append(q)
        return len(reps)
    in_d = lambda v: all(x % 2 == 0 for x in v) and sum(x // 2 for x in v) % 2 == 0     # v / 2 whole, with even sum
    whole = lambda v: all(x % 2 == 0 for x in v)
    n_d = classes(lambda q, r: in_d([a - b for a, b in zip(q, r)]) or in_d([a + b for a, b in zip(q, r)]))
    n_z = classes(lambda q, r: whole([a - b for a, b in zip(q, r)]))
    got["under"] = (stay, pts == box, lattice, n_d, n_z)
    out("   k = 6 over k = 3: %d motions fix the origin; the images of the origin are the points with whole half-cell"
        " coordinates of even sum: %s; the shifts 2 (p - q) between them have invariant factors %s in the whole shifts;"
        % (stay, pts == box, lattice))
    out("          modulo the point reflections in these points (the normal closure of T^3) the points fall into %d"
        " classes, modulo all whole shifts into %d: the 8 cosets of < T > and the 4 conjugates of T in G_3" % (n_d, n_z))
    check(got["under"] == (6, True, [1, 1, 2], 8, 4), "the answer at 3 under the crystal")
    if 4 in fin:
        g4 = closure([tuple(r[column(L)] for r in fin[4]["over"]) for L in LETTERS])     # G_4 on the 5 cosets of < T >
        kinds = {}
        for p in g4:
            key = (order_of(p), sign(p), len(cycles(p)) - 1)
            kinds[key] = kinds.get(key, 0) + 1
        got["sphere4"] = sorted(kinds.items())
        out("   k = 4: G_4 acts on the 5 cosets of < T >, so on the functions on them with sum 0, a space of 4 dimensions,"
            " and on its unit sphere. (order, determinant, dimension of what is fixed): number of elements")
        out("          %s" % sorted(kinds.items()))
        lines = set()
        for p in g4:
            if sign(p) == -1:
                fixedpoint = [i for i in range(5) if p[i] == i]
                lines.add(tuple(fixedpoint))
        out("          the %d elements of determinant -1 fix two points each, +v_j and -v_j with v_j = 5 [j] - 1;"
            " %d such pairs; G_4 permutes the v_j and never sends v_j to -v_i: 2 kinds of 5 special points"
            % (sum(1 for p in g4 if sign(p) == -1), len(lines)))
        tt = tuple(r[column("T")] for r in fin[4]["over"])
        t2 = mul(tt, tt)
        got["twice"] = (cycles(t2), cycles(tt))
        out("          T T on the 5 cosets has cycles %s: +1 on %d functions, -1 on %d" % (cycles(t2), len(cycles(t2)), sum(1 for c in cycles(t2) if c == 2)))
        check(sorted(kinds.items()) == [((1, 1, 4), 1), ((2, 1, 2), 5), ((4, -1, 1), 10), ((5, 1, 0), 4)] and len(lines) == 5
              and cycles(t2) == [1, 2, 2], "G_4 on the sphere")
    out("   k = 2: G_2 = Z/2; T as (w, x, y, z) -> (w, -x, -y, -z) on the unit sphere fixes two points.")

    out("")
    out("8. The sentences of register row P-908")
    stands = {}
    stands["at three there are eight"] = cosets[2] == 8
    stands["the group is the one whose doublet is the undisturbed state"] = bool(got.get("doublet")) and bool(got.get("g3_is_sl23"))
    stands["at four there are five"] = cosets[3] == 5
    stands["comparing twice is j -> -j, +1 on three functions and -1 on two"] = (got.get("twice", (None,))[0] == [1, 2, 2]
                                                                                  and bool(got.get("minus")))
    stands["at five eleven"] = cosets[4] == 11
    stands["at six it is the crystal of B2064"] = bool(got.get("motions")) and 6 in inf
    stands["from seven on no end"] = False if 7 in fin else None
    stands["on the crystal the five cannot turn with the moves"] = got.get("five", (0, 1))[1] == 0
    for s in stands:
        out("   %-70s %s" % (s + ":", "not decided in this run" if stands[s] is None else "stands" if stands[s] else "does not stand"))
    got["stands"] = stands
    wrong = [s for s in stands if not stands[s]]
    check(all(v is not None for v in stands.values()), "a sentence was not decided")
    if check(wrong == ["from seven on no end"], "the row"):
        out("DECISIVE: of the row's sentences one does not stand: \"from seven on no end\". At seven there are 29 things"
            " and the group has 203 elements. From eight on: infinite at 8, 10, 12 by certificate; 9 and 11 not decided here.")
    out("   The row's \"in space: round with one and with five special points of each kind, then flat, then curved the other"
        " way\": the counts 1 + 1 (k = 2) and 5 + 5 (k = 4) are computed in part 7 on the round sphere; that the closed"
        " spaces are these quotients of the sphere, that k = 6 is flat (B2064) and that from k = 8 on the space is curved"
        " the other way are not computed in this file.")
    out("")
    out("all checks passed: %s" % good)
    return got, good


if __name__ == "__main__":
    _, fine = run()
    sys.exit(0 if fine else 1)
