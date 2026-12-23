"""B2036: the sixteen lines of B2035 seen from the figure-eight's wave, and what is left of Spin(10) when the wave and the meridian are kept. No data.
Exact: every permutation (from B2035's integer arithmetic). To 1e-9 and better: the Lie algebra, on 32 states.
Run: python3 sixteen.py  (writes sixteen.json)"""
import glob, itertools, json, os, sys
from collections import Counter
import numpy as np
from scipy.linalg import expm, logm, null_space
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(glob.glob(os.path.join(HERE, "..", "..", "B2035_*"))[0], "verification"))
from waves import RINGS, Waves, figure_eight                           # noqa: E402
from spaces import ONE as ONE_M, act, field, generators, inv, mat       # noqa: E402


def perm(W, f_odd, f_even): return tuple(W.line_of((f_odd if W.parity[i] < 0 else f_even)(W.lines[i]))[0] for i in range(16))


def cycles(gs, S):
    left, out = set(S), []
    while left:
        o = {left.pop()}; Fr = list(o)
        while Fr:
            x = Fr.pop()
            for g in gs:
                if g[x] not in o: o.add(g[x]); Fr.append(g[x])
        left -= o; out.append(sorted(o))
    return sorted(out, key=lambda o: (len(o), o))


def eight():
    W = Waves(-3); a_o, b_o = figure_eight(W); pa = perm(W, a_o, lambda v: W.u((1, 0), v)); pb = perm(W, b_o, lambda v: W.low((1, -1), v, 1))
    orb = cycles((pa, pb), range(16)); w0 = next(o[0] for o in orb if len(o) == 1 and W.parity[o[0]] < 0); five = [i for i in range(16) if W.parity[i] < 0 and i != w0]
    d = lambda i: tuple((p+q) % 2 for p, q in zip(W.label[i][0]+W.label[i][1], W.label[w0][0]+W.label[w0][1])); add = lambda p, q: tuple((x+y) % 2 for x, y in zip(p, q))
    pair = {(i, j): next(k for k in range(16) if d(k) == add(d(five[i]), d(five[j]))) for i, j in itertools.combinations(range(5), 2)}
    mer, two = (tuple(five.index(p[k]) for k in five) for p in (pa, pb))
    ok = {"each even line is the wave plus two of the five, every pair once": sorted(pair.values()) == [k for k in range(16) if W.parity[k] > 0],
          "the five sum to zero, so a pair and the other three agree": all(sum(d(k)[c] for k in five) % 2 == 0 for c in range(4)),
          "the group moves the pairs as it moves the five": all(p[pair[(i, j)]] == pair[tuple(sorted((q[i], q[j])))] for p, q in ((pa, mer), (pb, two)) for i, j in pair)}
    return W, orb, w0, five, mer, two, ok


def stabiliser_orbits(D):
    """the group that keeps one odd wave over another ring: its orbits on the sixteen lines (generators found as words that keep it up to sign)"""
    W = Waves(D); g = generators(D); M = mat(D); i0 = next(i for i in range(16) if W.parity[i] < 0); wl = W.lines[i0]; flip = tuple(tuple(-x for x in c) for c in wl); names = [c for c in "atul" if c in g]; full = {**g, **{c.upper(): inv(g[c]) for c in g}}
    gens, words = [], [""]
    even = lambda m, v: _even(W, m, v)
    for L in range(1, 6 if D not in (-3, -4) else 5):
        words = [w+c for w in words for x in names for c in (x, x.upper()) if not (w and w[-1] == c.swapcase())]
        for w in words:
            m = ONE_M
            for c in w: m = M(m, full[c])
            if act(W, m, wl) in (wl, flip): gens.append(perm(W, lambda v: act(W, m, v), lambda v: even(m, v)))
        gens = list(dict.fromkeys(gens))
    return [(len(o), "odd" if W.parity[o[0]] < 0 else "even") for o in cycles(gens, range(16))]


def _even(W, m, v):
    class E:                                                            # the same walk as spaces.act with the even sign of S
        D = W.D; u = staticmethod(W.u); low = staticmethod(lambda c, x, s: W.low(c, x, 1)); Sinv = staticmethod(lambda x, s: W.Sinv(x, 1))
    return act(E, m, v)


# ---------------------------------------------------------------- Spin(10) on the exterior algebra of five modes: 16 = the even subsets
sz, sm, i2 = np.diag([1., -1]), np.array([[0, 1.], [0, 0]]), np.eye(2)


def modes():
    out = []
    for k in range(5):
        M = np.eye(1)
        for l in range(5): M = np.kron(M, sz if l < k else sm if l == k else i2)
        out.append(M)
    return out


C = modes(); GAM = [x for k in C for x in (k+k.T, -1j*(k-k.T))]; SO10 = [GAM[i]@GAM[j]/2 for i, j in itertools.combinations(range(10), 2)]
NUM = np.diag(sum(k.T@k for k in C)).round().astype(int); EVEN = [i for i in range(32) if NUM[i] % 2 == 0]; VAC = np.eye(32)[int(np.argmin(NUM))]


