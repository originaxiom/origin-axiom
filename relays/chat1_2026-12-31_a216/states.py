"""A216, third program: what the shortest hidden runs do to the record's two letters. Exact."""
import itertools, collections, importlib.util, os, io, contextlib, sys
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('tk', os.path.join(here, 'two_kinds.py')); tk = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(tk)
red, inv = tk.red, tk.inv
def app(f, w):
    o = []
    for x in w: o += list(f[x-1] if x > 0 else inv(f[-x-1]))
    return red(o)
comp = lambda f, g: tuple(app(f, w) for w in g)
I2 = ((1,), (2,))
S = {1: ((1, 2), (2,)), 2: ((1,), (-1, 2)), 3: ((2, 1), (2,))}              # the braid triple of the first program
Si = {-1: ((1, -2), (2,)), -2: ((1,), (1, 2)), -3: ((-2, 1), (2,))}
G = {**S, **Si}
assert all(comp(G[k], G[-k]) == I2 for k in (1, 2, 3))
assert comp(S[1], comp(S[2], S[1])) == comp(S[2], comp(S[1], S[2])) and comp(S[2], comp(S[3], S[2])) == comp(S[3], comp(S[2], S[3]))
def act(word):
    f = I2
    for k in word: f = comp(f, G[k])
    return f
# the fourth strand walks round strand i ; the fifth point is the seam
loop = {3: (3, 3), 2: (3, 2, 2, -3), 1: (3, 2, 1, 1, -2, -3)}
def run(w):
    o = ()
    for x in w: g = loop[abs(x)]; o += g if x > 0 else tuple(-s for s in reversed(g))
    return o
def inner(f):                                                              # w with f(x) = w x w^-1, or None
    A, B = f
    w = A[:(len(A)-1)//2]
    if red(w+(1,)+inv(w)) != A: return None
    for n in range(-40, 41):
        t = red(w+((1,)*n if n >= 0 else (-1,)*(-n)))
        if red(t+(2,)+inv(t)) == B: return t
    return None
def depth(w, D=7):                                                         # first degree of w - 1, letters 1, 2
    m = {(): 1}
    for x in w:
        i = abs(x); m = tk.mul(m, {(): 1, (i,): 1} if x > 0 else {(i,)*k: (-1)**k for k in range(D+1)}, D)
    return min((len(k) for k in m if k), default=None)
q = {1: ((1j, 0), (0, -1j)), 2: ((0, 1), (-1, 0))}
mm = lambda A, B: tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
def mat(w, R):
    M = ((1, 0), (0, 1))
    for x in w:
        A = R[abs(x)]
        if x < 0: A = ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))
        M = mm(M, A)
    return M
rows = []
for e in sorted(tk.el):
    f = act(run(e)); w = inner(f); rows.append((tk.kind(e), None if w is None else len(w), w, e))
print("runs", len(rows), "; inner:", sum(r[2] is not None for r in rows))
print("control, a walk that shadows show, is it inner:", [inner(act(run(x))) is not None for x in ((1,), (1, 2, -1), (1, -2))])
ok = [r for r in rows if r[2] is not None]
print("length of w by kind:", {k: dict(sorted(collections.Counter(r[1] for r in ok if r[0] == k).items())) for k in ('odd', 'even')})
print("depth of w in brackets by kind:", {k: dict(collections.Counter(depth(r[2]) for r in ok if r[0] == k)) for k in ('odd', 'even')})
one = ((1, 0), (0, 1))
print("at the common point w stands for one:", sum(mat(r[2], q) == one for r in ok), "of", len(ok))
R = {1: ((1, 1), (1, 2)), 2: ((1, -1), (-1, 2))}                            # a pair with trace of the bracket -2
print("bracket's trace there:", (lambda M: M[0][0]+M[1][1])(mat((1, 2, -1, -2), R)))
print("at a pair with bracket -2, w stands for one:", sum(mat(r[2], R) == one for r in ok), "of", len(ok),
      "; traces of w by kind:", {k: dict(collections.Counter(mat(r[2], R)[0][0]+mat(r[2], R)[1][1] for r in ok if r[0] == k)) for k in ('odd', 'even')})
for k in ('odd', 'even'):
    r = min((r for r in ok if r[0] == k), key=lambda r: r[1]); print("shortest w,", k, ":", r[2])
