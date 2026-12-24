"""The tick's group with T^k = 1, counted by coset enumeration (k small), and where the answers can meet."""
def cosets(rels, sub, ngen, limit=400000):
    """Todd and Coxeter: the number of cosets of <sub>.  Letters 1..n and -1..-n.  Every relation is traced at every coset."""
    col = {x: i for i, x in enumerate([y for g in range(1, ngen + 1) for y in (g, -g)])}
    inv = [i ^ 1 for i in range(2 * ngen)]
    tab, par = [[None] * (2 * ngen)], [0]
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def merge(x, y):
        q = [(x, y)]
        while q:
            x, y = map(find, q.pop())
            if x == y: continue
            if x > y: x, y = y, x
            par[y] = x
            for c in range(2 * ngen):
                z = tab[y][c]
                if z is None: continue
                z = find(z)
                if tab[x][c] is None: tab[x][c] = z
                else: q.append((tab[x][c], z))
                if tab[z][inv[c]] is None: tab[z][inv[c]] = x
                else: q.append((tab[z][inv[c]], x))
    def step(x, c, make):
        x = find(x)
        if tab[x][c] is None:
            if not make: return None
            if len(tab) >= limit: raise MemoryError
            tab.append([None] * (2 * ngen)); par.append(len(par))
            tab[x][c] = len(tab) - 1; tab[-1][inv[c]] = x
        return find(tab[x][c])
    def trace(x, w):                       # force w to fix x, making cosets as needed
        f, i, g, j = find(x), 0, find(x), len(w)
        while i < j:
            y = step(f, w[i], False)
            if y is None: break
            f = y; i += 1
        while j > i:
            y = step(g, inv[w[j - 1]], False)
            if y is None: break
            g = y; j -= 1
        while j - i > 1: f = step(f, w[i], True); i += 1
        if j == i: merge(f, g)
        else:
            f, g = find(f), find(g); c = w[i]
            if tab[f][c] is None and tab[g][inv[c]] is None: tab[f][c] = g; tab[g][inv[c]] = f
            else:
                if tab[f][c] is not None: merge(tab[f][c], g)
                if tab[find(g)][inv[c]] is not None: merge(tab[find(g)][inv[c]], f)
    R = [[col[x] for x in r] for r in rels]
    for w in sub: trace(0, [col[x] for x in w])
    x = 0
    while x < len(tab):
        for r in R:
            if par[x] == x: trace(x, r)
        if par[x] == x:
            for c in range(2 * ngen): step(x, c, True)
        x += 1
    live = [x for x in range(len(tab)) if par[x] == x]
    for x in live:                         # verify: a true action in which every relation holds
        for c in range(2 * ngen): assert find(tab[find(tab[x][c])][inv[c]]) == x
        for r in R:
            y = x
            for c in r: y = find(tab[y][c])
            assert y == x
    return len(live), len(tab)
a, b, t = 1, 2, 3
base = [[t, a, -t, -a, -b], [t, b, -t, -a]]          # T A T^-1 = B A,  T B T^-1 = A
print("T A T^-1 = B A, T B T^-1 = A, T^k = 1: the things (cosets of the tick), and the cosets used on the way")
for k in (1, 2, 3, 4, 5, 7):
    print("  k =", k, cosets(base + [[t] * k], [[t]], 3))
def luc(n):
    x, y = 2, 1
    for _ in range(n): x, y = y, x + y
    return x
# first homology of the records' part: |det(M^k - 1)|, M = [[1,1],[1,0]]
print("commuting part of it, k = 1..12:", [abs(luc(k) - 1 - (-1)**k) for k in range(1, 13)])
print("five (3^k = 1 mod 5) turns with the tick at k =", [k for k in range(1, 31) if pow(3, k, 5) == 1])
print("3^k mod 5 at k = 6, 18, 30:", [pow(3, k, 5) for k in (6, 18, 30)], "(4 is -1)")
# B2064, Theorem 1 at the quarter for the tick: n (1/2 +- 1/3) = 1/2 mod 1, T of order 2 n
from fractions import Fraction as Q
ok = [n for n in range(1, 25) if all((n * (Q(1, 2) + s * Q(1, 3))) % 1 == Q(1, 2) for s in (1, -1))]
print("axis orders n on which the state closes:", ok, "-> k = 2n =", [2*n for n in ok])
print("k with both the state's closing and the five:", [2*n for n in range(1, 2001) if n % 6 == 3 and pow(3, 2*n, 5) == 1])
