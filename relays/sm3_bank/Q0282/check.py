"""sm3 (fam1-v1-unset-06): banking recomputation for Q0282, from the card's written definitions, own code.
python3 relays/sm3_bank/Q0282/check.py [--control]    the control keeps the self costs in the counting: exit 1

Z_N = sum over n of the product of (N z_i)^n_i/n_i! times exp(-(n^T A n - diag(A).n)/(2N))."""
import itertools
import math
import sys
from fractions import Fraction as F
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(282)
ok = True


def say(text, good):
    global ok
    ok = ok and bool(good)
    print("DECISIVE: %s: %s" % (text, bool(good)))


def info(*a):
    print("  ", *a, flush=True)


def rest(A, z):
    x = z.copy()
    for _ in range(4000):
        x = 0.5*x + 0.5*z*np.exp(-A @ x)
    for _ in range(4):
        x = x - np.linalg.solve(np.eye(len(z)) + (x[:, None]*A), x - z*np.exp(-A @ x))
    return x


def pieces(A, z):
    x = rest(A, z)
    s = np.sqrt(x)
    T = s[:, None]*A*s
    t = np.linalg.eigvalsh(T)
    H = np.diag(1/x) + A
    Hi = np.linalg.inv(H)
    return x, x.sum() + x @ A @ x/2, 0.5*np.sum(t - np.log1p(t)), Hi @ np.diag(A @ Hi @ A)/2, Hi, 0.5*t.sum()


def whole(A, z, N):
    """log Z_N - N z.1-free height and the mean counts, by whole sums; what is left out is far below 1e-15"""
    x = rest(A, z)
    lo = [max(0, int(N*q - 11*math.sqrt(N*q) - 14)) for q in x]
    hi = [int(N*q + 11*math.sqrt(N*q) + 34) for q in x]
    g = np.meshgrid(*[np.arange(a, b+1) for a, b in zip(lo, hi)], indexing="ij")
    n = np.stack([u.ravel() for u in g], 1).astype(float)
    lf = np.array([math.lgamma(m+1) for m in range(max(hi)+1)])
    d = np.zeros(len(z)) if CONTROL else np.diag(A)
    L = sum(n[:, i]*math.log(N*z[i]) - lf[n[:, i].astype(int)] for i in range(len(z)))
    L = L - (np.einsum("ai,ij,aj->a", n, A, n) - n @ d)/(2*N)
    m = L.max()
    p = np.exp(L-m)
    S = p.sum()
    return m + math.log(S), (p @ n)/S


def draw(k, load):
    A = rng.uniform(0, 1, (k, k))
    A = (A + A.T)/2
    z = rng.uniform(.3, 1, k)
    return A*rng.uniform(.5, 2), z, load


print("1. the constant and its derivative, by whole sums")
worst, worstd, signs, slope = 0, 0, set(), []
cases = []
for k, load in ((1, .9), (1, .5), (2, .95), (2, .7), (2, .95), (3, .9), (3, .8)):
    A, z, _ = draw(k, load)
    if k == 2 and load == .95:
        A[0, 0], A[1, 1] = .1*A[0, 1], .2*A[0, 1]            # not positive as a form
    z = z*load/(math.e*A.max()*z.sum())
    cases.append((A, z))
A = np.array([[0., 1.], [1., 0.]]); cases.append((A, np.array([.17, .18])))    # like ones do not touch at all
for A, z in cases:
    x, height, const, shift, Hi, self_ = pieces(A, z)
    signs.add(bool(np.linalg.eigvalsh(A)[0] > 0))
    Ns = (40, 80, 160) if len(z) < 3 else (30, 60, 120)
    v = [whole(A, z, N) for N in Ns]
    e = [a - N*height for (a, _), N in zip(v, Ns)]
    d = [b - N*x for (_, b), N in zip(v, Ns)]
    lim = lambda q: (q[0] - 6*q[1] + 8*q[2])/3               # takes off 1/N and 1/N^2
    worst = max(worst, abs(lim(e) - const))
    worstd = max(worstd, np.abs(lim(d) - shift).max())
    slope.append((e[0]-const)/(e[1]-const))
    info("labels", len(z), " bound e max A sum z = %.2f" % (math.e*A.max()*z.sum()), " constant %.8f, found %.8f" % (const, lim(e)), " with self costs kept it would be %.8f" % (const-self_))
info("largest miss: constant %.1e, mean count %.1e; what is left halves when N doubles: %s" % (worst, worstd, [round(float(s), 3) for s in slope]))
say("log Z_N = N(sum x + x A x/2) + Tr[T - log(1+T)]/2 + O(1/N), also for A that is not a positive form", worst < 2e-6 and signs == {True, False} and all(1.8 < s < 2.2 for s in slope))
say("after one derivative in log z the constant is H^-1 diag(A H^-1 A)/2", worstd < 2e-6)

print("2. connected graphs through five copies, exactly, one label and two")


def connected(v):
    E = list(itertools.combinations(range(v), 2))
    out = {}
    for m in range(1 << len(E)):
        es = [E[i] for i in range(len(E)) if m >> i & 1]
        if len(es) < v-1:
            continue
        r = list(range(v))
        def top(i):
            while r[i] != i:
                i = r[i]
            return i
        for a, b in es:
            r[top(a)] = top(b)
        if len({top(i) for i in range(v)}) == 1:
            out.setdefault(len(es), []).append(es)
    return out


