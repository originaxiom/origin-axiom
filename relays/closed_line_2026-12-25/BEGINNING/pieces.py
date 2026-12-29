"""Beginnings by chance: what goes over into a piece of space with one torus for a wall and special points in it? cld-fermat's own. No data.
Reads what pieces.c and gems.c have made. A sign on the piece is a number modulo two for each pair of glued faces, nothing round every edge, told apart up to a change at the tetrahedra. It is heard at a point if it is not nothing on the plane round that point.
Tried on each piece: (1) every sign is heard at an even number of points; (2) two signs that are unlike on the wall, neither nothing there, are both heard at an odd number of points, and else at an even number;
(3) is there a sign, not nothing on the wall, that is heard nowhere, and with how many points; (4) let the letters' sign s and three labels, one for each sign on the wall, go over in any way of their own: is there ever, label by label, the same count with s and without? (a reader's sharper form; my first form asked less)
And how often the three together have the same count, though label by label they have not.
python3 pieces.py FILE LIMIT [planted]    planted: one special point is forgotten"""
import sys
from collections import Counter
PLANT = len(sys.argv) > 3; LIMIT = int(sys.argv[2]); C = Counter(); two = Counter(); least = {}; bad = Counter(); EV = [(a, b) for a in range(4) for b in range(a + 1, 4)]; seen = set()
def reduced(rows):
    piv = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in piv: r ^= piv[h]
            else: piv[h] = r; break
    return piv
def rest(r, piv):
    while r:
        h = r.bit_length() - 1
        if h not in piv: return r
        r ^= piv[h]
    return 0
def kernel(rows, m):
    piv = {}
    for r in rows:
        for h, q in piv.items():
            if r >> h & 1: r ^= q
        if r:
            h = r.bit_length() - 1
            for g in list(piv):
                if piv[g] >> h & 1: piv[g] ^= r
            piv[h] = r
    out = []
    for f in range(m):
        if f not in piv: out.append(1 << f | sum(1 << h for h, q in piv.items() if q >> f & 1))
    return out
