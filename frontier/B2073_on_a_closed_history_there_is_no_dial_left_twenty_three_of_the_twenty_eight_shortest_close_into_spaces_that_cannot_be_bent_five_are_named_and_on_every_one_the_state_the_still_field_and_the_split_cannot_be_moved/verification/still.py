"""Can the fields on a closed odd history be moved while they stay flat? First cohomology of the run's group with the field's own algebra as coefficients, by Fox's calculus over the rationals (ranks modulo a large prime).
Generators a, b, T' with T' l = 1/l T' (l the loop round both records); relators T' a = f(a) T', T' b = f(b) T', T'^(2n) = 1, n the least axis on which the state closes (1, 2, 3 for no turn, a quarter, a third of the cube).
Coefficients: signs of a and b, and what T' does. Main's own check of package K3 of the session of 2026-12-25. No data."""
import itertools
from words import Aut, Ad, A, B, L, P as SW, l, inv, red, one, matrix
Pr = 2147483629
def rank(M):
    M = [[x % Pr for x in r] for r in M]; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; v = pow(M[r][c], Pr - 2, Pr); M[r] = [x*v % Pr for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(x - f*y) % Pr for x, y in zip(M[i], M[r])]
        r += 1
    return r
mul = lambda X, Y: [[sum(X[i][k]*Y[k][j] for k in range(len(Y))) for j in range(len(Y[0]))] for i in range(len(X))]; I = lambda n: [[int(i == j) for j in range(n)] for i in range(n)]; add = lambda X, Y, s=1: [[x + s*y for x, y in zip(p, q)] for p, q in zip(X, Y)]
def h1(rel, rep, d):
    """rel: words in 1 (a), 2 (b), 3 (T') and their negatives; rep: matrices of the generators (each of finite order, integers)"""
    def m(x): return rep[x] if x > 0 else inverse(rep[-x])
    rows = []
    for w in rel:
        D = {g: [[0]*d for _ in range(d)] for g in (1, 2, 3)}; acc = I(d)
        for x in w:
            if x > 0: D[x] = add(D[x], acc); acc = mul(acc, m(x))
            else: acc = mul(acc, m(x)); D[-x] = add(D[-x], acc, -1)
        assert acc == I(d), 'not a representation'
        for i in range(d): rows.append([D[g][i][j] for g in (1, 2, 3) for j in range(d)])
    cob = [[add(rep[g], I(d), -1)[i][j] for j in range(d)] for g in (1, 2, 3) for i in range(d)]; return 3*d - rank(rows) - rank(cob)
def inverse(X):
    P = X
    while True:
        Q = mul(P, X)
        if Q == I(len(X)): return P
        P = Q
def closed(word):
    f = one
    for x in word: f = f*(L if x == 'L' else SW)
    img = f(l); k = 0
    while img[k] == -img[-1 - k]: k += 1
    u, core = img[:k], img[k:len(img) - k]; r = next(i for i in range(4) if core[i:] + core[:i] == inv(l)); g = red(u + core[:r]); return Ad(inv(g))*f
signs = [(1, -1), (-1, 1), (-1, -1)]                                                      # of a and b: the three parities
def perm(T):
    """how the run moves the three parities: s -> s o T"""
    e = lambda w, s: s[0]**sum(abs(x) == 1 for x in w)*s[1]**sum(abs(x) == 2 for x in w); return [signs.index((e(T.a, s), e(T.b, s))) for s in signs]
def turn(T):
    """the rotation the run makes of the cube, on the directions i, j, k of the state a -> i, b -> j: i goes to the state's value on f(a), and so on; with its signs"""
    q = {1: (1, 1), 2: (1, 2)}; table = {(1, 2): (1, 3), (2, 3): (1, 1), (3, 1): (1, 2), (2, 1): (-1, 3), (3, 2): (-1, 1), (1, 3): (-1, 2)}
    def val(w):
        s, u = 1, 0
        for x in w:
            v = abs(x); s *= 1 if x > 0 else -1
            if u == 0: u = v
            elif u == v: s, u = -s, 0
            else: e, u = table[u, v]; s *= e
        return s, u
    cols = [val(T.a), val(T.b), val(T.a + T.b)]; return [[cols[j][0]*int(cols[j][1] == i + 1) for j in range(3)] for i in range(3)]
out = []
for total in range(1, 7):
    for m in (1, 3, 5):
        seen = set()
        for a in itertools.product(range(1, total + 1), repeat=m):
            if sum(a) != total or min(a[i:] + a[:i] for i in range(m)) in seen: continue
            seen.add(min(a[i:] + a[:i] for i in range(m))); w = ''.join('L'*x + 'P' for x in a); T = closed(w); p = perm(T); order = 1; q = p
            while q != [0, 1, 2]: q = [p[x] for x in q]; order += 1
            ex = matrix(T); half = order == 2 and (sum(a) - m) % 1 == 0
            rel = lambda n: [(3, 1, -3) + inv(T.a), (3, 2, -3) + inv(T.b), (3,)*(2*n)]
            n = order; Rm = turn(T); tr = Rm[0][0] + Rm[1][1] + Rm[2][2]; kind = {3: 'no turn', 1: 'a quarter', 0: 'a third', -1: 'a half'}[tr]; row = {}
            for name, s in (('nothing', 1), ('the sense', -1)): row[name] = h1(rel(n), {1: [[1]], 2: [[1]], 3: [[s]]}, 1)
            kept = [i for i in range(3) if p[i] == i]
            for s in (1, -1): row['a kept parity, T %+d' % s] = [h1(rel(n), {1: [[signs[i][0]]], 2: [[signs[i][1]]], 3: [[s]]}, 1) for i in kept]
            D = lambda k: [[(1 if i == k else -1) if i == j else 0 for j in range(3)] for i in range(3)]            # a turns j and k over, b turns i and k
            for s, name in ((1, 'the state\'s own algebra'), (-1, 'the three directions')): row[name] = h1(rel(n), {1: D(0), 2: D(1), 3: [[s*x for x in r] for r in Rm]}, 3)
            out.append((w, n, kind, row))
for w, n, kind, row in out: print('%-14s axis %d %-10s' % (w, n, kind), {k.replace('a kept parity', 'parity').replace('the ', '').replace('state\'s own algebra', 'state'): v for k, v in row.items()})
out = [(w, n, r) for w, n, kind, r in out if kind != 'a half']
ok = all(r['nothing'] == 0 and r['the sense'] == 0 and all(x == 0 for x in r['a kept parity, T +1']) and all(x == 1 for x in r['a kept parity, T -1']) and r["the state's own algebra"] == 0 for w, n, r in out)
print('%d runs of up to six adds on which the undisturbed state has a hand: the still field, the sign on the fibre and the state cannot be moved; the sign placed on the turn as well can, and the space keeps its own directions: %s' % (len(out), ok)); print('a field of type 3 + 2 on the fibre has 12 parts without a sign and 12 with one: 12 x 0 + 12 x 0 = 0 ways to move it; with the sign on the turn too 12 x 1 = 12')
