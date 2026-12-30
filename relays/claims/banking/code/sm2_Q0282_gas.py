#!/usr/bin/env python3
"""Q0282, by sm2: the gas of counts, reckoned three ways of my own.
1. log Z_N as an exact series in the activities, every power of 1/N kept (fractions); its N^1 and N^0 parts against the claimed closed forms.
2. Z_N summed at N up to 160: N times what is left over settles, for log Z and for its derivatives along a probe.
3. The projected source by a finite difference of the claimed order-one term along the probe.
--control counts the self costs; then the order-one part is another one and the program ends with 1."""
import sys, math
from fractions import Fraction as Q
from itertools import product
CONTROL = "--control" in sys.argv; ok = []
def say(name, good, text):
    ok.append(bool(good)); print(f"DECISIVE: {name}: {'PASS' if good else 'FAIL'} - {text}")
# --- 1. exact: one parameter t, z_i = t w_i; a coefficient is a Laurent polynomial in N, a dict power -> fraction
ORDER = 6
def pmul(a, b):
    r = {}
    for i, x in a.items():
        for j, y in b.items(): r[i + j] = r.get(i + j, 0) + x*y
    return {k: v for k, v in r.items() if v}
def padd(a, b, s=1):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, 0) + s*v
    return {k: v for k, v in r.items() if v}
def exact_log(A, w):
    m = len(w); Z = [dict() for _ in range(ORDER + 1)]
    for n in product(range(ORDER + 1), repeat=m):
        t = sum(n)
        if t > ORDER: continue
        c = Q(1)
        for i in range(m): c *= Q(w[i])**n[i] / math.factorial(n[i])
        cost = sum(A[i][j]*n[i]*n[j] for i in range(m) for j in range(m)) - (0 if CONTROL else sum(A[i][i]*n[i] for i in range(m)))
        e = {t - k: c*(-cost/2)**k / math.factorial(k) for k in range(ORDER + 2)}      # exp(-cost/(2N)) in powers of 1/N, far enough
        Z[t] = padd(Z[t], {k: v for k, v in e.items() if v})
    L = [dict() for _ in range(ORDER + 1)]                                             # t L' = t Z'/Z
    for k in range(1, ORDER + 1):
        s = {p: v*k for p, v in Z[k].items()}
        for j in range(1, k): s = padd(s, pmul({p: v*j for p, v in L[j].items()}, Z[k - j]), -1)
        L[k] = {p: v/k for p, v in s.items()}
    return L
