"""Is the room of a single run of the kind of which such theorems speak (arithmetic)?

The room: the punctured torus of the two records, carried once round the run and glued. If it is
arithmetic, the square of every trace of its group is a whole number of ONE imaginary quadratic field
(Reid; Maclachlan and Reid), so that for every such square t both 2 Re t and |t|^2 are whole numbers.
One square for which one of the two is not whole therefore says: not arithmetic.

First by algebra, for L^n R^m. The traces of a, b, ab are x, y, z, with x^2 + y^2 + z^2 = x y z, and going
round gives them back up to signs. L^n leaves x and makes z = m y; so all hangs on X = x^2, a root of one
polynomial with whole numbers. The run that is meant is the root for which all tetrahedra are turned one way.
Then the same test by a program of others (SnapPy) for every run of the hexagon with a trace up to 60.
The control: L R, L L R and L L R R must come out as yes."""
import sys, itertools, cmath, math, warnings
import sympy as sp
X, Y = sp.symbols("X Y")   # x^2 and y^2

def step(word, t):
    a, b, c = t; pairs = []
    for w in word:
        if w == "L": pairs.append((c, a)); a, b, c = a, c, a * c - b     # b becomes ab
        else: pairs.append((b, c)); a, b, c = c, b, b * c - a            # a becomes ab
    return (a, b, c), pairs

def lob(th): return sum(math.sin(2 * n * th) / n ** 2 for n in range(1, 3000)) / 2
def volume_and_turn(word, t):
    """Each step is a tetrahedron, with the shape - (next side / side before)^2."""
    shapes = [-(p / q) ** 2 for p, q in step(word, t)[1]]
    return sum(lob(cmath.phase(u)) for s in shapes for u in (s, 1 / (1 - s), 1 - 1 / s)), [s.imag for s in shapes]

