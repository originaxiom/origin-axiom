#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0193: an own recomputation from the claim card's definitions (sympy).
On g = -N^2 ds^2 + h, h = dt^2 + exp(-2t)(dx^2 + dy^2) (the cusp, curvature -1), N(t, x, y) general: the 4D Ricci tensor
from the metric, the null contraction, Delta_h, the trace inequality, the torus-mean inequality, the cutoff Laplacian and
the exp(-t) control.
    python3 relays/claims/banking/q0193_own.py             the decisive run
    python3 relays/claims/banking/q0193_own.py --control   the failing control: the drift sign flipped in Delta_h
Exit 0 when the run computed; with --control, 1 when the card's identities are lost."""
import sys
ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
import sympy as sp
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False
s, t, x, y = sp.symbols("s t x y", real=True)
X = [s, t, x, y]
N = sp.Function("N", positive=True)(t, x, y)
def ricci(g):
    gi = g.inv(); n = 4
    G = [[[sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(n)) / 2
           for c in range(n)] for b in range(n)] for a in range(n)]
    R = sp.zeros(n)
    for b in range(n):
        for c in range(n):
            R[b, c] = sp.simplify(sum(sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c])
                                      + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for d in range(n))
                                      for a in range(n)))
    return R
e = sp.exp(-2 * t)
h = sp.diag(1, e, e)
g = sp.diag(-N ** 2, 1, e, e)
R = ricci(g)
# spatial pieces from h alone
Y = [t, x, y]; hi = h.inv()
Gh = [[[sum(hi[a, d] * (sp.diff(h[d, b], Y[c]) + sp.diff(h[d, c], Y[b]) - sp.diff(h[b, c], Y[d])) for d in range(3)) / 2
        for c in range(3)] for b in range(3)] for a in range(3)]
Hess = sp.Matrix(3, 3, lambda i, j: sp.diff(N, Y[i], Y[j]) - sum(Gh[k][i][j] * sp.diff(N, Y[k]) for k in range(3)))
Lap = sp.simplify(sum(hi[i, j] * Hess[i, j] for i in range(3) for j in range(3)))
lap_card = sp.diff(N, t, 2) + (2 if CONTROL else -2) * sp.diff(N, t) + sp.exp(2 * t) * (sp.diff(N, x, 2) + sp.diff(N, y, 2))
c1 = sp.simplify(Lap - lap_card) == 0
c2 = sp.simplify(R[0, 0] - N * lap_card) == 0
c3 = all(sp.simplify(R[0, j]) == 0 for j in (1, 2, 3))
c4 = all(sp.simplify(R[i + 1, j + 1] - (-2 * h[i, j] - Hess[i, j] / N)) == 0 for i in range(3) for j in range(3))
show("Delta_h N = N_tt - 2N_t + exp(2t) Delta_flat N; Ric_ss = N Delta_h N; Ric_si = 0; Ric_ij = -2h_ij - Hess_ij N / N",
     (c1, c2, c3, c4), c1 and c2 and c3 and c4)
# null contraction for h-unit v: the three frame directions and a rotated one
th, ph = sp.symbols("theta phi", real=True)
vs = [sp.Matrix([1, 0, 0]), sp.Matrix([0, sp.exp(t), 0]), sp.Matrix([0, 0, sp.exp(t)]),
      sp.Matrix([sp.cos(th), sp.sin(th) * sp.cos(ph) * sp.exp(t), sp.sin(th) * sp.sin(ph) * sp.exp(t)])]
nul = []
for v in vs:
    k = sp.Matrix([1 / N, v[0], v[1], v[2]])
    assert sp.simplify((k.T * g * k)[0]) == 0
    lhs = (k.T * R * k)[0]
    rhs = -2 + (lap_card - (v.T * Hess * v)[0]) / N
    nul.append(sp.simplify(sp.expand_trig(lhs - rhs)) == 0)
tr = sp.simplify(sum(-2 + (lap_card - (v.T * Hess * v)[0]) / N for v in vs[:3]) - (2 * lap_card / N - 6)) == 0
show("Ric_g(k, k) = -2 + (Delta_h N - Hess N(v, v)) / N for k = N^-1 d_s + v (three frame v and a rotated v); the sum over "
     "three orthonormal v is 2 Delta_h N / N - 6 (so null convergence gives Delta_h N >= 3N)", (nul, tr), all(nul) and tr)
# radial: Ric(k,k) >= 0 with v = d_t reads -2N_t + exp(2t) Delta_flat N >= 2N; the torus mean kills the flat Laplacian
rad = sp.simplify(N * (-2 + (lap_card - Hess[0, 0]) / N) - (-2 * sp.diff(N, t) + sp.exp(2 * t) * (sp.diff(N, x, 2) + sp.diff(N, y, 2)) - 2 * N)) == 0
m, t0, m0 = sp.Function("m"), sp.symbols("t0"), sp.symbols("m0", positive=True)
bound = m0 * sp.exp(-(t - t0))
integ = sp.integrate(bound * sp.exp(-2 * t), (t, t0, sp.oo))
chi = sp.Function("chi")(t)
lapchi = sp.simplify(sum(hi[i, j] * (sp.diff(chi, Y[i], Y[j]) - sum(Gh[k][i][j] * sp.diff(chi, Y[k]) for k in range(3)))
                         for i in range(3) for j in range(3)))
cut = sp.simplify(lapchi - (sp.diff(chi, t, 2) - 2 * sp.diff(chi, t))) == 0
# divergence form: exp(-2t) Delta_h f = d_t(exp(-2t) f_t) + d_x(f_x) + d_y(f_y), so the pairing integrates by parts
f = sp.Function("f")(t, x, y)
divf = sp.simplify(sp.exp(-2 * t) * lap_card.subs(N, f).doit()
                   - (sp.diff(sp.exp(-2 * t) * sp.diff(f, t), t) + sp.diff(f, x, 2) + sp.diff(f, y, 2))) == 0
show("radial null convergence = -2N_t + exp(2t) Delta_flat N - 2N >= 0 (torus mean: m' <= -m); the bound m0 exp(-(t - t0)) "
     "integrates against exp(-2t) to; Delta_h chi(t) = chi'' - 2chi'; exp(-2t) Delta_h is in divergence form",
     (rad, sp.simplify(integ), cut, divf), rad and sp.simplify(integ - m0 / 3 * sp.exp(-2 * t0)) == 0 and cut and divf)
gc = sp.diag(-sp.exp(-2 * t), 1, e, e)
Rc = ricci(gc)
ctl = sp.simplify(Rc + 3 * gc).is_zero_matrix
show("N = exp(-t): Ric_g = -3g (null convergence saturated)", ctl, ctl)
sys.exit((1 if not ok else 0) if CONTROL else 0)
