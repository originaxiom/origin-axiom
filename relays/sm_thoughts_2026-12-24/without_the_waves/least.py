"""Which closed odd history is the least? Runs of L and F (F the tick, an add and a swap), an odd number of F, closed along the run done twice, without an axis. Volume of the two-sided space (SnapPy 3.3.2). For each: does the turn keep a sign on the records (trace even), is it its own reverse.   least.py MOVES PART OF"""
import sys, itertools, warnings
import numpy as np, snappy
warnings.filterwarnings("ignore")
def act(run):
    M = np.eye(2, dtype=object)
    for c in run: M = M @ (np.array([[1, 1], [0, 1]], dtype=object) if c == "L" else np.array([[1, 1], [1, 0]], dtype=object))
    return M
def twice(run):
    w, flip = "", False
    for ch in run * 2:
        w += "R" if flip else "L"
        if ch == "F": flip = not flip
    return w
def least_turn(r): return min(r[i:] + r[:i] for i in range(len(r)))
def runs(n):
    for t in itertools.product("FL", repeat=n):
        r = "".join(t)
        if r.count("F") % 2 and r == least_turn(r): yield r
def power(r): return max(k for k in range(1, len(r) + 1) if len(r) % k == 0 and r[:len(r) // k] * k == r)
def close(run, tries=25):
    M = snappy.Manifold("b++" + twice(run)); M.dehn_fill((0, 1)); best = None
    for _ in range(tries):
        try:
            s = M.solution_type()
            if s == "all tetrahedra positively oriented": return float(M.volume()), "+"
            if s == "contains negatively oriented tetrahedra": best = (float(M.volume()), "-")
        except Exception: pass
        M.randomize()
    if best: return best
    try:
        N = snappy.Manifold("b++" + twice(run)); N.dehn_fill((0, 1)); N = N.filled_triangulation(); return (float(N.volume()), "?") if N.volume() > .9 else (0., "none")
    except Exception: return 0., "none"
if __name__ == "__main__":
    n, part, of = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for i, r in enumerate(runs(n)):
        if i % of != part: continue
        t = int(np.trace(act(r))); v, s = close(r); rev = least_turn(r[::-1]); print(r, n, t, "sign" if t % 2 == 0 else "-", "own" if rev == r else "reverse:" + rev, power(r), "%.5f" % v, s, flush=True)
