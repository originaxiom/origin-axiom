"""Which closed odd histories have five for their own level, and is any of K7's nine rigid spaces among them? The own level of a run is
the odd part of t^2 + 4, t the trace of the run on the two counts (B2065, section 3; B2067, section 3). Whole numbers only; the
turn of the cube by integer quaternions. Standard library. No data.
How long a run of trace 1, 4 or 6 can be: every add makes the trace no smaller once a swap is in the run, and a run of n adds with a swap
has trace at least the least one found at n adds; the script goes on until the least trace is above 6 for three sizes in a row."""
import itertools, sys
L, F = ((1, 1), (0, 1)), ((1, 1), (1, 0))
def mul(p, q): return tuple(tuple(sum(p[i][k] * q[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mat(run):
    m = ((1, 0), (0, 1))
    for c in run: m = mul(m, L if c == 'L' else F)
    return m
def odd_part(n):
    while n % 2 == 0: n //= 2
    return n
def level(run): t = mat(run)[0][0] + mat(run)[1][1]; return t, odd_part(t * t + 4)
def qmul(p, q):
    a, b, c, d = p; e, f, g, h = q
    return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g, a*g - b*h + c*e + d*f, a*h + b*g - c*f + d*e)
def turn(run):                                    # lifts without their roots: L -> 1 - i, P -> i + j; |tr|^2 / norm = 4, 2, 1, 0
    u = (1, 0, 0, 0)
    for c in run.replace('F', 'LP'): u = qmul((1, -1, 0, 0) if c == 'L' else (0, 1, 1, 0), u)
    n = sum(x * x for x in u); return {4: 'nothing', 2: 'a quarter', 1: 'a third', 0: 'a half'}[4 * u[0] * u[0] // n]
def classes(n):
    seen = set()
    for bits in itertools.product('FL', repeat=n):
        w = ''.join(bits)
        if w.count('F') % 2:
            c = min(w[i:] + w[:i] for i in range(n))
            if c not in seen: seen.add(c); yield c
NINE = ['LLFLLFLLF', 'FFFFFFFFF', 'LLFFLFLFF', 'LFFLFFFFF', 'FFFFLLLFLLL', 'FFLLFLFLFLL', 'FFFFLFLFLFL', 'FFFLFLLLFLL', 'FFFLLFLLLFL']
five, above = [], 0
for n in range(1, 15):
    least = None
    for r in classes(n):
        t, N = level(r); least = t if least is None else min(least, t)
        if N == 5: five.append((r, t, turn(r)))
    above = above + 1 if least > 6 else 0
    if above == 3: break
print('odd histories with own level five: %d (sizes 1 to %d gone through; the least trace at the last three is above 6)' % (len(five), n))
for r, t, u in five: print('   %-7s trace %d, turns the cube by %s' % (r, t, u))
un = [r for r, t, u in five if u == 'nothing']; print('of them leave the cube unturned: %s' % ', '.join(un))
print('the nine rigid spaces of K7:')
for r in NINE: t, N = level(r); assert turn(r) == 'nothing'; print('   %-12s trace %3d, own level %d%s' % (r, t, N, '  (five divides it)' if N % 5 == 0 else ''))
bad = [r for r in NINE if level(r)[1] == 5]; print('of the nine with own level five: %d' % len(bad)); sys.exit(0 if not bad and un == ['FFF'] else 1)
