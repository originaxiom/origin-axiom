"""B2085, section 3: which sets of the changes that stand does EVERY change that stands take into itself, and which does every ORDINARY one (even; SU(N) is among them) take into itself?
The letters' changes: maps t_a -> f_a of N anticommuting letters, all of them or those without a divergence;
a place's changes: one copy of the letters' algebra, on which the letters' changes act (the places' among themselves commute).  Everything is a matrix modulo a prime; a rank found there is a rank, so 'fills everything'
is proved, and that a smaller set is all there is is seen by its being taken into itself.   python3 taken_into_itself.py [N ...]"""
import sys
from math import comb
import numpy as np
P = 32003
bits = lambda a: bin(int(a)).count('1')
def sgn(a, b): return -1 if sum(bits(a >> (i + 1)) for i in range(12) if b >> i & 1) % 2 else 1
class Letters:
    def __init__(s, n):
        s.n, s.m = n, 1 << n
        s.L = {(i, a): s.unit(i, a) for i in range(n) for a in range(s.m)}                    # t_i -> monomial a, as a matrix on the letters' algebra
    def unit(s, i, a):
        M = np.zeros((s.m, s.m), dtype=np.int64)
        for b in range(s.m):
            if b >> i & 1 and not a & (b ^ 1 << i): c = b ^ 1 << i; M[a | c, b] = (-1)**bits(b & ((1 << i) - 1))*sgn(a, c)
        return M
    def changes(s, measure):
        """a basis, each member with one weight, as lists (letter, monomial, coefficient)"""
        B = [[(i, a, 1)] for a in range(s.m) for i in range(s.n) if not measure or not a >> i & 1]
        if measure:                                                                          # t_i -> t_i g less t_j -> t_j g
            for g in range(s.m):
                free = [i for i in range(s.n) if not g >> i & 1]; B += [[(i, g | 1 << i, sgn(1 << i, g)), (j, g | 1 << j, -sgn(1 << j, g))] for i, j in zip(free, free[1:])]
        return B
    def vec(s, D):
        v = np.zeros(s.n*s.m, dtype=np.int64)
        for i, a, c in D: v[i*s.m + a] += c
        return v % P
    def on_letters(s, D): return sum(c*s.L[i, a] for i, a, c in D) % P
    def on_changes(s, D):
        """[D, .]: E = (t_j -> b) goes to t_i -> delta_ij D(b) - (-1)^{DE} E(D's i-th row)"""
        M = np.zeros((s.n*s.m, s.n*s.m), dtype=np.int64); O = s.on_letters(D); pd = (bits(D[0][1]) + 1) % 2
        for j in range(s.n): M[j*s.m:(j + 1)*s.m, j*s.m:(j + 1)*s.m] += O
        for j in range(s.n):
            for b in range(s.m):
                e = (-1)**(pd*((bits(b) + 1) % 2)); E = s.L[j, b]
                for i, a, c in D: M[i*s.m:(i + 1)*s.m, j*s.m + b] -= e*c*E[:, a]
        return M % P
def fills(start, ops, members=False):
    """the dimension of the least set that holds the start and that every matrix takes into itself: each new member is sent through all the matrices once, and what is new of it is kept (reduced rows; products of
    whole numbers far below 2^53, so exact in floating point)"""
    n = len(start); ops = ops.reshape(-1, n).astype(float); B, piv, k = np.zeros((0, n)), [], 0; Y = (start % P).astype(float)[None, :]
    while True:
        while Y.any() and len(piv) < n:
            r, c = np.argwhere(Y)[0]; x = Y[r]*pow(int(Y[r, c]), P - 2, P) % P
            Y = (Y - np.outer(Y[:, c], x)) % P; Y = Y[Y.any(axis=1)]; B = np.vstack([(B - np.outer(B[:, c], x)) % P, x]); piv.append(c)
        if k == len(piv) or len(piv) == n: return piv if members else len(piv)
        Y = (ops @ B[k] % P).reshape(-1, n); Y = (Y - Y[:, piv] @ B) % P; Y = Y[Y.any(axis=1)]; k += 1
def table(n, measure):
    """(what the letters' changes are in number; what one place's changes fill, from a product of k = 0 .. n letters; what a change of the letters fills, from one of each kind)"""
    s = Letters(n); W = s.changes(measure); gens = [D for D in W if bits(D[0][1]) <= 2]
    one = np.array([s.on_letters(D) for D in W]); place = [fills(np.eye(s.m, dtype=np.int64)[(1 << k) - 1], one) for k in range(n + 1)]
    two = np.array([s.on_changes(D) for D in gens]); starts = {}
    for D in W: starts.setdefault(max(bits(a) for _, a, _ in D), s.vec(D))
    if not measure:                                                                          # the part with a divergence: every letter times one and the same thing
        for k in range(n): g = (1 << k) - 1; starts['every letter times a product of %d' % k] = s.vec([(i, g | 1 << i, sgn(1 << i, g)) for i in range(n) if not g >> i & 1])
    return len(W), place, {k: fills(v, two) for k, v in starts.items()}