for line in open(sys.argv[1]):
    if C['pieces'] >= LIMIT: break
    p = line.split(); n = int(p[0]); F = 4*n; mate, g = [], []
    for x in p[1:F + 1]: a, b = x.split(':'); mate.append(int(a)); g.append([int(d) for d in b])
    chi = [int(x) for x in p[F + 1:]]; name = {}; m = 0
    for q in range(F):
        if q < mate[q]: name[q] = name[mate[q]] = m; m += 1
    par = list(range(6*n)); fnd = lambda x: x if par[x] == x else fnd(par[x])
    for q in range(F):
        t, f = divmod(q, 4); u = mate[q]//4
        for i, (a, b) in enumerate(EV):
            if f not in (a, b): A, B = sorted((g[q][a], g[q][b])); par[fnd(6*t + i)] = fnd(6*u + EV.index((A, B)))
    rel = Counter(); rows = {}
    for q in range(F):
        if q < mate[q]:
            t, f = divmod(q, 4)
            for i, (a, b) in enumerate(EV):
                if f not in (a, b): r = fnd(6*t + i); rows[r] = rows.get(r, 0) ^ (1 << name[q])
    cob = reduced([sum((1 << name[4*t + f]) for f in range(4) if mate[4*t + f]//4 != t) for t in range(n)]); H = []; piv = dict(cob)
    for v in kernel(list(rows.values()), m):
        r = rest(v, piv)
        if r: piv[r.bit_length() - 1] = r; H.append(v)
    corner = {}; links = []                                                            # the links: their triangles, and going from one to the next
    for s in range(4*n):
        if s in corner: continue
        comp = [s]; corner[s] = 0; sense = {s: 1}; steps = []; flat = True
        for x in comp:
            t, a = divmod(x, 4)
            for f in range(4):
                if f == a: continue
                q = 4*t + f; y = 4*(mate[q]//4) + g[q][a]; o = [d for d in range(4) if d != a]; im = [g[q][d] for d in o]; tgt = [d for d in range(4) if d != y % 4]; perm = [tgt.index(d) for d in im]
                turn = -1 if sum(perm[i] > perm[j] for i in range(3) for j in range(i + 1, 3)) % 2 == 0 else 1
                steps.append((x, y, name[q]))
                if y not in corner: corner[y] = 0; comp.append(y); sense[y] = sense[x]*turn
                elif sense[y] != sense[x]*turn: flat = False
        links.append((chi[s], flat, s, steps))
    wall = [l for l in links if l[0] == 0]; pts = [l for l in links if l[0] == 1]
    if len(wall) != 1 or not wall[0][1]: C['wall is no torus'] += 1; continue
    C['pieces'] += 1; k = len(pts)
    if PLANT and pts: pts = pts[1:]
    def heard(x, l):
        pot = {l[2]: 0}
        for a, b, e in l[3]:
            v = pot[a] ^ (x >> e & 1)
            if pot.setdefault(b, v) != v: return True
        return False
    cls = [0]
    for h in H: cls += [c ^ h for c in cls]
    w = {c: heard(c, wall[0]) for c in cls}; ear = {c: frozenset(i for i, l in enumerate(pts) if heard(c, l)) for c in cls}; can = {c: c for c in cls}; low = {rest(c, cob): c for c in cls}; add = lambda a, b: low[rest(a ^ b, cob)]
    rank = Counter(); N = lambda c: len(pts) - 2*len(ear[c])
    for x in cls:
        if w[x] and any(w[a] and not w[add(a, x)] and N(a) == N(add(a, x)) for a in cls) and any(w[b] and w[add(b, x)] and N(b) == N(add(b, x)) for b in cls): bad['4'] += 1
    C['signs on the wall that go over: %d (points %d)' % (len({frozenset(y for y in cls if not w[add(x, y)]) for x in cls if w[x]}), k)] += 1
    if any(w[a] and w[b] and w[add(a, b)] and sum(len(pts) - 2*len(ear[c]) for c in (a, b, d)) == sum(len(pts) - 2*len(ear[add(c, x)]) for c in (a, b, d)) != 0 for x in cls if w[x] for a in cls if w[a] and not w[add(a, x)] for b in cls if w[b] and w[add(b, x)] for d in cls if w[d] and not w[add(d, add(a, b))]): C['the same count for the three together, for some ways of going over'] += 1; C['   and that count, in halves, may be: %s' % sorted({abs(sum(len(pts) - 2*len(ear[c]) for c in (a, b, d))) for x in cls if w[x] for a in cls if w[a] and not w[add(a, x)] for b in cls if w[b] and w[add(b, x)] for d in cls if w[d] and not w[add(d, add(a, b))] if sum(len(pts) - 2*len(ear[c]) for c in (a, b, d)) == sum(len(pts) - 2*len(ear[add(c, x)]) for c in (a, b, d)) != 0})] += 1
    for x in cls:
        if len(ear[x]) % 2: bad['1'] += 1
        if w[x] and not ear[x] and k: C['a sign on the wall heard at no point'] += 1; least[k] = least.get(k, 0) + 1
        for y in cls:
            free = w[x] and w[y] and w[add(x, y)]; odd = len(ear[x] & ear[y]) % 2
            if odd != free: bad['2'] += 1
            if free:
                rank['two'] = 1
                if not ear[x]: bad['3'] += 1
    C['pieces over which two signs go'] += rank['two']; two[k] += rank['two']; C['points: %d' % k] += 1
print(sys.argv[1].split('/')[-1], dict(C)); print('   signs on the wall that no point hears, by the number of points: %s' % dict(sorted(least.items()))); print('   pieces over which two signs go, by the number of points: %s' % {a: b for a, b in sorted(two.items()) if b}); print('   broken: %s' % (dict(bad) or 'nothing')); sys.exit(1 if bad else 0)
