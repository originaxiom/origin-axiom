"""B2151 (Review 105): six small reckonings that the readers' findings asked for.  No measured number.   python3 what_the_readers_asked.py
1. B2138: with the turning of a force along ours alone, how often does one of ours shrink, without and with gravity's own walls among ours?
2. B2141: one step of the ring, with each cube root and with a minus on the turn: what stands?
3. B2142: for a step on which the turn has a minus: is the coloured companion light and the doublet not?
4. B2144: rows 1, 1, m - 1: the three more of the one hand, for every m from three on: the formula beside the program.
5. B2059: the turn is minus a turn round the axis by a half round and half of the axis's own angle, m = n - 1: is the window whole, all of one hand?
6. B2147: the area of a bent sheet from the metric of the page itself, twist and all: twice its second order less (slopes^2 - 3 V^2), the slopes taken with the twist?"""
import importlib.util, pathlib, sys
from fractions import Fraction as F
import numpy as np
ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "frontier").is_dir())


def load(b, name):
    p = next((ROOT / "frontier").glob(b + "_*")) / "verification" / (name + ".py"); sys.path.insert(0, str(p.parent)); s = importlib.util.spec_from_file_location("asked_" + name, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


def shrinks(n=1_000_000):
    rng = np.random.default_rng(3); d = rng.normal(size=(n, 6)); d -= d.mean(1, keepdims=True); a = (1 / 6 + d * np.sqrt(5 / 6) / np.linalg.norm(d, axis=1, keepdims=True))[:, :3]; s = a.sum(1, keepdims=True)
    turn = (1 - s + a > 0).all(1); own = (1 - s + 2 * a > 0).all(1); return [round(float((a[ok] < 0).any(1).mean()), 2) for ok in (turn, turn & own)]


def once():
    m = load("B2141", "step_and_roots"); S = [(s, 1) for s in m.SCREWS]; return [[m.light(2, 1, True, S + [(m.TURN, t), (m.STEP, pow(m.W, k, m.P))])[1] for k in range(3)] for t in (1, m.P - 1)]


def step_with_a_minus():
    m = load("B2142", "light_with_a_cube_root"); H = m.run("LLLP" * 3); r = [(m.root(3, i), m.root(3, j)) for i in range(3) for j in range(3) if (i, j) != (0, 0)]; r = [x for x in r if all(m.fox(w, x)[1] == v for w, v in zip(H, x))]
    return sorted({m.solutions(H, x, -1) for x in r}), m.solutions(H, (1, 1), -1)


def by_formula(m, k):
    """bendings 2, 1 or 1, 0 and steps 0, 1, by Riemann and Roch: see the page, B2144, section 4"""
    k = min(k % m, m - k % m); return (3, 0) if k < 2 else (4, 1)


def window(): m = load("B2059", "state_and_axis"); return all(m.table(n, b, n - 1).get(x, 0) == (1 if b < x < F(1, 2) - b else 0) for n in (2, 4, 6, 8, 10, 14) for b in (F(0), F(1, 8), F(1, 6)) for x in m.table(n, b, n - 1) if 0 < x < F(1, 2) and x != b)


def bent_sheet():
    import contextlib, io
    import sympy as sp
    with contextlib.redirect_stdout(io.StringIO()): m = load("B2147", "near_the_sheet")
    q, s = m.q, sp.symbols("s"); V = sp.symbols("v1:%d" % (q + 1)); p = sp.Matrix(q, 3, sp.symbols("p1:%d" % (3 * q + 1))); g = m.g.subs(dict(zip(m.Y, [s * v for v in V])))
    J = sp.Matrix.vstack(sp.eye(3), s * p); hh = m.h**2; ind = (J.T * g * J * hh).expand()                                      # the sheet y = s V(x), slopes p; in the history's own rods
    D = sp.Matrix(q, 3, lambda k, i: m.h * (p[k, i] + sp.diff(m.rows[k][i], m.Y[k ^ 1]) * V[k ^ 1]))
    return sp.expand(sp.diff(ind.det(), s, 2).subs(s, 0) / 2 - (sum(x * x for x in D) - 3 * sum(v * v for v in V)))


if __name__ == "__main__":
    a = shrinks(); print("1. one of ours shrinks: turning alone %.2f; with gravity's own walls among ours %.2f" % tuple(a))
    b = once(); print("2. once, with 1, w, w w: the turn", b[0], "| the turn with a minus", b[1])
    c = step_with_a_minus(); print("3. steps on which the turn has a minus: with a cube root", c[0], "| with nothing heard", c[1])
    m = load("B2144", "a_line_times_a_surface"); d = all(tuple(map(len, m.light(j, k))) == by_formula(j, k) for j in range(3, 61) for k in range(j)); print("4. rows 1, 1, m - 1: program and formula alike for m from 3 to 60 and every phase:", d)
    e = window(); print("5. m = n - 1: just the window stands, all of one hand:", e)
    f = bent_sheet(); print("6. the bent sheet, from the metric: what is left over", f)
    sys.exit(0 if f == 0 and a == [0.85, 0.80] and b == [[[0, 1, 0, 0]] * 3, [[0, 0, 1, 0]] * 3] and c == ([1], 0) and d and e else 1)
