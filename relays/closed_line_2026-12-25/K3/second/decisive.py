"""K3, the second computation: the first cohomology of the group of a closed odd run, with the line's own flat bundles
as coefficients, computed without Fox calculus. Exact (whole numbers and fractions only); standard library only; no data.

The objects (the conventions of the plan).  F2 = <a, b>.  L: a -> a, b -> b a.  P: a <-> b.  F = L P.  A run is a
cyclic word in L and F with an odd number of F; psi is built by  x, y = a, b;  for each letter c (written in L and P):
x, y = subst_c(x), subst_c(y).  Gamma(run, n) = < a, b, T | T a T^-1 = psi(a), T b T^-1 = psi(b), T^(2n) = 1 >,
n = 1, 2, 3 for a run that turns the cube by nothing, a quarter, a third.

The route.  Every bundle W used here factors through one finite group G, the image of Gamma(run, n) under
g -> (S(g), e(g)): S the turn of the cube (a, b the half turns diag(1,-1,-1), diag(-1,1,-1); T the run's turn C) and
e the sign of orientation (a, b -> 1, T -> -1).  For a subgroup H of G let Gamma_H be its preimage, and let theta be
the character of G on the first rational homology of the kernel.  Then
    b1(Gamma_H) = < theta, 1_H^G >     (Shapiro's lemma),        dim H^1(Gamma; W) = < theta, chi_W >     (transfer).
Route 1: a character with rational values is a rational combination of the permutation characters 1_H^G of the cyclic
subgroups H (Artin), chi_W = sum c_H 1_H^G, so  dim H^1(Gamma; W) = sum c_H b1(Gamma_H).  b1(Gamma_H) is the corank of
the Reidemeister-Schreier relation matrix of Gamma_H: each relator is traced from each coset through the coset table and
its passages over the edges outside a spanning tree are counted.
Route 2: theta itself, as the trace of each deck transformation on the cycles of the covering graph of the kernel less
its trace on the span of the relators' cycles; then the inner product with chi_W.
The two routes share the coset table and the tracing of a word; they share no linear algebra.

    python3 decisive.py                 the lines the result rests on, each starting "DECISIVE:"; exit 0 if all hold
    python3 decisive.py --plant open    the planted error of control.py: the closing relation T^(2n) = 1 is left out
"""
import sys
from fractions import Fraction

MAX_ADDS = 6

# ---------------------------------------------------------------- words in a, b, T: tuples of 1, 2, 3 and their negatives


def inv(w):
    return tuple(-g for g in reversed(w))


def red(w):
    out = []
    for g in w:
        if out and out[-1] == -g:
            out.pop()
        else:
            out.append(g)
    return tuple(out)


SUBST = {"L": {1: (1,), 2: (2, 1)}, "P": {1: (2,), 2: (1,)}}        # L: a -> a, b -> b a.   P: a <-> b.


def subst(c, w):
    out = ()
    for g in w:
        out += SUBST[c][g] if g > 0 else inv(SUBST[c][-g])
    return red(out)


def psi(run):
    """x, y = a, b; for each letter c of the run, written in L and P: x, y = subst_c(x), subst_c(y)"""
    x, y = (1,), (2,)
    for c in run.replace("F", "LP"):
        x, y = subst(c, x), subst(c, y)
    return x, y


def show(w):
    return " ".join({1: "a", 2: "b", 3: "T", -1: "a^-1", -2: "b^-1", -3: "T^-1"}[g] for g in w) or "1"


def rotations(run):
    return [run[i:] + run[:i] for i in range(len(run))]


def runs(max_adds):
    """the cyclic words in L and F with an odd number of F, one of each class under rotation: the first in the order L < F"""
    out = []
    for size in range(1, max_adds + 1):
        for m in range(2 ** size):
            w = "".join("F" if m >> (size - 1 - i) & 1 else "L" for i in range(size))
            if w.count("F") % 2 == 1 and w == min(rotations(w), key=lambda r: r.replace("L", "0").replace("F", "1")):
                out.append(w)
    return out


# ---------------------------------------------------------------- the common point: quaternions with whole coefficients

