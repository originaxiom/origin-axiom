"""sm3 (fam1-v1-unset-06): banking recomputation for Q0281, from the card's written definitions, own code.
python3 relays/sm3_bank/Q0281/check.py [--control]    the control leaves out the term d.n (a ring meets itself): exit 1

P(n) goes as the product of N^n_i/n_i! times exp(-k (n^T I n - d.n)/(2N));  W(a) = E exp(-k a.n/N);  R(a) = log W(a) + k a.E n/N."""
import math
import sys
import numpy as np

CONTROL = "--control" in sys.argv[1:]
rng = np.random.default_rng(281)
ok = True


def say(text, good):
    global ok
    ok = ok and bool(good)
    print("DECISIVE: %s: %s" % (text, bool(good)))


def info(*a):
    print("  ", *a, flush=True)


class Crowd:
    """the whole sum over n in a box; what is left out is below 1e-14 of it"""

    def __init__(self, I, k, N, top=None):
        self.I, self.k, self.N = np.array(I, float), float(k), N
        r = len(I)
        x = rest(self.I, self.k)
        s = 9.5
        lo = [max(0, int(N*x[i]-s*math.sqrt(N*x[i])-12)) for i in range(r)]
        hi = [int(N*x[i]+s*math.sqrt(N*x[i])+30) for i in range(r)]
        g = np.meshgrid(*[np.arange(a, b+1) for a, b in zip(lo, hi)], indexing="ij")
        n = np.stack([u.ravel() for u in g], 1).astype(float)
        lf = np.array([math.lgamma(m+1) for m in range(max(hi)+1)])
        d = np.zeros(r) if CONTROL else np.diag(self.I)
        L = n.sum(1)*math.log(N)-sum(lf[n[:, i].astype(int)] for i in range(r))
        L -= self.k*(np.einsum("ai,ij,aj->a", n, self.I, n)-n @ d)/(2*N)
        p = np.exp(L-L.max())
        self.n, self.p = n, p/p.sum()
        self.m = self.p @ n/N

    def W(self, a):
        return float(self.p @ np.exp(-self.k*(self.n @ np.asarray(a, float))/self.N))

    def R(self, a):
        """log E exp(-(X - E X)), summed so that nothing is lost by taking off"""
        y = self.k*((self.n/self.N-self.m) @ np.asarray(a, float))
        return math.log1p(float(self.p @ (np.expm1(-y)+y)))


def rest(I, k):
    """x = exp(-k I x), the least of sum x(log x - 1) + k/2 x I x, downhill by Newton with a brake"""
    r = len(I)
    best = None
    E = lambda x: (x*(np.log(x)-1)).sum()+k/2*x @ I @ x
    for t in range(12):
        x = np.exp(-2*np.random.default_rng(t).random(r)) if t else np.full(r, .5)
        for _ in range(4000):
            g = np.log(x)+k*I @ x
            x = x*np.exp(-g/(1+k*I.sum(1).max()))
            if abs(g).max() < 1e-13:
                break
        if best is None or E(x) < best[0]-1e-12:
            best = (E(x), x)
    return best[1]


# 1. the exact steps, for lists with rings that cross themselves
worst = [0, 0, 0]
for t in range(14):
    r = int(rng.integers(1, 4))
    A = rng.integers(0, 4, (r, r))
    I = np.triu(A)+np.triu(A, 1).T
    k, N = float(rng.uniform(.1, 1.2)), int(rng.integers(3, 26))
    C = Crowd(I, k, N)
    # the box has to hold all: from nought, for these small N
    Rm = np.array([C.W(I[i]) for i in range(r)])
    worst[0] = max(worst[0], abs(Rm/C.m-1).max())
    worst[1] = max(worst[1], max(abs(math.log(C.m[i])+k*I[i] @ C.m-C.R(I[i])) for i in range(r)))
    a = rng.integers(0, 4, r).astype(float)
    X = np.exp(-k*(C.n @ a)/N)
    w = float(C.p @ X)
    v = float(C.p @ (X-w)**2)
    worst[2] = max(worst[2], abs(C.R(2*a)-2*C.R(a)-math.log1p(v/w**2)))