def smul(a, b):
    r = [Q(0)]*(ORDER + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(ORDER + 1 - i): r[i + j] += x*b[j]
    return r
def sexp(a):
    r = [Q(1)] + [Q(0)]*ORDER
    for k in range(1, ORDER + 1): r[k] = sum(j*a[j]*r[k - j] for j in range(1, k + 1))/k
    return r
def closed(A, w):
    m = len(w); x = [[Q(0)]*(ORDER + 1) for _ in range(m)]
    for _ in range(ORDER + 1):
        x = [[Q(0)] + [Q(w[i])*c for c in sexp([-sum(A[i][j]*x[j][k] for j in range(m)) for k in range(ORDER + 1)])[:ORDER]] for i in range(m)]
    lead = [sum(x[i][k] for i in range(m)) + sum(A[i][j]*smul(x[i], x[j])[k] for i in range(m) for j in range(m))/2 for k in range(ORDER + 1)]
    M = [[[A[i][j]*c for c in x[i]] for j in range(m)] for i in range(m)]; P = M; one = [Q(0)]*(ORDER + 1)   # Tr[T - log(1+T)]/2 by powers of D A
    for p in range(2, ORDER + 1):
        P = [[[sum(smul(P[i][l], M[l][j])[k] for l in range(m)) for k in range(ORDER + 1)] for j in range(m)] for i in range(m)]
        one = [one[k] + Q((-1)**p, 2*p)*sum(P[i][i][k] for i in range(m)) for k in range(ORDER + 1)]
    return lead, one
CASES = [([[Q(1)]], [1]), ([[Q(1), Q(2)], [Q(2), Q(1, 3)]], [1, 2]), ([[Q(0), Q(3)], [Q(3), Q(0)]], [2, 1]), ([[Q(1), Q(1, 2), Q(2)], [Q(1, 2), Q(0), Q(1)], [Q(2), Q(1), Q(3)]], [1, 1, 2])]
lead_ok = one_ok = none_above = True; seen = 0
for A, w in CASES:
    L = exact_log(A, w); a, b = closed(A, w)
    for k in range(1, ORDER + 1):
        lead_ok &= L[k].get(1, 0) == a[k]; one_ok &= L[k].get(0, 0) == b[k]; none_above &= all(p <= 1 for p in L[k]); seen += 1
say("the part of order N", lead_ok and none_above, f"sum x + x.Ax/2 to order {ORDER} in the activities, {seen} exact coefficients, none of a higher power of N")
say("the part of order one", one_ok, "Tr[T - log(1+T)]/2, the same coefficients, exact")
# --- 2. numbers, inside e a sum z < 1
def solve(M, v):
    n = len(v); a = [list(M[i]) + [v[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(a[r][i])); a[i], a[p] = a[p], a[i]
        for r in range(n):
            if r != i:
                f = a[r][i]/a[i][i]; a[r] = [u - f*s for u, s in zip(a[r], a[i])]
    return [a[i][n]/a[i][i] for i in range(n)]
A = [[0.6, 1.0], [1.0, 0.3]]; z = [0.2, 0.15]; m = 2
assert math.e*max(map(max, A))*sum(z) < 1
def fixed(h):
    x = [z[i]*math.exp(h[i]) for i in range(m)]
    for _ in range(300): x = [z[i]*math.exp(h[i] - sum(A[i][j]*x[j] for j in range(m))) for i in range(m)]
    return x
def orders(h):
    x = fixed(h); d = (1 + x[0]*A[0][0])*(1 + x[1]*A[1][1]) - x[0]*x[1]*A[0][1]**2
    return sum(x) + sum(x[i]*A[i][j]*x[j] for i in range(m) for j in range(m))/2, (sum(x[i]*A[i][i] for i in range(m)) - math.log(d))/2
def logZ(N, h):                                                # and the mean counts, which are the derivatives by h
    x = fixed(h); top = [int(N*v + 14*math.sqrt(N*v) + 30) for v in x]; terms = []
    for n in product(range(top[0]), range(top[1])):
        c = sum(A[i][j]*n[i]*n[j] for i in range(m) for j in range(m)) - (0 if CONTROL else sum(A[i][i]*n[i] for i in range(m)))
        terms.append((sum(n[i]*(math.log(N*z[i]) + h[i]) - math.lgamma(n[i] + 1) for i in range(m)) - c/(2*N), n))
    b = max(t for t, _ in terms); W = [(math.exp(t - b), n) for t, n in terms]; s = math.fsum(u for u, _ in W)
    return b + math.log(s), [math.fsum(u*n[i] for u, n in W)/s for i in range(m)]
def source(h):
    x = fixed(h); H = [[A[i][j] + (1/x[i] if i == j else 0) for j in range(m)] for i in range(m)]
    AHA = [sum(A[i][k]*solve(H, [A[l][i] for l in range(m)])[k] for k in range(m)) for i in range(m)]
    return x, H, [v/2 for v in AHA]
h0 = [0.0, 0.0]; x, H, r = source(h0); shift = solve(H, r); lead, one = orders(h0); rows = []
for N in (40, 80, 160):
    l, mean = logZ(N, h0); rows.append((N*(l - N*lead - one), *[N*(mean[i] - N*x[i] - shift[i]) for i in range(m)]))
settles = all(abs(rows[2][c] - rows[1][c]) < 0.7*abs(rows[1][c] - rows[0][c]) + 1e-6 and abs(rows[2][c]) < 1 for c in range(3))
say("what is left over is O(1/N), for log Z and its derivatives", settles, "N times it at N = 40, 80, 160: " + "; ".join(" ".join(f"{v:+.3f}" for v in row) for row in rows))
# --- 3. the projected source, one probe direction and two
def along(P, eps=1e-4):
    k = len(P[0]); g = []
    for c in range(k):
        up, dn = ([s*eps*P[i][c] for i in range(m)] for s in (1, -1)); g.append((orders(up)[1] - orders(dn)[1])/(2*eps))
    Hi = [solve(H, [1.0*(i == j) for i in range(m)]) for j in range(m)]
    G = [[sum(P[i][a]*Hi[i][j]*P[j][b] for i in range(m) for j in range(m)) for b in range(k)] for a in range(k)]
    lead2 = []                                                  # the metric is the second change of the leading term
    for a in range(k):
        up, dn = ([s*1e-3*P[i][a] for i in range(m)] for s in (1, -1)); lead2.append((orders(up)[0] - 2*lead + orders(dn)[0])/1e-6)
    p = solve(G, [sum(P[i][a]*shift[i] for i in range(m)) for a in range(k)])
    return max(abs(sum(G[a][b]*p[b] for b in range(k)) - g[a]) for a in range(k)), max(abs(lead2[a] - G[a][a]) for a in range(k))
bad = [along(P) for P in ([[1.0], [2.0]], [[1.0, 0.5], [-1.0, 2.0]])]
say("the projected source and its metric", max(b[0] for b in bad) < 1e-7 and max(b[1] for b in bad) < 1e-5, "P^T H^-1 r is the change of the order-one part along P, and P^T H^-1 P the second change of the leading part")
sys.exit(0 if all(ok) else 1)
