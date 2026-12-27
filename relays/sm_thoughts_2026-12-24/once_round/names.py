"""runs of L = [[1, 1], [0, 1]] and F = [[1, 1], [1, 0]] (add and swap), up to where one begins; the signs that a run keeps; SnapPy's word for a run done twice"""
import itertools
import numpy as np
MOVE = {"L": np.array([[1, 1], [0, 1]]), "F": np.array([[1, 1], [1, 0]])}
def act(run):
    M = np.eye(2, dtype=int)
    for m in run: M = M @ MOVE[m]
    return M
def least_turn(r): return min(r[i:] + r[:i] for i in range(len(r)))
def primitive(r): return not any(len(r) % d == 0 and r == r[:d] * (len(r) // d) for d in range(1, len(r)))
def runs(n, odd=None):
    for t in itertools.product("FL", repeat=n):
        r = "".join(t)
        if "F" in r and (odd is None or r.count("F") % 2 == odd) and r == least_turn(r): yield r
def curved(r):
    """evenly curved when closed: five ticks or more, or three with no two of them side by side"""
    i = r.index("F"); w = r[i + 1:] + r[:i + 1]; m = [len(x) + 1 for x in w.split("F")[:-1]]; return len(m) >= 5 or (len(m) == 3 and min(m) > 1)
def after(run, c):
    """what the run makes of a sign c = (on a, on b)"""
    a, b = (1, 0), (0, 1)
    for m in run: s = (a[0] ^ b[0], a[1] ^ b[1]); a, b = (a, s) if m == "L" else (s, a)
    f = lambda w: (c[0] * w[0] + c[1] * w[1]) % 2; return f(a), f(b)
def kept(run): return [c for c in ((0, 1), (1, 0), (1, 1)) if after(run, c) == c]
def twice(run):
    w, flip = "", False
    for m in run * 2:
        w += "R" if flip else "L"
        if m == "F": flip = not flip
    return w
