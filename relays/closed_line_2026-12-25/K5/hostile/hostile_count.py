"""K5, the hostile reader's own count (exact; standard library only; no data).

Every subgroup H of index at most a bound of the two flat groups, built from the geometry and not from a
presentation and a coset table: H is told by its point group Q (a subgroup of the point group P), its lattice M (a
sublattice of the whole vectors that Q keeps) and one shift modulo M for each element of Q.
Index = [P : Q] * [whole vectors : M].
For each H: the special points of R^3 / H counted from the definition (classes under H of the points that are the
isolated fixed point of an element of H reversing orientation), the orders of their groups, the constant forms kept,
and whether the three parity signs are three different lines. Classes under conjugation in the group, and what the
normaliser of the group among the affine motions does to them.

    python3 hostile_count.py            bounds 48 (the tick) and 32 (three ticks); writes hostile_count_out.txt
                                        (about 35 seconds)
    python3 hostile_count.py 12 12      other bounds, printed only
    python3 hostile_count.py 72 48 > hostile_count_further_out.txt      beyond the first computation's bounds
                                        (about three minutes)
"""
import itertools, pathlib, sys
from fractions import Fraction as Fr

HERE = pathlib.Path(__file__).resolve().parent
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def mm(p, q): return tuple(tuple(sum(p[i][k] * q[k][j] for k in range(3)) for j in range(3)) for i in range(3))
def mv(p, v): return tuple(sum(p[i][k] * v[k] for k in range(3)) for i in range(3))
def det(p): return (p[0][0] * (p[1][1] * p[2][2] - p[1][2] * p[2][1]) - p[0][1] * (p[1][0] * p[2][2] - p[1][2] * p[2][0])
                    + p[0][2] * (p[1][0] * p[2][1] - p[1][1] * p[2][0]))
def tr(p): return p[0][0] + p[1][1] + p[2][2]
def diag(a, b, c): return ((a, 0, 0), (0, b, 0), (0, 0, c))
def add(u, v): return tuple(x + y for x, y in zip(u, v))
MINUS = diag(-1, -1, -1)


# ---- motions: (linear part, twice the shift), so that all entries are whole numbers
def mul(g, h): return (mm(g[0], h[0]), add(g[1], mv(g[0], h[1])))
def minv(p):                                                        # inverse of a signed permutation matrix: its transpose
    return tuple(tuple(p[j][i] for j in range(3)) for i in range(3))
def inv(g): q = minv(g[0]); return (q, tuple(-x for x in mv(q, g[1])))

C = ((0, 0, 1), (1, 0, 0), (0, -1, 0))
A = (diag(-1, -1, 1), (0, -1, -1))                                   # B2064's A: (x,y,z) -> (-x, -y-1/2, z-1/2)
B = (diag(-1, 1, -1), (-1, 1, 0))                                    # B2064's B: (x,y,z) -> (-x-1/2, y+1/2, -z)
T = (C, (0, 0, 0))                                                   # (x,y,z) -> (z, x, -y)
ONE = (I3, (0, 0, 0))
def power(g, n):
    out = ONE
    for _ in range(n): out = mul(out, g)
    return out


def word(w, images):
    out = ONE
    for c in w: out = mul(out, images[c])
    return out


def run_automorphism(run):
    """the task's convention: x, y = a, b; for each letter, substitute in the current images. A = a^-1, B = b^-1."""
    def subst(letter, w):
        table = {'L': {'a': 'a', 'b': 'ba', 'A': 'A', 'B': 'AB'}, 'P': {'a': 'b', 'b': 'a', 'A': 'B', 'B': 'A'}}[letter]
        return ''.join(table[c] for c in w)
    x, y = 'a', 'b'
    for letter in run: x, y = subst(letter, x), subst(letter, y)
    return x, y


