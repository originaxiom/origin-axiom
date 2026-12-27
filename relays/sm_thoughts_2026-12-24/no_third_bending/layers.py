"""NO_THIRD_BENDING.md: the layers of an open history, and what the turn does to the two inner bendings.
A run of L and F (F: add and swap). Block i for move i; w_i is the angle at its two crossing edges; at an F the pivot changes."""
import numpy as np
from scipy.optimize import linprog
B = np.array([1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510])
def lob(t):
    """Lobachevsky's function"""
    t = np.asarray(t, float); k = np.arange(1, 9); s = np.sign(np.mod(t + np.pi / 2, np.pi) - np.pi / 2); u = np.abs(np.mod(t + np.pi / 2, np.pi) - np.pi / 2) + 1e-300; x = 2 * u
    return s * (.5 * x * (1 - np.log(x)) + .5 * sum(abs(B[i - 1]) * x ** (2 * i + 1) / (2 * i * np.prod(np.arange(1, 2 * i + 2, dtype=float))) for i in k)) if np.all(x < 2.2) else _lob(t)
def _lob(t):
    n = np.arange(1, 4000); t = np.atleast_1d(t); return .5 * (np.sin(2 * np.outer(t, n)) / n ** 2).sum(1)
def angles(run):
    """rows: w, side one (the pivot, or at an F the old pivot), side two (the other, or at an F the new pivot), each as a linear thing in w and a constant"""
    n = len(run); I = np.eye(n); W, X, Y = [], [], []
    for i, m in enumerate(run):
        a, b, c = I[i], I[(i - 1) % n], I[(i + 1) % n]; W.append((a, 0.))
        if m == "F": X.append(((b - a - c) / 2, np.pi / 2)); Y.append(((c - a - b) / 2, np.pi / 2))
        else: X.append(((b + c) / 2 - a, 0.)); Y.append((-(b + c) / 2, np.pi))
    M = np.array([r[0] for r in W + X + Y]); return M, np.array([r[1] for r in W + X + Y])
def blocks(run):
    """the angles of greatest volume; all blocks stand the right way round if all angles are positive"""
    M, c = angles(run); n = len(run); lp = linprog(np.r_[np.zeros(n), -1], A_ub=np.c_[-M, np.ones(3 * n)], b_ub=c, bounds=[(None, None)] * (n + 1)); w = lp.x[:n]; assert lp.x[n] > 1e-9, run
    for _ in range(200):
        a = M @ w + c; g = -M.T @ np.log(2 * np.sin(a)); H = -(M.T * (1 / np.tan(a))) @ M; d = np.linalg.lstsq(-H, g, rcond=1e-14)[0]; t = 1.
        while (M @ (w + t * d) + c).min() < .1 * a.min(): t /= 2
        w = w + t * d
        if np.abs(d).max() < 1e-14: break
    a = M @ w + c; return w, a[n:2 * n], a[2 * n:], np.abs(g).max()
def tau(run, w=None):
    """the turn on the two inner bendings, from the angles alone: positive steps, one for every F"""
    w = blocks(run)[0] if w is None else w; n = len(run); at = [i for i, m in enumerate(run) if m == "F"]; T = np.eye(2)
    for h, k in zip(at, at[1:] + [at[0] + n]):
        s = np.sin(w[k % n] / 2); A = sum(1 + 1 / (np.tan(w[(i - 1) % n] / 2) * np.tan(w[i % n] / 2)) for i in range(h + 1, k + 1)); T = np.array([[0, 1 / s], [s, s * A]]) @ T
    return T
if __name__ == "__main__":
    for run in ("F", "LF", "LLF", "LLLF", "LFLFF", "FFF", "LLFLFFF", "LFF", "LLFF", "LFLLF"):
        w, x, y, e = blocks(run); T = tau(run, w); n = len(run); v = sum(lob(np.array([a])).sum() for a in np.concatenate([w, x, y])); print("%-8s F's %d | w / pi %s | least angle / pi %.4f, gradient %.0e | volume of one round %.6f | tau %.6f, det %.6f, lam %.6f" % (run, run.count("F"), np.round(w / np.pi, 4), min(w.min(), x.min(), y.min()) / np.pi, e, v, np.trace(T), np.linalg.det(T), np.abs(np.linalg.eigvals(T)).max()))
