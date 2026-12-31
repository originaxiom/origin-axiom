"""M191 (B2144), 1 and 2: how many light things of each hand, with a true direction, for each phase that a closed run keeps. From the run's two words alone: a and b, with the two relations that the run done twice gives them back.
Evenly curved rooms: steps are the group's maps to numbers, bendings its maps to the four directions of light and space (cocycles modulo the empty ones), each with the phase; the turn's trace parts the hands.
A line times a surface (1, 1, 5): the changes of shape are the maps to the surface's own three small motions.   python3 light_with_a_direction.py [run]   L: add, F: add then exchange      --control: for LLLLFFF, the other family of answers"""
import itertools, sys
import numpy as np
from scipy.optimize import least_squares
import one_alone as O
ETA = O.ETA
def words(run, times=1):
    A, B = "a", "b"
    for m in run * times: A, B = (A, B + A) if m == "L" else (B + A, A)
    return A, B
def phases(run):
    """all pairs of numbers for a and b, as parts of a round, that the run keeps"""
    t = O.trace(run); (p, q), (r, s) = [(w.count("a"), w.count("b")) for w in words(run)]; return t, [(x, y) for x in range(t) for y in range(t) if (p * x + q * y - x) % t == 0 and (r * x + s * y - y) % t == 0]
class Room:
    def __init__(self, run, act, T): self.run, self.act, self.T, self.n = run, act, T, act["a"].shape[0]; self.w1, self.w2 = words(run), words(run, 2)
    def along(self, w, ch):
        """what a map does on a word, from what it does on a and b: a matrix with two blocks"""
        n = self.n; out = {"a": np.zeros((n, n), complex), "b": np.zeros((n, n), complex)}; g = np.eye(n, dtype=complex)
        for c in w: out[c] += g; g = g @ self.act[c] * ch[c]
        return np.hstack([out["a"], out["b"]]), g
    def count(self, x, y, t):
        """dimension of the maps modulo the empty ones, and the turn's trace on them; also how far the relations are from holding, and the gap in the rank"""
        n = self.n; ch = {"a": np.exp(2j * np.pi * x / t), "b": np.exp(2j * np.pi * y / t)}; Ra, ga = self.along(self.w2[0], ch); Rb, gb = self.along(self.w2[1], ch); I2 = np.eye(2 * n); R = np.vstack([Ra - I2[:n], Rb - I2[n:]]); off = max(np.abs(ga - self.act["a"] * ch["a"]).max(), np.abs(gb - self.act["b"] * ch["b"]).max())
        u, d, v = np.linalg.svd(R); top = max(d[0], 1.); r = int((d > 1e-5 * top).sum()); gap = (d[r - 1] / top if r else 1., d[r] / top if r < 2 * n else 0.); Z = v[r:].conj().T
        E = np.vstack([np.eye(n) - self.act[c] * ch[c] for c in "ab"]); u, d, v = np.linalg.svd(E, full_matrices=False); s = int((d > 1e-6).sum()); B = u[:, :s]
        Ta, _ = self.along(self.w1[0], ch); Tb, _ = self.along(self.w1[1], ch); M = np.vstack([self.T @ Ta, self.T @ Tb]); tr = lambda V: np.trace(np.linalg.lstsq(V, M @ V, rcond=None)[0]) if V.shape[1] else 0.
        return Z.shape[1] - s, (tr(Z) - tr(B)).real, n - s, off, gap