def lift(p):
    Q = np.zeros((5, 5), complex)
    for i, j in enumerate(p): Q[j, i] = 1
    lg = logm(Q); return expm(sum(lg[i, j]*C[i].T@C[j] for i in range(5) for j in range(5))), round(np.linalg.det(Q).real)


def left(conds):                                                        # real combinations of the 45 only: the compact group
    M = np.vstack([np.array([f(g).ravel() for g in SO10]).T for f in conds]); B = null_space(np.vstack([M.real, M.imag]), rcond=1e-9); return [sum(B[k, m]*SO10[k] for k in range(45)) for m in range(B.shape[1])]


def kernel(N):                                                         # null space of a tall matrix from its normal matrix
    w, V = np.linalg.eigh(N); return V[:, w < 1e-9*max(1, w[-1])]


def structure(alg): return np.array([[[np.trace((x@y-y@x)@z.conj().T).real/np.trace(z@z.conj().T).real for y in alg] for z in alg] for x in alg])     # [x_i, x_j] = sum_k ad[i][k][j] x_k


def ideals(ad):
    n = len(ad); I = np.eye(n); N = np.zeros((n*n, n*n))
    for m in ad: X = np.kron(I, m)-np.kron(m.T, I); N += X.T@X
    K = kernel(N); r = np.random.default_rng(3); M = sum(r.normal()*K[:, k] for k in range(K.shape[1])).reshape(n, n); M = M+M.T; return sorted(Counter(np.round(np.linalg.eigvalsh(M), 5)).values())


def charges(alg, ad):
    X = np.concatenate([ad[:, :, j].T for j in range(len(alg))]); cen = kernel(X.T@X)
    if cen.shape[1] != 1: return cen.shape[1], None
    Y = (sum(cen[k, 0]*alg[k] for k in range(len(alg)))/1j)[np.ix_(EVEN, EVEN)]; e = np.linalg.eigvalsh(Y); e = np.round(e/e[np.argmax(np.abs(e))]*6, 6)+0.; return 1, sorted((float(k), v) for k, v in Counter(e).items())


def main():
    W, orb, w0, five, mer, two, ok = eight(); out = {"orbits of the figure-eight group on the sixteen": [(len(o), "odd" if W.parity[o[0]] < 0 else "even") for o in orb], "checks": ok, "the meridian on the five": mer, "the second generator on the five": two}
    print("orbits of the figure-eight group:", out["orbits of the figure-eight group on the sixteen"]); print(ok); print("meridian on the five:", mer, "| second generator:", two)
    rot = tuple(mer[two[i]] for i in range(5)); P, det = lift(mer); R, _ = lift(rot); keep = lambda g: g@VAC; com = lambda X: (lambda g: g@X-X@g)
    out["the meridian's lift keeps the wave"], out["determinant on the five"] = bool(np.allclose(P@VAC, VAC)), det; cases = {}
    for nm, cond in (("keep the wave", [keep]), ("commute with the meridian", [com(P)]), ("keep the wave and commute with the meridian", [keep, com(P)]), ("keep the wave's line only, and commute with the meridian", [lambda g: g@VAC-(VAC@(g@VAC))*VAC, com(P)]),
                     ("keep the wave and commute with a rotation of the five", [keep, com(R)]), ("keep the wave and commute with the whole group", [keep, com(P), com(R)])):
        alg = left(cond); ad = structure(alg); c = charges(alg, ad); cases[nm] = {"dimension": len(alg), "ideals": ideals(ad), "dimension of the centre": c[0], "charges on the sixteen, largest set to 6": c[1]}; print("%-58s dimension %2d, ideals %s, centre %d%s" % (nm, len(alg), cases[nm]["ideals"], c[0], "" if c[1] is None else ", charges %s" % c[1]))
    out["what is left of Spin(10)"] = cases; out["other rings: orbits of the group that keeps an odd wave"] = {str(D): stabiliser_orbits(D) for D in RINGS}
    for D, o in out["other rings: orbits of the group that keeps an odd wave"].items(): print("ring D = %s: %s" % (D, o))
    val = lambda s, x: (s[0]*x[0]+s[1]*x[1]+x[0]*x[1]) % 2; mv = lambda s, m: (val(s, (m[0][0] % 2, m[1][0] % 2)), val(s, (m[0][1] % 2, m[1][1] % 2))); S4 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    out["the fibre's four spin structures"] = {nm: cycles([{s: mv(s, m) for s in S4} for m in ms], S4) for nm, ms in (("the moves L and R", [((1, 1), (0, 1)), ((1, 0), (1, 1))]), ("the act LR", [((2, 1), (1, 1))]))}; print("the fibre's four:", out["the fibre's four spin structures"])
    json.dump(out, open(os.path.join(HERE, "sixteen.json"), "w"), indent=1)


if __name__ == "__main__": sys.exit(main())
