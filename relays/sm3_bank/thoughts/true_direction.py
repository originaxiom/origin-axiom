"""B2142 with the label a true direction: the evenly curved room of (P)^3 and its bendings.  sm3, data-free.
--control: the bendings are looked for with a phase that the run does not keep."""
import sys, itertools
import mpmath as mp
import numpy as np
from scipy.optimize import least_squares
mp.mp.dps = 60
CONTROL = '--control' in sys.argv
bad = []
def say(n, ok):
    print(('ok   ' if ok else 'FAIL ') + n)
    if not ok: bad.append(n)
# moves on pairs (images of a and b); a run is applied as a substitution word by word
def words(run):
    f = {'a': 'a', 'b': 'b'}
    add = {'a': 'ab', 'b': 'b'}; ex = {'a': 'b', 'b': 'a'}
    for c in run:
        g = add if c == 'l' else ex
        f = {k: ''.join(f[y] for y in g[k]) for k in 'ab'}
    return f
def trace_map(run, x, y, z):
    """traces of the images of a, b, ab, by matrices"""
    A, B = mats(x, y, z); f = words(run)
    PA, PB = prod(f['a'], A, B), prod(f['b'], A, B); return tr(PA), tr(PB), tr(PA*PB)
def tr(M): return M[0, 0]+M[1, 1]
def mats(x, y, z):
    s = mp.mpf(1)
    # A = [[x, -1],[1, 0]],  B = [[0, u],[-1/u, y]] with tr AB = z:  tr AB = 1/u + u
    u = (z + mp.sqrt(z*z-4))/2
    return mp.matrix([[x, -1], [1, 0]]), mp.matrix([[0, u], [-1/u, y]])
def prod(w, A, B):
    M = mp.eye(2)
    for c in w: M = M*(A if c == 'a' else B)
    return M
def carrier(P, A, B):
    """C with C conj(A) C^-1 = P(A), and the same for B: the motion that turns space over"""
    f = words(P); PA, PB = prod(f['a'], A, B), prod(f['b'], A, B); Ac, Bc = A.conjugate(), B.conjugate()
    rows = []
    for M, N in ((PA, Ac), (PB, Bc)):                      # M C - C N = 0
        for i in range(2):
            for j in range(2):
                r = [mp.mpc(0)]*4
                for k in range(2): r[2*k+j] += M[i, k]; r[2*i+k] -= N[k, j]
                rows.append(r)
    G = mp.matrix(rows); H = G.transpose_conj()*G; E, Q = mp.eigh(H); v = Q[:, 0]
    C = mp.matrix([[v[0], v[1]], [v[2], v[3]]]); C = C/mp.sqrt(mp.det(C)); return C, E[0]
def solve(P, ang, start):
    """traces with P(x,y,z) = conj, and the motion done twice a turn by ang"""
    def eq(v):
        x, y, z = (mp.mpc(v[0], v[1]), mp.mpc(v[2], v[3]), mp.mpc(v[4], v[5]))
        t = trace_map(P, x, y, z); r = []
        for s, q in zip(t, (x, y, z)): d = s-mp.conj(q); r += [d.real, d.imag]
        A, B = mats(x, y, z); C, _ = carrier(P, A, B); T2 = tr(C*C.conjugate())
        r.append(abs(T2)-2*mp.cos(ang/2)); return r
    def eqf(v): return [float(q) for q in eq(v)]
    s = least_squares(eqf, start, xtol=1e-15, ftol=1e-15, gtol=1e-15)
    if s.cost > 1e-16: return None
    v = mp.matrix([mp.mpf(q) for q in s.x])
    for _ in range(6):                                      # to many digits
        F = mp.matrix(eq(v)); h = mp.mpf(10)**-25; J = mp.matrix(7, 6)
        for k in range(6):
            w = v.copy(); w[k] += h; G = mp.matrix(eq(w))
            for i in range(7): J[i, k] = (G[i]-F[i])/h
        v = v - mp.lu_solve(J, F)
        if mp.norm(F) < mp.mpf(10)**-45: break
    return v, mp.norm(mp.matrix(eq(v)))
def open_shape(P, rs):                                      # how the numbers in OPEN were found
    best = []
    for _ in range(60):
        s = solve_open(P, rs.normal(size=6)*1.5)
        if s is not None: best.append(s)
    return best
