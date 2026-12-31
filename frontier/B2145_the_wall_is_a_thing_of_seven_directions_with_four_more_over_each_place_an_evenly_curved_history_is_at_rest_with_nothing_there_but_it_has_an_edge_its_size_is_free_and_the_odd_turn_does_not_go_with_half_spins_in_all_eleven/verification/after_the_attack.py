"""B2145 after the web seat's hostile reading (A209, row 2734): its cheaper door, and its condition on the odd turn, tried by main.  Exact; no data."""
from math import lcm
import sympy as sp
def cheaper_door():
    """one further direction: dr^2 + e^(2r) (- dt^2 + three flat) + 1/2 (dx^2 + dy^2 + dz^2)/z^2; is Ricci minus four times the measure at every place?"""
    r, t, a, b, c, x, y, z = q = sp.symbols('r t a b c x y z', positive=True); e = sp.exp(2 * r); n = 8
    g = sp.diag(1, -e, e, e, e, 1 / (2 * z**2), 1 / (2 * z**2), 1 / (2 * z**2)); gi = g.inv()
    G = [[[sum(gi[i, m] * (sp.diff(g[m, j], q[k]) + sp.diff(g[m, k], q[j]) - sp.diff(g[j, k], q[m])) for m in range(n)) / 2 for k in range(n)] for j in range(n)] for i in range(n)]
    R = sp.Matrix(n, n, lambda j, k: sp.simplify(sum(sp.diff(G[i][j][k], q[i]) - sp.diff(G[i][j][i], q[k]) + sum(G[i][i][m] * G[m][j][k] - G[i][k][m] * G[m][j][i] for m in range(n)) for i in range(n))))
    return sp.simplify(R + 4 * g) == sp.zeros(n), sp.integrate(sp.exp(2 * r), (r, 0, sp.oo))
def goes(m):
    """the turn takes the history's three to their opposite and turns the four by an m-th part of a round, from the side that goes with every turning of the history.
    It is nothing on the directions when done lcm(2, m) times.  On the half spins that do not hear that side three mirrors done twice are a minus, so there it is then (-1)^(lcm(2, m)/2)"""
    return (lcm(2, m) // 2) % 2 == 0
if __name__ == "__main__":
    ok, end = cheaper_door(); print("one further direction, the history closed and evenly curved: Ricci is minus four times the measure everywhere:", ok, "| what gravity in our four is spread over:", end)
    print("the odd turn goes with half spins in all eleven if the four are turned by an m-th part, m to 24:", [m for m in range(1, 25) if goes(m)])
    print("then the turn done twice turns the four over or more, so it is a fold, and an even number of adds meets there; is five among them?", any(goes(m) and 5 % (m // 2) == 0 for m in range(1, 25)))
