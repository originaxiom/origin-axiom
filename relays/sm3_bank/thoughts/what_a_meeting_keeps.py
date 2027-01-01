#!/usr/bin/env python3
"""All meetings (crossings on the surface of shapes, exchange included) of two closed histories given by their digits, and what each keeps.
   python3 what_a_meeting_keeps.py            (3) with (1,3,2), and a list of other pairs
   python3 what_a_meeting_keeps.py --control  the moments of the two histories are forgotten and the shape alone is kept; must fail (exit 1)
A digit d is the matrix [[d,1],[1,0]]: d adds and one exchange. Whole numbers all through but for where a crossing lies."""
import sys, math, itertools
I = ((1, 0), (0, 1))
def mul(*ms):
    r = I
    for m in ms: r = tuple(tuple(sum(r[i][k] * m[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
    return r
def det(m): return m[0][0] * m[1][1] - m[0][1] * m[1][0]
def inv(m): d = det(m); return ((d * m[1][1], -d * m[0][1]), (-d * m[1][0], d * m[0][0]))
def conj(g, m): return mul(g, m, inv(g))
def word(ds): return mul(*[((d, 1), (1, 0)) for d in ds])
def ends(m):
    """(going to, coming from) on the line of slopes"""
    (a, b), (c, d) = m; D = (a + d) ** 2 - 4 * det(m); s = math.sqrt(D) * (1 if a + d > 0 else -1)
    return (a - d + s) / (2 * c), (a - d - s) / (2 * c)
EDGE = (((-1, 0), (0, 1)), ((-1, 2), (0, 1)), ((1, 0), (2, -1)))           # turnings over in the sides of the triangle 0, 1, infinity
S3 = [I]
for g in S3:
    for s in (((0, 1), (1, 0)), ((-1, 1), (0, 1))):
        h = mul(g, s)
        if h not in S3 and tuple(tuple(-x for x in r) for r in h) not in S3: S3.append(h)
def apply(m, v): x, y = m[0][0] * v[0] + m[0][1] * v[1], m[1][0] * v[0] + m[1][1] * v[1]; return (x, y) if (y > 0 or (y == 0 and x > 0)) else (-x, -y)
def tile(g): return frozenset(apply(g, v) for v in ((0, 1), (1, 1), (1, 0)))
def passes(m, g):
    """does the line of m go through the triangle g(0,1,inf)?"""
    p, q = ends(conj(inv(g), m)); side = lambda x: 0 if x < 0 else 1 if x < 1 else 2
    return side(p) != side(q)
def tiles(m):
    """the triangles the line of m goes through, one period of them"""
    front = [I]; seen = {tile(I)}; g = I
    if not passes(m, I):
        while not passes(m, g):
            new = [mul(f, e) for f in front for e in EDGE]; front = [f for f in new if tile(f) not in seen]; seen |= {tile(f) for f in front}
            g = next((f for f in front if passes(m, f)), front[0])
    out = [g]; goal = tile(mul(m, g)); back = tile(mul(inv(m), g)); best = None
    for first in EDGE:
        h = mul(g, first); path = [g]; prev = tile(g)
        if not passes(m, h): continue
        while True:
            if tile(h) == goal: return path
            if tile(h) == back or len(path) > 400: break
            path.append(h); nxt = [mul(h, e) for e in EDGE if tile(mul(h, e)) != prev and passes(m, mul(h, e))]; prev = tile(h); h = nxt[0]
    raise RuntimeError
def cross(a, b):
    """where the two lines cross in the upper half-plane, or None"""
    (p, q), (r, s) = ends(a), ends(b)
    c1, r1, c2, r2 = (p + q) / 2, abs(p - q) / 2, (r + s) / 2, abs(r - s) / 2
    if abs(c1 - c2) < 1e-13: return None
    x = ((r1 * r1 - c1 * c1) - (r2 * r2 - c2 * c2)) / (2 * (c2 - c1)); y2 = r1 * r1 - (x - c1) ** 2
    return complex(x, math.sqrt(y2)) if y2 > 1e-18 else None
def move(g, z):
    w = z if det(g) == 1 else z.conjugate(); return (g[0][0] * w + g[0][1]) / (g[1][0] * w + g[1][1])
def reduce(z):
    for _ in range(1000):
        x = z.real - round(z.real); z = complex(abs(x), z.imag)
        if abs(z) < 1 - 1e-12: z = 1 / z.conjugate()
        else: break
    return z
def where(z):
    k = [abs(z.real) < 1e-7, abs(z.real - .5) < 1e-7, abs(abs(z) - 1) < 1e-7]
    return 'inside' if not any(k) else 'on the edge' if sum(k) == 1 else 'in a corner'
def along(a, z):
    """how far along the line of a the point z stands"""
    p, q = ends(a); return math.log(abs((z - q) / (z - p)))
def meetings(A, B):
    L = math.log(abs(ends_mult(A))) ; out = {}
    TA = tiles(A); BB = {conj(mul(s, inv(h)), B): mul(s, inv(h)) for h in tiles(B) for s in S3}; LB = math.log(abs(ends_mult(B)))
    for g in TA:
        for b in BB:
            C = conj(g, b); z = cross(A, C)
            if z is None: continue
            k = math.floor(along(A, z) / L + 1e-9); P = I
            for _ in range(abs(k)): P = mul(P, inv(A) if k > 0 else A)
            C = conj(P, C); z = cross(A, C); G = mul(P, g, BB[b])
            mod = lambda x, l: 0. if min(x % l, l - x % l) < 1e-7 else x % l
            out[C] = (z, (round(mod(along(A, z), L), 6), round(mod(along(B, move(inv(G), z)), LB), 6)))   # the shape; the moment of each history
    return out
def ends_mult(m):
    t = abs(m[0][0] + m[1][1]); d = det(m); return ((t + math.sqrt(t * t - 4 * d)) / 2) ** 2
def rows(ms, n): return sum(all((v[0] * m[0][j] + v[1] * m[1][j] - v[j]) % n == 0 for m in ms for j in (0, 1)) for v in itertools.product(range(n), repeat=2)) - 1
def name(ds): return '(' + ','.join(map(str, ds)) + ')'
FITS = {'inside': 1, 'on the edge': 2}
def group(out):
    by = {}
    for C, (z, m) in out.items(): r = reduce(z); by.setdefault(m, []).append((C, r, where(r)))
    return by
def main(control):
    bad = 0; a, b = (3,), (1, 3, 2); A = word(a)
    print('1. (3) and (1,3,2), both read from the first step of a digit')
    for j in range(3):
        w = b[j:] + b[:j]; M = word(w); z = cross(A, M)
        print(f'   second started at {w[0]}: shared fixed rows mod 3: {rows((A, M), 3)};  do the two lines cross? ' + ('yes' if z else 'no'))
    bad += (rows((A, word((1, 3, 2))), 3), rows((A, word((3, 2, 1))), 3)) != (2, 0)
    print('\n2. Every meeting of the two')
    B = word(b); out = meetings(A, B)
    if control: out = {C: (z, (round(reduce(z).real, 5), round(reduce(z).imag, 5))) for C, (z, m) in out.items()}   # the moments forgotten, the shape alone kept
    by = group(out); again = meetings(B, A)
    print(f'   {len(by)} meetings (a moment of the one and a moment of the other at one shape), {len(out)} ways to match the two records. Ways counted from the other history: {len(again)}')
    bad += len(out) != len(again) or any(len(l) != FITS[l[0][2]] for l in by.values() if l[0][2] != 'in a corner')
    for m, lst in sorted(by.items(), key=lambda x: (x[1][0][1].real, x[0])):
        r = lst[0][1]; print(f'   shape {r.real:.4f}+{r.imag:.4f}i, {lst[0][2]}: ' + '; or '.join(f'B = {C}, tr AB = {sum(mul(A, C)[i][i] for i in (0, 1))}, shared rows mod 3: {rows((A, C), 3)}' for C, _, _ in lst))
    c = [rows((A, C), 3) for C in out]; print('   shared fixed rows mod 3 over all matchings:', {k: c.count(k) for k in sorted(set(c))})
    print('\n3. Is that so for other pairs? (all closed histories of digits with sum up to 6 and an odd number of exchanges)')
    hs = []
    for n in (1, 3, 5):
        for ds in itertools.product(range(1, 7), repeat=n):
            if sum(ds) <= 6 and ds == min(ds[i:] + ds[:i] for i in range(n)) and not (n > 1 and len(set(ds)) == 1): hs.append(ds)
    from collections import Counter
    pairs = unlike = 0; fits = Counter(); half = 0
    for p, q in itertools.combinations(hs, 2):
        if any(q[::-1][i:] + q[::-1][:i] == p for i in range(len(q))): half += 1; continue     # one line gone both ways: it lies on itself
        P, Q = word(p), word(q); o = meetings(P, Q); by = group(o); pairs += 1
        for l in by.values(): fits[l[0][2], len(l)] += 1; bad += l[0][2] != 'in a corner' and len(l) != FITS[l[0][2]]
        unlike += any(len({rows((P, C), n) for C in o}) > 1 for n in (2, 3, 5)); bad += len(o) != len(meetings(Q, P))
    print(f'   {len(hs)} histories, {pairs} pairs ({half} left out: a history and the same read backwards are one line), {sum(fits.values())} meetings')
    for (w, k), n in sorted(fits.items()): print(f'      {w}: {n} meetings, with {k} matching{"s" if k > 1 else ""} each')
    print(f'   Pairs whose meetings do not all keep the same number of shared fixed rows, mod 2, 3 or 5: {unlike} of {pairs}')
    print('all as it should be' if not bad else f'{bad} thing(s) not as they should be'); return 1 if bad else 0
if __name__ == '__main__': sys.exit(main('--control' in sys.argv))
