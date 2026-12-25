"""K1, the hostile reading: checks made with code written for this reading, by routes that neither of the two
computations of the package used.  Exact; no data.  Standard library, and python-flint beside it where it is installed
(the output is the same without it).  About one minute.

G = < A, B, T | T A T^-1 = B A, T B T^-1 = A >,  G_k = G / << T^k >>.   Since A = T B T^-1, G = < B, T | T T B = B T B T >.

  1. The finite orders by a rewriting system, not by a coset table.  A Knuth-Bendix completion of
     < B, b, T | B b = b B = 1, T^k = 1, T T B = B T B T > in the short-lex order.  The finished system is tested by
     itself: every rule lowers its word; no left side contains another; every overlap of two left sides rewrites to
     one word (so every word has one normal form); the four defining equations hold between normal forms; every rule
     holds in a model written down by hand.  The number of normal forms is then the order of the group the rules
     present.  That it is at least the order of G_k rests on each rule being a consequence of the defining equations,
     which is how the completion makes them (an overlap of two rules gives two rewritings of one word); that it is at
     most the order of G_k follows from the defining equations holding between normal forms.  The cosets of < T >, the
     conjugates of T, the centre and the order of l are counted on the normal forms.
  2. The infinite ones by a derivation, not by a subgroup.  If rho is a representation of G_k on a rational vector
     space and d: G_k -> that space satisfies d(g h) = d(g) + rho(g) d(h) and is not of the form g -> rho(g) v - v,
     then G_k is infinite (in a finite group the mean of d over the group gives such a v).  The representations are
     written down by hand: the three directions V at k = 6 and 12; the five points Z/5 with a sign at k = 8; the
     functions on Z/11 at k = 10.  The dimension of the space of such d modulo the trivial ones is computed with
     fractions.  Beside it: the first Betti number and the torsion of a point stabiliser, for the hand-built actions
     and for the tables the two computations give, and whether these are the same actions.
  3. The abelianisation of F(2, k) by a Smith form, against |det(M^k - 1)| written with Lucas numbers.
  4. Homomorphisms between the answers at 3, 4 and 6 in models written down by hand (unit quaternions; x -> u x + s
     modulo 5; permutations of five points), not in coset tables.
  5. F(2, 9) maps onto the quaternion group of order 8: it is not abelian.
  6. Elements of finite order in the crystal, on the motions (B2064's identification of G_6 is taken as given there).

Lines this reading rests on begin with "OWN:".  A line beginning "DIFFERS:" marks a place where a statement of one of
the two computations is not what comes out here.  Exit 0 only if every test passed.
"""
import heapq
import itertools
import sys
from fractions import Fraction

try:
    import flint
except ImportError:                                   # the Smith forms are then made by the routine written out here only
    flint = None

FAIL = []


def need(flag, text):
    if not flag:
        FAIL.append(text)
        print("FAILED: " + text)
    return flag


# ------------------------------------------------------------------------------------------------ part 1: rewriting
ALPHABET = "BbT"                                      # b is the inverse of B; T^-1 is T^(k-1)
RANK = {c: i for i, c in enumerate(ALPHABET)}


def shortlex(w):
    return (len(w), [RANK[c] for c in w])


class Rewriting:
    def __init__(self, k, cap=16):
        self.k = k
        self.equations = [("Bb", ""), ("bB", ""), ("T" * k, ""), ("TTB", "BTBT")]
        self.rules = {}
        self.longest = 0
        self.cap = cap
        self.complete()

    def reduce(self, w):
        i = 0
        while i < len(w):
            hit = False
            for n in range(1, min(self.longest, len(w) - i) + 1):
                r = self.rules.get(w[i:i + n])
                if r is not None:
                    w = w[:i] + r + w[i + n:]
                    i = max(0, i - self.longest)
                    hit = True
                    break
            if not hit:
                i += 1
        return w

    def complete(self):
        heap, count = [], 0
        for u, v in self.equations:
            count += 1
            heapq.heappush(heap, (len(u) + len(v), count, u, v))
        while heap:
            _, _, u, v = heapq.heappop(heap)
            u, v = self.reduce(u), self.reduce(v)
            if u == v:
                continue
            if shortlex(u) < shortlex(v):
                u, v = v, u
            for old in [x for x in self.rules if u in x]:          # a left side that the new one rewrites: back as an equation
                count += 1
                heapq.heappush(heap, (len(old) + len(self.rules[old]), count, old, self.rules.pop(old)))
            self.rules[u] = v
            self.longest = max(len(x) for x in self.rules)
            for x, rx in list(self.rules.items()):                  # overlaps of the new rule with every rule
                for (a, ra), (c, rc) in (((u, v), (x, rx)), ((x, rx), (u, v))):
                    for n in range(1, min(len(a), len(c))):
                        if a[-n:] == c[:n]:
                            p, q = ra + c[n:], a[:-n] + rc
                            if len(p) <= self.cap and len(q) <= self.cap:
                                count += 1
                                heapq.heappush(heap, (len(p) + len(q), count, p, q))
        self.rules = {x: self.reduce(r) for x, r in self.rules.items()}

    # ---- the tests of the finished system, which do not use how it was found
    def decreasing(self):
        return all(shortlex(r) < shortlex(x) for x, r in self.rules.items())

    def confluent(self):
        items = list(self.rules.items())
        for a, ra in items:
            for c, rc in items:
                if a != c and a in c:
                    return False
                for n in range(1, min(len(a), len(c))):
                    if a[-n:] == c[:n] and self.reduce(ra + c[n:]) != self.reduce(a[:-n] + rc):
                        return False
        return True

    def defining_hold(self):
        return all(self.reduce(u) == self.reduce(v) for u, v in self.equations)

    def normal_forms(self, limit=100000):
        left = set(self.rules)
        level, out = [""], [""]
        while level:
            nxt = []
            for w in level:
                for c in ALPHABET:
                    x = w + c
                    if not any(x[-n:] in left for n in range(1, min(self.longest, len(x)) + 1)):
                        nxt.append(x)
            out += nxt
            if len(out) > limit:
                return None
            level = nxt
        return out

    def inverse(self, w):
        return self.reduce("".join({"B": "b", "b": "B", "T": "T" * (self.k - 1)}[c] for c in reversed(w)))