def solve_open(P, st):
    def eq(v):
        x, y, z = complex(v[0], v[1]), complex(v[2], v[3]), complex(v[4], v[5])
        try: t = [complex(q) for q in trace_map(P, mp.mpc(x), mp.mpc(y), mp.mpc(z))]
        except Exception: return [1e3]*8
        k = x*x+y*y+z*z-x*y*z
        r = [t[0]-x.conjugate(), t[1]-y.conjugate(), t[2]-z.conjugate(), k]; return [u for q in r for u in (q.real, q.imag)]
    s = least_squares(eq, st, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=80)
    return s.x if s.cost < 1e-18 and np.linalg.norm(s.x) > 1e-3 and np.abs(s.x[[1, 3, 5]]).max() > 1e-3 else None

OPEN = {'lx': (1.5, .8660254, 1.5, -.8660254, 1.5, .8660254), 'llx': (1.55377, .64359, 1.55377, -.64359, 1.41421, 1.41421), 'lllx': (1.6219, .43812, 1.6219, -.43812, 1.41126, 1.6987)}
def follow(P, goal, n=24):
    """from the open shape, the angle from nothing to the goal"""
    st = list(OPEN[P]); out = None; path = []
    for k in range(1, n+1):
        th = goal*mp.mpf(k)/n
        out = solve(P, th, st)
        if out is None: return None, path
        st = [float(q) for q in out[0]]; path.append((float(th), max(abs(st[1]), abs(st[3]), abs(st[5])), float(out[1])))
    return out, path
def bendings(P, v, chi, times):
    """forms of degree one with values in the four of space and time and a phase chi = (of a, of b); the closed run is P done `times`, twice over"""
    x, y, z = [mp.mpc(v[2*i], v[2*i+1]) for i in range(3)]; A, B = mats(x, y, z); C, err = carrier(P, A, B); f = words(P)
    act = lambda M: np.array([[M[i, k]*mp.conj(M[j, l]) for k in range(2) for l in range(2)] for i in range(2) for j in range(2)])
    O, I4 = np.array([[mp.mpc(0)]*4 for _ in range(4)]), np.array([[mp.mpc(i == j) for j in range(4)] for i in range(4)])
    ga, gb = chi[0]*act(A), chi[1]*act(B); za, zb = np.hstack([I4, O]), np.hstack([O, I4]); a, b = (ga, za), (gb, zb)
    mul = lambda p, q: (p[0].dot(q[0]), p[1]+p[0].dot(q[1]))
    def sub(a, b):
        r = []
        for k in 'ab':
            o = None
            for c in f[k]: o = (a if c == 'a' else b) if o is None else mul(o, a if c == 'a' else b)
            r.append(o)
        return r
    a1, b1 = sub(a, b); once = np.vstack([a1[1], b1[1]])
    for _ in range(2*times): a, b = sub(a, b)
    whole = np.vstack([a[1], b[1]]) - np.vstack([za, zb]); back = max(max(abs(q) for q in (a[0]-ga).ravel()), max(abs(q) for q in (b[0]-gb).ravel()))
    # the motion on the four: X -> C X^T C*
    tau = np.array([[C[i, k]*mp.conj(C[j, l]) for l in range(2) for k in range(2)] for i in range(2) for j in range(2)])
    # columns: X_{lk} as X = rows l, cols k ; (C X^T C*)_{ij} = sum C_ik X_lk conj(C_jl)
    ti = mp.matrix(4, 4)
    for i in range(4):
        for j in range(4): ti[i, j] = tau[i, j]
    ti = ti**-1; TI = np.array([[ti[i, j] for j in range(4)] for i in range(4)]); Z = O
    L = np.vstack([np.hstack([TI, Z]), np.hstack([Z, TI])]).dot(once)        # z -> tau^-1 z after P
    empty = np.vstack([ga-I4, gb-I4])
    return whole, L, empty, back, err
def kernel(M, tol=mp.mpf(10)**-15):
    m = mp.matrix(M.shape[0], M.shape[1])
    for i in range(M.shape[0]):
        for j in range(M.shape[1]): m[i, j] = M[i, j]
    E, Q = mp.eigh(m.transpose_conj()*m); k = [i for i in range(len(E)) if E[i] < tol**2]
    return np.array([[complex(Q[i, j]) for j in k] for i in range(M.shape[1])]).reshape(M.shape[1], len(k)), [mp.sqrt(abs(e)) for e in E]
def count(P, v, chi, times):
    whole, L, empty, back, err = bendings(P, v, chi, times); K, E = kernel(whole)
    Em = np.array([[complex(q) for q in r] for r in empty]); r0 = np.linalg.matrix_rank(Em, 1e-9)
    n = K.shape[1]-r0
    ev = []
    if n > 0:                                                   # the ring on what is left
        Lc = np.array([[complex(q) for q in r] for r in L]); q, _ = np.linalg.qr(Em); rest = K - q.dot(q.conj().T.dot(K)); u, sv, _ = np.linalg.svd(rest, full_matrices=False); W = u[:, :n]
        m = W.conj().T.dot(Lc).dot(W); ev = [round(float(np.angle(e)/np.pi*6)/1, 4) for e in np.linalg.eigvals(m)]
    gap = [mp.nstr(e, 3) for e in E[:n+r0+1]]
    return n, sorted(ev), gap, mp.nstr(back, 3), mp.nstr(err, 3)
