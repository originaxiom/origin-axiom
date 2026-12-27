"""TWINS.md, section 2: open odd histories that keep one sign. tau is the number of NO_THIRD_BENDING.md (the turn on the two inner ways), without a sign and with it, from the angles of the blocks with some hundred digits. Is the one with the sign another root of the equation of the one without?   python3 same_equation.py"""
import sys, warnings; warnings.filterwarnings("ignore"); sys.set_int_max_str_digits(0)
import mpmath as mp, flint, twins as W
from names import kept
def tau(run, z, c=None):
    """the turn on the two inner ways, without a sign or with the sign c; the same steps as in no_third_bending/signs.py"""
    n = len(run); z = z[1:] + z[:1]; o = 0; w, x, y = [], [], []
    for i in range(2 * n): q = [mp.arg(z[i]), mp.arg(1 / (1 - z[i])), mp.arg(1 - 1 / z[i])]; w.append(q[1]); x.append(q[0] if o else q[2]); y.append(q[2] if o else q[0]); o ^= run[i % n] == "F"
    W_, X, Y = (lambda i: w[i % (2 * n)]), (lambda i: x[i % (2 * n)]), (lambda i: y[i % (2 * n)]); a, b, eps = (1, 0), (0, 1), []
    for i in range(3 * n): eps.append(-1 if c is None or (c[0] * b[0] + c[1] * b[1]) % 2 == 0 else 1); s = (a[0] ^ b[0], a[1] ^ b[1]); a, b = (a, s) if run[i % n] == "L" else (s, a)
    f = lambda e, p: mp.sin(p) if e < 0 else mp.cos(p); T = mp.eye(2); at = [i for i in range(n) if run[i] == "F"]
    for h, k in zip(at, at[1:] + [at[0] + n]):
        h, k = h + n, k + n; v = [mp.mpf(1)]
        for i in range(h + 1, k): p = W_(i - 1) / 2; v.append(-eps[i] * v[-1] * f(eps[i - 1], p) / f(eps[i - 1], p + Y(i)))
        e = eps[h - 1]; p = W_(h - 1) / 2; first = f(e, p); p += Y(h); s = mp.mpf(0)
        for q, i in enumerate(range(h + 1, k + 1)): s += v[q] * f(e, p); p += X(i)
        last = -eps[k] * f(e, p); T = mp.matrix([[0, v[-1]], [first / last, s / last]]) * T
    return T[0, 0] + T[1, 1]
for r in ("FL", "FLLL", "FFFL", "FLLLLL", "FFFLLL", "FFFFFL"):
    D = 700; z, st, vol, step = W.shapes_open(r, D); mp.mp.dps = D; c = kept(r)[0]; t, s = tau(r, z), tau(r, z, c); f = W.equation(t, D, 20); val = lambda x: abs(mp.polyval([mp.mpf(int(f[i])) for i in range(f.degree(), -1, -1)], x)); hit = min(((val(e * s), e) for e in (1, -1))) if f is not None else (None, None)
    print("%-7s sign %d%d | without the sign %s, with it %s | %s" % (r, *c, mp.nstr(t, 12), mp.nstr(s, 12), "no equation up to degree 20" if f is None else "the equation of the first has degree %d%s; the second, times %+d, put into it: %s" % (f.degree(), ": " + str(f).replace("*", "") if f.degree() < 5 else "", hit[1], mp.nstr(hit[0], 2))), flush=True)
