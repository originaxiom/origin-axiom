"""B2146: the step on which the web seat's Theorem A stands, from the metric itself.  Exact, for unknown functions of two directions of the base; no data.
The whole: e^(2A) (our flat four) + e^(2A) (dz^2 + e^(2 s) dw^2 + f^2 (evenly curved history)), A, s, f any functions of z and w.  Light sees the bracket without e^(2A), up to what the warp adds.
Asked: is Ricci along a light ray that runs along the history, times what makes it a length of one, equal to Lap_m ln(1/f) - 2/f^2, with m = e^((n + 2) A) f^3 (the base's own measure), n = 5 further directions?"""
import sympy as sp
def ricci(g, q):
    n = len(q); gi = g.inv(); G = [[[sum(gi[i, m] * (sp.diff(g[m, j], q[k]) + sp.diff(g[m, k], q[j]) - sp.diff(g[j, k], q[m])) for m in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]
    return lambda j, k: sp.simplify(sum(sp.diff(G[i][j][k], q[i]) - sp.diff(G[i][j][i], q[k]) + sum(G[i][i][m] * G[m][j][k] - G[i][k][m] * G[m][j][i] for m in range(n)) for i in range(n)))
def step(curving=-1):
    t, a, b, c, z, w, x, y, h = q = sp.symbols('t a b c z w x y h', positive=True); A, s, f = [sp.Function(n)(z, w) for n in 'Asf']; e = sp.exp(2 * A)
    hist = 1 / h**2 if curving < 0 else sp.Integer(1)                                       # the saddle space, or a flat one as the control
    g = sp.diag(-e, e, e, e, e, e * sp.exp(2 * s), e * f**2 * hist, e * f**2 * hist, e * f**2 * hist); R = ricci(g, q)
    ray = R(0, 0) + R(8, 8) / (f**2 * hist)                                                  # k = d_t + (1/(f h^-1)) d_h, a light ray along the history
    u = sp.log(1 / f); D = sp.exp(7 * A) * f**3 * sp.exp(s); lap = (sp.diff(D * sp.diff(u, z), z) + sp.diff(D * sp.exp(-2 * s) * sp.diff(u, w), w)) / D
    return sp.simplify(ray - (lap - (2 / f**2 if curving < 0 else 0)))
if __name__ == "__main__":
    print("the ray along an evenly curved history is Lap_m ln(1/f) - 2/f^2, nothing left over:", step() == 0)
    print("control, a flat history with the same sentence without its curving:", step(0) == 0, "; and with the curving where there is none:", sp.simplify(step(0) - 2 / sp.Function('f')(*sp.symbols('z w', positive=True))**2) == 0)
