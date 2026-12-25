"""K5, first computation: the covers of the two flat closed runs and their special points. Exact; no data.

The two groups, in the letters of the plan (a, b the two records, T once round the run):
  the tick        G1 = < a, b, T | T a T^-1 = b,     T b T^-1 = a b,       T^6 = 1 >   (crystal group 205, P a -3)
  three ticks     G3 = < a, b, T | T a T^-1 = b a b, T b T^-1 = a b b a b, T^2 = 1 >   (crystal group 61, P b c a)
as motions of R^3 (B2064, crystal_group.py, with a = its B and b = its A):
  a = (x,y,z) -> (-x-1/2, y+1/2, -z),  b = (x,y,z) -> (-x, -y-1/2, z-1/2),  T = (x,y,z) -> (z, x, -y);
for three ticks the same a and b, and T = (x,y,z) -> (-x,-y,-z), which is the tick's T done three times.

A special point of a subgroup H is a point of R^3 that is the only fixed point of an element of H that reverses
orientation; the special points of the space R^3 / H are the H-orbits of such points.

What is recomputed here, each on a line that starts with DECISIVE:
  1. the motions obey the relators; point groups of order 24 and 8; the shifts are the whole vectors;
  2. no motion of G1 whose linear part is a half turn or a mirror has a fixed point (so no subgroup has one);
  3. by counting orbits, for each of the five point groups that hold -1: the number of special points,
     (16 + 4 * number of thirds of a turn) / order, and the constant forms of even less odd degree;
  4. every subgroup up to conjugacy to a stated index (low-index enumeration from relators), each with its special
     points counted twice (cycles of the points' own groups on the cosets; orbits of fixed points in space) and its
     constant forms; how many have exactly six;
  5. the symmetries of each group (its normaliser among the affine motions, modulo the group) and which covers they keep.

The relators used for the search are the three of the group together with relators that the motions obey (the unit
shifts commute; a, b, T carry them as their linear parts say; a a, b b and a b a b are the shifts they are). With them
the presentation is the group of motions by a short argument (THOUGHT.md), and the search is fast. To index 12 the
search is also made from the three relators alone, and gives the same subgroups.

Standard library only. Run:  python3 decisive.py  [bound for the tick] [bound for three ticks]   (default 48 32)
"""
import sys
from fractions import Fraction as Fr
from itertools import product

PLANT = False          # the control's one planted error: every point above a special point is counted as special

# ----------------------------------------------------------------------------------------------- motions of R^3
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
MINUS = ((-1, 0, 0), (0, -1, 0), (0, 0, -1))
ZERO = (Fr(0), Fr(0), Fr(0))
HALF = Fr(1, 2)