# models written down by hand.  Quaternions with doubled whole coordinates (2 = the number one).
def qmul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    r = (a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e)
    return tuple(x // 2 for x in r)


Q1, QI, QJ, QK = (2, 0, 0, 0), (0, 2, 0, 0), (0, 0, 2, 0), (0, 0, 0, 2)
QMINUS_U = (-1, -1, -1, -1)                           # -(1 + i + j + k)/2


def qinv(q):
    return (q[0], -q[1], -q[2], -q[3])


def model(k):
    """(identity, times, inverse, image of B, image of T, size) of a group in which the relations of G_k hold"""
    if k == 1:
        return 0, (lambda x, y: 0), (lambda x: 0), 0, 0
    if k == 2:
        return 0, (lambda x, y: (x + y) % 2), (lambda x: x), 0, 1
    if k == 3:
        return Q1, qmul, qinv, QI, QMINUS_U
    p, r = {4: (5, 3), 5: (11, 4), 7: (29, 24)}[k]              # x -> u x + s modulo p, as (u, s); T is x -> r x
    times = lambda f, g: (f[0] * g[0] % p, (f[0] * g[1] + f[1]) % p)      # f after g
    inv = lambda f: (pow(f[0], -1, p), (-pow(f[0], -1, p) * f[1]) % p)
    return (1, 0), times, inv, (1, 1), (r, 0)


def model_value(word, k):
    e, times, inv, b, t = model(k)
    img = {"B": b, "b": inv(b), "T": t}
    g = e
    for c in word:
        g = times(g, img[c])
    return g


def generated(seed, times, e):
    seen, order = {e}, [e]
    for x in order:
        for s in seed:
            y = times(x, s)
            if y not in seen:
                seen.add(y)
                order.append(y)
    return order


def part1():
    print("1. The finite orders by a rewriting system (Knuth-Bendix, short-lex, letters B, b = B^-1, T; A = T B T^-1)")
    found = {}
    for k in (1, 2, 3, 4, 5, 7):
        R = Rewriting(k)
        nf = R.normal_forms()
        tests = (R.decreasing(), R.confluent(), R.defining_hold())
        in_model = all(model_value(x, k) == model_value(r, k) for x, r in R.rules.items())
        e, times, inv, b, t = model(k)
        size_model = len(generated([b, t], times, e))
        need(all(tests) and nf is not None, "k = %d: the rewriting system is not complete" % k)
        need(in_model, "k = %d: a rule does not hold in the model" % k)
        n = len(nf)
        mul = lambda u, v: R.reduce(u + v)
        tord = next(m for m in range(1, 4 * k + 1) if R.reduce("T" * m) == "")
        # cosets g < T >: classes of normal forms under g -> g T
        seen, cosets = set(), 0
        for w in nf:
            if w not in seen:
                cosets += 1
                x = w
                for _ in range(tord):
                    seen.add(x)
                    x = mul(x, "T")
        conj = {mul(mul(R.inverse(w), "T"), w) for w in nf}
        centre = [w for w in nf if all(mul(w, g) == mul(g, w) for g in ("B", "T"))]
        a = R.reduce("TB" + "T" * (k - 1))                         # A = T B T^-1
        loop = R.reduce(a + "B" + R.inverse(a) + "b")              # l = A B A^-1 B^-1
        lord = next(m for m in range(1, n + 1) if R.reduce(loop * m) == "")
        # the kernel of G_k -> Z/k: the normal forms with exponent sum of T divisible by k; the x_i = T^i B T^-i
        xs = [R.reduce("T" * i + "B" + "T" * ((k - i) % k)) for i in range(k)]
        fib_ok = all(mul(xs[i], xs[(i + 1) % k]) == xs[(i + 2) % k] for i in range(k))
        sub, order = {""}, [""]
        for x in order:
            for s in xs:
                y = mul(x, s)
                if y not in sub:
                    sub.add(y)
                    order.append(y)
        found[k] = (n, tord, cosets, len(conj), len(centre), lord, len(sub))
        need(fib_ok and len(sub) * k == n, "k = %d: the x_i do not generate a subgroup of index k" % k)
        need(size_model == n, "k = %d: the model has another order" % k)
        print("   k = %d: %d rules; each rule lowers its word: %s; overlaps all resolve: %s; the defining equations hold: %s;"
              " every rule holds in the model: %s; normal forms: %d, the longest of length %d; the model has %d elements"
              % (k, len(R.rules), tests[0], tests[1], tests[2], in_model, n, max(len(w) for w in nf), size_model))
        print("          T has order %d; cosets of < T >: %d; conjugates of T: %d (centraliser of order %d); centre of"
              " order %d; l has order %d; the x_i = T^i B T^-i obey x_i x_(i+1) = x_(i+2) and generate %d elements"
              % (tord, cosets, len(conj), n // len(conj), len(centre), lord, len(sub)))
    orders = [found[k][0] for k in (1, 2, 3, 4, 5, 7)]
    cos = [found[k][2] for k in (1, 2, 3, 4, 5, 7)]
    con = [found[k][3] for k in (1, 2, 3, 4, 5, 7)]
    fib = [found[k][6] for k in (1, 2, 3, 4, 5, 7)]
    if need(orders == [1, 2, 24, 20, 55, 203] and cos == [1, 1, 8, 5, 11, 29] and con == [1, 1, 4, 5, 11, 29]
            and fib == [1, 1, 8, 5, 11, 29] and all(found[k][1] == k for k in found), "part 1"):
        print("OWN: by complete rewriting systems the orders of G_k at k = 1, 2, 3, 4, 5, 7 are %s; the cosets of < T >"
              " number %s; the conjugates of T number %s; the kernel of G_k -> Z/k has %s elements. The two computations"
              " give the same numbers." % (orders, cos, con, fib))
        print("OWN: at seven the group has 203 elements and 29 cosets of < T >: the row's \"from seven on no end\" does"
              " not stand at seven.")
    return found


# --------------------------------------------------------------------------------- part 2: derivations (twisted H^1)
def rank(rows):
    m = [[Fraction(x) for x in r] for r in rows]
    r = 0
    ncol = len(m[0]) if m else 0
    for c in range(ncol):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(r + 1, len(m)):
            if m[i][c] != 0:
                f = m[i][c] / m[r][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


def mat_mul(x, y):
    return [[sum(x[i][l] * y[l][j] for l in range(len(y))) for j in range(len(y[0]))] for i in range(len(x))]


def mat_inverse(x):
    """the inverse of a square matrix, exactly"""
    n = len(x)
    a = [[Fraction(v) for v in row] + [Fraction(1 if i == j else 0) for j in range(n)] for i, row in enumerate(x)]
    for c in range(n):
        p = next(i for i in range(c, n) if a[i][c] != 0)
        a[c], a[p] = a[p], a[c]
        d = a[c][c]
        a[c] = [v / d for v in a[c]]
        for i in range(n):
            if i != c and a[i][c] != 0:
                f = a[i][c]
                a[i] = [v - f * w for v, w in zip(a[i], a[c])]
    return [row[n:] for row in a]


def identity(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def derivation_count(k, rho):
    """rho: dict B, T -> matrices (inverse = transpose) with the relations of G_k.  Returns (n, dimension of the
    derivations, dimension of the trivial ones, a derivation that is not trivial or None).
    A derivation is fixed by d(B), d(T); d(u v) = d(u) + rho(u) d(v); it must vanish on T^k and on T T B (B T B T)^-1."""
    n = len(rho["B"])
    img = {"B": rho["B"], "T": rho["T"], "b": mat_inverse(rho["B"]), "t": mat_inverse(rho["T"])}
    one = identity(n)
    relators = ["T" * k, "TTBtbtb"]
    for r in relators:                                  # the relations hold in rho
        m = one
        for c in r:
            m = mat_mul(m, img[c])
        if m != one:
            return None
    rows = []                                           # d(r) as a linear map of (d(B), d(T)): n rows, 2 n columns
    for r in relators:
        coef = {"B": [[0] * n for _ in range(n)], "T": [[0] * n for _ in range(n)]}
        pre = one
        for c in r:
            if c.isupper():                             # d(g) enters with rho(prefix)
                coef[c] = [[coef[c][i][j] + pre[i][j] for j in range(n)] for i in range(n)]
                pre = mat_mul(pre, img[c])
            else:                                       # d(g^-1) = - rho(g^-1) d(g): enters with - rho(prefix g^-1)
                pre = mat_mul(pre, img[c])
                g = c.upper()
                coef[g] = [[coef[g][i][j] - pre[i][j] for j in range(n)] for i in range(n)]
        for i in range(n):
            rows.append(coef["B"][i] + coef["T"][i])
    z = 2 * n - rank(rows)
    # the trivial derivations: v -> ((rho(B) - 1) v, (rho(T) - 1) v): the column space of a 2n by n matrix
    triv = [[rho["B"][i][j] - one[i][j] for j in range(n)] for i in range(n)] + \
           [[rho["T"][i][j] - one[i][j] for j in range(n)] for i in range(n)]
    b = rank(triv)
    # one derivation outside the trivial ones: a vector of the kernel of rows that is not in the column space of triv
    witness = None
    if z > b:
        basis = kernel_basis(rows, 2 * n)
        cols = [[triv[i][j] for i in range(2 * n)] for j in range(n)]
        for v in basis:
            if rank(cols + [v]) > rank(cols):
                witness = v
                break
    return n, z, b, witness


def kernel_basis(rows, ncols):
    m = [[Fraction(x) for x in r] for r in rows]
    piv, r = [], 0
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
        piv.append(c)
        r += 1
    out = []
    for c in range(ncols):
        if c in piv:
            continue
        v = [Fraction(0)] * ncols
        v[c] = Fraction(1)
        for i, pc in enumerate(piv):
            v[pc] = -m[i][c]
        den = 1
        for x in v:
            den = den * x.denominator // _gcd(den, x.denominator)
        w = [int(x * den) for x in v]
        g = 0
        for x in w:
            g = _gcd(g, abs(x))
        out.append([x // g for x in w])
    return out


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def perm_matrix(p):
    """the matrix of the permutation i -> p[i] on functions: e_i -> e_p[i]"""
    n = len(p)
    return [[1 if p[j] == i else 0 for j in range(n)] for i in range(n)]


def canonical(pb, pt, base):
    """the action renumbered by a breadth-first walk from the point `base` (letters B, T, B^-1, T^-1 in this order)"""
    n = len(pb)
    ib, it = [0] * n, [0] * n
    for i in range(n):
        ib[pb[i]] = i
        it[pt[i]] = i
    num, order = {base: 0}, [base]
    for c in order:
        for p in (pb, pt, ib, it):
            d = p[c]
            if d not in num:
                num[d] = len(order)
                order.append(d)
    if len(order) != n:
        return None
    return tuple(num[pb[c]] for c in order), tuple(num[pt[c]] for c in order)


def same_action(x, y):
    """two transitive actions (pb, pt) are the same up to the names of the points"""
    cy = canonical(y[0], y[1], 0)
    return cy is not None and any(canonical(x[0], x[1], base) == cy for base in range(len(x[0])))


def smith_factors(rows):
    """the invariant factors above 1, and the rank, of a square whole-number matrix: by the routine written out below,
    and by python-flint beside it when it is there (the two must agree)"""
    d = smith_plain(rows)
    if flint is not None:
        sn = flint.fmpz_mat(rows).snf()
        df = [abs(int(sn[i, i])) for i in range(min(sn.nrows(), sn.ncols()))]
        need(sorted(x for x in df if x) == sorted(d), "the two Smith forms differ")
    return sorted(x for x in d if x > 1), len(d)


def stabiliser_homology(k, pb, pt):
    """the chain complex of the covering 2-complex: points, edges (point, B or T), cells (point, relator).  Returns
    (first Betti number of a point stabiliser, torsion of its abelianisation)"""
    n = len(pb)
    ib, it = [0] * n, [0] * n
    for i in range(n):
        ib[pb[i]] = i
        it[pt[i]] = i
    edge = lambda c, g: 2 * c + (0 if g == "B" else 1)
    rows = []
    for r in ("T" * k, "TTBtbtb"):
        for c in range(n):
            v, x = [0] * (2 * n), c
            for ch in r:
                if ch == "B":
                    v[edge(x, "B")] += 1
                    x = pb[x]
                elif ch == "T":
                    v[edge(x, "T")] += 1
                    x = pt[x]
                elif ch == "b":
                    x = ib[x]
                    v[edge(x, "B")] -= 1
                else:
                    x = it[x]
                    v[edge(x, "T")] -= 1
            if x != c:
                return None
            rows.append(v)
    torsion, rk = smith_factors(rows)
    return 2 * n - rk - (n - 1), torsion


# hand-built actions ------------------------------------------------------------------------------------------------
def action_directions():
    """k = 6 and 12: the six directions +e1, -e1, +e2, -e2, +e3, -e3 under V: B = diag(1,-1,-1), T = -C, C e1 = e2 .."""
    pts = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    b = lambda v: (v[0], -v[1], -v[2])
    t = lambda v: (-v[2], -v[0], -v[1])                # -C: (x, y, z) -> -(z, x, y)
    return tuple(pts.index(b(v)) for v in pts), tuple(pts.index(t(v)) for v in pts)


def action_affine(p, r):
    """the points x modulo p with B: x -> x + 1 and T: x -> r x"""
    return tuple((x + 1) % p for x in range(p)), tuple(r * x % p for x in range(p))


FIRST_TABLES = {                                       # the certificates as the first computation prints them (B, T)
    6: ([1, 0, 2, 5, 4, 3], [2, 4, 5, 0, 3, 1]),
    8: ([3, 5, 6, 2, 0, 8, 4, 1, 9, 7], [5, 8, 1, 9, 7, 2, 0, 6, 4, 3]),
    10: ([3, 6, 9, 10, 0, 8, 4, 1, 7, 5, 2], [0, 3, 4, 7, 9, 10, 1, 5, 6, 8, 2]),
    12: ([1, 0, 2, 5, 4, 3], [2, 4, 5, 0, 3, 1]),
}
SECOND_TABLES = {                                      # the stored tables of the second computation (B, T), from 1
    6: ([2, 1, 3, 6, 5, 4], [3, 5, 6, 1, 4, 2]),
    8: ([4, 6, 7, 3, 1, 9, 5, 2, 10, 8], [6, 9, 2, 10, 8, 3, 1, 7, 5, 4]),
    10: ([4, 7, 10, 11, 1, 9, 5, 2, 8, 6, 3], [1, 4, 5, 8, 10, 11, 2, 6, 7, 9, 3]),
    12: ([2, 1, 3, 6, 5, 4], [3, 5, 6, 1, 4, 2]),
}


def part2():
    print("")
    print("2. The infinite ones by a derivation with values in a representation written down by hand")
    out = {}
    # the three directions V: B = a -> diag(1,-1,-1), A = b -> diag(-1,1,-1), T -> -C
    V = {"B": [[1, 0, 0], [0, -1, 0], [0, 0, -1]], "T": [[0, 0, -1], [-1, 0, 0], [0, -1, 0]]}
    for k in (6, 12):
        res = derivation_count(k, V)
        if need(res is not None, "k = %d: V is not a representation" % k):
            n, z, b, w = res
            out[k] = z - b
            print("   k = %2d: V (3 dimensions; B = diag(1,-1,-1), T = -C): derivations %d, trivial ones %d, so H^1(G_%d; V)"
                  " has dimension %d; one that is not trivial: d(B) = %s, d(T) = %s" % (k, z, b, k, z - b, w[:n], w[n:]))
    for k in (3, 9):
        res = derivation_count(k, V)
        print("   k = %2d: V is a representation of G_%d: %s" % (k, k, res is not None))
        need(res is None, "V at odd k")
    # k = 8: the five points Z/5 with B: x -> x + 1 and T: x -> 3 x, and a sign on each point when T moves it:
    # B e_x = e_(x+1), T e_x = eps(x) e_(3x).  All 32 choices of the signs eps are tried.
    signed = {}
    for eps in itertools.product((1, -1), repeat=5):
        rho = {"B": [[1 if i == (j + 1) % 5 else 0 for j in range(5)] for i in range(5)],
               "T": [[eps[j] if i == (3 * j) % 5 else 0 for j in range(5)] for i in range(5)]}
        res = derivation_count(8, rho)
        if res is not None:
            signed[eps] = res[1] - res[2]
    print("   k =  8: on Z/5 with B e_x = e_(x+1), T e_x = eps(x) e_(3x): the signs (eps(0), .., eps(4)) at which the"
          " relations of G_8 hold, with the dimension of H^1: %s" % ", ".join("%s: %d" % (list(e), d) for e, d in sorted(signed.items(), reverse=True)))
    good8 = [e for e, d in signed.items() if d > 0]
    need(len(signed) == 4 and good8 == [(-1, 1, -1, -1, -1)], "k = 8: the signed representations")
    if good8:
        out[8] = signed[good8[0]]
        e8 = good8[0]
        res = derivation_count(8, {"B": [[1 if i == (j + 1) % 5 else 0 for j in range(5)] for i in range(5)],
                                   "T": [[e8[j] if i == (3 * j) % 5 else 0 for j in range(5)] for i in range(5)]})
        print("          at the signs %s: derivations %d, trivial ones %d; one that is not trivial: d(B) = %s, d(T) = %s"
              % (list(e8), res[1], res[2], res[3][:5], res[3][5:]))
    eps8 = (-1, 1, -1, -1, -1)
    pts8 = [(x, s) for x in range(5) for s in range(2)]            # the two sheets over the five points
    b8 = lambda v: ((v[0] + 1) % 5, v[1])
    t8 = lambda v: (3 * v[0] % 5, (v[1] + (1 if eps8[v[0]] == -1 else 0)) % 2)
    pb, pt = tuple(pts8.index(b8(v)) for v in pts8), tuple(pts8.index(t8(v)) for v in pts8)
    # k = 10: functions on Z/11, B: x -> x + 1, T: x -> 8 x (8 * 8 = 8 + 1 modulo 11, of order 10)
    pb10, pt10 = action_affine(11, 8)
    full10 = {"B": perm_matrix(pb10), "T": perm_matrix(pt10)}
    res10 = derivation_count(10, full10)
    other = derivation_count(10, {"B": perm_matrix(action_affine(11, 4)[0]), "T": perm_matrix(action_affine(11, 4)[1])})
    if need(res10 is not None and other is not None, "k = 10: the hand-built action is not one of G_10"):
        out[10] = res10[1] - res10[2]
        print("   k = 10: functions on Z/11 (B: x -> x + 1; T: x -> 8 x): derivations %d, trivial ones %d, H^1 of dimension"
              " %d; with T: x -> 4 x, the other root of x^2 = x + 1: H^1 of dimension %d"
              % (res10[1], res10[2], res10[1] - res10[2], other[1] - other[2]))
    # controls of the count: the finite groups have no such derivation
    ctrl = {}
    for k, (p, r) in ((4, (5, 3)), (5, (11, 4)), (7, (29, 24))):
        a = action_affine(p, r)
        res = derivation_count(k, {"B": perm_matrix(a[0]), "T": perm_matrix(a[1])})
        ctrl[k] = None if res is None else res[1] - res[2]
    print("   the same count where the group is finite (functions on Z/5, Z/11, Z/29 at k = 4, 5, 7): %s"
          % ", ".join("k = %d: %s" % (k, ctrl[k]) for k in sorted(ctrl)))
    need(all(v == 0 for v in ctrl.values()), "a finite group with a derivation that is not trivial")
    if need(out == {6: 1, 8: 1, 10: 1, 12: 1}, "part 2: H^1"):
        print("OWN: G_6, G_8, G_10, G_12 each have a rational representation with finite image and a derivation that is"
              " not trivial (H^1 of dimension 1). A finite group has none. So these four groups are infinite.")
    # the same as first Betti numbers of point stabilisers, and against the tables of the two computations
    print("   point stabilisers: (index, first Betti number, torsion of the abelianisation)")
    def right(action):                                 # a left action read as a right one: point . g = g^-1 (point)
        out = []
        for p in action[:2]:
            q = [0] * len(p)
            for i, j in enumerate(p):
                q[j] = i
            out.append(tuple(q))
        return tuple(out)
    hand = {6: right(action_directions()), 12: right(action_directions()), 8: right((pb, pt)), 10: right((pb10, pt10))}
    agree = True
    for k in (6, 8, 10, 12):
        h = stabiliser_homology(k, hand[k][0], hand[k][1])
        f = stabiliser_homology(k, FIRST_TABLES[k][0], FIRST_TABLES[k][1])
        s2 = ([x - 1 for x in SECOND_TABLES[k][0]], [x - 1 for x in SECOND_TABLES[k][1]])
        s = stabiliser_homology(k, s2[0], s2[1])
        same_f = same_action(hand[k], FIRST_TABLES[k])
        same_s = same_action(hand[k], s2)
        agree = agree and h == f == s and same_f and same_s and h is not None and h[0] == 1
        print("   k = %2d: index %d; hand-built %s; first computation's table %s; second computation's table %s; the"
              " hand-built action is the first's up to the names of the points: %s; the second's: %s"
              % (k, len(hand[k][0]), h, f, s, same_f, same_s))
    if need(agree, "part 2: the tables"):
        print("OWN: the certificates of the two computations are one and the same action at each of k = 6, 8, 10, 12, and"
              " it is: the six directions of V (k = 6, 12); two sheets over Z/5 with T: x -> 3 x changing the sheet"
              " everywhere but at x = 1 (k = 8); Z/11 with T: x -> 8 x (k = 10). The stabiliser of a point has first Betti"
              " number 1 in each.")
    return out


# --------------------------------------------------------------------------------------- part 3: abelianisations
def lucas(k):
    a, b = 2, 1
    for _ in range(k):
        a, b = b, a + b
    return a


def smith_plain(rows):
    """invariant factors of a square whole-number matrix by row and column steps (used when flint is absent, and beside it)"""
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
            again = False
            for i in range(1, len(m)):
                q = m[i][0] // p
                if q:
                    m[i] = [x - q * y for x, y in zip(m[i], m[0])]
                if m[i][0]:
                    m[0], m[i] = m[i], m[0]
                    again = True
                    break
            if again:
                continue
            for j in range(1, len(m[0])):
                q = m[0][j] // p
                if q:
                    for row in m:
                        row[j] -= q * row[0]
                if m[0][j]:
                    for row in m:
                        row[0], row[j] = row[j], row[0]
                    again = True
                    break
            if again:
                continue
            bad = next((i for i in range(1, len(m)) if any(x % p for x in m[i][1:])), None)
            if bad is None:
                break
            m[0] = [x + y for x, y in zip(m[0], m[bad])]
        out.append(abs(m[0][0]))
        m = [row[1:] for row in m[1:]]
    return out


def part3():
    print("")
    print("3. The abelianisation of F(2, k): Smith form of the k by k matrix of x_i + x_(i+1) - x_(i+2), against Lucas numbers")
    rows_out, ok = [], True
    for k in range(1, 13):
        c = [[0] * k for _ in range(k)]
        for i in range(k):
            c[i][i] += 1
            c[i][(i + 1) % k] += 1
            c[i][(i + 2) % k] -= 1
        diag = smith_plain(c)
        if flint is not None:
            sn = flint.fmpz_mat(c).snf()
            ok = ok and sorted(abs(int(sn[i, i])) for i in range(k)) == sorted(diag)
        ok = ok and len(diag) == k and 0 not in diag
        factors = [d for d in sorted(diag) if d > 1]
        order = 1
        for d in factors:
            order *= d
        det = abs(1 + (-1) ** k - lucas(k))
        ok = ok and order == det
        rows_out.append((k, det, factors))
        print("   k = %2d: |1 + (-1)^k - L_k| = %3d; invariant factors %s" % (k, det, factors or [1]))
    need(ok, "part 3")
    expect = {1: [], 2: [], 3: [2, 2], 4: [5], 5: [11], 6: [4, 4], 7: [29], 8: [3, 15], 9: [2, 38], 10: [11, 11],
              11: [199], 12: [8, 40]}
    if need(all(f == expect[k] for k, _, f in rows_out), "part 3: the invariant factors"):
        print("OWN: the abelianisation of F(2, k) has order 1, 1, 4, 5, 11, 16, 29, 45, 76, 121, 199, 320 at k = 1 .. 12, with"
              " invariant factors (2, 2) at 3, (4, 4) at 6, (3, 15) at 8, (2, 38) at 9, (11, 11) at 10, (8, 40) at 12 and"
              " cyclic elsewhere. Both computations have the same; they write the same groups in two ways.")
    return rows_out


# --------------------------------------------------------------------------------- part 4: homomorphisms in models
def homs(j, elements, times, inv, e):
    """pairs (b, t) with t^j = 1 and t t b = b t b t"""
    out = []
    for t in elements:
        x = e
        for _ in range(j):
            x = times(x, t)
        if x != e:
            continue
        tt = times(t, t)
        for b in elements:
            bt = times(b, t)
            if times(tt, b) == times(bt, bt):
                out.append((b, t))
    return out


def part4():
    print("")
    print("4. Homomorphisms between the answers at 3, 4 and 6, in models written down by hand")
    e3, m3, i3, b3, t3 = model(3)
    e4, m4, i4, b4, t4 = model(4)
    g3, g4 = generated([b3, t3], m3, e3), generated([b4, t4], m4, e4)
    need(len(g3) == 24 and len(g4) == 20, "the models")
    res = {}
    for name, j, g, times, inv, e, t_own in (("G_3 -> G_4", 3, g4, m4, i4, e4, t4), ("G_4 -> G_3", 4, g3, m3, i3, e3, t3),
                                            ("G_6 -> G_3", 6, g3, m3, i3, e3, t3), ("G_6 -> G_4", 6, g4, m4, i4, e4, t4)):
        hs = homs(j, g, times, inv, e)
        sizes = [len(generated([b, t], times, e)) for b, t in hs]
        keep = [(b, t) for b, t in hs if t == t_own]
        keep_onto = sum(1 for b, t in keep if len(generated([b, t], times, e)) == len(g))
        onto_by_order_of_t = {}
        for (b, t), n in zip(hs, sizes):
            if n == len(g):
                o, x = 1, t
                while x != e:
                    x, o = times(x, t), o + 1
                onto_by_order_of_t[o] = onto_by_order_of_t.get(o, 0) + 1
        res[name] = (len(hs), sorted(set(sizes)), sum(1 for n in sizes if n == len(g)), len(keep), keep_onto)
        print("   %s: %d homomorphisms; images of order %s; onto: %d%s; with T -> T: %d, of them onto: %d"
              % (name, len(hs), sorted(set(sizes)), res[name][2],
                 (" (by the order of the image of T: %s)" % sorted(onto_by_order_of_t.items())) if onto_by_order_of_t else "",
                 len(keep), keep_onto))
    need(res == {"G_3 -> G_4": (1, [1], 0, 0, 0), "G_4 -> G_3": (8, [1, 2, 4], 0, 0, 0),
                 "G_6 -> G_3": (66, [1, 2, 3, 6, 24], 48, 4, 3), "G_6 -> G_4": (6, [1, 2], 0, 0, 0)}, "part 4: the counts")
    # five points
    s5 = list(itertools.permutations(range(5)))
    pm = lambda p, q: tuple(q[i] for i in p)
    pe = tuple(range(5))
    counts = {}
    for j in (3, 4, 6, 12):
        hs = homs(j, s5, pm, None, pe)
        trans = 0
        for b, t in hs:
            orbit, todo = {0}, [0]
            while todo:
                c = todo.pop()
                for g in (b, t):
                    if g[c] not in orbit:
                        orbit.add(g[c])
                        todo.append(g[c])
            trans += len(orbit) == 5
        counts[j] = (len(hs), trans)
    print("   actions on five points (all, with one orbit): G_3: %s, G_4: %s, G_6: %s, G_12: %s"
          % (counts[3], counts[4], counts[6], counts[12]))
    need(counts[6] == (186, 0) and counts[4][1] == 120 and counts[12][1] == 120 and counts[3][1] == 0, "part 4: five points")
    # T T in a homomorphic image of G_6 has order 1 or 3; the sign of type 3 + 2 at four is T T of order 2
    tt4 = m4(t4, t4)
    order_tt4 = next(n for n in range(1, 21) if model_pow(tt4, n, m4, e4) == e4)
    print("   T T has order %d in G_4 and order 3 in G_6 (T has order exactly k in G_k): in an image of G_6 the image of"
          " T T has order 1 or 3, never 2" % order_tt4)
    need(order_tt4 == 2, "T T in G_4")
    # the product G_3 x G_4
    pair = generated([(b3, b4), (t3, t4)], lambda x, y: (m3(x[0], y[0]), m4(x[1], y[1])), (e3, e4))
    tord = next(n for n in range(1, 500) if model_pow((t3, t4), n, lambda x, y: (m3(x[0], y[0]), m4(x[1], y[1])), (e3, e4)) == (e3, e4))
    print("   the image of G in G_3 x G_4 has %d elements; T has order %d there" % (len(pair), tord))
    need(len(pair) == 480 and tord == 12, "part 4: the product")
    print("OWN: with T sent to T there are 4 homomorphisms G_6 -> G_3 (3 onto) and none between any other two of G_3, G_4,"
          " G_6. All homomorphisms: G_3 -> G_4: 1; G_4 -> G_3: 8; G_6 -> G_3: 66 (48 onto, 24 with T of order 3 and 24 with"
          " T of order 6); G_6 -> G_4: 6. G_6 has 186 actions on five points, none with one orbit. G maps onto G_3 x G_4"
          " (480 elements, T of order 12). Both computations have the same numbers.")
    return res


def model_pow(x, n, times, e):
    y = e
    for _ in range(n):
        y = times(y, x)
    return y


# ------------------------------------------------------------------------------------------ part 5: F(2, 9) onto Q8
def part5():
    print("")
    print("5. F(2, 9) and the quaternion group")
    seq = [QI, QJ]
    for _ in range(9):
        seq.append(qmul(seq[-2], seq[-1]))
    period3 = seq[3] == seq[0] and seq[4] == seq[1]
    period9 = seq[9] == seq[0] and seq[10] == seq[1]
    q8 = generated(seq[:2], qmul, Q1)
    commute = qmul(QI, QJ) == qmul(QJ, QI)
    # with the cyclic group of order 19: x_i -> (q_i, 5^i), 5 * 5 = 5 + 1 modulo 19 and 5 has order 9
    lam = 5
    xs = [(seq[i], pow(lam, i, 19)) for i in range(9)]
    times = lambda x, y: (qmul(x[0], y[0]), (x[1] + y[1]) % 19)
    rel = all(times(xs[i], xs[(i + 1) % 9]) == xs[(i + 2) % 9] for i in range(9))
    big = generated(xs, times, (Q1, 0))
    print("   x_i -> i, j, k, i, j, k, ..: period 3: %s, so period 9: %s; the image has %d elements; i j = j i: %s"
          % (period3, period9, len(q8), commute))
    print("   x_i -> (i, j, k, .. ; 5^i modulo 19), 5 * 5 = 5 + 1 modulo 19, 5 of order %d: the relations of F(2, 9) hold: %s;"
          " the image has %d elements" % (next(n for n in range(1, 19) if pow(lam, n, 19) == 1), rel, len(big)))
    if need(period9 and len(q8) == 8 and not commute and rel and len(big) == 152 and (lam * lam - lam - 1) % 19 == 0, "part 5"):
        print("OWN: F(2, 9) maps onto the quaternion group of order 8, so it is not abelian, so it is larger than its"
              " abelianisation (order 76). It maps onto a group of order 152, so G_9 has at least 9 x 152 = 1368 elements.")
        print("DIFFERS: the first computation writes that at k = 9 it is not decided whether F(2, 9) is larger than its"
              " abelian shadow, and the DECISIVE line (e) of the second writes 'not decided here at k = [9, 11]'. At 9 it"
              " is decided by this one map, which factors through G_9 -> G_3. At 11 it stays undecided.")


# -------------------------------------------------------------------------------- part 6: the crystal's finite subgroups
def part6():
    print("")
    print("6. The crystal (the motions of B2064, taken as G_6): elements of finite order and the points they keep")
    half = Fraction(1, 2)
    mot = {"A": (((-1, 0, 0), (0, -1, 0), (0, 0, 1)), (Fraction(0), -half, -half)),
           "B": (((-1, 0, 0), (0, 1, 0), (0, 0, -1)), (-half, half, Fraction(0))),
           "T": (((0, 0, 1), (1, 0, 0), (0, -1, 0)), (Fraction(0), Fraction(0), Fraction(0)))}
    mm = lambda x, y: tuple(tuple(sum(x[i][l] * y[l][j] for l in range(3)) for j in range(3)) for i in range(3))
    mv = lambda x, v: tuple(sum(x[i][j] * v[j] for j in range(3)) for i in range(3))
    mul = lambda f, g: (mm(f[0], g[0]), tuple(a + b for a, b in zip(mv(f[0], g[1]), f[1])))          # f after g
    one3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    ident = (one3, (Fraction(0),) * 3)
    inv = lambda f: (tuple(zip(*f[0])), tuple(-x for x in mv(tuple(zip(*f[0])), f[1])))

    def value(word):
        g = ident
        for c in word:
            g = mul(g, mot[c] if c.isupper() else inv(mot[c.upper()]))
        return g
    rel_ok = all(value(r) == ident for r in ("TAtab", "TBta", "TTTTTT"))
    # one motion for each linear part, then all shifts by whole vectors in a box
    parts, order = {one3: ident}, [one3]
    for x in order:
        for g in "ABT":
            m = mul(parts[x], mot[g])
            if m[0] not in parts:
                parts[m[0]] = (m[0], tuple(x % 1 for x in m[1]))          # shift taken in [0, 1): a whole shift away
                order.append(m[0])
    three = [value(w) for w in ("AA", "BB", "BABA")]
    shifts_whole = all(g[0] == one3 and all(x.denominator == 1 for x in g[1]) for g in three)
    sh = [[int(x) for x in g[1]] for g in three]
    basis = abs(sh[0][0] * (sh[1][1] * sh[2][2] - sh[1][2] * sh[2][1]) - sh[0][1] * (sh[1][0] * sh[2][2] - sh[1][2] * sh[2][0])
                + sh[0][2] * (sh[1][0] * sh[2][1] - sh[1][1] * sh[2][0])) == 1
    box = list(itertools.product(range(-2, 3), repeat=3))
    elements = [(m[0], tuple(a + b for a, b in zip(m[1], n))) for m in parts.values() for n in box]

    def power_order(g, limit=12):
        x = g
        for n in range(1, limit + 1):
            if x == ident:
                return n
            x = mul(x, g)
        return None
    torsion = [(g, power_order(g)) for g in elements]
    torsion = [(g, n) for g, n in torsion if n is not None and n > 1]
    orders = sorted({n for _, n in torsion})
    # the points of the cell [0, 1)^3 kept by an element of finite order that keeps one point only (1 - M invertible)
    def det3(x):
        return (x[0][0] * (x[1][1] * x[2][2] - x[1][2] * x[2][1]) - x[0][1] * (x[1][0] * x[2][2] - x[1][2] * x[2][0])
                + x[0][2] * (x[1][0] * x[2][1] - x[1][1] * x[2][0]))

    def fixed_point(g):
        d = tuple(tuple((1 if i == j else 0) - g[0][i][j] for j in range(3)) for i in range(3))
        dd = Fraction(det3(d))
        if dd == 0:
            return None
        out = []
        for j in range(3):
            dj = tuple(tuple(g[1][i] if c == j else d[i][c] for c in range(3)) for i in range(3))
            out.append(Fraction(det3(dj)) / dd)
        return tuple(out)
    special = {}
    for g, n in torsion:
        p = fixed_point(g)
        if p is not None and all(0 <= x < 1 for x in p):
            special.setdefault(p, set())
    for p in special:                                   # the whole group of the point: every element in the box keeping it
        special[p] = {g for g in elements if tuple(a + b for a, b in zip(mv(g[0], p), g[1])) == p}
    stab_orders = sorted(len(s) for s in special.values())
    cyclic = all(any(power_order(g) == len(s) for g in s) for s in special.values())
    print("   the motions obey the relators: %s; A A, B B, (B A)^2 are whole shifts: %s, and a basis of the whole shifts: %s;"
          " linear parts: %d" % (rel_ok, shifts_whole, basis, len(parts)))
    print("   the box: one motion to each linear part with its shift in [0, 1)^3, times the whole shifts with entries -2 .. 2."
          " An element that keeps a point p of the cell [0, 1)^3 has the shift p - M p, with entries between -1 and 2, so"
          " it is in the box; and every element of finite order keeps a point, which a whole shift brings into the cell.")
    print("   elements of finite order above 1 met in the box: orders %s" % orders)
    print("   points of a cell kept by an element that keeps one point only: %d; the orders of their groups: %s; each group"
          " cyclic: %s" % (len(special), stab_orders, cyclic))
    # every finite group of motions keeps a point (the mean of an orbit), and a point of a third-turn axis that is not
    # special has a group of order 3; so a finite subgroup has order 1, 2, 3 or 6 and is cyclic.
    if need(rel_ok and shifts_whole and basis and len(parts) == 24 and orders == [2, 3, 6] and stab_orders == [6] * 8 and cyclic,
            "part 6"):
        print("OWN: in the crystal the elements of finite order have order 1, 2, 3 or 6, and there are 8 special points to"
              " a cell, each with a cyclic group of order 6. So G_6 has no element of order 4 or 5: neither G_3 nor G_4"
              " goes into G_6 one to one, and no homomorphism from G_3 or G_4 to G_6 sends T to T (the second computation"
              " says the same; the first left the homomorphisms into G_6 open).")


def main():
    part1()
    part2()
    part3()
    part4()
    part5()
    part6()
    print("")
    print("every test passed: %s" % (not FAIL))
    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())