def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def qconj(p):
    return (p[0], -p[1], -p[2], -p[3])


def qnorm(p):
    return sum(x * x for x in p)


Q1, QI, QJ, QK = (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
LIFT = {"L": (1, -1, 0, 0), "P": (0, 1, 1, 0)}       # sqrt2 times the lifts of the moves: 1 - i for L, i + j for P


def qact(u, v):
    """u v u^-1 for a whole quaternion u of any length; the result must be whole again"""
    r = qmul(qmul(u, v), qconj(u))
    n = qnorm(u)
    if any(x % n for x in r):
        return None
    return tuple(x // n for x in r)


def qword(w):
    """the common point a -> i, b -> j on a word in a, b"""
    r = Q1
    for g in w:
        r = qmul(r, {1: QI, 2: QJ, -1: qconj(QI), -2: qconj(QJ)}[g])
    return r


def moves_lift():
    """u_L i u_L^-1 = i, u_L j u_L^-1 = j i; u_P i u_P^-1 = j, u_P j u_P^-1 = i"""
    return (qact(LIFT["L"], QI) == QI and qact(LIFT["L"], QJ) == qmul(QJ, QI)
            and qact(LIFT["P"], QI) == QJ and qact(LIFT["P"], QJ) == QI)


def lift(run):
    """the lift U of the run, times a power of sqrt2. The order of the product is not assumed: both are tried and
    those that give U rho(x) U^-1 = rho(psi(x)) for x = a and b are returned, as (name of the order, U)."""
    pa, pb = psi(run)
    held = []
    for order in ("the last letter's lift on the left", "the first letter's lift on the left"):
        u = Q1
        for c in run.replace("F", "LP"):
            u = qmul(LIFT[c], u) if order.startswith("the last") else qmul(u, LIFT[c])
        if qact(u, QI) == qword(pa) and qact(u, QJ) == qword(pb):
            held.append((order, u))
    return held


def cube(u):
    """the rotation v -> u v u^-1 of the imaginary quaternions as a whole 3 x 3 matrix (columns: the images of i, j, k)"""
    cols = [qact(u, e)[1:] for e in (QI, QJ, QK)]
    return tuple(tuple(cols[c][r] for c in range(3)) for r in range(3))


TURN = {4: ("nothing", 1), 2: ("a quarter", 2), 1: ("a third", 3), 0: ("a half", None)}    # by |tr U|^2


# ---------------------------------------------------------------- small exact linear algebra

def mmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))


def ident(d):
    return tuple(tuple(1 if i == j else 0 for j in range(d)) for i in range(d))


def transpose(A):
    return tuple(zip(*A))


def scal(s, A):
    return tuple(tuple(s * x for x in row) for row in A)