if __name__ == '__main__':
    third = 2*mp.pi/3
    print('1. the shape, by opening the angle to a third of a round')
    fl, path = follow('lx', third*mp.mpf('0.98')); print('   the tick (control), nearly there: largest part that is not real', [round(p[1], 4) for p in path[::6]], round(path[-1][1], 4))
    say('the tick closes up at the end (it is flat there)', path[-1][1] < .35)
    shapes = {}
    for P in ('llx', 'lllx'):
        o, path = follow(P, third); print('  ', P, 'three times:', [round(p[1], 4) for p in path[::6]], round(path[-1][1], 4), '; residue', mp.nstr(o[1], 3) if o else None); shapes[P] = o[0]
        say(P + ': the shape is reached and does not close up', path[-1][1] > .3)
        print('     traces of a, b, ab:', [mp.nstr(mp.mpc(o[0][2*i], o[0][2*i+1]), 12) for i in range(3)])
    print('2. bendings (a sixth of a round is written 2; the ring done three times is the turn)')
    w = mp.expjpi(mp.mpf(2)/3); m1 = mp.mpf(-1)
    n, ev, gap, back, err = count('llx', shapes['llx'], (mp.mpf(1), mp.mpf(1)), 3); print('   control, add add exchange three times, no phase:', n, ev, 'comes back to', back, 'gap', gap[-2:]); ctl = n
    res = {}
    for k in range(3):
        c = (w**k, w**k) if not (CONTROL and k) else (mp.expjpi(mp.mpf(2*k)/7), mp.expjpi(mp.mpf(2*k)/7))
        n, ev, gap, back, err = count('lllx', shapes['lllx'], c, 3); res[k] = (int(n), ev); print('   P three times, cube root to the', k, ':', n, 'bendings; the ring on them, in twelfths of a round:', ev, '; comes back to', back, '; gap', gap[-2:])
    say('two for each power of the cube root', all(v[0] == 2 for v in res.values()))
    say('the ring moves the two bendings by a third of a round, one each way, and the turn takes both alike', all([abs(abs(e)-4) < 1e-6 for e in v[1]] == [True, True] and sum(v[1]) == 0 for v in res.values()))
    # the one of the sort 1: a closed step with the phase, no matrices
    f = words('lllx'); q = complex(w)
    def one(word, z):
        o, g = 0, 1
        for c in word: o += g*z[c == 'b']; g *= q
        return o
    M = np.array([[one(f['a'], (1, 0)), one(f['a'], (0, 1))], [one(f['b'], (1, 0)), one(f['b'], (0, 1))]]); e = np.linalg.eigvals(M); emp = np.array([1, 1])*(q-1)
    ex = (M@emp)[0]/emp[0]; o = [x for x in e if abs(x-ex) > 1e-9]; print('   the closed step with the cube root: the ring takes it by', np.round(o, 9), '(-1 is the turn\'s own sign for a step, B2142)')
    say('so the ring gives the three the three cube roots', len(o) == 1 and abs(o[0]+1) < 1e-9)
    print('3. does a ring of three make equal weights?')
    rs = np.random.default_rng(5); S = np.roll(np.eye(3), 1, 0); u, d = [sum(c*np.linalg.matrix_power(S, i) for i, c in enumerate(rs.normal(size=3)+1j*rs.normal(size=3))) for _ in range(2)]
    say('two laws that the ring keeps', all(np.allclose(S@m@S.T, m) for m in (u, d)))
    wu, wd = [np.linalg.svd(m)[1] for m in (u, d)]; print('   weights:', np.round(wu, 3), np.round(wd, 3)); say('the three are unlike all the same', min(abs(np.diff(wu))) > .05 and min(abs(np.diff(wd))) > .05)
    V = np.abs(np.linalg.svd(u)[0].conj().T@np.linalg.svd(d)[0]); print('   how the families of the one go over into those of the other:', np.round(V, 6).tolist()); say('and none turns into another', all(abs(x) < 1e-9 or abs(x-1) < 1e-9 for x in V.ravel()))
    print('DECISIVE:', {k: v for k, v in res.items()})
    sys.exit(1 if bad else 0)
