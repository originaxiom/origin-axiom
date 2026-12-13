"""Finite, exact return tests for reversible transport over five points."""
from fractions import Fraction as F
from itertools import permutations, product
import sys


def need(ok, why):
    if not ok:
        print("FAIL:", why)
        sys.exit(1)


E = tuple(range(5))
S = list(permutations(E))
K = [p for p in S if p[0] == 0]


def even(p):
    return sum(i > j for k, i in enumerate(p) for j in p[k+1:]) % 2 == 0


G = [p for p in S if even(p)]
H = [p for p in K if even(p)]


def mul(a, b):
    return tuple(a[i] for i in b)


def inv(a):
    return tuple(a.index(i) for i in E)


def conj(g, a):
    return mul(g, mul(a, inv(g)))


L = (1, 2, 3, 4, 0)
J = (0, 2, 1, 4, 3)
R = mul(L, mul(J, L))
r = inv(R)


def matrix_test():
    def m(x, y):
        a, b, c, d = x
        e, f, g, h = y
        return ((a*e+b*g) % 5, (a*f+b*h) % 5, (c*e+d*g) % 5, (c*f+d*h) % 5)

    def mi(x):
        a, b, c, d = x
        return d, -b % 5, -c % 5, a

    def move(t, support):
        return frozenset(m(m(t, s), mi(t)) for s in support)

    roots = [s for s in product(E, repeat=4) if m(s, s) == (4, 0, 0, 4)
             and (s[0]*s[3]-s[1]*s[2]) % 5 == 1]
    a, b = (1, 1, 0, 1), (1, 0, 1, 1)
    j = m(a, m(mi(b), a))
    base = frozenset(s for s in roots if m(j, s) in (m(s, j), tuple(-z % 5 for z in m(s, j))))
    labels = [base]
    for _ in range(4):
        labels.append(move(a, labels[-1]))
    need(len(roots) == 30 and len(base) == 6 and set().union(*labels) == set(roots), "root sets")
    for t, p in [(a, L), (b, R), (j, J)]:
        need(tuple(labels.index(move(t, s)) for s in labels) == p, "level five")
    need(mul(L, mul(r, L)) == mul(r, mul(L, r)) == J, "letter relation")


def edges(u, v):
    d = {(a, a): E for a in E}
    for h in H:
        for i, j, z in [(0, 1, u), (1, 0, inv(u)), (1, 2, v), (2, 1, inv(v))]:
            x = conj(h, z)
            if d.setdefault((h[i], h[j]), x) != x:
                return None
    need(len(d) == 25, "edge coverage")
    return d


def along(d, start, word):
    x, a = start, E
    for g in word:
        a, x = mul(d[x, g[x]], a), g[x]
    return x, a


def braid(d):
    return all(along(d, x, [L, r, L]) == along(d, x, [r, L, r]) for x in E)


def edge_test(plant):
    laws = [d for p, q in product(K, repeat=2) if (d := edges(p, q)) is not None]
    bad = edges(E, (0, 2, 1, 4, 3))
    need(bad in laws and not braid(bad), "plant not detected")
    if plant:
        need(braid(bad), "reversible endpoint plant breaks braid")
    valid = [d for d in laws if braid(d)]
    flat = [d for d in laws if all(mul(d[b, c], d[a, b]) == d[a, c]
                                  for a, b, c in product(E, repeat=3))]
    need(len(laws) == 30 and len(valid) == 3 and valid == flat, "edge counts")
    print("DECISIVE: endpoints 30 braid 3 flat 3")


def generate(gens, images):
    seen, todo = {E: E}, [E]
    while todo:
        x = todo.pop()
        for a, b in zip(gens, images):
            y, z = mul(a, x), mul(b, seen[x])
            if y in seen:
                if z != seen[y]:
                    return None
            else:
                seen[y] = z
                todo.append(y)
    return seen


def ok(d, group):
    return all(d[conj(h, g), h[x]] == conj(h, d[g, x])
               for h, g, x in product(group, G, E))


def full_test():
    need(len(generate((L, R), (L, R))) == 60, "letter image")
    gens = (J, (0, 2, 3, 1, 4))
    need(set(generate(gens, gens)) == set(H), "stabilizer generators")
    homs = []
    for a, b in product(K, repeat=2):
        rho = generate(gens, (a, b))
        if rho and all(rho[conj(h, g)] == conj(h, rho[g]) for g, h in product(H, repeat=2)):
            homs.append(rho)
    need(len(homs) == 2, "isotropy choices")
    # t[x] maps 0 to x. All arrows factor through these five arrows.
    t = {x: next(p for p in G if p[0] == x) for x in E}
    ti = {x: inv(z) for x, z in t.items()}
    need(t[0] == E, "base")
    laws = []
    for rho, seed in product(homs, K):
        q = {0: E}
        for x in E[1:]:
            h = next(p for p in H if p[1] == x)
            # h t[1] h^-1 = t[x] k with k fixing 0
            k = mul(ti[x], conj(h, t[1]))
            q[x] = mul(conj(h, seed), inv(rho[k]))
        d = {}
        for g, x in product(G, E):
            y = g[x]
            k = mul(ti[y], mul(g, t[x]))
            d[g, x] = mul(q[y], mul(rho[k], inv(q[x])))
        if not ok(d, H):
            continue
        need(d not in laws, "duplicate law")
        need(all(d[E, x] == E for x in E), "full reset")
        need(all(d[mul(h, g), x] == mul(d[h, g[x]], d[g, x])
                 for h, g, x in product(G, G, E)), "composition")
        laws.append(d)
    flat = [d for d in laws if all(d[h, 0] == E for h in H)]
    active = [d for d in laws if all(d[h, 0] == h for h in H)]
    need(len(laws) == 6 and len(flat) == len(active) == 3, "move counts")
    need([d for d in laws if all(map(even, d.values()))] == flat, "parity")
    need(sum(ok(d, K) for d in flat) == sum(ok(d, K) for d in active) == 1, "extra symmetry")
    # Position-dependent conventions are exactly the equivariant maps 0 -> x.
    choices = [{x: e[0, x] for x in E} for u in K if (e := edges(u, E)) is not None]
    for d in laws:
        changed = [{(g, x): mul(q[g[x]], mul(z, inv(q[x]))) for (g, x), z in d.items()}
                   for q in choices]
        target = flat if d in flat else active
        need(len(changed) == 3 and all(z in changed for z in target), "gauge classes")
    need(sum(mul(h, h) == E for h in H) == 4 and
         sum(mul(h, mul(h, h)) == E for h in H) == 9, "orders")
    print("DECISIVE: move 6 flat 3 faithful 3 gauge classes 2 enlarged 2")
    print("DECISIVE: faithful return orders 1 2 3 counts 1 3 8 full reset identity")


def cyclic_test():
    for p in (F(1, 3), F(2, 3), F(1)):
        w = (1-p, p/2, p/2)
        a = [[w[(j-i) % 3] for j in range(3)] for i in range(3)]
        need(all(sum(c) == 1 for c in zip(*a)), "uniform")
        b = [[sum(a[i][k]*a[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
        need((b == a) == (p == F(2, 3)), "idempotence")
    print("DECISIVE: cyclic stationary 3 idempotent 1 of three tests")


if __name__ == "__main__":
    need(sys.argv[1:] in ([], ["--retain-plant"]), "arguments")
    matrix_test()
    edge_test(bool(sys.argv[1:]))
    full_test()
    cyclic_test()
