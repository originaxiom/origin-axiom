"""Card W-G4, step 3, exploratory: how the knot's own symmetries act on the irreducibles. Exact search for the automorphisms, then their action on the
characters of G16. Importable: mirror.build() returns the walls script's namespace, the eight symmetries and the permutations they induce on ns['IR']."""
import io, contextlib, itertools, os, sys, tempfile
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def r0(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
def m0(g, h): return tuple(tuple(a+b for a, b in zip(r0(g[2*i], h[j]), r0(g[2*i+1], h[2+j]))) for i in (0, 1) for j in (0, 1))
def i0(g): n = lambda x: (-x[0], -x[1]); return (g[3], n(g[1]), n(g[2]), g[0])
O, I, w_ = (0, 0), (1, 0), (0, 1); ONE0 = (I, O, O, I); a0, b0 = (I, I, O, I), (I, O, (0, -1), I); G0 = {"a": a0, "b": b0, "A": i0(a0), "B": i0(b0)}
def w0(s, D=G0):
    r = ONE0
    for c in s: r = m0(r, D[c])
    return r
tr0 = lambda g: (g[0][0]+g[3][0], g[0][1]+g[3][1])
def find():
    """pairs (x, y) of words, x = a or A, y a conjugate of a generator or its inverse, with the traces of (a, b) (orientation kept) or their conjugates (reversed)"""
    out = {}; t = tr0(m0(a0, b0)); tbar = (t[0]-t[1], -t[1]); wds = [""]; 
    for n in range(1, 7): wds += ["".join(p) for p in itertools.product("abAB", repeat=n) if all(p[i] != p[i+1].swapcase() for i in range(n-1))]
    for x in "aA":
        for u in wds:
            for c in "abAB":
                y = u+c+u[::-1].swapcase(); T = tr0(m0(G0[x], w0(y)))
                for kind, tt in (("kept", t), ("reversed", tbar)):
                    if T == tt and tr0(w0(y)) == (2, 0):                    # up to conjugation by the cusp's group: keep one pair for each class of y under a and the longitude
                        Y = w0(y); cl = next((k for k in out if k[0] == kind and k[1] == x and same(Y, w0(out[k][1]))), None)
                        if cl is None: out[kind, x, sum(1 for k in out if k[:2] == (kind, x))] = (x, y)
    return out
def same(Y, Z):
    """is Z = p Y p^-1 for p = a^i L^j"""
    A, Lw = ONE0, w0("BabAAbaB"); T = [ONE0]
    for i in range(1, 9): T += [w0("a"*i), w0("A"*i)]
    for q in T:
        for l in (ONE0, Lw, i0(Lw)):
            p = m0(q, l)
            if m0(m0(p, Y), i0(p)) == Z: return True
    return False
def build():
    ns = {"__name__": "x", "__file__": os.path.join(tempfile.mkdtemp(), "x.py")}; arg = sys.argv; sys.argv = ["x"]
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(os.path.join(HERE, "wg4_walls.py")).read(), "wg4_walls.py", "exec"), ns)
    sys.argv = arg; mul, inv, word, idx, coord = (ns[k] for k in ("mul", "inv", "word", "idx", "coord")); LIFT, LI, ORB, IR, PROD, ONE = (ns[k] for k in ("LIFT", "LI", "ORB", "IR", "PROD", "ONE"))
    # words for the 320 lifts, and conjugates of a^4, b^4 that span Gamma(4)/Gamma(16)
    names = {0: ""}; i = 0; order = [0]
    while i < len(order):
        for c in "ab":
            h = int(idx(mul(LIFT[order[i]], ns["G"][c])))
            if h not in names and (mul(LIFT[order[i]], ns["G"][c]) == LIFT[h]).all(): names[h] = names[order[i]]+c; order.append(h)
        i += 1
    assert len(names) == 320
    span = []; vec = []
    def rank2(V): 
        M = [int("".join(str(x % 2) for x in v), 2) for v in V]; r = 0
        for bit in range(5, -1, -1):
            p = next((m for m in M if m >> bit & 1), None)
            if p is None: continue
            r += 1; M = [m ^ p if m >> bit & 1 else m for m in M if m is not p]
        return r
    cand = [names[h]+c*4+names[h][::-1].swapcase() for h in range(320) for c in "ab"]; rg = __import__("random").Random(4)       # a^4 and its conjugates do not span; powers of words do
    for _ in range(400):
        u = "".join(rg.choice("abAB") for _ in range(rg.randrange(2, 9))); g = word(u); n = 1; x = g
        while not (x % 4 == ONE).all(): x = mul(x, g); n += 1
        cand.append(u*n)
    for s in cand:
        for _ in (0,):
            v = coord(word(s))
            if rank2(vec+[v]) > len(vec): vec.append(v); span.append(s)
        if len(vec) == 6: break
    B = np.array(vec); assert len(vec) == 6
    # inverse of B modulo 4
    import fractions; D = round(np.linalg.det(B)); adj = np.rint(np.linalg.inv(B)*D).astype(int); Bi = (adj*pow(D % 4, -1, 4)) % 4; assert ((B@Bi) % 4 == np.eye(6)).all()
    def phi(pair):
        X = {"a": word(pair[0]), "b": word(pair[1])}; X["A"], X["B"] = inv(X["a"]), inv(X["b"]); im = np.array([coord(word(s, X)) for s in span]); L4 = np.array([word(names[h], X) for h in range(320)])
        assert all((word(s, X) % 4 == ONE).all() for s in span) and (mul(X["a"], word("bABa", X)) == mul(word("bABa", X), X["b"])).all()
        def f(g):
            h = idx(g); A = coord(mul(LI[h], g)); c = (A@Bi@im) % 4; Z = np.zeros(c.shape[:-1]+(8,), int); Z[..., :6] = c; Z[..., 6] = -c[..., 0]; Z[..., 7] = -c[..., 1]; return mul(L4[h], (ONE+4*Z) % 16)
        rg = np.random.default_rng(5); t = ns["WD"][rg.integers(len(ns["WD"]), size=60)]; u = ns["WD"][rg.integers(len(ns["WD"]), size=60)]; assert (f(mul(t, u)) == mul(f(t), f(u))).all(); return f
    loc_, pr_, al_ = {}, {}, {}
    def chi(e, Yall):
        o = e["orbit"]; psi, pts, first, S = ORB[o]
        if o not in loc_:
            loc = np.full(320, -1); loc[S] = np.arange(len(S)); LS = LIFT[S]; pr = loc[PROD[np.ix_(S, S)]]; loc_[o] = loc; pr_[o] = pr; al_[o] = 1j**((coord(mul(mul(LS[:, None], LS[None]), LI[S][pr]))@psi) % 4)
        loc, pr, al = loc_[o], pr_[o], al_[o]; Y = mul(mul(LI[first][:, None], Yall[None]), LIFT[first][:, None]); h = loc[idx(Y)]; P = e["Q"]@e["Q"].conj().T; k = np.arange(len(S)); tr = np.array([np.sum(al[g]*P[k, pr[g]]) for g in k]); hh = np.maximum(h, 0)
        return np.where(h >= 0, 1j**((coord(mul(LI[S][hh], Y))@psi) % 4)*tr[hh], 0).sum(0)
    FP = ns["FPS"]; perms = {}
    for k, pair in find().items():
        f = phi(pair); Y = f(ns["WD"]); p = []
        for e in IR: c = chi(e, Y); d = np.abs(FP-c).max(1); j = int(d.argmin()); assert d[j] < 1e-5; p.append(j)
        perms[k] = p
    d = [int(np.abs(FP-FP[j].conj()).max(1).argmin()) for j in range(len(IR))]; return ns, find(), perms, d
if __name__ == "__main__":
    for k, v in find().items(): print(k, v)
