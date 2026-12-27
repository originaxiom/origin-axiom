"""TWINS.md: the equation with whole numbers of the squared size of a trace. For a loop that has the sign: only even powers means that a change of a root turns its sign.
python3 twins.py closed|open LEAST_MOVES MOST_MOVES DIGITS DEGREE     (needs SnapPy and python-flint)"""
import sys, os, time, warnings; warnings.filterwarnings("ignore"); sys.set_int_max_str_digits(0)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "once_round"))
import mpmath as mp, numpy as np, snappy, flint
import once_round as O, long_run as R
from names import kept, curved, twice, runs
def shapes_open(run, digits):
    M = snappy.Manifold("b++" + twice(run)); eq = M.gluing_equations("rect"); n = M.num_tetrahedra(); keep = M.gluing_equations
    class Q:                                                                                                       # the open history: the edges, and that the loop once round the end is nothing
        def gluing_equations(self, kind): return eq[:n] + eq[n:n + 1]
        def num_tetrahedra(self): return n
        def high_precision(self): return M.high_precision()
    Z, step = R.sharp(Q(), digits); f = lambda q: mp.mpf(q.mid().str(digits + 5, radius=False)); return [mp.mpc(f(q.real), f(q.imag)) for q in Z], M.solution_type(), float(M.volume()), step
def matrices(run, digits, is_open):
    mp.mp.dps = digits; z, st, vol, step = shapes_open(run, digits) if is_open else R.group(run, digits); keep = O.shapes_of; O.shapes_of = lambda r: (z, st, vol)
    try: ha, hb, hc, mu, st, vol = O.group(run)
    finally: O.shapes_of = keep
    a, b = hb * hc, ha * hc; A, B = a, b
    for m in run: A, B = (A, B * A) if m == "L" else (B * A, A)
    tr = lambda M: M[0, 0] + M[1, 1]; off = max(min(abs(tr(X) - mp.conj(tr(x))), abs(tr(X) + mp.conj(tr(x)))) for X, x in ((A, a), (B, b))); return a, b, vol, float(off)
def equation(t, digits, degree):
    """the least equation of t with whole numbers, if its degree is at most that; None if there is none that the digits can vouch for"""
    D = digits - 25; S = mp.mpf(10) ** D; rows = []; p = mp.mpf(1)
    for i in range(degree + 1): r = [0] * (degree + 2); r[i] = 1; r[-1] = int(mp.nint(p * S)); rows.append(r); p *= t
    M = flint.fmpz_mat(rows).lll(); v = [int(M[0, j]) for j in range(degree + 1)]; size = max(len(str(abs(x))) for x in v)
    if size * (degree + 2) > .7 * D: return None
    f = flint.fmpz_poly(v)
    if f.degree() < 1: return None
    val = lambda g: abs(mp.polyval([mp.mpf(int(g[i])) for i in range(g.degree(), -1, -1)], t)); best = min((g for g, _ in f.factor()[1]), key=val); return best if val(best) < mp.mpf(10) ** (-D * .8) else None
if __name__ == "__main__":
    is_open = sys.argv[1] == "open"; lo, hi, digits, degree = (int(x) for x in sys.argv[2:6]); t0 = time.time(); out = []
    for n in range(lo, hi + 1):
        for r in runs(n, 1):
            ks = kept(r)
            if not ks or (not is_open and not curved(r)) or (is_open and any(n % d == 0 and r == r[:d] * (n // d) for d in range(1, n))): continue
            try: a, b, vol, off = matrices(r, digits, is_open)
            except Exception as x: print("%-13s failed: %s" % (r, repr(x)[:80]), flush=True); continue
            tr = lambda M: M[0, 0] + M[1, 1]; w = {(1, 0): a, (0, 1): b, (1, 1): a * b}; c = ks[0]; g = next(k for k in w if (c[0] * k[0] + c[1] * k[1]) % 2); t = abs(tr(w[g])) ** 2; f = equation(t, digits, degree); even = None if f is None else all(int(f[i]) == 0 for i in range(1, f.degree() + 1, 2)); out.append((r, len(ks), None if f is None else f.degree(), even)); print("%-13s keeps %d sign%s | volume %.4f, traces come back to %.0e | loop %s with sign %d%d: %s" % (r, len(ks), " " if len(ks) == 1 else "s", vol, off, "ab"[g[1]] if sum(g) == 1 else "ab with b", *c, "no equation up to degree %d" % degree if f is None else "degree %d, %s%s" % (f.degree(), "ONLY EVEN POWERS" if even else "odd powers too", ": " + str(f).replace("*", "") if f.degree() <= 4 else "")), flush=True)
    one = [q for q in out if q[1] == 1]; three = [q for q in out if q[1] == 3]; print("%s, %d to %d moves: one sign kept: %d histories, equation found for %d, only even powers in %d; three signs kept: %d, found %d, only even powers in %d (%.0f s)" % (sys.argv[1], lo, hi, len(one), sum(q[2] is not None for q in one), sum(q[3] is True for q in one), len(three), sum(q[2] is not None for q in three), sum(q[3] is True for q in three), time.time() - t0))
