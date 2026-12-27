"""TWINS.md: closed histories that keep one sign, one of each pair that are each other's reverse. t is a sum over three loops with the sign, 1, 2 and 3 times the squared size of the trace, so that a change of a root that turns t has to turn all three. The equation g of t t is found first (half the degree); if g(x x) does not fall apart, t has only even powers in its own equation and a change of a root turns its sign.
python3 twin_test.py MOVES PART OF [open] [one]          (one: with one loop only, which is quicker)"""
import sys, time, warnings; warnings.filterwarnings("ignore"); sys.set_int_max_str_digits(0)
import flint, twins as W
from names import kept, curved, runs, least_turn
def twin(r, is_open=False, one=False, stages=((500, 18), (1100, 34), (2400, 56), (4200, 80), (6500, 106))):
    c = kept(r)[0]
    for digits, degree in stages:
        a, b, vol, off = W.matrices(r, digits, is_open); tr = lambda M: M[0, 0] + M[1, 1]; w = {(1, 0): a, (0, 1): b, (1, 1): a * b}; sg = lambda k: (c[0] * k[0] + c[1] * k[1]) % 2; g, h0 = next(w[k] for k in w if sg(k)), next(w[k] for k in w if not sg(k)); size = lambda M: abs(tr(M)) ** 2; t = size(g) if one else size(g) + 2 * size(g * h0) + 3 * size(g * h0 * h0); f = W.equation(t * t, digits, degree)
        if f is not None: h = [0] * (2 * f.degree() + 1); h[::2] = [int(f[i]) for i in range(f.degree() + 1)]; parts = flint.fmpz_poly(h).factor()[1]; return c, vol, 2 * f.degree(), len(parts) == 1 and parts[0][1] == 1
    return c, vol, None, None
if __name__ == "__main__":
    is_open = "open" in sys.argv; n, part, of = (int(x) for x in sys.argv[1:4]); many = 10 ** 9; seen, todo = set(), []
    for r in runs(n, 1):
        if (not is_open and not curved(r)) or (is_open and any(n % d == 0 and r == r[:d] * (n // d) for d in range(1, n))) or len(kept(r)) != 1 or least_turn(r[::-1]) in seen: continue
        seen.add(r); todo.append(r)
    if many < len(todo): import random; random.Random(12).shuffle(todo); todo = todo[:many]
    for i, r in enumerate(todo):
        if i % of != part: continue
        t0 = time.time(); c, vol, d, ok = twin(r, is_open, "one" in sys.argv); print("%-13s volume %.4f  sign %d%d: %s  (%.0f s)" % (r, vol, *c, "no equation up to degree 212" if d is None else "degree %d, %s" % (d, "ONLY EVEN POWERS" if ok else "FALLS APART"), time.time() - t0), flush=True)
    print("done", part, of, len(todo), flush=True)
