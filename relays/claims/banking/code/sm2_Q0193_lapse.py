#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0193, the local identities of its proof recomputed exactly. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0193_lapse.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0193_lapse.py --control  # the cusp metric read as dt^2 + e^(+2t) h_flat (still hyperbolic, t -> -t): the cusp Laplacian, the radial form, the cutoff and the control lapse fail, exit 1

On g = -N^2 ds^2 + h, with h = dt^2 + e^(-2t)(dx^2 + dy^2) (one cusp, curvature -1) and N = N(t, x, y) > 0 arbitrary, the
full 4D Ricci tensor is computed from the Christoffel symbols. Checked:
  * Ric_h = -2h, so sectional curvature -1 in three dimensions.
  * Ric_ss = N Delta_h N, Ric_si = 0, and Ric_ij = Ric_h,ij - Hess_h,ij N / N, with Delta_h = div grad.
  * For the null vector k = N^-1 d_s + v, with v h-unit along each of e_t = d_t, e_x = e^t d_x and e_y = e^t d_y:
    Ric(k, k) = -2 + (Delta N - Hess N(v, v)) / N.
  * The sum over the three gives -6 + 2 Delta N / N, so null convergence gives Delta N >= 3N.
  * Delta_h N = N_tt - 2 N_t + e^(2t)(N_xx + N_yy).
  * The radial inequality Ric(k_t, k_t) >= 0 reads -2 N_t + e^(2t) Delta_flat N >= 2N. On a torus mean the flat
    Laplacian integrates to zero, so mean' <= -mean.
  * A radial cutoff has Delta chi = chi'' - 2 chi'.
  * The local control N = e^-t has Ric_g = -3 g, so it saturates null convergence.
