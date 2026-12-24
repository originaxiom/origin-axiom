"""Card M138, addendum: all closed runs of the moves, SE1 and SE2 dropped.   PYTHONPATH=<snappy> python3 without_se1.py
Moves on the traces (x, y, z) = (tr A, tr B, tr AB): L (A, B) -> (A, AB): (x, z, x z - y); R (A, B) -> (BA, B) : (z, y, y z - x); P (A, B) -> (B, A): (y, x, z)."""
import itertools, math, sympy as sp
import snappy
x, y, z, k = sp.symbols("x y z k"); X = (x, y, z)
mv = {"L": lambda p: (p[0], p[2], p[0]*p[2]-p[1]), "R": lambda p: (p[2], p[1], p[1]*p[2]-p[0]), "P": lambda p: (p[1], p[0], p[2])}
mat = {"L": sp.Matrix([[1, 1], [0, 1]]), "R": sp.Matrix([[1, 0], [1, 1]]), "P": sp.Matrix([[0, 1], [1, 0]])}
kap = lambda p: sp.expand(p[0]**2+p[1]**2+p[2]**2-p[0]*p[1]*p[2]-2)
for m, f in mv.items(): assert sp.expand(kap(f(X))-kap(X)) == 0 and f((0, 0, 0)) == (0, 0, 0)
print("every move keeps kappa and fixes x = y = z = 0")
assert mat["P"]*mat["L"]*mat["P"] == mat["R"]
def canon(w):                                                                # cyclic word in L, R up to rotation, reversal (inverse and mirror) and L <-> R
    s = w.translate(str.maketrans("LR", "RL")); return min(v[i:]+v[:i] for v in (w, w[::-1], s, s[::-1]) for i in range(len(w)))
words = sorted({canon("".join(t)) for n in range(2, 7) for t in itertools.product("LR", repeat=n) if len(set(t)) == 2}, key=lambda w: (len(w), w))
print("== even runs: words in L and R to length 6, up to rotation, inverse and the swap: %d" % len(words))
def tr(w):
    A = sp.eye(2)
    for q in w: A = A*mat[q]
    return A.trace()
rows = []
for w in words:
    M = snappy.Manifold("b++"+w); c = float(M.chern_simons()); rows.append((w, float(M.volume()), min(c % .5, .5-c % .5), M.symmetry_group().is_amphicheiral()))
for w, v, c, a in rows: print("   %-7s trace %3d  volume %.6f  |CS| modulo 1/2 = %.6f  mirror symmetric: %s" % (w, tr(w), v, c, a))
print("   with CS not 0 modulo 1/2:", sum(c > 1e-9 for _, _, c, _ in rows), "of", len(rows), "| mirror symmetric:", sum(bool(a) for *_, a in rows), "| not symmetric yet CS = 0:", [w for w, _, c, a in rows if c < 1e-9 and not a])
print("== the fixed points of a run on the traces: linear representations of the space's group")
def comp(w):                                                                 # w acts letter by letter
    p = X
    for q in w: p = tuple(sp.expand(c) for c in mv[q](p))
    return p
def locus(w):
    p = comp(w); G = sp.groebner([sp.expand(p[i]-X[i]) for i in range(3)], x, y, z, order="grevlex")
    zero = G.is_zero_dimensional; return zero, G
odd = sorted({min(v[i:]+v[:i] for v in (w,) for i in range(len(w))) for n in range(1, 5) for w in map("".join, itertools.product("LR", repeat=n))}, key=lambda w: (len(w), w))
print("odd runs: a word in L and R followed by one swap, words to length 4 (one per rotation; a rotation past the swap exchanges L and R, so classes repeat)")
for w in odd:
    A = sp.eye(2)
    for q in w+"P": A = A*mat[q]
    if abs(A.trace()) == 0: continue
    zero, G = locus(w+"P"); irr = None
    if zero:
        E = sp.groebner(list(G.exprs)+[k-kap(X)], x, y, z, k, order="lex"); pk = [e for e in E.exprs if e.free_symbols <= {k}]; irr = sp.factor(pk[0]) if pk else None
    print("   %-6s |trace| %2d  isolated points only: %-5s  %s" % (w+"P", abs(A.trace()), zero, "the values of kappa solve %s = 0" % irr if zero else "a curve"))
print("even runs, words to length 4: isolated points only:", {w: locus(w)[0] for w in words if len(w) <= 4})
print("== the invariant trace fields of the first runs")
for w in words[:6]:
    M = snappy.Manifold("b++"+w)
    try: print("   %-6s shapes' field sample: %s" % (w, [complex(round(s.real(), 6), round(s.imag(), 6)) if hasattr(s, "real") and callable(getattr(s, "real")) else s for s in M.tetrahedra_shapes("rect")][:2]))
    except Exception as e: print("   ", w, "shapes not read:", type(e).__name__)