def mmul(p, q):
    return tuple(tuple(sum(p[i][k] * q[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def mvec(p, v):
    return tuple(sum(p[i][k] * v[k] for k in range(3)) for i in range(3))


def det(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def trace(m):
    return m[0][0] + m[1][1] + m[2][2]


def transpose(m):
    return tuple(tuple(m[j][i] for j in range(3)) for i in range(3))


def one_minus(m):
    return tuple(tuple((1 if i == j else 0) - m[i][j] for j in range(3)) for i in range(3))


def solve3(m, v):
    """the solution x of m x = v for an invertible 3 x 3 matrix, by the adjugate; exact"""
    d = det(m)
    assert d != 0
    adj = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [k for k in range(3) if k != i]
            c = [k for k in range(3) if k != j]
            minor = m[r[0]][c[0]] * m[r[1]][c[1]] - m[r[0]][c[1]] * m[r[1]][c[0]]
            adj[j][i] = (-1) ** (i + j) * minor                     # the adjugate is the transpose of the cofactors
    return tuple(sum(Fr(adj[i][k]) * v[k] for k in range(3)) / d for i in range(3))


def minv(m):
    """the inverse of a whole matrix of determinant +-1"""
    assert det(m) in (1, -1)
    cols = [solve3(m, tuple(Fr(int(i == j)) for i in range(3))) for j in range(3)]
    out = tuple(tuple(int(cols[j][i]) for j in range(3)) for i in range(3))
    assert mmul(out, m) == I3
    return out


def mul(p, q):
    """p after q:  x -> p(q(x))"""
    return (mmul(p[0], q[0]), tuple(x + y for x, y in zip(mvec(p[0], q[1]), p[1])))


def inv(p):
    mi = minv(p[0])
    return (mi, tuple(-x for x in mvec(mi, p[1])))


def act(p, x):
    return tuple(s + t for s, t in zip(mvec(p[0], x), p[1]))


def whole(v):
    return all(Fr(x).denominator == 1 for x in v)


IDENT = (I3, ZERO)
MOTION_A = (((-1, 0, 0), (0, 1, 0), (0, 0, -1)), (-HALF, HALF, Fr(0)))        # the record a
MOTION_B = (((-1, 0, 0), (0, -1, 0), (0, 0, 1)), (Fr(0), -HALF, -HALF))        # the record b
MOTION_T = (((0, 0, 1), (1, 0, 0), (0, -1, 0)), ZERO)                          # the tick: a third of a turn, turned over
MOTION_T3 = (MINUS, ZERO)                                                      # three ticks: x -> -x

# ----------------------------------------------------------------------------------------------- words and runs
# a word is a tuple of nonzero integers: 1, 2, 3 for a, b, T and -1, -2, -3 for their inverses
LETTERS = (1, 2, 3, -1, -2, -3)


def winv(w):
    return tuple(-x for x in reversed(w))


def reduced(w):
    """freely and cyclically reduced"""
    out = []
    for k in w:
        if out and out[-1] == -k:
            out.pop()
        else:
            out.append(k)
    while len(out) > 1 and out[0] == -out[-1]:
        out = out[1:-1]
    return tuple(out)


def show(w):
    return "".join("abT"[abs(k) - 1] + ("'" if k < 0 else "") for k in w)


def psi_of_run(run):
    """the run's automorphism by the plan's rule: apply each letter's substitution, first letter first, to the images"""
    sub = {"L": {1: (1,), 2: (2, 1)}, "P": {1: (2,), 2: (1,)}}
    x, y = (1,), (2,)
    for c in run:
        x = tuple(z for g in x for z in sub[c][g])
        y = tuple(z for g in y for z in sub[c][g])
    return x, y


def relators_of_run(run, n):
    pa, pb = psi_of_run(run)
    return [(3, 1, -3) + winv(pa), (3, 2, -3) + winv(pb), (3,) * (2 * n)]


class Crystal:
    """a group of motions with shifts Z^3, given by the motions of its three generators and its relators"""

    def __init__(self, name, motions, relators):
        self.name = name
        self.relators = [tuple(r) for r in relators]
        self.gen = {1: motions[0], 2: motions[1], 3: motions[2]}
        for k in (1, 2, 3):
            self.gen[-k] = inv(self.gen[k])
        # the point group with a word for each element (breadth first), and that word's shift
        self.word = {I3: ()}
        todo = [I3]
        while todo:
            nxt = []
            for g in todo:
                for k in LETTERS:
                    h = mmul(g, self.gen[k][0])
                    if h not in self.word:
                        self.word[h] = self.word[g] + (k,)
                        nxt.append(h)
            todo = nxt
        self.point = sorted(self.word)
        self.shift = {g: self.motion(self.word[g])[1] for g in self.point}
        # words for the three unit shifts: the first found among the short words
        self.unit = {}
        seen = {IDENT: ()}
        todo = [IDENT]
        targets = {tuple(Fr(int(i == j)) for j in range(3)): i for i in range(3)}
        while len(self.unit) < 3:
            nxt = []
            for p in todo:
                for k in LETTERS:
                    q = mul(p, self.gen[k])
                    if q not in seen:
                        seen[q] = seen[p] + (k,)
                        nxt.append(q)
                        if q[0] == I3 and q[1] in targets and targets[q[1]] not in self.unit:
                            self.unit[targets[q[1]]] = seen[q]
            todo = nxt
            assert len(seen) < 200000

    def motion(self, w):
        p = IDENT
        for k in w:
            p = mul(p, self.gen[k])
        return p

    def contains(self, p):
        return p[0] in self.word and whole(x - y for x, y in zip(p[1], self.shift[p[0]]))

    def shift_word(self, lam):
        w = ()
        for i in range(3):
            w += (self.unit[i] if lam[i] >= 0 else winv(self.unit[i])) * abs(lam[i])
        return w

    def word_of(self, p):
        """a word in the generators for the motion p of the group: unit shifts first, then the point group's word"""
        assert self.contains(p)
        w = self.shift_word([int(x - y) for x, y in zip(p[1], self.shift[p[0]])]) + self.word[p[0]]
        assert self.motion(w) == p
        return w

    def shifts_are_whole(self):
        """the kernel of the map to the point group is generated by the words w x w'^-1 (w, w' the words of two
        elements of the point group, x a generator): each of them is a whole shift, and the three unit shifts are in
        the group"""
        ok = len(self.unit) == 3
        for g in self.point:
            for k in (1, 2, 3):
                h = mmul(g, self.gen[k][0])
                s = self.motion(self.word[g] + (k,) + winv(self.word[h]))
                ok = ok and s[0] == I3 and whole(s[1])
        return ok

    def extended_relators(self, lifts=((1, 1), (2, 2), (1, 2, 1, 2))):
        """relators that the motions obey, beside the group's own: the unit shifts commute; each generator carries each
        unit shift to the shift its linear part says; and each word of lifts is the shift it is"""
        extra = []
        for i in range(3):
            for j in range(i):
                extra.append(self.unit[i] + self.unit[j] + winv(self.unit[i]) + winv(self.unit[j]))
            for k in (1, 2, 3):
                img = mvec(self.gen[k][0], tuple(int(i == j) for j in range(3)))
                extra.append((k,) + self.unit[i] + (-k,) + winv(self.shift_word(img)))
        for w in lifts:
            m = self.motion(w)
            assert m[0] == I3 and whole(m[1])
            extra.append(tuple(w) + winv(self.shift_word([int(x) for x in m[1]])))
        extra = sorted({reduced(e) for e in extra} - {()}, key=lambda e: (len(e), e))
        return [e for e in extra if e not in self.relators]

    def special_kinds(self):
        """the group's own special points modulo its shifts, one for each orbit, each with its own group as words"""
        pts = set()
        for g in self.point:
            d = det(one_minus(g))
            if det(g) != -1 or d == 0:
                continue
            for lam in product(range(abs(d)), repeat=3):             # every class of whole vectors modulo (1 - g)
                v = tuple(x + y for x, y in zip(self.shift[g], lam))
                pts.add(tuple(x % 1 for x in solve3(one_minus(g), v)))
        kinds = []
        left = set(pts)
        while left:
            p = min(left)
            orbit = {tuple(x % 1 for x in act((g, self.shift[g]), p)) for g in self.point}
            left -= orbit
            p = min(orbit)
            stab = []
            for g in self.point:
                lam = tuple(x - y for x, y in zip(p, act((g, self.shift[g]), p)))
                if whole(lam):
                    stab.append((g, tuple(x + y for x, y in zip(self.shift[g], lam))))
            assert all(act(s, p) == p for s in stab)
            kinds.append({"point": p, "in a cell": len(orbit), "group": stab,
                          "words": [self.word_of(s) for s in stab]})
        return sorted(kinds, key=lambda k: k["point"])


def tick_group():
    return Crystal("the tick", (MOTION_A, MOTION_B, MOTION_T), relators_of_run("LP", 3))


def three_ticks_group():
    return Crystal("three ticks", (MOTION_A, MOTION_B, MOTION_T3), relators_of_run("LPLPLP", 1))


# ----------------------------------------------------------------------------------------------- low index
def col(k):
    """column of the coset table for the letter k: 0, 1, 2 for a, b, T and 3, 4, 5 for the inverses"""
    return k - 1 if k > 0 else 2 - k


def cinv(x):
    return x + 3 if x < 3 else x - 3


def low_index(relators, bound):
    """Every subgroup of index at most bound of < a, b, T | relators >, one from each conjugacy class, as a coset
    table: table[c][x] is the coset reached from coset c by the letter of column x; the subgroup is what keeps coset 0.
    The low-index backtrack: fill the first empty place with an old coset or a new one, draw the consequences of the relators,
    and keep a table only while no other base point gives a smaller table."""
    rel = set()
    for r in relators:
        for w in (tuple(r), winv(r)):
            for i in range(len(w)):
                rel.add(tuple(col(k) for k in w[i:] + w[:i]))
    by_first = [[w for w in sorted(rel) if w[0] == x] for x in range(6)]
    table = []
    found = []

    def define(c, x, d, trail):
        table[c][x] = d
        table[d][cinv(x)] = c
        trail.append((c, x))
        trail.append((d, cinv(x)))
        stack = [(c, x), (d, cinv(x))]
        while stack:
            c0, x0 = stack.pop()
            for w in by_first[x0]:
                f, i, n = c0, 0, len(w)
                while i < n and table[f][w[i]] >= 0:
                    f = table[f][w[i]]
                    i += 1
                if i == n:
                    if f != c0:
                        return False
                    continue
                b, j = c0, n - 1
                while j >= i and table[b][cinv(w[j])] >= 0:
                    b = table[b][cinv(w[j])]
                    j -= 1
                if j < i:
                    if f != b:
                        return False
                elif j == i:
                    table[f][w[i]] = b
                    table[b][cinv(w[i])] = f
                    trail.append((f, w[i]))
                    trail.append((b, cinv(w[i])))
                    stack.append((f, w[i]))
                    stack.append((b, cinv(w[i])))
        return True

    def undo(trail):
        for c, x in trail:
            table[c][x] = -1

    def first_in_class():
        n = len(table)
        for alpha in range(1, n):
            new_of = [-1] * n
            old_of = [-1] * n
            new_of[alpha], old_of[0], nxt = 0, alpha, 1
            decided = False
            for i in range(n):
                if old_of[i] < 0:
                    break
                row = table[old_of[i]]
                cur = table[i]
                for x in range(6):
                    if row[x] < 0 or cur[x] < 0:
                        decided = True
                        break
                    if new_of[row[x]] < 0:
                        new_of[row[x]] = nxt
                        old_of[nxt] = row[x]
                        nxt += 1
                    if new_of[row[x]] < cur[x]:
                        return False
                    if new_of[row[x]] > cur[x]:
                        decided = True
                        break
                if decided:
                    break
        return True

    def search():
        n = len(table)
        place = None
        for c in range(n):
            for x in range(6):
                if table[c][x] < 0:
                    place = (c, x)
                    break
            if place:
                break
        if place is None:
            found.append(tuple(tuple(r) for r in table))
            return
        c, x = place
        for d in range(n):
            if table[d][cinv(x)] < 0:
                trail = []
                if define(c, x, d, trail) and first_in_class():
                    search()
                undo(trail)
        if n < bound:
            table.append([-1] * 6)
            trail = []
            if define(c, x, n, trail) and first_in_class():
                search()
            undo(trail)
            table.pop()

    sys.setrecursionlimit(max(10000, sys.getrecursionlimit()))
    table.append([-1] * 6)
    search()
    return found


def standard(perms, base):
    """the coset table of a transitive action given by six permutations, renumbered from the base point in the order of
    first appearance, as bytes (the index stays below 256)"""
    n = len(perms[0])
    new_of = [-1] * n
    old_of = [base]
    new_of[base] = 0
    out = bytearray()
    i = 0
    while i < len(old_of):
        c = old_of[i]
        for x in range(6):
            d = perms[x][c]
            if new_of[d] < 0:
                new_of[d] = len(old_of)
                old_of.append(d)
            out.append(new_of[d])
        i += 1
    assert len(old_of) == n
    return bytes(out)


# ----------------------------------------------------------------------------------------------- one cover
def perms_of_table(table):
    return [tuple(row[x] for row in table) for x in range(6)]


def image(perms, w, point):
    for k in w:
        point = perms[col(k)][point]
    return point


def perm_of_word(perms, w):
    return tuple(image(perms, w, c) for c in range(len(perms[0])))


def lattice_basis(vectors):
    """a basis (three rows, echelon form) of the lattice spanned by whole vectors"""
    rows = [list(v) for v in vectors if any(v)]
    basis = []
    for c in range(3):
        while True:
            live = [r for r in rows if r[c] != 0]
            if len(live) <= 1:
                break
            live.sort(key=lambda r: abs(r[c]))
            piv = live[0]
            for r in live[1:]:
                q = r[c] // piv[c]
                for k in range(3):
                    r[k] -= q * piv[k]
            rows = [r for r in rows if any(r)]
        live = [r for r in rows if r[c] != 0]
        if live:
            piv = live[0]
            if piv[c] < 0:
                piv[:] = [-z for z in piv]
            basis.append(piv)
            rows = [r for r in rows if r is not piv]
    assert not rows
    for i in range(len(basis) - 1, -1, -1):                          # reduce the entries above each pivot
        c = next(k for k in range(3) if basis[i][k] != 0)
        for r in basis[:i]:
            q = r[c] // basis[i][c]
            for k in range(3):
                r[k] -= q * basis[i][k]
    return tuple(tuple(r) for r in basis)


TURN_NAMES = {(1, 0): "no turn", (2, 0): "one half turn", (4, 0): "three half turns",
              (3, 2): "thirds of a turn about one axis", (12, 8): "the twelve turns of the tetrahedron"}


def point_group_name(pg):
    """named by its turns, and by what else it holds: -1, or glides only"""
    turns = [g for g in pg if det(g) == 1]
    base = TURN_NAMES[(len(turns), sum(1 for g in turns if trace(g) == 0))]
    if len(turns) == len(pg):
        return "turns only: " + base
    return ("-1 and " if MINUS in pg else "glides, no -1, and ") + base


def forms_of(pg):
    """the constant forms a point group keeps, by degree: the average of the character on the forms of that degree"""
    f = [0, 0, 0, 0]
    lef = 0
    for g in pg:
        t = trace(g)
        f[0] += 1
        f[1] += t
        f[2] += (t * t - trace(mmul(g, g))) // 2
        f[3] += det(g)
        lef += det(one_minus(g))                                     # the sum over degrees with signs, in one number
    assert all(x % len(pg) == 0 for x in f)
    f = tuple(x // len(pg) for x in f)
    assert (f[0] - f[1] + f[2] - f[3]) * len(pg) == lef
    return f


def analyse(G, table, kinds):
    """everything about the cover R^3 / H, H the subgroup of G that keeps coset 0 of the table"""
    perms = perms_of_table(table)
    n = len(table)
    out = {"index": n}
    # does H hold an element that reverses orientation?  Colour the cosets by the sign of the way there.
    sign = [0] * n
    sign[0] = 1
    todo = [0]
    reverses = False
    while todo:
        c = todo.pop()
        for k in (1, 2, 3):
            d = perms[col(k)][c]
            s = sign[c] * det(G.gen[k][0])
            if sign[d] == 0:
                sign[d] = s
                todo.append(d)
            elif sign[d] != s:
                reverses = True
    out["reverses"] = reverses
    # first count: the group of each special point of G acts on the cosets; one of its orbits is one orbit of H on the
    # points of that kind, and what keeps a coset of the orbit is the group H has at such a point
    by_cycles = []
    for kind in kinds:
        sp = [perm_of_word(perms, w) for w in kind["words"]]
        left = set(range(n))
        while left:
            c = min(left)
            left -= {p[c] for p in sp}
            keep = [s for s, p in zip(kind["group"], sp) if p[c] == c]
            if PLANT or any(det(s[0]) == -1 and det(one_minus(s[0])) != 0 for s in keep):
                by_cycles.append(len(keep))
    out["special by cycles"] = sorted(by_cycles)
    # second count, in space: the shifts of H, its point group, the fixed points of its turned-over elements modulo
    # its shifts, and their orbits
    tau = [perm_of_word(perms, G.unit[i]) for i in range(3)]
    for i in range(3):
        for j in range(i):
            assert all(tau[i][tau[j][c]] == tau[j][tau[i][c]] for c in range(n)), "the unit shifts do not commute"
    label = {0: (0, 0, 0)}
    todo = [0]
    lattice_gens = []
    while todo:
        c = todo.pop()
        for i in range(3):
            d = tau[i][c]
            lab = tuple(label[c][k] + (1 if k == i else 0) for k in range(3))
            if d not in label:
                label[d] = lab
                todo.append(d)
            else:
                lattice_gens.append(tuple(x - y for x, y in zip(lab, label[d])))
    basis = lattice_basis(lattice_gens)
    assert len(basis) == 3 and abs(det(basis)) == len(label)
    out["shifts"] = basis
    out["index of the shifts"] = len(label)
    cols = transpose(basis)                                          # the basis vectors as columns

    def modulo_shifts(p):
        return tuple(x % 1 for x in solve3(cols, p))                 # coordinates in the basis of H's shifts, modulo 1

    reps = []
    for g in G.point:
        back = perm_of_word(perms, G.word[g]).index(0)               # the coset that the word of g carries to coset 0
        if back in label:
            reps.append((g, tuple(x + y for x, y in zip(G.shift[g], label[back]))))
    pg = [r[0] for r in reps]
    assert n == (len(G.point) // len(pg)) * len(label)
    for r in reps:
        assert image(perms, G.word_of(r), 0) == 0
    out["point group order"] = len(pg)
    out["point group"] = point_group_name(pg)
    pts = {}
    for g, v in reps:
        m = one_minus(g)
        if det(g) != -1 or det(m) == 0:
            continue
        # twice a shift of H is (1 - g) of a shift of H, since 2 / (1 - g) is 1 for g = -1 and 1 + g + g g for a third
        # of a turn turned over; so the eight sums of basis vectors reach every class
        assert g == MINUS or mmul(m, tuple(tuple(x + y + z for x, y, z in zip(r1, r2, r3))
                                           for r1, r2, r3 in zip(I3, g, mmul(g, g)))) == ((2, 0, 0), (0, 2, 0), (0, 0, 2))
        for k in product((0, 1), repeat=3):
            lam = tuple(sum(k[i] * basis[i][j] for i in range(3)) for j in range(3))
            p = solve3(m, tuple(x + y for x, y in zip(v, lam)))
            pts.setdefault(modulo_shifts(p), p)
    in_space = []
    left = set(pts)
    while left:
        q = min(left)
        orbit = {modulo_shifts(act(r, pts[q])) for r in reps}
        assert orbit <= set(pts)
        left -= orbit
        assert len(reps) % len(orbit) == 0
        in_space.append(len(reps) // len(orbit))
    out["special in space"] = sorted(in_space)
    # what the count of orbits (line 3) gives for this point group
    thirds = sum(1 for g in pg if det(g) == 1 and trace(g) == 0)
    out["by the point group"] = (16 + 4 * thirds) // len(pg) if MINUS in pg else 0
    out["forms"] = forms_of(pg)
    out["even less odd"] = out["forms"][0] + out["forms"][2] - out["forms"][1] - out["forms"][3]
    out["all bases"] = [standard(perms, base) for base in range(n)]
    same = sum(1 for t in out["all bases"] if t == out["all bases"][0])
    out["conjugates"] = n // same
    out["normal"] = same == n
    # the three parities of the two records are the signs that the linear part gives the three axes; they are flat
    # lines on the cover when its point group is diagonal, and as many different lines as there are different signs
    diagonal = all(g[i][j] == 0 for g in pg for i in range(3) for j in range(3) if i != j)
    out["lines"] = len({tuple(g[i][i] for g in pg) for i in range(3)}) if diagonal else 0
    out["three lines"] = out["lines"] == 3
    return out


# ----------------------------------------------------------------------------------------------- the symmetries
def signed_permutations():
    out = []
    for perm in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)):
        for signs in product((1, -1), repeat=3):
            out.append(tuple(tuple(signs[i] if perm[i] == j else 0 for j in range(3)) for i in range(3)))
    return out


def normaliser(G):
    """The affine motions n with n G n^-1 = G, one from each class modulo G. Conjugation keeps the shifts Z^3 and the
    point group, so the linear part is a whole matrix that normalises the point group: it permutes the three axes that
    the half turns keep, so it is a signed permutation. And since x -> -x is in G, twice the shift of n is whole. All
    48 * 8 candidates are tried."""
    assert G.contains((MINUS, ZERO))
    out = []
    for m in signed_permutations():
        for t in product((Fr(0), HALF), repeat=3):
            n = (m, t)
            ni = inv(n)
            if all(G.contains(mul(mul(n, G.gen[k]), ni)) and G.contains(mul(mul(ni, G.gen[k]), n)) for k in (1, 2, 3)):
                out.append(n)
    classes = []
    for n in out:
        if not any(G.contains(mul(inv(c), n)) for c in classes):
            classes.append(n)
    assert len(out) == len(classes) * len(G.point)
    return classes


def moved_perms(G, perms, n):
    """the action on the cosets of n H n^-1: a generator x acts as n^-1 x n did"""
    ni = inv(n)
    new = [None] * 6
    for k in LETTERS:
        new[col(k)] = perm_of_word(perms, G.word_of(mul(mul(ni, G.gen[k]), n)))
    return new


# ----------------------------------------------------------------------------------------------- the lines
def point_groups_with_minus(G):
    """For a subgroup H of the tick's group whose point group P holds -1: the points where an x -> -x of H sits are 8
    classes modulo the shifts of H. The identity and -1 keep all 8; a half turn or a mirror keeps none (it would fix a
    point, line 2); a third of a turn, turned over or not, acts on the 8 as an affine map of order three of
    (Z/2)^3 whose linear part keeps 2 vectors, so it keeps 2 (8 less a multiple of 3, and 0 or 2). The orbits are the
    average number of places kept."""
    turns = [g for g in G.point if det(g) == 1]
    seen = {}
    for g1 in turns:
        for g2 in turns:
            K = {I3}
            todo = [I3]
            while todo:
                h = todo.pop()
                for s in (g1, g2):
                    k = mmul(h, s)
                    if k not in K:
                        K.add(k)
                        todo.append(k)
            seen[frozenset(K)] = None
    rows = {}
    for K in seen:
        P = sorted(K | {mmul(MINUS, k) for k in K})
        kept = 0
        for g in P:
            core = g if det(g) == 1 else mmul(MINUS, g)
            if core == I3:
                kept += 8
            elif trace(core) == 0:
                lin = sum(1 for v in product((0, 1), repeat=3)
                          if all((x - y) % 2 == 0 for x, y in zip(mvec(core, v), v)))
                assert lin == 2
                kept += 2
        assert kept % len(P) == 0
        f = forms_of(P)
        key = (len(P), point_group_name(P), kept // len(P), f, f[0] + f[2] - f[1] - f[3])
        rows[key] = rows.get(key, 0) + 1
    return sorted(rows.items())


def no_fixed_point_without_minus(G):
    """the motions of G whose linear part is a half turn or a mirror: does any of them fix a point?  (g, v + whole
    vector) fixes a point exactly if v + whole vector lies in the image of 1 - g, that is, if v is whole along every
    axis that g keeps"""
    checked, bad = 0, 0
    for g in G.point:
        half_turn = det(g) == 1 and trace(g) == -1
        mirror = det(g) == -1 and trace(g) == 1
        if not (half_turn or mirror):
            continue
        checked += 1
        assert all(g[i][j] == 0 for i in range(3) for j in range(3) if i != j)
        if all(G.shift[g][i].denominator == 1 for i in range(3) if g[i][i] == 1):
            bad += 1
    return checked, bad


def survey(G, bound, relators=None):
    kinds = G.special_kinds()
    tables = low_index(G.relators + G.extended_relators() if relators is None else relators, bound)
    rows = [analyse(G, t, kinds) for t in tables]
    return kinds, tables, rows


def compute(b1, b3, alone=12):
    """the DECISIVE lines, and the faults: the tests of the computation that did not hold"""
    lines, faults, kept = [], [], {}

    def say(s):
        lines.append("DECISIVE: " + s)

    def test(ok, what):
        if not ok:
            faults.append(what)
        return ok

    G1, G3 = tick_group(), three_ticks_group()
    # 1
    for G in (G1, G3):
        ok = all(G.motion(r) == IDENT for r in G.relators)
        ext = G.extended_relators()
        ok2 = all(G.motion(r) == IDENT for r in ext)
        say("%s: relators %s; the motions obey them: %s; point group of order %d; the shifts are the whole vectors: %s"
            % (G.name, ", ".join(show(r) for r in G.relators), ok, len(G.point), G.shifts_are_whole()))
        say("%s: unit shifts along x, y, z as words: %s; %d more relators, which the motions obey: %s"
            % (G.name, ", ".join(show(G.unit[i]) for i in range(3)), len(ext), ok2))
        test(ok and ok2 and G.shifts_are_whole(), G.name + ": the motions do not obey the relators")
    inside = all(G1.contains(G3.gen[k]) for k in (1, 2, 3)) and G3.gen[3] == G1.motion((3, 3, 3))
    say("the motions of three ticks lie in the tick's group, with T equal to the tick's T done three times: %s; index %d"
        % (inside, len(G1.point) // len(G3.point)))
    test(inside, "three ticks is not inside the tick")
    for G in (G1, G3):
        kinds = G.special_kinds()
        say("%s: special points of the group itself: %d kinds, at %s, %s in a cell, own groups of order %s"
            % (G.name, len(kinds), ", ".join("(%s)" % ", ".join(str(x) for x in k["point"]) for k in kinds),
               [k["in a cell"] for k in kinds], [len(k["group"]) for k in kinds]))
        test(len(kinds) == 2, G.name + ": not two kinds of special points")
    # 2
    checked, bad = no_fixed_point_without_minus(G1)
    say("the tick: linear parts that are a half turn or a mirror: %d; of these with a motion that fixes a point: %d"
        % (checked, bad))
    test((checked, bad) == (6, 0), "a half turn or a mirror of the tick's group fixes a point")
    # 3
    say("point groups with -1 inside the tick's: order; name; how many; special points by the count of orbits; constant forms of degree 0, 1, 2, 3; even less odd")
    values = set()
    for (order, name, pts, forms, net), count in point_groups_with_minus(G1):
        say("   order %2d  %-46s x%d  special points %d  forms %s  even less odd %d"
            % (order, name, count, pts, list(forms), net))
        test(2 * net == pts, "half the special points is not the forms' count for the point group " + name)
        values.add(pts)
    say("so a subgroup of any finite index has no special point, or %s of them; six is not among these"
        % " or ".join(str(v) for v in sorted(values)))
    test(6 not in values, "six is among the values")
    # 4
    for G, bound in ((G1, b1), (G3, b3)):
        kinds, tables, rows = survey(G, bound)
        rev = [r for r in rows if r["reverses"]]
        agree = all(r["special by cycles"] == r["special in space"] for r in rows)
        euler = all(2 * r["even less odd"] == len(r["special in space"]) for r in rev)
        hist = {}
        for r in rev:
            hist[len(r["special in space"])] = hist.get(len(r["special in space"]), 0) + 1
        six = sum(1 for r in rows if len(r["special in space"]) == 6 or len(r["special by cycles"]) == 6)
        say("%s, subgroups of index at most %d up to conjugacy: %d; with an element that reverses orientation: %d"
            % (G.name, bound, len(rows), len(rev)))
        say("%s: number of special points: number of such covers: %s"
            % (G.name, ", ".join("%d: %d" % kv for kv in sorted(hist.items()))))
        say("%s: the two counts of special points agree on every cover, orders of the points' groups and all: %s"
            % (G.name, agree))
        say("%s: half the special points is the number of constant forms of even less odd degree on every reversing cover: %s"
            % (G.name, euler))
        formula = all(len(r["special in space"]) == r["by the point group"] for r in rows)
        say("%s: on every cover the number of special points is the one its point group gives in the list above (none without -1): %s"
            % (G.name, formula))
        test(formula, G.name + ": a cover whose special points are not what its point group gives")
        say("%s: covers with exactly six special points: %d" % (G.name, six))
        test(agree, G.name + ": the two counts of special points differ on some cover")
        test(euler, G.name + ": half the special points is not the forms' count on some cover")
        test(six == 0, G.name + ": a cover with six special points")
        if alone:
            few = min(alone, bound)
            t_alone = set(low_index(G.relators, few))
            t_ext = {t for t in tables if len(t) <= few}
            say("%s: to index %d the search from the three relators alone gives the same %d subgroups: %s"
                % (G.name, few, len(t_ext), t_alone == t_ext))
            test(t_alone == t_ext, G.name + ": the three relators alone give other subgroups")
        kept[G.name] = (G, kinds, tables, rows)
    # 5
    for name in (G1.name, G3.name):
        G, kinds, tables, rows = kept[name]
        N = normaliser(G)
        where = {}
        twice = False
        for i, r in enumerate(rows):
            for t in r["all bases"]:
                twice = twice or where.get(t, i) != i
                where[t] = i
        test(not twice, name + ": two of the listed subgroups are conjugate")
        for i, t in enumerate(tables):
            perms = perms_of_table(t)
            moved = [standard(moved_perms(G, perms, n), 0) for n in N]
            test(all(m in where for m in moved), name + ": a symmetry leads out of the list of covers")
            rows[i]["class kept"] = all(where.get(m) == i for m in moved)
            rows[i]["kept"] = rows[i]["normal"] and all(m == rows[i]["all bases"][0] for m in moved)
            rows[i]["images"] = len({where.get(m) for m in moved})
        say("%s: symmetries (affine motions that carry the group to itself, modulo the group): %d; of these with a linear part of order three: %d"
            % (name, len(N), sum(1 for n in N if trace(n[0]) == 0)))
        rev = [r for r in rows if r["reverses"]]
        say("%s: reversing covers that are normal and kept by every symmetry, as (index, special points, point group): %s"
            % (name, "; ".join("(%d, %d, %s)" % (r["index"], len(r["special in space"]), r["point group"])
                               for r in rev if r["kept"])))
        up = sorted((r["index"], len(r["special in space"])) for r in rev if r["class kept"])
        hist = {}
        for _, v in up:
            hist[v] = hist.get(v, 0) + 1
        say("%s: reversing covers kept up to conjugacy by every symmetry: %d of %d; by number of special points: %s"
            % (name, len(up), len(rev), ", ".join("%d: %d" % kv for kv in sorted(hist.items()))))
        three = [r for r in rev if r["three lines"]]
        with_points = [r for r in three if r["special in space"]]
        say("%s: reversing covers on which the three parities are three different flat lines: %d with special points (two each, point group -1 and three half turns) and %d with none (glides and one half turn)"
            % (name, len(with_points), len(three) - len(with_points)))
        say("%s: those with special points are at the indices %s; of all of them, kept up to conjugacy by every symmetry: at the indices %s"
            % (name, sorted({r["index"] for r in with_points}), sorted(r["index"] for r in three if r["class kept"])))
        say("%s: reversing covers by the number of different flat lines the three parities give (0: they are not lines there): %s"
            % (name, ", ".join("%d: %d" % (k, sum(1 for r in rev if r["lines"] == k)) for k in (0, 1, 2, 3))))
        test(all(len(r["special in space"]) in (0, 2) for r in three), name + ": three different lines with more than two special points")
        test(all((r["lines"], len(r["special in space"])) in ((3, 2), (2, 4), (1, 8), (0, 4), (0, 2))
                 for r in rev if r["special in space"]), name + ": lines and special points do not go together as stated")
    return lines, faults, kept


def main(argv):
    b1 = int(argv[1]) if len(argv) > 1 else 48
    b3 = int(argv[2]) if len(argv) > 2 else 32
    lines, faults, _ = compute(b1, b3)
    for s in lines:
        print(s)
    for f in faults:
        print("FAULT: " + f)
    return 2 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