def by_algebra(n, m):
    x, y = sp.symbols("x y"); word = "L" * n + "R" * m; found = []
    for e1, e2 in itertools.product((1, -1), repeat=2):
        u = [sp.Integer(0), sp.Integer(1)]                    # L^n: y -> u_n z - u_(n-1) y
        while len(u) < n + 1: u.append(sp.expand(x * u[-1] - u[-2]))
        if u[n] == 0: continue
        k = sp.cancel((u[n - 1] + e2) / u[n])                 # so z = k y
        yy = sp.cancel(x ** 2 / (x * k - 1 - k ** 2))         # and y^2 from the relation
        (a, b, c), _ = step(word, (x, y, k * y))
        p = sp.Poly(sp.numer(sp.together(a - e1 * x)), y)
        even = sum(co * yy ** (d // 2) for (d,), co in p.terms() if d % 2 == 0)
        odd = sum(co * yy ** ((d - 1) // 2) for (d,), co in p.terms() if d % 2 == 1)
        eq = sp.numer(sp.together(even if odd == 0 else (odd if even == 0 else even ** 2 - yy * odd ** 2)))
        for f, _ in sp.factor_list(sp.resultant(sp.expand(eq), X - x ** 2, x), X)[1]:
            if sp.degree(f, X) < 1: continue
            for r in sp.Poly(f, X).nroots(n=50, maxsteps=200):
                xv = sp.sqrt(r); kv, y2 = (sp.N(g.subs(x, xv), 40) for g in (sp.sympify(k), yy))
                if not (y2.is_finite and abs(y2) > 1e-12): continue
                for yv in (sp.sqrt(y2), -sp.sqrt(y2)):
                    T = tuple(complex(v) for v in (xv, yv, kv * yv)); (a1, b1, c1), _ = step(word, T)
                    if max(abs(a1 - e1 * T[0]), abs(b1 - e2 * T[1]), abs(c1 - e1 * e2 * T[2])) > 1e-7: continue
                    shapes = [-(p / q) ** 2 for p, q in step(word, T)[1]]
                    if min(abs(s.imag) for s in shapes) < 1e-9: continue       # a flat one: not the room
                    vol, turn = volume_and_turn(word, T)
                    if all(v > 1e-9 for v in turn) or all(v < -1e-9 for v in turn):
                        found.append((f, [sp.N(v, 30) for v in (r, y2, kv ** 2 * y2)], abs(vol)))
    return found

def whole(v, eps): return abs(v - round(v)) < eps
def test(sq, eps): return all(whole(2 * s.real, eps) and whole(abs(s) ** 2, eps) for s in sq)

ok = True
print("BY ALGEBRA")
for (n, m), w in {(1, 1): True, (2, 1): True, (2, 2): True, (3, 3): False}.items():
    found = by_algebra(n, m); f, sq, vol = found[0]; sq = [complex(v) for v in sq]
    assert len({str(g[0]) for g in found}) == 1 and max(g[2] for g in found) - min(g[2] for g in found) < 1e-6
    got = test(sq, 1e-10); ok &= got == w
    print("  L^%d R^%d  volume %.6f  x^2 is a root of %s, degree %d; 2 Re and |.|^2 of the squares: %s: %s" % (
        n, m, vol, f, sp.degree(f, X), ", ".join("%.4f and %.4f" % (2 * s.real, abs(s) ** 2) for s in sq), "possible" if got else "NOT ARITHMETIC"))

print("BY A PROGRAM OF OTHERS")
with warnings.catch_warnings():
    warnings.simplefilter("ignore"); import snappy
def squares(word):
    G = snappy.ManifoldHP("b++" + word).fundamental_group(); g = G.generators(); W = g + [p + q for p in g for q in g]
    out = []
    for v in W:
        M = G.SL2C(v); t = M[0, 0] + M[1, 1]; out.append(t * t)
    return out
def test_hp(word):
    worst = 0
    for t in squares(word):
        for v in (2 * t.real(), t.real() * t.real() + t.imag() * t.imag()): worst = max(worst, abs(float(v - round(float(v)))))
    return worst
for w in ("LR", "LLR", "LLRR", "LRLR", "LLRLLR"):
    d = test_hp(w); ok &= d < 1e-20; print("  control %-7s farthest from a whole number: %.1e" % (w, d))

def hold(rows):
    a, b, c, d = 1, 0, 0, 1
    for n in rows: a, b, c, d = c, d, a + n * c, b + n * d
    return a, b, c, d
def carries(rows):
    a, b, c, d = hold(rows)
    return len(rows) % 2 == 1 and (a % 2, b % 2, c % 2, d % 2) == (1, 0, 0, 1) and ((a - 1) * (d - 1) - b * c) % 3 == 0
def runs(top):
    seen, out, todo = set(), [], [(n,) for n in range(1, top + 1)]
    while todo:
        r = todo.pop(); a, b, c, d = hold(r)
        if a + d > top: continue
        todo += [r + (n,) for n in range(1, top + 1) if sum(hold(r + (n,))[i] for i in (0, 3)) <= top]
        least = min(q[i:] + q[:i] for q in (r, r[::-1]) for i in range(len(r)))   # a run and the same read backwards are one
        if carries(r) and least not in seen: seen.add(least); out.append((a + d, least))
    return sorted(out)
R = runs(60); ok &= len(R) == 14
print("  runs of the hexagon with a trace up to 60, one read backwards not counted again: %d (B2144 has 14); all traces multiples of twelve: %s" % (len(R), all(t % 12 == 0 for t, _ in R)))
for t, r in R:
    word = "".join("LR"[i % 2] * n for i, n in enumerate(r + r)); d = test_hp(word); ok &= d > 1e-3
    print("  trace %2d rows %-22s farthest from a whole number: %.3f  %s" % (t, ",".join(map(str, r)), d, "NOT ARITHMETIC" if d > 1e-3 else "possible"))
print("AS EXPECTED: the three controls yes, the ring and all other runs of the hexagon no" if ok else "NOT AS EXPECTED")
sys.exit(0 if ok else 1)