def matrices(s, D=(), F=()):
    """on the letters' changes and three places' together: the letters' changes D, and (place p goes to the product f) for f in F, which take E = (t_j -> b) up to a sign to E(f) at the place p"""
    n, m = s.n, s.m; c, out = n*m, []
    for d in D:
        M = np.zeros((c + 3*m,)*2, dtype=np.int64); M[:c, :c] = s.on_changes(d); O = s.on_letters(d)
        for p in range(3): M[c + p*m:c + (p + 1)*m, c + p*m:c + (p + 1)*m] = O
        out.append(M)
    for p in range(3):
        for f in F:
            M = np.zeros((c + 3*m,)*2, dtype=np.int64)
            for j in range(n):
                for b in range(m): M[c + p*m:c + (p + 1)*m, j*m + b] = -(-1)**(((bits(f) + 1) % 2)*((bits(b) + 1) % 2))*s.L[j, b][:, f]
            out.append(M % P)
    return np.array(out)
def whole(n, measure):
    """every change: what is filled by a change with a part that moves a letter and any places' parts, and by a product of two letters on any one direction, a mixture of the three places"""
    s = Letters(n); W = s.changes(measure); c, m = n*s.m, s.m; ops = matrices(s, [D for D in W if bits(D[0][1]) <= 2], range(m))
    r = np.random.default_rng(5); a = r.integers(0, P, c + 3*m); a[:c] = s.vec(W[-1]); b = np.zeros(c + 3*m, dtype=np.int64); b[[c + p*m + 3 for p in range(3)]] = r.integers(1, P, 3); return [fills(a, ops), fills(b, ops)]
def ordinary(n=5, measure=True):
    """the even changes alone: for each odd piece what it brings with it, as {('letter' or 'place', number of letters it goes to): dimension}.  A letter's pieces are those with no divergence, 's', and if the measure is not kept those with one, 't'"""
    s = Letters(n); m = s.m; c = n*m; ops = matrices(s, [D for D in s.changes(measure) if bits(D[0][1]) % 2], [f for f in range(m) if bits(f) % 2]); r = np.random.default_rng(6); starts, out = {}, {}
    for k in range(0, n + 1, 2):
        v = np.zeros(c + 3*m, dtype=np.int64)
        if k < n: v[((1 << k) - 1) << 1] = 1; starts['letter', k, 's'] = v.copy()              # the first letter goes to a product of k others
        if k > 0 and not measure: v[:] = 0; g = (1 << (k - 1)) - 1; v[:c] = s.vec([(i, g | 1 << i, sgn(1 << i, g)) for i in range(n) if not g >> i & 1]); starts['letter', k, 't'] = v.copy()
        v[:] = 0; v[[c + p*m + (1 << k) - 1 for p in range(3)]] = r.integers(1, P, 3); starts['place', k, ''] = v   # a mixture of the three places goes to a product of k letters
    for name, v in starts.items():
        got = {}
        for q in fills(v, ops, True): key = ('letter' if q < c else 'place', bits(q % m)); got[key] = got.get(key, 0) + 1
        out[name] = dict(sorted(got.items()))
    return out
if __name__ == '__main__':
    ok = []
    for n in [int(a) for a in sys.argv[1:]] or [3, 4, 5]:
        for measure in (False, True):
            dim, place, letters = table(n, measure); m = 2**n; full = m - 1 if measure else m; w = whole(n, measure)
            print('%d letters, %s: %d changes of the letters. One place\'s %d changes, started from a product of 0 ... %d letters, fill %s; a change of the letters, started from %d different ones, fills %s' % (n, 'the measure kept' if measure else 'without the measure', dim, m, n, place, len(letters), sorted(set(letters.values()))))
            print('   all together, three places: a change with a part that moves a letter fills %d = %d and 3 x %d%s; a product of two letters on a mixture of the three places fills %d' % (w[0], dim, full, ' and the one product of all letters it had itself' if measure else '', w[1]))
            ok += [dim == ((n - 1)*m + 1 if measure else n*m), place == ([1] + [m - 1]*(n - 1) + [m] if measure else [1] + [m]*n), set(letters.values()) == {dim}, w == [dim + 3*full + measure, full]]
            if n == 5:
                for (w, k, part), v in ordinary(5, measure).items(): print('   ordinary changes alone: an odd change, %s to %d letters%s, brings' % (w, k, {'s': ', no divergence', 't': ', every letter times one thing', '': ''}[part]), ', '.join('%s to %d: %d' % (*q, d) for q, d in v.items()))
    print('all as stated' if all(ok) else 'NOT as stated'); sys.exit(0 if all(ok) else 1)