def check_relations(out):
    """the motions obey the relations of the two groups, in the task's letters: a is B2064's B, b its A."""
    a, b = B, A
    im = {'a': a, 'b': b, 'A': inv(a), 'B': inv(b)}
    for name, run, t, n in (('the tick, axis 3', 'LP', T, 3), ('three ticks, no axis', 'LPLPLP', power(T, 3), 1)):
        pa, pb = run_automorphism(run)
        ok = (mul(mul(t, a), inv(t)) == word(pa, im), mul(mul(t, b), inv(t)) == word(pb, im), power(t, 2 * n) == ONE)
        out.append('%s: psi(a) = %s, psi(b) = %s; T a T^-1 = psi(a): %s; T b T^-1 = psi(b): %s; T^%d = 1: %s'
                   % (name, pa, pb, ok[0], ok[1], 2 * n, ok[2]))
        assert all(ok)
    l = mul(mul(a, b), mul(inv(a), inv(b)))
    out.append('the loop l = a b a^-1 b^-1 is the shift %s (in whole cells); T l T^-1 = l^-1: %s'
               % (str(tuple(x // 2 for x in l[1])), mul(mul(T, l), inv(T)) == inv(l)))
    assert l[0] == I3 and mul(mul(T, l), inv(T)) == inv(l)
    return tuple(x // 2 for x in l[1])


# ---- lattices in Hermite normal form (rows are a basis, upper triangular)
def hnf(rows):
    work = [list(r) for r in rows]; basis = []
    for col in range(3):
        while True:
            nz = sorted((r for r in work if r[col] != 0), key=lambda r: abs(r[col]))
            if len(nz) <= 1: break
            p = nz[0]
            for r in nz[1:]:
                k = r[col] // p[col]
                for j in range(3): r[j] -= k * p[j]
        p = nz[0]
        if p[col] < 0: p[:] = [-x for x in p]
        basis.append(p); work = [r for r in work if r is not p]
    for i in (1, 2):
        for k in range(i):
            f = basis[k][i] // basis[i][i]
            for j in range(3): basis[k][j] -= f * basis[i][j]
    return tuple(tuple(r) for r in basis)


def reduce_mod(v, h, scale=1):
    """v modulo the lattice scale * h; entries may be fractions"""
    v = list(v)
    for i in range(3):
        k = v[i] // (scale * h[i][i])
        if k:
            for j in range(i, 3): v[j] -= k * scale * h[i][j]
    return tuple(v)


def lattices(index):
    for a in range(1, index + 1):
        if index % a: continue
        for d in range(1, index // a + 1):
            if (index // a) % d: continue
            f = index // a // d
            for b in range(d):
                for c in range(f):
                    for e in range(f): yield ((a, b, c), (0, d, e), (0, 0, f))


def lattice_reps(h): return [(x, y, z) for x in range(h[0][0]) for y in range(h[1][1]) for z in range(h[2][2])]
def fmt(h): return '[' + ' | '.join(' '.join(str(x) for x in r) for r in h) + ']'


def closure_matrices(gs):
    S = {I3}; todo = [I3]
    while todo:
        g = todo.pop()
        for h in gs:
            x = mm(g, h)
            if x not in S: S.add(x); todo.append(x)
    return frozenset(S)


# ---- the group: point group, one motion over each of its elements
class Flat:
    def __init__(self, name, gens):
        self.name, self.gens = name, gens
        cl = {I3: (0, 0, 0)}; todo = [ONE]; full = {ONE}
        while todo:                                                 # the group modulo the whole vectors
            g = todo.pop()
            for h in gens:
                k = mul(g, h); k = (k[0], tuple(x % 2 for x in k[1]))
                if k not in full: full.add(k); todo.append(k); cl.setdefault(k[0], k[1])
        self.P = sorted(cl); self.base = cl
        assert len(full) == len(self.P), 'a shift of the group is not a whole vector'
        self.subgroups = {}
        for k in (0, 1, 2, 3):
            for gs in itertools.combinations(self.P, k): self.subgroups.setdefault(closure_matrices(gs), gs)

    def contains(self, g):
        return g[0] in self.base and all((x - y) % 2 == 0 for x, y in zip(g[1], self.base[g[0]]))

    def whole_vectors_inside(self):
        """each unit shift as a word in the generators, found by search: so the lattice is all of the whole vectors"""
        want = {(2, 0, 0): None, (0, 2, 0): None, (0, 0, 2): None}
        layer = {ONE: ''}; letters = 'xyz'[:len(self.gens)]
        for _ in range(8):
            new = {}
            for g, w in layer.items():
                for c, h in zip(letters, self.gens):
                    k = mul(g, h)
                    if k not in new: new[k] = w + c
                    if k[0] == I3 and k[1] in want and want[k[1]] is None: want[k[1]] = w + c
            layer = new
            if all(v is not None for v in want.values()): break
        return want

    def normaliser(self):
        """affine motions n with n G n^-1 = G: the linear part keeps the whole vectors and permutes the axes of the
        half turns, so it is a signed permutation; -1 is in G, so twice the shift is whole. All 48 * 8 are tried."""
        found = []
        for perm in itertools.permutations(range(3)):
            for signs in itertools.product((1, -1), repeat=3):
                m = tuple(tuple(signs[i] if perm[i] == j else 0 for j in range(3)) for i in range(3))
                for t in itertools.product((0, 1), repeat=3):
                    n = (m, t); ni = inv(n)
                    if all(self.contains(mul(mul(n, g), ni)) and self.contains(mul(mul(ni, g), n)) for g in self.gens): found.append(n)
        reps = []
        for n in found:
            if not any(self.contains(mul(inv(c), n)) for c in reps): reps.append(n)
        assert len(found) == len(reps) * len(self.P)
        return reps

    def all_subgroups(self, bound):
        """every subgroup of index at most bound: (index, lattice, frozenset of (linear part, twice the shift modulo 2 M))"""
        out = set()
        for Q, gs in self.subgroups.items():
            r = len(self.P) // len(Q); sizes = [len(closure_matrices(gs[:i + 1])) for i in range(len(gs))]
            for m in range(1, bound // r + 1):
                for h in lattices(m):
                    if any(reduce_mod(mv(q, row), h) != (0, 0, 0) for q in gs for row in h): continue
                    reps = lattice_reps(h)
                    def grow(i, chosen):
                        if i == len(gs):
                            yield self._closure(chosen, h, len(Q)); return
                        q = gs[i]
                        for t in reps:
                            g = (q, reduce_mod(add(self.base[q], tuple(2 * x for x in t)), h, 2))
                            if self._closure(chosen + [g], h, sizes[i]) is not None: yield from grow(i + 1, chosen + [g])
                    for S in grow(0, []):
                        assert S is not None and len(S) == len(Q)
                        out.add((r * m, h, S))
        return sorted(out, key=key)

    @staticmethod
    def _closure(start, h, cap):
        S = {ONE}; todo = [ONE]
        while todo:
            g = todo.pop()
            for s in start:
                k = mul(g, s); k = (k[0], reduce_mod(k[1], h, 2))
                if k not in S:
                    S.add(k); todo.append(k)
                    if len(S) > cap: return None
        return frozenset(S) if len(S) == cap else None

    @staticmethod
    def conj(H, g):
        index, h, S = H; gi = inv(g)
        h2 = hnf([mv(g[0], row) for row in h])
        return (index, h2, frozenset((k[0], reduce_mod(k[1], h2, 2)) for k in (mul(mul(g, s), gi) for s in S)))


def key(H): return (H[0], H[1], sorted(H[2]))


def classes(subs, gens):
    """orbits of the list under conjugation by the generators (a finite set, so orbits of the group they generate);
    returns for each subgroup the least member of its orbit"""
    parent = {H: H for H in subs}
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for H in subs:
        for g in gens:
            K = Flat.conj(H, g); assert K in parent, 'conjugation left the list'
            a, b = find(H), find(K)
            if a != b:
                if key(a) < key(b): parent[b] = a
                else: parent[a] = b
    return {H: find(H) for H in subs}


# ---- what is counted on one subgroup
def point_group_name(Q):
    n = len(Q); has_inv = MINUS in Q; rev = any(det(q) == -1 for q in Q)
    return {1: '1', 2: '-1' if has_inv else ('m' if rev else '2'), 3: '3', 4: '2/m' if has_inv else ('mm2' if rev else '222'),
            6: '-3', 8: 'mmm', 12: '23', 24: 'm-3'}[n]


def cof(N, i, j):
    r = [k for k in range(3) if k != i]; c = [k for k in range(3) if k != j]
    return (-1) ** (i + j) * (N[r[0]][c[0]] * N[r[1]][c[1]] - N[r[0]][c[1]] * N[r[1]][c[0]])


def special_points(H):
    """from the definition. Returns the sorted list of the orders of the groups of the special points of R^3 / H."""
    index, h, S = H; pts = set()
    for q, v in S:
        N = tuple(tuple((1 if i == j else 0) - q[i][j] for j in range(3)) for i in range(3)); dN = det(N)
        if det(q) != -1 or dN == 0: continue                         # reverses orientation, and the fixed point is alone
        ninv = tuple(tuple(Fr(cof(N, j, i), dN) for j in range(3)) for i in range(3))
        # classes of M modulo (1 - q) M: if q q q = -1 then (1 - q)(1 + q + q q) = 2, so the sums of basis vectors reach all
        span = 2 if mm(q, mm(q, q)) == MINUS else abs(dN)
        for c in itertools.product(range(span), repeat=3):
            m = tuple(sum(c[k] * h[k][j] for k in range(3)) for j in range(3))
            w = tuple(Fr(v[j], 2) + m[j] for j in range(3))
            p = tuple(sum(ninv[i][j] * w[j] for j in range(3)) for i in range(3))
            assert tuple(sum(q[i][j] * p[j] for j in range(3)) + w[i] for i in range(3)) == p
            pts.add(reduce_mod(p, h))
    orders = []; left = set(pts); CYCLIC[0] = True
    while left:
        p = next(iter(left)); orb = set(); stab = []
        for q, v in S:
            x = reduce_mod(tuple(sum(q[i][j] * p[j] for j in range(3)) + Fr(v[i], 2) for i in range(3)), h)
            orb.add(x)
            if x == p: stab.append(q)
        assert orb <= pts and len(stab) * len(orb) == len(S)
        left -= orb; orders.append(len(stab))
        CYCLIC[0] = CYCLIC[0] and any(order(q) == len(stab) for q in stab)
    return sorted(orders)
CYCLIC = [True]                                                      # set by special_points: every point's group has a generator
def order(q):
    k, x = 1, q
    while x != I3: x = mm(x, q); k += 1
    return k


def constant_forms(Q):
    """dimensions of the constant forms of degree 0, 1, 2, 3 kept by the point group: the average of the characters"""
    s = [0, 0, 0, 0]
    for q in Q:
        t = tr(q); s[0] += 1; s[1] += t; s[2] += (t * t - tr(mm(q, q))) // 2; s[3] += det(q)
    assert all(x % len(Q) == 0 for x in s)
    return [x // len(Q) for x in s]


def lines(Q):
    """how many different sign characters the three diagonal entries give on Q; 0 if Q is not diagonal"""
    if any(q[i][j] for q in Q for i in range(3) for j in range(3) if i != j): return 0
    return len({tuple(q[i][i] for q in sorted(Q)) for i in range(3)})


def by_formula(Q):
    """section 0, E2: (8 + 2 * elements of order 3) / |Q+| if -1 is in Q, else 0; no half turn fixes a centre"""
    if MINUS not in Q: return 0
    plus = [q for q in Q if det(q) == 1]
    return Fr(8 + 2 * sum(1 for q in plus if tr(q) == 0), len(plus))


def report(G, bound, out, loop):
    out.append('')
    out.append('== %s ==' % G.name)
    out.append('point group of order %d; its subgroups: %d' % (len(G.P), len(G.subgroups)))
    w = G.whole_vectors_inside(); assert all(v is not None for v in w.values())
    out.append('the three unit shifts lie in the group (words in the generators, in the order given): %s'
               % ', '.join('%s by %s' % (str(tuple(x // 2 for x in k)), w[k]) for k in sorted(w, reverse=True)))
    kinds = {}
    for q in G.P:
        if det(q) == -1:
            k = 'x -> -x' if q == MINUS else ('a mirror' if tr(q) == 1 else 'a third of a turn turned over')
            kinds[k] = kinds.get(k, 0) + 1
    out.append('linear parts that reverse orientation: %s; a fixed point alone only for the first and the last kind'
               % ', '.join('%s: %d' % kv for kv in sorted(kinds.items())))
    screw = all(q[i][i] != 1 or v[i] % 2 == 1 for q, v in G.base.items() if det(q) == 1 and tr(q) == -1 for i in range(3))
    out.append('every element whose linear part is a half turn moves along its axis by an odd number of half cells: %s' % screw)
    assert screw
    glides = []
    for q in G.P:
        if det(q) == -1 and tr(q) == 1:
            i = next(k for k in range(3) if q[k][k] == -1)
            glides.append('across %s a glide by half a cell along %s' % ('xyz'[i], ' and '.join('xyz'[j] for j in range(3) if j != i and G.base[q][j] % 2) or 'nothing (a mirror)'))
    out.append('every element whose linear part is a mirror: %s' % '; '.join(sorted(glides)))
    N = G.normaliser()
    out.append('symmetries (affine motions that carry the group to itself, modulo the group): %d; with a linear part of order three: %d'
               % (len(N), sum(1 for n in N if tr(n[0]) == 0)))
    subs = G.all_subgroups(bound)
    cls = classes(subs, G.gens); reps = sorted(set(cls.values()), key=key); size = {}
    for H in subs: size[cls[H]] = size.get(cls[H], 0) + 1
    out.append('subgroups of index at most %d: %d; up to conjugacy: %d' % (bound, len(subs), len(reps)))
    out.append('TABLE (same columns as the first computation\'s TABLE 1)')
    out.append('  index   all  reversing     0     2     4     8   six')
    table = {}; info = {}; values = set(); bad_forms = bad_formula = 0; cyclic = True
    for rep in reps:
        index, h, S = rep; Q = frozenset(q for q, _ in S); row = table.setdefault(index, [0, 0, 0, 0, 0, 0, 0]); row[0] += 1
        rev = any(det(q) == -1 for q in Q); sp = special_points(rep); n = len(sp); f = constant_forms(Q); cyclic = cyclic and CYCLIC[0]
        info[rep] = {'rev': rev, 'sp': sp, 'Q': Q, 'pg': point_group_name(Q), 'forms': f, 'lines': lines(Q)}
        if by_formula(Q) != n: bad_formula += 1
        if not rev:
            assert n == 0; continue
        row[1] += 1; values.add(n); row[2 + (0, 2, 4, 8, 6).index(n)] += 1
        if 2 * (f[0] + f[2] - f[1] - f[3]) != n: bad_forms += 1
    tot = [0] * 7
    for index in sorted(table):
        out.append('  %5d %5d %10d %5d %5d %5d %5d %5d' % (index, *table[index])); tot = [x + y for x, y in zip(tot, table[index])]
    out.append('  total %5d %10d %5d %5d %5d %5d %5d' % tuple(tot))
    out.append('numbers of special points met on reversing covers: %s; covers with exactly six: %d' % (sorted(values), tot[6]))
    out.append('reversing covers where twice (even less odd constant forms) is not the number of special points: %d' % bad_forms)
    out.append('covers where (8 + 2 * thirds of a turn) / (number of turns), or 0 without -1, is not the number counted from the definition: %d' % bad_formula)
    out.append('the group of every special point of every cover is cyclic (generated by x -> -x, or by a third of a turn turned over): %s' % cyclic)
    assert tot[6] == 0 and bad_forms == 0 and bad_formula == 0 and cyclic
    out.append('reversing covers by point group: special points | orders of their groups | constant forms of degree 0,1,2,3 | different lines (0: not lines) | covers')
    pat = {}
    for rep in reps:
        d = info[rep]
        if d['rev']: k = (d['pg'], len(d['sp']), tuple(d['sp']), tuple(d['forms']), d['lines']); pat[k] = pat.get(k, 0) + 1
    for k in sorted(pat): out.append('  %-4s | %d | %s | %s | %d | %d' % (k[0], k[1], list(k[2]), list(k[3]), k[4], pat[k]))
    revs = [r for r in reps if info[r]['rev']]
    out.append('reversing covers by the number of different lines the three parities give: %s'
               % ', '.join('%d: %d' % (k, sum(1 for r in revs if info[r]['lines'] == k)) for k in (0, 1, 2, 3)))
    # the symmetries
    kept_class = {r: all(cls[Flat.conj(r, n)] == r for n in N) for r in reps}
    kept_itself = {r: size[r] == 1 and all(Flat.conj(r, n) == r for n in N) for r in reps}
    up = [r for r in revs if kept_class[r]]; hist = {}
    for r in up: hist[len(info[r]['sp'])] = hist.get(len(info[r]['sp']), 0) + 1
    out.append('reversing covers kept up to conjugacy by every symmetry: %d of %d; by number of special points: %s'
               % (len(up), len(revs), ', '.join('%d: %d' % kv for kv in sorted(hist.items()))))
    out.append('reversing covers that are normal and kept by every symmetry, as (index, special points, point group): %s'
               % '; '.join('(%d, %d, %s)' % (r[0], len(info[r]['sp']), info[r]['pg']) for r in revs if kept_itself[r]))
    least = {}
    for r in revs:
        if kept_class[r] and info[r]['sp']: least.setdefault(len(info[r]['sp']), []).append(r)
    for n in sorted(least):
        i0 = min(r[0] for r in least[n]); here = [r for r in least[n] if r[0] == i0]
        out.append('  kept up to conjugacy, %d special points: least index %d, %d cover(s) there: %s' % (n, i0, len(here),
                   '; '.join('%s, %d conjugates, shifts %s' % (info[r]['pg'], size[r], fmt(r[1])) for r in here)))
    if len(up) <= 12:
        for r in up: out.append('  kept up to conjugacy: index %d, special points %d, %s, %d conjugates, shifts %s'
                                % (r[0], len(info[r]['sp']), info[r]['pg'], size[r], fmt(r[1])))
    # three different lines with special points
    three = [r for r in revs if info[r]['lines'] == 3 and info[r]['sp']]
    diagonal_odd = all(all(r[1][i][j] == 0 for i in range(3) for j in range(3) if i != j) and all(r[1][i][i] % 2 for i in range(3)) for r in three)
    out.append('covers with special points and three different lines: %d, all with point group mmm and two special points: %s; '
               'their shifts are odd multiples of the unit shifts: %s; kept up to conjugacy by every symmetry: at the indices %s'
               % (len(three), all(info[r]['pg'] == 'mmm' and len(info[r]['sp']) == 2 for r in three), diagonal_odd,
                  sorted(r[0] for r in three if kept_class[r])))
    # the subgroup that T and the unit shifts generate
    t = G.gens[2]; HT = (len(G.P) // order(t[0]), I3, Flat._closure([(t[0], tuple(x % 2 for x in t[1]))], I3, order(t[0])))
    r = cls[HT]
    out.append('the subgroup generated by T and the unit shifts: index %d, point group %s, special points %d with groups of order %s, '
               '%d conjugates, the only cover of its index: %s, kept up to conjugacy by every symmetry: %s'
               % (r[0], info[r]['pg'], len(info[r]['sp']), info[r]['sp'], size[r], table[r[0]][0] == 1, kept_class[r]))
    # the lattice that the conjugates of the loop l span, with one x -> -x
    hl = hnf([mv(q, loop) for q in G.P])
    mine = [r for r in reps if r[1] == hl and info[r]['pg'] == '-1']
    out.append('the conjugates of the loop l span the shifts %s, of index %d in the whole vectors; covers that are these shifts and one x -> -x: %d'
               % (fmt(hl), det(hl), len(mine)) + (' (index %d, %d special points, %d conjugates, kept up to conjugacy by every symmetry: %s)'
                  % (mine[0][0], len(info[mine[0]]['sp']), size[mine[0]], kept_class[mine[0]]) if len(mine) == 1 else ' (beyond the bound)' if not mine else ''))
    return subs, reps, info


def controls(out):
    """two flat groups that are covers of neither closed run. The same counter must return six there."""
    out.append('')
    out.append('== controls: the counter on two groups that are not covers of either closed run ==')
    h = hnf([(1, 1, 0), (2, 0, 0), (0, 2, 0), (0, 0, 2)])              # coordinates doubled: the lattice of (1/2,1/2,0), (1,0,0), (0,1,0), (0,0,1)
    Q = closure_matrices([MINUS, diag(-1, 1, -1)])
    six = ((1, -1, 0), (1, 0, 0), (0, 0, 1))                         # a sixth of a turn in a hexagonal basis
    Q6 = closure_matrices([mm(MINUS, six)])
    for name, lat, grp in (('C 2/m (a true half turn through centres)', h, Q), ('P -6 (a sixth of a turn turned over)', I3, Q6)):
        sp = special_points((1, lat, frozenset((q, (0, 0, 0)) for q in grp))); f = constant_forms(grp)
        out.append('%s: special points %d, groups of order %s; constant forms %s, even less odd %d'
                   % (name, len(sp), sp, f, f[0] + f[2] - f[1] - f[3]))
        assert len(sp) == 6 and f[0] + f[2] - f[1] - f[3] == 2
    out.append('so the counter can return six, and there half the special points (3) is not even less odd (2)')


def main(b1, b3):
    out = ['K5, the hostile reader: subgroups of index at most %d (the tick) and %d (three ticks), from the geometry' % (b1, b3)]
    loop = check_relations(out)
    tick = Flat('the tick', [A, B, T])
    three = Flat('three ticks', [A, B, power(T, 3)])
    res = {}
    for G, bound in ((tick, b1), (three, b3)): res[G.name] = report(G, bound, out, loop)
    sub3 = [H for H in res[tick.name][0] if H[0] == 3 and len(H[2]) == 8]
    out.append('')
    out.append('subgroups of index 3 of the tick\'s group with point group of order 8: %d; it is the group of three ticks: %s'
               % (len(sub3), len(sub3) == 1 and sub3[0][1] == I3 and all((q, tuple(x % 2 for x in v)) in sub3[0][2] for q, v in (A, B, power(T, 3)))))
    controls(out)
    return out


if __name__ == '__main__':
    b1 = int(sys.argv[1]) if len(sys.argv) > 1 else 48
    b3 = int(sys.argv[2]) if len(sys.argv) > 2 else 32
    text = '\n'.join(main(b1, b3)) + '\n'
    if len(sys.argv) == 1: (HERE / 'hostile_count_out.txt').write_text(text)
    sys.stdout.write(text)