def graph_side(v, A):
    """by labels of the v copies: the parts of order N and 1 of the sum over connected graphs of products of (exp(-A/N) - 1), over v!"""
    C = connected(v)
    k = len(A)
    tree, one = {}, {}
    for lab in itertools.product(range(k), repeat=v):
        key = tuple(lab.count(i) for i in range(k))
        for es in C.get(v-1, [()] if v == 1 else []):
            w = F(1)
            for a, b in es:
                w *= -A[lab[a]][lab[b]]
            tree[key] = tree.get(key, 0) + w/math.factorial(v)
            # second order of one edge: exp(-A/N) - 1 = -A/N (1 - A/(2N) + ...)
            one[key] = one.get(key, 0) + w*sum(-A[lab[a]][lab[b]]/2 for a, b in es)/math.factorial(v)
        for es in C.get(v, []):
            w = F(1)
            for a, b in es:
                w *= -A[lab[a]][lab[b]]
            one[key] = one.get(key, 0) + w/math.factorial(v)
    return tree, one


# power series in z for the resummed side: dict key -> Fraction, up to degree 5
D = 5


def mul(p, q):
    o = {}
    for a, u in p.items():
        for b, w in q.items():
            c = tuple(i+j for i, j in zip(a, b))
            if sum(c) <= D and u and w:
                o[c] = o.get(c, 0) + u*w
    return o


def add(*ps):
    o = {}
    for c, p in ps:
        for a, u in p.items():
            o[a] = o.get(a, 0) + c*u
    return o


def resummed(A):
    k = len(A)
    unit = {tuple([0]*k): F(1)}
    e = [tuple(int(i == j) for j in range(k)) for i in range(k)]
    x = [{e[i]: F(1)} for i in range(k)]
    for _ in range(D):
        new = []
        for i in range(k):
            y = add(*[(-A[i][j], x[j]) for j in range(k)])
            ex, term = dict(unit), dict(unit)
            for m in range(1, D+1):
                term = {a: u/m for a, u in mul(term, y).items()}
                ex = add((F(1), ex), (F(1), term))
            new.append(mul({e[i]: F(1)}, ex))
        x = new
    h = add(*[(F(1), q) for q in x], *[(A[i][j]/2, mul(x[i], x[j])) for i in range(k) for j in range(k)])
    M = [[{a: A[i][j]*u for a, u in x[i].items()} for j in range(k)] for i in range(k)]     # D A, same traces as T
    P = M
    c = {}
    for m in range(1, D+1):
        t = add(*[(F(1), P[i][i]) for i in range(k)])
        if m > 1 or CONTROL:
            c = add((F(1), c), (F((-1)**m, 2*m), t))
        P = [[add(*[(F(1), mul(P[i][l], M[l][j])) for l in range(k)]) for j in range(k)] for i in range(k)]
    return h, c


for A in ([[F(3, 7)]], [[F(1, 3), F(2, 5)], [F(2, 5), F(1, 7)]]):
    h, c = resummed(A)
    good = True
    count = 0
    for v in range(1, D+1):
        tr, one = graph_side(v, A)
        for key in set(tr) | set(one) | {a for a in h if sum(a) == v} | {a for a in c if sum(a) == v}:
            good &= h.get(key, 0) == tr.get(key, 0) and c.get(key, 0) == one.get(key, 0)
            count += 1
    say("trees give the height, one ring or one edge taken twice gives the constant, exactly: %d label(s), %d coefficients" % (len(A), count), good)

print("3. the source as a field sees it")
miss, plain = 0, 0
for A, z in cases[2:7]:
    k = len(z)
    P = rng.normal(size=(k, max(1, k-1)))
    x, _, _, shift, Hi, _ = pieces(A, z)
    r = np.diag(A @ Hi @ A)/2
    p = np.linalg.solve(P.T @ Hi @ P, P.T @ Hi @ r)
    # the field's own first derivatives: constant's derivative by differences, and the second derivative of the height
    step = 1e-4
    c = lambda y: pieces(A, z*np.exp(P @ y))
    q = P.shape[1]
    I = np.eye(q)*step
    grad = np.array([(8*(c(I[i])[2]-c(-I[i])[2]) - (c(2*I[i])[2]-c(-2*I[i])[2]))/(12*step) for i in range(q)])
    hess = np.array([P.T @ (c(I[i])[0]-c(-I[i])[0])/(2*step) for i in range(q)])
    miss = max(miss, np.abs(np.linalg.solve(hess, grad) - p).max(), np.abs(hess - P.T @ Hi @ P).max())
info("largest miss %.1e" % miss)
say("P^T H^-1 P is the second derivative of the height in the field, P^T H^-1 r the derivative of the constant, and p solves the one by the other", miss < 1e-6)

print("4. the bound")
m = 0
for _ in range(3000):
    k = rng.integers(1, 6)
    A = rng.uniform(0, 1, (k, k))**rng.uniform(.2, 4); A = (A+A.T)/2
    z = rng.uniform(0, 1, k)+1e-6; z *= rng.uniform(.01, .9999)/(math.e*A.max()*z.sum())
    x = z.copy()
    for _ in range(60):
        x = z*np.exp(-A @ x)
    s = np.sqrt(x); m = max(m, np.abs(np.linalg.eigvalsh(s[:, None]*A*s)).max())
info("largest size of an eigenvalue of T on 3000 lists inside the bound: %.4f; 1/e = %.4f" % (m, 1/math.e))
say("inside the bound T stays below 1/e, so that 1 + T and H are positive", m < 1/math.e)
sys.exit(0 if ok else 1)
