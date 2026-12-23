"""The check of sm2's three readings, rebuilt from its PLAN.md alone. numpy, scipy, cvxpy. No file of any seat is read.   python3 cascade_check.py"""
import itertools, math, sys, random
from collections import defaultdict, Counter
import numpy as np, cvxpy as cp
from scipy.optimize import minimize
from scipy.linalg import expm
mul = lambda g, h: (g[0]*h[0]+g[1]*h[2], g[0]*h[1]+g[1]*h[3], g[2]*h[0]+g[3]*h[2], g[2]*h[1]+g[3]*h[3]); inv = lambda g: (g[3], -g[1], -g[2], g[0])
E, L, R, S = (1, 0, 0, 1), (1, 1, 0, 1), (1, 0, 1, 1), (0, -1, 1, 0); U = mul(L, inv(R)); MOVES = [(L, 1, 0), (inv(L), -1, 0), (R, 0, 1), (inv(R), 0, -1)]
print("== Q1, Q2. which phases can two meeting histories see?")
lvl = {(E, 0, 0)}; lat = set(); first = {E: (0, 0)}
for n in range(1, 13):
    lvl = {(mul(g, m), i+p, j+q) for g, i, j in lvl for m, p, q in MOVES}
    for g, i, j in lvl:
        x = first.setdefault(g, (i, j)); lat.add((i-x[0], j-x[1]))
