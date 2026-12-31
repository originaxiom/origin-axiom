"""A216, fourth program (not foretold; asked by the third's output): the net winding of the place round the two records, and the
two kinds. Exact. The proof idea it tries: x1..x4 act as v -> 2 h - v on the plain torus."""
import os, io, contextlib, importlib.util, collections, itertools
here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('st', os.path.join(here, 'states.py')); st = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(st)
wind = lambda w: (sum((x == 1)-(x == -1) for x in w), sum((x == 2)-(x == -2) for x in w))
tab = collections.defaultdict(collections.Counter)
for k, n, w, e in st.ok: tab[k][wind(w)] += 1
for k in tab: print(k, dict(sorted(tab[k].items())))
print("all windings are multiples of eight:", all(a % 8 == 0 and b % 8 == 0 for t in tab.values() for a, b in t))
print("windings over eight, taken even or odd, by kind:",
      {k: dict(collections.Counter((a//8 % 2, b//8 % 2) for (a, b), m in t.items() for _ in range(m))) for k, t in tab.items()})
# longer hidden walks, made of brackets of the four loops in every order, and of the odd one: does the rule hold?
tk = st.tk; al = {1: (1,), 2: (2,), 3: (3,), 4: (-3, -2, -1)}
c = tk.comm; more = []
for p in itertools.permutations((1, 2, 3, 4)):
    a, b, d, e = (al[i] for i in p)
    more += [c(c(c(a, b), d), e), c(c(a, b), c(d, e))]
odd = c(c((1,), (2,)), c((1,), (2, 3))); more += [odd, tk.red(odd+odd), tk.red(odd+more[0]), tk.red(more[1]+odd+more[3])]
t2 = collections.defaultdict(collections.Counter)
for w in more:
    assert tk.hid(w); f = st.act(st.run(w)); v = st.inner(f)
    t2[tk.kind(w)][None if v is None else tuple(x//8 for x in wind(v)) if all(x % 8 == 0 for x in wind(v)) else ('not by eight', wind(v))] += 1
print("built ones, winding over eight:", {k: dict(v) for k, v in t2.items()})
