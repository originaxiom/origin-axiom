"""A218, first program: the rule at first order. Whole numbers only.
m1..m4 = the tetrahedral sign changes of (x, y, z). Even: all [[[ma, mb], mc], md], [u, v] = u x v (each cross product carries the same power of two).
Odd: [[m1, m2], [m1, m3]]. Is the odd one in the span of the even ones over the two-adic whole numbers?"""
import itertools, random
rnd = random.Random(1)
cr = lambda u, v: (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
v2 = lambda n: (n & -n).bit_length()-1 if n else 10**6
def basis(rows):                                          # echelon over the two-adic whole numbers (denominators odd allowed)
    from fractions import Fraction as F
    rows = [list(map(F, r)) for r in rows if any(r)]; out = []
    for c in range(3):
        p = [r for r in rows if r[c]]
        if not p: continue
        val = lambda q: v2(q.numerator)-v2(q.denominator); p.sort(key=lambda r: val(r[c])); b = p[0]; out.append((c, b))
        rows = [[s-r[c]/b[c]*t for s, t in zip(r, b)] for r in rows if r is not b]; rows = [r for r in rows if any(r)]
    return out, val
def inside(w, rows):
    from fractions import Fraction as F
    out, val = basis(rows); w = list(map(F, w))
    for c, b in out:
        q = w[c]/b[c]
        if q and val(q) < 0: return False
        w = [s-q*t for s, t in zip(w, b)]
    return not any(w)
def ask(x, y, z):
    m = [(x, y, z), (x, -y, -z), (-x, y, -z), (-x, -y, z)]
    ev = [cr(cr(cr(m[a], m[b]), m[c]), m[d]) for a, b, c, d in itertools.permutations(range(4))]; od = cr(cr(m[0], m[1]), cr(m[0], m[2]))
    return not inside(od, ev), sum(1 for _ in basis(ev)[0])
tab = {}
for a, b, c in itertools.product(range(5), repeat=3):
    if min(a, b, c): continue
    s = set()
    for _ in range(60): s.add(ask(*((2*rnd.randrange(500)+1)*rnd.choice((1, -1)) << e for e in (a, b, c))))
    tab[(a, b, c)] = s
print("one answer for each triple of v's, whatever the odd parts:", all(len(s) == 1 for s in tab.values()))
print("tells for v's less their least, up to order:", sorted({tuple(sorted(k)) for k, s in tab.items() if any(t for t, _ in s)}))
print("does not tell:", sorted({tuple(sorted(k)) for k, s in tab.items() if not all(t for t, _ in s)}))
print("order of x, y, z does not matter:", all(tab[k] == tab[tuple(sorted(k))] for k in tab))