def rref(rows):
    """a reduced basis of the row space over the rationals, and its pivot columns"""
    M = [[Fraction(x) for x in r] for r in rows]
    piv, rk, ncol = [], 0, len(M[0]) if M else 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        M[rk] = [x / M[rk][c] for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        piv.append(c)
        rk += 1
    return M[:rk], piv


def rank(rows):
    return len(rref(rows)[1])


def solve(columns, target):
    """the rational c with sum c_k columns[k] = target, or None; the columns must be of full rank"""
    m = len(columns)
    M = [[Fraction(columns[k][i]) for k in range(m)] + [Fraction(target[i])] for i in range(len(target))]
    R, piv = rref(M)
    if piv != list(range(m)):
        return None
    return [R[k][m] for k in range(m)]


def diagonalise(rows, ncol):
    """Z^ncol modulo the rows as a sum of cyclic groups: (the number of free generators, the orders, not yet ordered)"""
    M = [list(r) for r in rows]
    diag, t = [], 0
    while t < ncol:
        M = [r for r in M if any(r[t:])]
        if not M:
            break
        while True:
            _, i, j = min((abs(M[i][j]), i, j) for i in range(len(M)) for j in range(t, ncol) if M[i][j])
            M[0], M[i] = M[i], M[0]
            for r in M:
                r[t], r[j] = r[j], r[t]
            p, dirty = M[0][t], False
            for r in M[1:]:
                if r[t]:
                    f = r[t] // p
                    for k in range(t, ncol):
                        r[k] -= f * M[0][k]
                    dirty = dirty or bool(r[t])
            for k in range(t + 1, ncol):
                if M[0][k]:
                    f = M[0][k] // p
                    for r in M:
                        r[k] -= f * r[t]
                    dirty = dirty or bool(M[0][k])
            if not dirty:
                break
        diag.append(abs(M[0][t]))
        M = M[1:]
        t += 1
    return ncol - len(diag), [d for d in diag if d > 1]


def primary(orders):
    """the prime powers of a sum of cyclic groups, in increasing order"""
    out = []
    for d in orders:
        p = 2
        while d > 1:
            q = 1
            while d % p == 0:
                d //= p
                q *= p
            if q > 1:
                out.append(q)
            p += 1
    return sorted(out)


def invariant_factors(orders):
    """the orders d1 | d2 | ... of the same group"""
    by_prime = {}
    for q in primary(orders):
        p = next(k for k in range(2, q + 1) if q % k == 0)
        by_prime.setdefault(p, []).append(q)
    out = []
    while any(by_prime.values()):
        d = 1
        for p in by_prime:
            if by_prime[p]:
                d *= by_prime[p].pop()
        out.append(d)
    return sorted(out)


def group_text(free, orders):
    parts = ["Z"] * free + ["Z/%d" % d for d in invariant_factors(orders)]
    return " + ".join(parts) if parts else "0"


# ---------------------------------------------------------------- the group of a run and its finite image

class Run:
    """Gamma(run, n), or Gamma(run) with closing=False, together with the finite image G of g -> (S(g), e(g))"""

    def __init__(self, run, closing=True):
        self.run = run
        held = lift(run)
        if not held:
            raise ValueError("no order of the product of the lifts carries the common point over the run " + run)
        self.orders_held = [o for o, _ in held]
        u = held[0][1]
        self.tr2 = Fraction(4 * u[0] * u[0], qnorm(u))            # |tr U|^2
        self.turn, self.n = TURN[int(self.tr2)]
        self.C = cube(u)
        self.psi = psi(run)
        self.relators = [red((3, 1, -3) + inv(self.psi[0])), red((3, 2, -3) + inv(self.psi[1]))]
        self.relator_names = ["T a T^-1 = psi(a)", "T b T^-1 = psi(b)"]
        if closing and self.n:
            self.relators.append((3,) * (2 * self.n))
            self.relator_names.append("T^%d = 1" % (2 * self.n))
        Da, Db = ((1, 0, 0), (0, -1, 0), (0, 0, -1)), ((-1, 0, 0), (0, 1, 0), (0, 0, -1))
        self.phi = {1: (Da, 1), 2: (Db, 1), 3: (self.C, -1)}
        for g in (1, 2, 3):
            self.phi[-g] = (transpose(self.phi[g][0]), self.phi[g][1])
        e = (ident(3), 1)
        self.elems, self.index, self.words = [e], {e: 0}, [()]
        k = 0
        while k < len(self.elems):
            for g in (1, 2, 3):
                x = self.gmul(self.elems[k], self.phi[g])
                if x not in self.index:
                    self.index[x] = len(self.elems)
                    self.elems.append(x)
                    self.words.append(self.words[k] + (g,))
            k += 1
        self.N = len(self.elems)
        self.rmul = [{g: self.index[self.gmul(x, self.phi[g])] for g in (1, 2, 3, -1, -2, -3)} for x in self.elems]
        self.mult = [[self.walk(i, self.words[j]) for j in range(self.N)] for i in range(self.N)]
        self.image_ok = [self.walk(0, r) == 0 for r in self.relators]        # each relator dies in G

    @staticmethod
    def gmul(x, y):
        return (mmul(x[0], y[0]), x[1] * y[1])

    def walk(self, i, w):
        for g in w:
            i = self.rmul[i][g]
        return i

    # ------------------------------------------------------------ the bundles
    def kept(self):
        """the non-zero (p, q) in (Z/2)^2 with the character a -> (-1)^p, b -> (-1)^q unchanged by psi"""
        out = []
        for p, q in ((0, 1), (1, 0), (1, 1)):
            val = {1: (-1) ** p, 2: (-1) ** q, -1: (-1) ** p, -2: (-1) ** q}
            ca, cb = 1, 1
            for g in self.psi[0]:
                ca *= val[g]
            for g in self.psi[1]:
                cb *= val[g]
            if ca == val[1] and cb == val[2]:
                out.append((p, q))
        return out

    def bundles(self):
        """name -> the matrices of a, b, T"""
        one = ((1,),)
        S = {g: self.phi[g][0] for g in (1, 2, 3)}
        V = {1: S[1], 2: S[2], 3: scal(-1, S[3])}
        W = {"W0": {1: one, 2: one, 3: one}, "We": {1: one, 2: one, 3: scal(-1, one)}}
        for p, q in self.kept():
            x, y = scal((-1) ** p, one), scal((-1) ** q, one)
            W["chi(%d,%d)+" % (p, q)] = {1: x, 2: y, 3: one}
            W["chi(%d,%d)-" % (p, q)] = {1: x, 2: y, 3: scal(-1, one)}
        W["V"], W["S"] = V, S
        for p, q in self.kept():
            for name, B in (("V", V), ("S", S)):
                W["%sxchi(%d,%d)" % (name, p, q)] = {1: scal((-1) ** p, B[1]), 2: scal((-1) ** q, B[2]), 3: B[3]}
        return W

    @staticmethod
    def evaluate(B, w):
        r = ident(len(B[1]))
        for g in w:
            r = mmul(r, B[g] if g > 0 else transpose(B[-g]))
        return r

    def is_representation(self, B):
        """each matrix is orthogonal with whole entries (its inverse is its transpose); each relator must go to 1"""
        d = len(B[1])
        if not all(mmul(B[g], transpose(B[g])) == ident(d) for g in (1, 2, 3)):
            return [False] * len(self.relators)
        return [self.evaluate(B, r) == ident(d) for r in self.relators]

    def character(self, B):
        """the traces of B on the elements of G, or None if B does not factor through G"""
        vals = [self.evaluate(B, w) for w in self.words]
        if not all(vals[self.rmul[i][g]] == mmul(vals[i], B[g]) for i in range(self.N) for g in (1, 2, 3)):
            return None
        return [sum(M[i][i] for i in range(len(M))) for M in vals]

    @staticmethod
    def h0(B):
        d = len(B[1])
        return d - rank([[B[g][i][j] - (1 if i == j else 0) for j in range(d)] for g in (1, 2, 3) for i in range(d)])

    # ------------------------------------------------------------ the subgroups of G
    def closure(self, gens):
        S, frontier = {0}, [0]
        while frontier:
            new = []
            for s in frontier:
                for g in gens:
                    t = self.mult[s][g]
                    if t not in S:
                        S.add(t)
                        new.append(t)
            frontier = new
        return frozenset(S)

    def subgroup_classes(self, cyclic_only=False):
        """one subgroup of each conjugacy class: (its elements, the size of the class, whether it is cyclic)"""
        inverse = [next(h for h in range(self.N) if self.mult[g][h] == 0) for g in range(self.N)]
        cyc = {self.closure([g]) for g in range(self.N)}
        subs = set(cyc)
        while not cyclic_only:
            new = {self.closure(sorted(A | B)) for A in subs for B in subs} - subs
            if not new:
                break
            subs |= new
        reps = {}
        for H in subs:
            conj = {tuple(sorted(self.mult[self.mult[inverse[g]][h]][g] for h in H)) for g in range(self.N)}
            reps[min(conj)] = (len(conj), H in cyc)
        return [(key, size, c) for key, (size, c) in sorted(reps.items(), key=lambda kv: (len(kv[0]), kv[0]))]

    # ------------------------------------------------------------ Reidemeister-Schreier for the preimage of H
    def cosets(self, H):
        """the right cosets H g: the action of the generators on them, and the permutation character 1_H^G"""
        label, cos = {}, []
        for g in range(self.N):
            c = frozenset(self.mult[h][g] for h in H)
            if c not in label:
                label[c] = len(cos)
                cos.append(c)
        where = [None] * self.N
        for c, k in label.items():
            for g in c:
                where[g] = k
        act = [{x: where[self.rmul[min(c)][x]] for x in (1, 2, 3, -1, -2, -3)} for c in cos]
        perm = [sum(1 for c in cos if where[self.mult[min(c)][g]] == label[c]) for g in range(self.N)]
        return act, perm

    def relation_rows(self, act):
        """each relator traced from each coset: its passages over the edges (coset, generator) outside a spanning tree"""
        ncos = len(act)
        tree, seen, queue = set(), {0}, [0]
        while queue:
            c = queue.pop(0)
            for x in (1, 2, 3):
                d = act[c][x]
                if d not in seen:
                    seen.add(d)
                    tree.add((c, x))
                    queue.append(d)
                d = act[c][-x]
                if d not in seen:
                    seen.add(d)
                    tree.add((d, x))
                    queue.append(d)
        if len(seen) != ncos:
            raise ValueError("the coset graph is not connected")
        col = {}
        for c in range(ncos):
            for x in (1, 2, 3):
                if (c, x) not in tree:
                    col[(c, x)] = len(col)
        rows = []
        for c in range(ncos):
            for r in self.relators:
                v, at = [0] * len(col), c
                for g in r:
                    if g > 0:
                        if (at, g) in col:
                            v[col[(at, g)]] += 1
                        at = act[at][g]
                    else:
                        at = act[at][g]
                        if (at, -g) in col:
                            v[col[(at, -g)]] -= 1
                if at != c:
                    raise ValueError("a relator does not close up in the coset table")
                rows.append(v)
        return rows, len(col)

    def b1(self, H):
        act, perm = self.cosets(H)
        rows, ncol = self.relation_rows(act)
        return ncol - rank(rows), perm

    def abelianisation(self, H):
        """the abelianisation of the preimage of H: (free rank, orders of the cyclic summands)"""
        act, _ = self.cosets(H)
        rows, ncol = self.relation_rows(act)
        return diagonalise(rows, ncol)

    # ------------------------------------------------------------ route 1: Artin induction from the cyclic subgroups
    def by_induction(self, chars):
        cyc = self.subgroup_classes(cyclic_only=True)
        data = [self.b1(H) for H, _, _ in cyc]
        out, coeff = {}, {}
        for name, chi in chars.items():
            c = solve([perm for _, perm in data], chi)
            if c is None:
                raise ValueError("a character is not a rational combination of the cyclic permutation characters")
            val = sum(ck * b for ck, (b, _) in zip(c, data))
            if val.denominator != 1 or val < 0:
                raise ValueError("a dimension came out not a whole number")
            out[name], coeff[name] = int(val), c
        return out, [(len(H), size, b) for (H, size, _), (b, _) in zip(cyc, data)], coeff

    # ------------------------------------------------------------ route 2: the character of G on H_1 of the kernel
    def theta(self):
        """for each element of G: its trace, as a deck transformation, on the cycles of the covering graph of the
        kernel, less its trace on the span of the relators' cycles"""
        N = self.N
        edges = [(g, x) for g in range(N) for x in (1, 2, 3)]
        eidx = {e: k for k, e in enumerate(edges)}

        def trace(start, w):
            v, at = [0] * len(edges), start
            for g in w:
                if g > 0:
                    v[eidx[(at, g)]] += 1
                    at = self.rmul[at][g]
                else:
                    at = self.rmul[at][g]
                    v[eidx[(at, -g)]] -= 1
            return v, at
        tree = {(self.walk(0, self.words[g][:-1]), self.words[g][-1]) for g in range(1, N)}
        nontree = [e for e in edges if e not in tree]
        proj = [eidx[e] for e in nontree]
        cycles = []
        for (g, x) in nontree:                              # from the root to g, over the edge, and back to the root
            v, at = trace(0, self.words[g] + (x,) + inv(self.words[self.rmul[g][x]]))
            if at != 0:
                raise ValueError("a cycle does not close")
            cycles.append(v)
        rel = [trace(g, r)[0] for g in range(N) for r in self.relators]
        Rb, piv = rref([[v[k] for k in proj] for v in rel])
        lifted = []
        for row in Rb:                                      # each reduced basis row as a cycle on all the edges
            full = [Fraction(0)] * len(edges)
            for m, val in enumerate(row):
                if val:
                    for q, cval in enumerate(cycles[m]):
                        if cval:
                            full[q] += val * cval
            lifted.append(full)
        out = []
        for h in range(N):
            move = [eidx[(self.mult[h][g], x)] for (g, x) in edges]        # the deck transformation on the edges
            back = [0] * len(edges)
            for k, m in enumerate(move):
                back[m] = k
            tz = sum(cyc[back[proj[k]]] for k, cyc in enumerate(cycles))
            tb = sum(full[back[proj[piv[k]]]] for k, full in enumerate(lifted))
            out.append(Fraction(tz) - tb)
        return out

    def by_module(self, chars):
        th = self.theta()
        out = {}
        for name, chi in chars.items():
            val = sum(t * c for t, c in zip(th, chi)) / self.N
            if val.denominator != 1 or val < 0:
                raise ValueError("a multiplicity came out not a whole number")
            out[name] = int(val)
        return out, th


def study(run, closing=True, all_subgroups=True):
    G = Run(run, closing)
    res = {"run": run, "turn": G.turn, "n": G.n, "order": G.N, "orders_held": G.orders_held, "G": G}
    if G.n is None:
        return res
    res["image_ok"] = G.image_ok
    bundles = G.bundles()
    res["rep_checks"] = {name: G.is_representation(B) for name, B in bundles.items()}
    res["dropped"] = [name for name in bundles if not all(res["rep_checks"][name])]
    good = {name: B for name, B in bundles.items() if name not in res["dropped"]}
    chars = {name: G.character(B) for name, B in good.items()}
    res["through_G"] = all(c is not None for c in chars.values())
    res["dims"] = {name: len(B[1]) for name, B in good.items()}
    res["h0"] = {name: G.h0(B) for name, B in good.items()}
    res["h0_by_character"] = {name: Fraction(sum(chars[name]), G.N) for name in good}
    res["h1"], res["cyclic"], res["coefficients"] = G.by_induction(chars)
    res["h1_module"], res["theta"] = G.by_module(chars)
    res["chars"] = chars
    res["ab"] = G.abelianisation(tuple(range(G.N)))
    if all_subgroups:
        res["subgroups"] = []
        for H, size, is_cyc in G.subgroup_classes():
            b, perm = G.b1(H)
            want = sum(t * p for t, p in zip(res["theta"], perm)) / G.N
            res["subgroups"].append((len(H), size, is_cyc, b, want, G.abelianisation(H)))
    return res


def readings(res):
    """the readings as flat gauge fields, infinitesimal only: a list of (text, dimension)"""
    h = res["h1"]
    out = [("(i) the state as a flat SU(2) bundle, dim H^1(S)", h["S"]),
           ("(ii) the still SU(5) field, 24 dim H^1(W0)", 24 * h["W0"])]
    for name in h:
        if name.startswith("chi") and name.endswith("+"):
            out.append(("(iii) the sign 3 + 2 on %s, T -> 1: 12 dim H^1(W0) + 12 dim H^1(%s)" % (name[:-1], name),
                        12 * h["W0"] + 12 * h[name]))
        if name.startswith("chi") and name.endswith("-"):
            out.append(("(iii) the sign 3 + 2 on %s, T -> the sign: 12 dim H^1(W0) + 12 dim H^1(%s)" % (name[:-1], name),
                        12 * h["W0"] + 12 * h[name]))
    return out


# ---------------------------------------------------------------- the claim, as filed: what decisive.py must find again

HALF = ["LLLF", "LLFFF", "LLFLFF", "LLFFLF", "LFFFFF"]
CLAIM = {    # run: (n, the abelianisation, the non-zero dimensions of H^1; every other bundle of the run has 0)
    "F": (3, "Z/6", {"V": 1}),
    "LF": (2, "Z/2 + Z/4", {"V": 1, "chi(1,1)-": 1}),
    "LLF": (3, "Z/3 + Z/6", {"V": 1}),
    "FFF": (1, "Z/2 + Z/2 + Z/2", {"V": 3, "chi(0,1)-": 1, "chi(1,0)-": 1, "chi(1,1)-": 1,
                                   "Vxchi(0,1)": 2, "Vxchi(1,0)": 2, "Vxchi(1,1)": 2}),
    "LFFF": (2, "Z/2 + Z/12", {"V": 1, "chi(0,1)-": 1}),
    "LLLLF": (3, "Z/30", {"V": 1}),
    "LFLFF": (3, "Z/3 + Z/18", {"V": 1}),
    "FFFFF": (3, "Z/66", {"V": 1}),
    "LLLLLF": (2, "Z/2 + Z/12", {"V": 1, "chi(1,1)-": 1}),
    "LLLFFF": (2, "Z/2 + Z/20", {"V": 1, "chi(0,1)-": 1}),
    "LFLFLF": (2, "Z/2 + Z/28", {"V": 1, "chi(1,1)-": 1}),
}
BUNDLES = {1: 16, 2: 8, 3: 4}      # the number of bundles on a run, by its axis


def main(argv):
    plant = argv[argv.index("--plant") + 1] if "--plant" in argv else None
    if plant not in (None, "open"):
        print("unknown planted error: %s" % plant)
        return 3
    closing = plant != "open"
    ok = True

    def line(text, good=True):
        nonlocal ok
        ok = ok and good
        print("DECISIVE: " + text + ("" if good else "   <-- DOES NOT HOLD"))

    if plant:
        print("PLANTED ERROR: the closing relation T^(2n) = 1 is left out of every group")
    line("the lifts of the moves carry the common point: u_L = (1 - i)/sqrt2, u_P = (i + j)/sqrt2: %s" % moves_lift(),
         moves_lift())
    all_runs = runs(MAX_ADDS)
    results = [study(r, closing) for r in all_runs]
    hand = [r for r in results if r["n"]]
    half = [r["run"] for r in results if not r["n"]]
    by_turn = {t: sum(1 for r in hand if r["turn"] == t) for t in ("nothing", "a quarter", "a third")}
    line("odd runs of at most %d adds, one of each cyclic class: %d; with a hand: %d (the cube turned by nothing %d, "
         "a quarter %d, a third %d); a half turn, no hand: %d (%s)" % (
             MAX_ADDS, len(results), len(hand), by_turn["nothing"], by_turn["a quarter"], by_turn["a third"],
             len(half), " ".join(half)),
         len(results) == 16 and len(hand) == 11 and sorted(half) == sorted(HALF))
    line("the order of the product: U = (the last letter's lift) ... (the first letter's lift) on all %d runs: %s" % (
        len(results), all(r["orders_held"][0].startswith("the last") for r in results)),
        all(r["orders_held"][0].startswith("the last") for r in results))
    for r in hand:
        reps = (not r["dropped"]) and all(r["image_ok"]) and r["through_G"]
        same = r["h1"] == r["h1_module"]
        every = all(b == want for _, _, _, b, want, _ in r["subgroups"])
        h0 = all(r["h0"][k] == r["h0_by_character"][k] for k in r["h0"])
        nonzero = {k: v for k, v in r["h1"].items() if v}
        ab = group_text(*r["ab"])
        filed = CLAIM.get(r["run"])
        as_filed = filed is not None and filed == (r["n"], ab, nonzero) and len(r["h1"]) == BUNDLES[r["n"]]
        line("%-6s turn %-9s n=%d |G|=%-2d Gamma^ab = %-15s %2d bundles, all representations: %s; dim H^1 not zero: %s; "
             "the two routes agree: %s; b1 of all %d subgroup classes fits theta: %s; H^0 two ways: %s; as filed: %s" % (
                 r["run"], r["turn"], r["n"], r["order"], ab, len(r["h1"]), reps,
                 " ".join("%s=%d" % kv for kv in nonzero.items()) or "none", same, len(r["subgroups"]), every, h0,
                 as_filed),
             reps and same and every and h0 and as_filed)
    zero_everywhere = sorted({k for r in hand for k, v in r["h1"].items() if not v}
                             - {k for r in hand for k, v in r["h1"].items() if v})
    line("zero on every run that carries it: %s" % " ".join(
        sorted({"W0", "We", "S"} & set(zero_everywhere)) + ["chi+ (%d of %d)" % (
            sum(1 for r in hand for k, v in r["h1"].items() if k.endswith("+") and not v),
            sum(1 for r in hand for k in r["h1"] if k.endswith("+")))] + ["S x chi (%d of %d)" % (
                sum(1 for r in hand for k, v in r["h1"].items() if k.startswith("Sx") and not v),
                sum(1 for r in hand for k in r["h1"] if k.startswith("Sx")))]),
        all(r["h1"][k] == 0 for r in hand for k in r["h1"] if k in ("W0", "We", "S") or k.endswith("+") or k.startswith("Sx")))
    kept_dirs = {"nothing": 3, "a quarter": 1, "a third": 1}
    line("V: dim H^1 = the number of directions the run's turn keeps (3, 1, 1 for nothing, a quarter, a third) on %d of %d"
         % (sum(1 for r in hand if r["h1"]["V"] == kept_dirs[r["turn"]]), len(hand)),
         all(r["h1"]["V"] == kept_dirs[r["turn"]] for r in hand))
    minus = [(r["run"], k, v) for r in hand for k, v in r["h1"].items() if k.endswith("-")]
    line("chi-: dim H^1 = 1 on %d of the %d kept parities (%d runs keep one, FFF keeps three, the %d third turns none)" % (
        sum(1 for _, _, v in minus if v == 1), len(minus), by_turn["a quarter"], by_turn["a third"]),
        all(v == 1 for _, _, v in minus))
    h0_rule = all(r["h0"][k] == (1 if k == "W0" or k.startswith("Sx") else 0) for r in hand for k in r["h0"])
    line("H^0: dimension 1 for W0 and for S x chi on each kept parity, 0 for every other bundle, on %d of %d runs" % (
        sum(1 for r in hand if all(r["h0"][k] == (1 if k == "W0" or k.startswith("Sx") else 0) for k in r["h0"])),
        len(hand)), h0_rule)
    rd = {r["run"]: readings(r) for r in hand}
    i_zero = sum(1 for r in hand if rd[r["run"]][0][1] == 0)
    ii_zero = sum(1 for r in hand if rd[r["run"]][1][1] == 0)
    plus = [(run, d) for run in rd for t, d in rd[run] if "T -> 1" in t]
    sign = [(run, d) for run in rd for t, d in rd[run] if "T -> the sign" in t]
    line("(i) the state as a flat SU(2) bundle: dimension 0 on %d of %d runs" % (i_zero, len(hand)), i_zero == len(hand))
    line("(ii) the still SU(5) field: dimension 0 on %d of %d runs" % (ii_zero, len(hand)), ii_zero == len(hand))
    line("(iii) the sign 3 + 2 on a kept parity, T -> 1: dimension 0 on %d of %d pairs of a run and a parity" % (
        sum(1 for _, d in plus if d == 0), len(plus)), all(d == 0 for _, d in plus))
    line("(iii) the same with T -> the sign: dimension 12 on %d of %d pairs (%s)" % (
        sum(1 for _, d in sign if d == 12), len(sign),
        ", ".join("%s x %d" % (run, sum(1 for q, _ in sign if q == run)) for run in dict(sign))),
        all(d == 12 for _, d in sign))
    all_zero = [r["run"] for r in hand if all(d == 0 for _, d in rd[r["run"]])]
    line("every one of (i), (ii), (iii) is zero on: %s (the third turns, which keep no parity); not on: %s" % (
        " ".join(all_zero), " ".join(r["run"] for r in hand if r["run"] not in all_zero)),
        all_zero == [r["run"] for r in hand if r["turn"] == "a third"])
    print("RESULT: %s" % ("every line holds" if ok else "at least one line does not hold"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