def basis(V):                                                              # the lattice of the differences (net L, net R), in Hermite form
    a, b, c = 0, 0, 0
    rows = [v for v in V if v != (0, 0)]
    while True:
        rows = [r for r in rows if r != (0, 0)]; lead = [r for r in rows if r[0]]
        if len(lead) <= 1: break
        p = min(lead, key=lambda r: abs(r[0])); rows = [p]+[(r[0]-(r[0]//p[0])*p[0], r[1]-(r[0]//p[0])*p[1]) for r in rows if r is not p]; rows = list(set(rows))
    p = [r for r in rows if r[0]][0]; g = 0
    for r in rows:
        if not r[0]: g = math.gcd(g, r[1])
    p = p if p[0] > 0 else (-p[0], -p[1]); return p[0], p[1] % g, g
B = basis(lat); print("histories up to 12 moves: the differences form the lattice spanned by (%d, %d) and (0, %d)" % B)
print("so meeting histories see a%+db and %db, that is a + b and 12 b: the invisible phases are the %d characters" % (B[1] if B[1] <= B[2]//2 else B[1]-B[2], B[2], B[0]*B[2]))
grid = [(x, y) for x in range(24) for y in range(24)]; same = lambda p, q: ((p[0]-q[0]+p[1]-q[1]) % 24 == 0) and (12*(p[0]-q[0])) % 24 == 0       # in units of 15 degrees, where all mirror-symmetric rules lie
sym = [p for p in grid if same(p, (-p[0], -p[1]))]; cl = []
for p in sym:
    if not any(same(p, q) for q in cl): cl.append(p)
print("mirror-symmetric rules up to the characters:", [(15*x, 15*y) for x, y in cl], "-> %d" % len(cl)); RULES = {"trivial": (0, 0), "A": (90, 90), "B": (15, -15), "C": (15, 165)}
assert len(cl) == 4 and all(sum(same((a//15, b//15), q) for q in cl) == 1 for a, b in RULES.values())
print("\n== Q3. the largest value of H over ALL unitary representations of SL(2, Z)")
pw = lambda g, n: E if n == 0 else mul(pw(g, n-1), g); K = list(dict.fromkeys([pw(S, k) for k in range(4)]+[pw(U, k) for k in range(6)])); assert len(K) == 8 and pw(U, 3) == pw(S, 2) == (-1, 0, 0, -1)
PRO = [[mul(inv(x), y) for y in K] for x in K]; ELS = defaultdict(list); [ELS[PRO[i][j]].append((i, j)) for i in range(8) for j in range(8)]; assert L in ELS and R in ELS
def program(a, b, extra=None, floor=None, w=None):
    G = cp.Variable((8, 8), hermitian=True); con = [G >> 0, cp.real(G[0, 0]) == 1]
    for g, P in ELS.items(): con += [G[P[0]] == G[p] for p in P[1:]]
    ea, eb = np.exp(1j*math.radians(a)), np.exp(1j*math.radians(b)); obj = 2*cp.real(ea*G[ELS[L][0]]+eb*G[ELS[R][0]])
    if floor is not None: con.append(obj >= floor); goal = cp.Maximize(sum(cp.real(c*G[ELS[g][0]]) for g, c in w.items()))
    else: goal = cp.Maximize(obj)
    pr = cp.Problem(goal, con)
    for t in (1e-11, 1e-9, 1e-7):                                          # run 1 stopped here: the uniqueness test has almost no interior, so the tolerance is loosened step by step
        try: pr.solve(solver=cp.CLARABEL, tol_gap_abs=t, tol_gap_rel=t, tol_feas=t); return pr.value, G.value
        except cp.error.SolverError: pass
    raise SystemExit("no solution at any tolerance")
def rep(d, sign, ks, ku, x):
    """a unitary representation with rho(-1) = sign, from the eigenspaces' sizes and a unitary"""
    s = np.array(sum([[v]*k for v, k in zip((1, -1) if sign > 0 else (1j, -1j), ks)], []), complex); u = np.array(sum([[v]*k for v, k in zip([np.exp(2j*np.pi*t/6) for t in ((0, 2, 4) if sign > 0 else (1, 3, 5))], ku)], []), complex)
    X = np.zeros((d, d), complex); iu = np.triu_indices(d, 1); n = len(iu[0]); X[iu] = x[:n]+1j*x[n:2*n]; X = X-X.conj().T; V = expm(X); return np.diag(s), V@np.diag(u)@V.conj().T
wordSU = {}
def words():                                                               # L and R as words in S and U, found by search
    fr = {E: ""}; seen = {E: ""}
    while L not in seen or R not in seen:
        nx = {}
        for g, w in fr.items():
            for m, c in ((S, "S"), (U, "U")):
                h = mul(g, m)
                if h not in seen: seen[h] = w+c; nx[h] = w+c
        fr = nx
    return seen[L], seen[R]
WL, WR = words(); ev = lambda w, s, u: np.linalg.multi_dot([np.eye(len(s))]*2+[s if c == "S" else u for c in w])
def Hrep(a, b, s, u): X = np.exp(1j*math.radians(a))*ev(WL, s, u)+np.exp(1j*math.radians(b))*ev(WR, s, u); return X+X.conj().T
OUT = {}
for name, (a, b) in RULES.items():
    v, G = program(a, b); rank = int((np.linalg.eigvalsh(G) > 1e-5).sum()); rg = np.random.default_rng(7); width = 0.
    for _ in range(4):
        w = {g: rg.normal()+1j*rg.normal() for g in ELS if g != E}; hi = program(a, b, floor=v-1e-6, w=w)[0]; lo = -program(a, b, floor=v-1e-6, w={g: -c for g, c in w.items()})[0]; width = max(width, hi-lo)
    vals = {g: G[ELS[g][0]] for g in ELS}; m1 = vals[pw(S, 2)].real; best = {}
    for d in range(1, 5):
        for sign in (1, -1):
            for ks in itertools.product(range(d+1), repeat=2):
                if sum(ks) != d: continue
                for ku in itertools.product(range(d+1), repeat=3):
                    if sum(ku) != d or (d > 1 and (max(ks) == d or max(ku) == d)): continue
                    f = lambda x: -np.linalg.eigvalsh(Hrep(a, b, *rep(d, sign, ks, ku, x)))[-1]
                    for tr in range(1 if d == 1 else 3):
                        r = minimize(f, np.random.default_rng(100*d+tr).normal(size=max(1, d*(d-1))), method="BFGS") if d > 1 else None; val = -r.fun if r else -f(np.zeros(1))
                        best.setdefault(d, []).append((val, sign, ks, ku, None if r is None else r.x))
    top = {d: max(x[0] for x in best[d]) for d in best}; dmin = min(d for d in top if top[d] > v-1e-5) if any(top[d] > v-1e-5 for d in top) else None; OUT[name] = (v, dmin)
    print("rule %-7s (%d, %d): maximum %.9f, squared %.9f; rank of the solution %d, value of -1 there %+.4f, spread of the solutions %.1e" % (name, a, b, v, v*v, rank, m1, width)); print("     best value by dimension:", {d: round(top[d], 7) for d in top}, "| smallest dimension that reaches it:", dmin)
    if dmin:
        sols = {}
        for val, sign, ks, ku, x in best[dmin]:
            if val > v-1e-6:
                s, u = rep(dmin, sign, ks, ku, x if x is not None else np.zeros(1)); key = tuple(np.round([np.trace(ev(w, s, u)) for w in ("S", "U", "SU", "SUU", "SUSU", "SUSUU", "SUUSUU")], 4)+0.); sols.setdefault((sign, ks, ku, key), (s, u))
        print("     different representations found in dimension %d: %d" % (dmin, len(sols)))
        for (sign, ks, ku, key), (s, u) in list(sols.items())[:4]:
            gen = [s, u]; el = [np.eye(dmin, dtype=complex)]; i = 0
            while i < len(el) and len(el) < 400:
                for g in gen:
                    h = el[i]@g
                    if not any(np.abs(h-y).max() < 1e-4 for y in el): el.append(h)
                i += 1
            com = np.vstack([np.kron(np.eye(dmin), m)-np.kron(m.T, np.eye(dmin)) for m in gen]); irr = int((np.linalg.svd(com, compute_uv=False) < 1e-6).sum()) == 1
            print("       -1 -> %+d; S eigenvalues %s, U eigenvalues %s; irreducible: %s; order of its image: %s; H's spectrum %s; trace of L %s, of R %s" % (sign, ks, ku, irr, len(el) if len(el) < 400 else "over 400", np.round(np.linalg.eigvalsh(Hrep(a, b, s, u)), 6), np.round(np.trace(ev(WL, s, u)), 4), np.round(np.trace(ev(WR, s, u)), 4)))
print("\n== Q4. the histories' own space: H on the square-summable functions on SL(2, Z)")
def regular(a, b, N, seed):
    """a large random representation in which S and U are free over -1: its spectrum tends to that of the regular representation"""
    rg = np.random.default_rng(seed); out = []
    for sign in (1, -1):
        Q = np.linalg.qr(rg.normal(size=(N, N))+1j*rg.normal(size=(N, N)))[0]; s = np.array([1, -1] if sign > 0 else [1j, -1j]).repeat(N//2); u = np.array([np.exp(2j*np.pi*t/6) for t in ((0, 2, 4) if sign > 0 else (1, 3, 5))]).repeat(N//3)
        out.append(np.linalg.eigvalsh(Hrep(a, b, np.diag(s), (Q*u)@Q.conj().T)))
    return out
for name, (a, b) in RULES.items():
    ed = []; atoms = Counter()
    for N in (300, 600, 1200):
        sp = regular(a, b, N, N); ed.append([round(float(x[-1]), 5) for x in sp])
    for x, sg in zip(sp, "+-"):
        i = 0
        while i < len(x):
            j = i
            while j+1 < len(x) and x[j+1]-x[i] < 1e-7: j += 1
            if j-i > 5: atoms["%s: %.6f" % (sg, x[i])] = round((j-i+1)/len(x), 4)
            i = j+1
    print("rule %-7s: top of the spectrum on -1 = +1 and -1 = -1, sizes 300, 600, 1200: %s; gaps at the top (last) %s; eigenvalues with a share of the space: %s" % (name, ed, [round(float(x[-1]-x[-2]), 5) for x in sp], dict(atoms) or "none"))
print("the amplitude of coming back to the start after 2n moves, from exact counting; the 2n-th root tends to the top of that spectrum")
for name, (a, b) in RULES.items():
    psi = {E: 1+0j}; ph = {L: np.exp(1j*math.radians(a)), R: np.exp(1j*math.radians(b))}; ph[inv(L)] = ph[L].conjugate(); ph[inv(R)] = ph[R].conjugate(); rt = []
    for n in range(1, 13):
        nw = defaultdict(complex)
        for g, z in psi.items():
            for m, p in ph.items(): nw[mul(g, m)] += z*p
        psi = {g: z for g, z in nw.items() if abs(z) > 1e-12}; rt.append((n, sum(abs(z)**2 for z in psi.values()), len(psi)))
    print("   rule %-7s: sum of |amplitude|^2 after n = 8, 10, 12 moves, 2n-th root: %s; matrices reached after 12: %d" % (name, [round(rt[n-1][1]**(1/(2*n)), 4) for n in (8, 10, 12)], rt[-1][2]))
print("\n== Reading 2. the share of runs of length one")
print("by moves, words in L and R alone: 1/2; reduced words with inverses: 2/3; all words with undone moves kept: 3/4 (each by hand: the chance that the next move is another one)")
def by_size(T):
    one = tot = 0; F = [np.array([[1, 1, 0, 1, 0, 1, 1, 0, 0], [1, 0, 1, 1, 1, 1, 1, 0, 0]], dtype=np.int64)]              # a b c d, last letter, length of the last run, runs, closed ones
    st = F[0]
    while len(st):
        st = st[st[:, 0]+st[:, 3] <= T]; tot += st[:, 6].sum(); one += (st[:, 7]+(st[:, 5] == 1)).sum(); nx = []
        for c in (0, 1):
            y = st.copy(); 
            if c == 0: y[:, 1] += y[:, 0]; y[:, 3] += y[:, 2]
            else: y[:, 0] += y[:, 1]; y[:, 2] += y[:, 3]
            sm = st[:, 4] == c; y[:, 7] += (~sm)&(st[:, 5] == 1); y[:, 6] += ~sm; y[:, 5] = np.where(sm, st[:, 5]+1, 1); y[:, 4] = c; nx.append(y)
        st = np.concatenate(nx); st = st[(st[:, 0]+st[:, 3] <= T) & ~((st[:, 1] == 0) & (st[:, 2] > T)) & ~((st[:, 2] == 0) & (st[:, 1] > T))]
        st = st[(st[:, 1]*st[:, 2] > 0) | (np.maximum(st[:, 1], st[:, 2]) <= T)]
    return one/tot, tot
for T in (50, 200, 800): r, n = by_size(T); print("   by size, trace up to %d: share %.4f (%d runs)" % (T, r, n))
print("   the limit for typical continued fractions, log2(4/3) = %.4f" % math.log2(4/3))
print("\n== Reading 3. where histories go"); rn = random.Random(3); ends = []; left = []
for h in range(400):
    M = E; N_ = E; e3 = []
    for k in range(400):
        m = rn.choice(MOVES)[0]; M = mul(M, m); N_ = mul(m, N_)
        if k in (199, 399): e3.append((M, N_))
    im = lambda g, z: (g[0]*z+g[1])/(g[2]*z+g[3])
    ch = lambda z, w: abs(z-w)/math.sqrt((1+abs(z)**2)*(1+abs(w)**2)); z1, z2 = 1j, 2+3j
    ends.append((ch(im(e3[1][0], z1), im(e3[1][0], z2)), ch(im(e3[0][0], z1), im(e3[1][0], z1)), im(e3[1][0], z1).real)); left.append(ch(im(e3[0][1], z1), im(e3[1][1], z1)))
print("400 random histories of 400 moves, later moves acting first: median distance between two starts %.1e, between move 200 and move 400 %.1e; the ends spread from the 10th to the 90th percentile: %.2f to %.2f" % (np.median([e[0] for e in ends]), np.median([e[1] for e in ends]), *np.quantile([e[2] for e in ends], (.1, .9))))
print("later moves acting last: median distance between move 200 and move 400: %.2f (no limit)" % np.median(left))