The global part (the L^1 bound, then the cutoff pairing 3 int chi_R N <= int N Delta chi_R -> 0) is a proof, read and
checked in the seal's reason, not computed.
"""
import sys
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
s, t, x, y = sp.symbols("s t x y", real=True)
X = [s, t, x, y]
N = sp.Function("N", positive=True)(t, x, y)
w = sp.exp(2 * t) if CONTROL else sp.exp(-2 * t)
g = sp.diag(-N ** 2, 1, w, w)
gi = g.inv()
def christoffel(g, gi, X):
    n = len(X)
    return [[[sp.simplify(sum(gi[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(n)) / 2)
              for c in range(n)] for b in range(n)] for a in range(n)]
def ricci(g, gi, X):
    G = christoffel(g, gi, X); n = len(X)
    R = sp.zeros(n, n)
    for b in range(n):
        for c in range(n):
            R[b, c] = sp.simplify(sum(sp.diff(G[a][b][c], X[a]) - sp.diff(G[a][b][a], X[c]) for a in range(n))
                                  + sum(G[a][a][d] * G[d][b][c] - G[a][c][d] * G[d][b][a] for a in range(n) for d in range(n)))
    return R
Ric = ricci(g, gi, X)
h = g[1:, 1:]; hi = h.inv(); Y3 = [t, x, y]
Rich = ricci(h, hi, Y3)
Gh = christoffel(h, hi, Y3)
grad = [sp.diff(N, v) for v in Y3]
Hess = sp.Matrix(3, 3, lambda i, j: sp.diff(N, Y3[i], Y3[j]) - sum(Gh[k][i][j] * grad[k] for k in range(3)))
sqrt_h = sp.sqrt(h.det())
Lap = sp.simplify(sum(sp.diff(sqrt_h * sum(hi[i, j] * grad[j] for j in range(3)), Y3[i]) for i in range(3)) / sqrt_h)
ok["Ric_h = -2h"] = sp.simplify(Rich + 2 * h) == sp.zeros(3, 3)
ok["Ric_ss"] = sp.simplify(Ric[0, 0] - N * Lap) == 0
ok["Ric_si"] = all(sp.simplify(Ric[0, i]) == 0 for i in (1, 2, 3))
ok["Ric_ij"] = sp.simplify(Ric[1:, 1:] - (Rich - Hess / N)) == sp.zeros(3, 3)
ok["cusp Laplacian"] = sp.simplify(Lap - (sp.diff(N, t, 2) - 2 * sp.diff(N, t) + sp.exp(2 * t) * (sp.diff(N, x, 2) + sp.diff(N, y, 2)))) == 0
units = [sp.Matrix([0, 1, 0, 0]), sp.Matrix([0, 0, sp.sqrt(1 / w), 0]), sp.Matrix([0, 0, 0, sp.sqrt(1 / w)])]
kk = []; kform = True
for v in units:
    k = v + sp.Matrix([1 / N, 0, 0, 0])
    nul = sp.simplify((k.T * g * k)[0, 0]) == 0
    val = sp.simplify((k.T * Ric * k)[0, 0])
    vh = v[1:, 0]
    kform &= nul and sp.simplify(val - (-2 + (Lap - (vh.T * Hess * vh)[0, 0]) / N)) == 0
    kk.append(val)
ok["Ric(k, k)"] = kform
ok["trace"] = sp.simplify(sum(kk) - (-6 + 2 * Lap / N)) == 0
radial = sp.simplify(kk[0] * N - (-2 * sp.diff(N, t) + sp.exp(2 * t) * (sp.diff(N, x, 2) + sp.diff(N, y, 2)) - 2 * N))
ok["radial form"] = radial == 0
chi = sp.Function("chi")(t)
lap_chi = sp.simplify(sum(sp.diff(sqrt_h * sum(hi[i, j] * sp.diff(chi, Y3[j]) for j in range(3)), Y3[i]) for i in range(3)) / sqrt_h)
ok["cutoff Laplacian"] = sp.simplify(lap_chi - (sp.diff(chi, t, 2) - 2 * sp.diff(chi, t))) == 0
gc = g.subs(N, sp.exp(-t)).doit(); gci = gc.inv()
Ricc = ricci(gc, gci, X)
ok["control lapse"] = sp.simplify(Ricc + 3 * gc) == sp.zeros(4, 4)
print("Ric_h = -2h: %s; Ric_ss = N Delta N: %s; Ric_si = 0: %s; Ric_ij = Ric_h - Hess N / N: %s; Delta_h N = N_tt - 2N_t + e^2t Delta_flat N: %s"
      % (ok["Ric_h = -2h"], ok["Ric_ss"], ok["Ric_si"], ok["Ric_ij"], ok["cusp Laplacian"]))
print("Ric(k, k) = -2 + (Delta N - Hess N(v, v))/N for k null along e_t, e_x, e_y: %s; their sum -6 + 2 Delta N / N: %s; radial form -2N_t + e^2t Delta_flat N - 2N: %s;"
      " Delta chi = chi'' - 2chi': %s; N = e^-t gives Ric = -3g: %s"
      % (ok["Ric(k, k)"], ok["trace"], ok["radial form"], ok["cutoff Laplacian"], ok["control lapse"]))
print("DECISIVE: for g = -N^2 ds^2 + h on a hyperbolic cusp, Ric_ss = N Delta N, Ric_si = 0, Ric_ij = Ric_h - Hess N / N, Ric(k, k) = -2 + (Delta N -"
      " Hess N(v, v))/N, so null convergence forces Delta N >= 3N and, radially, -2N_t + e^2t Delta_flat N >= 2N (mean' <= -mean): %s"
      % all(ok[k] for k in ("Ric_h = -2h", "Ric_ss", "Ric_si", "Ric_ij", "cusp Laplacian", "Ric(k, k)", "trace", "radial form")))
print("DECISIVE: the cutoff Laplacian is chi'' - 2chi', and the isolated cusp with N = e^-t has Ric = -3g (saturating null convergence): %s"
      % (ok["cutoff Laplacian"] and ok["control lapse"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: the local identities hold exactly; the global argument is checked in the reason" if good
                      else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