def curved(run):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); G, A, B, _, _ = O.turn(run, X, sg); T = O.lorentz(G) @ O.CONJ; return Room(run, {"a": O.lorentz(A), "b": O.lorentz(B)}, T)
def small(M): S = [np.array([[1, 0], [0, -1]]), np.array([[0, 1], [0, 0]]), np.array([[0, 0], [1, 0]])]; Mi = np.linalg.inv(M); return np.array([[(M @ s @ Mi)[0, 0], (M @ s @ Mi)[0, 1], (M @ s @ Mi)[1, 0]] for s in S]).T
def surface(run, y=3., wrong=False):
    """1, 1, 5: the motions of the surface for a and b. a is a turn by a sixth of a round, b a glide with a mirror, of any length (y): the one size that the surface has.
    The relations have two families of answers: in one (wrong=True) a and a^-1 b b turn against each other, and the turn would be a mirror of the surface; in the room they turn the same way, and the turn is a half-turn. Found by a search and by hand; checked here by the relations"""
    a = np.array([[np.sqrt(3), -1], [1, 0]]); z = np.sqrt(3) * (y if wrong else y + 2 / y); u = (z + np.sqrt(z * z + 4)) / 2; b = np.array([[0, u], [1 / u, y]])                 # determinants 1 and -1; the trace of a b is z
    val = lambda w: np.linalg.multi_dot([np.eye(2)] + [a if c == "a" else b for c in w] + [np.eye(2)]); (p, q), (r, s) = words(run), words(run, 2); far = max(min(np.abs(val(x) - e * m).max() / np.abs(m).max() for e in (1, -1)) for x, m in ((r, a), (s, b)))
    best = None
    for e in itertools.product((1, -1), repeat=2):                                                       # the turn on the surface: T a = phi(a) T, T b = phi(b) T
        M = np.vstack([np.kron(val(p), np.eye(2)) - e[0] * np.kron(np.eye(2), a.T), np.kron(val(q), np.eye(2)) - e[1] * np.kron(np.eye(2), b.T)]); _, d, v = np.linalg.svd(M)
        if best is None or d[-1] / d[0] < best[0]: best = (d[-1] / d[0], v[-1].reshape(2, 2))
    T = best[1]; T = T / np.sqrt(abs(np.linalg.det(T))); six = lambda m: np.abs(np.linalg.matrix_power(m, 6) + np.eye(2)).max(); c = np.linalg.inv(a) @ b @ b; same = np.sign(a[1, 0] * np.trace(a)) == np.sign(c[1, 0] * np.trace(c)); k = np.trace(a @ b @ np.linalg.inv(a) @ np.linalg.inv(b))
    print("  the surface: a six times is nothing to %.0e, and so is a^-1 b b to %.0e; they turn %s; determinants of a and b %+.0f, %+.0f; the remainder is a way along the surface: %s; the run done twice gives a and b back to %.0e; the turn is a %s of the surface (trace %.0e, determinant %+.0f, fits to %.0e)" % (six(a), six(c / np.sqrt(np.linalg.det(c))), "the same way" if same else "AGAINST EACH OTHER", np.linalg.det(a), np.linalg.det(b), k < -2, far, "half-turn" if np.linalg.det(T) > 0 else "MIRROR", abs(np.trace(T)), np.linalg.det(T), best[0]))
    return Room(run, {"a": small(a).astype(complex), "b": small(b).astype(complex)}, small(T).astype(complex))
if __name__ == "__main__":
    run = next((x for x in sys.argv[1:] if set(x) <= set("LF")), "LFLFFFF"); t, ph = phases(run); print("%s: trace %d, phases that it keeps: %d" % (run, t, len(ph)))
    if run != "LLLLFFF":
        R = curved(run); one = Room(run, {"a": np.eye(1), "b": np.eye(1)}, np.eye(1)); table = {}; worst = 0.
        for x, y in ph:
            s, ts, zero, _, _ = one.count(x, y, t); b, tb, _, off, gap = R.count(x, y, t); worst = max(worst, off); table.setdefault((s + zero, round(ts, 6), b, round(tb, 6)), []).append((x, y)); assert gap[0] > 50 * max(gap[1], 1e-9), gap
        for (s, ts, b, tb), L in sorted(table.items()): print("  steps (or the size) %d, bendings %d, the turn's trace on the bendings %+.3f: of the one hand %d, of the other %d | for %d phases" % (s, b, tb, s + round((b + abs(tb)) / 2), round((b - abs(tb)) / 2), len(L)))
        print("  (the relations hold to %.0e)" % worst)
    else:
        R = surface(run, wrong="--control" in sys.argv); one = Room(run, {"a": np.eye(1), "b": np.eye(1)}, np.eye(1)); table = {}
        for x, y in ph:
            q, tq, z, off, gap = R.count(x, y, t); s1, t1, z1, _, _ = one.count(x, y, t); s2, t2, z2, _, _ = one.count(x, (y + t // 2) % t, t); assert gap[0] > 50 * max(gap[1], 1e-9), gap      # the line is turned over by b: a direction along it is a step with that sign beside
            k = min((6 * x // (t // 2)) % 6, -(6 * x // (t // 2)) % 6) if False else x * 6 // t if x * 6 % t == 0 else None; kind = "nothing" if (x, y) == (0, 0) else "a sign" if (2 * x % t, 2 * y % t) == (0, 0) else "a cube root" if (3 * x % t, 3 * y % t) == (0, 0) else "a cube root with a sign"
            table.setdefault((kind, s1 + z1, s2 + z2, q, round(tq, 6)), []).append("a carries %s sixths" % (k if k is not None else "%d/%d of" % (x, t)))
        for (kind, s1, s2, q, tq), L in sorted(table.items()): print("  %-24s steps: in the surface %d, along the line %d; changes of shape %d, the turn's trace on them %+.3f: of the one hand %d, of the other %d | %d phases (%s)" % (kind, s1, s2, q, tq, s1 + s2 + round((q + abs(tq)) / 2), round((q - abs(tq)) / 2), len(L), ", ".join(sorted(set(L)))))