info("farthest off: m_i = W(I_i) %.1e; log m_i = -k (I m)_i + R(I_i) %.1e; R(2a) - 2R(a) = log(1 + Var/W^2) %.1e" % tuple(worst))
say("the law of the means with its own source and the rule for twice the probe hold exactly, rings that cross themselves among them", max(worst) < 1e-9)

# 2. simple slopes (1,0), (0,1), (1,2), small k
sl = [(1, 0), (0, 1), (1, 2)]
I3 = np.array([[abs(a[0]*b[1]-a[1]*b[0]) for b in sl] for a in sl], float)
out = []
for N in (6, 12):
    rowm, rows_ = [], []
    for k in (.02, .01, .005):
        C = Crowd(I3, k, N)
        x = rest(I3, k)
        dm = (C.m-x)*2*N/k**2
        ds = k*I3 @ (C.m-x)*2*N/k**3
        rowm.append(dm); rows_.append(ds)
    ex = lambda z: (8*z[2]-6*z[1]+z[0])/3                  # to k -> 0, two orders taken off
    out.append((ex(rowm), ex(rows_)))
    info("N = %d: means above the rest branch, in k^2/(2N):" % N, np.round(ex(rowm), 3), " sizes, in k^3/(2N):", np.round(ex(rows_), 3))
say("(5, 2, 5) and (12, 10, 12)", all(abs(a-np.array([5, 2, 5])).max() < .02 and abs(b-np.array([12, 10, 12])).max() < .04 for a, b in out))

# 3. fixed k, N large
good = True
for I, k in ((I3, 1.0), (I3, 2.5), (np.array([[2., 1], [1, 0]]), 1.5)):
    r = len(I)
    x = rest(I, k)
    H = np.diag(1/x)+k*I
    assert np.linalg.eigvalsh(H).min() > 0
    for a in [np.eye(r)[0], np.arange(1., r+1)]+[I[0]]:
        goal = k*k*a @ np.linalg.solve(H, a)/2
        v = [N*Crowd(I, k, N).R(a) for N in (200, 400, 800)]
        lim = (8*v[2]-6*v[1]+v[0])/3
        good &= abs(lim/goal-1) < .01
        info("k = %.1f a = %s: N R(a) = %.4f %.4f %.4f, taken on %.4f; k^2 a H^-1 a/2 = %.4f" % (k, a, *v, lim, goal))
say("N R(a) goes to k^2 a H^-1 a^T/2 at fixed k", good)

# 4, 5. periods: on the primitive slopes (n, 1) in one handle of a closed surface a period of a continuous function goes as n x + o(n)
k, N = 1.0, 10
C = Crowd(I3, k, N)
x = rest(I3, k)
H = np.diag(1/x)+k*I3
pr = lambda c: np.array([abs(c[0]*s[1]-c[1]*s[0]) for s in sl], float)
ns = [10, 100, 1000, 10000]
q = [k*k*pr((n, 1)) @ np.linalg.solve(H, pr((n, 1)))/2 for n in ns]
info("the coefficient on (n,1), over n:", ["%.3f" % (z/n) for z, n in zip(q, ns)], "; over n^2:", ["%.4f" % (z/n**2) for z, n in zip(q, ns)])
say("the coefficient grows as the square along c^n d, a period only as n", abs(q[-1]/ns[-1]**2/(q[-2]/ns[-2]**2)-1) < .01 and q[-1] > 0)
full = Crowd(I3, k, N)
none = float(full.p[(full.n == 0).all(1)].sum())
assert none > 0
E = lambda n: k*pr((n, 1)) @ full.m
logW = [math.log(full.W(pr((n, 1)))) for n in ns]
one = k*pr((1, 0)) @ full.m
info("log W on (n,1):", ["%.4f" % z for z in logW], " never below log of the chance of no ring: %.4f" % math.log(none))
info("so the exact R over n goes to k a.m of c alone: %.5f, %.5f; but R of c itself is less by %.5f" % ((E(ns[-1])+logW[-1])/ns[-1], one, -math.log(full.W(pr((1, 0))))))
say("the exact R grows as n only; its limit k a.m is not R on c itself, since W < 1", min(logW) >= math.log(none)-1e-9 and abs((E(ns[-1])+logW[-1])/ns[-1]/one-1) < 1e-3 and full.W(pr((1, 0))) < 1-1e-3)
sys.exit(0 if ok else 1)
