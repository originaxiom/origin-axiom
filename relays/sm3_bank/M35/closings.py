"""All odd runs of up to eight adds with a hand, closed along the turn done twice with the least axis (--control: with three times it)."""
import sys
from spaces import *
CONTROL = "--control" in sys.argv
neck = lambda t: t == min(t[i:] + t[:i] for i in range(len(t)))
nm = lambda t: "".join("LP" if x else "L" for x in t)
rng = np.random.default_rng(1); hyp, flat, vols = [], [], {}
def lost(R, v, eps):
    """follow the structures while the matrices run away: (part of the closing done, volume)"""
    F = lambda v: (lambda e: np.concatenate([e.real, e.imag]))(R.eqs(v, eps)); T = 2 * np.pi / R.n
    a, b_ = close(R, v, eps, .9 * T)[1], close(R, v, eps, .93 * T)[1]; t = b_ - a; x = b_; out = []
    for goal in (1e3, 1e4, 1e5):
        while abs(R.tl(x)) < goal:
            h = 1e-6 * np.abs(x).max(); J = np.array([(F(x + h * d) - F(x - h * d)) / 2 / h for d in np.eye(6)]).T
            d = np.linalg.svd(J / np.linalg.norm(J, axis=1)[:, None])[2][-1]; d = d * np.sign(d @ t); y = x + .01 * np.abs(x).max() * d
            r = least_squares(lambda z: np.concatenate([F(z), [(z - y) @ d]]), y, method="lm", xtol=1e-15, ftol=1e-15); x = r.x; t = d
            if np.abs(r.fun).max() > 1e-6: return out
        q = R.phi(x, eps); p = 2 * abs(np.angle(q[0, 1] / q[1, 0])); p = min(p, abs(2 * np.pi - p)) if R.n > 1 else p
        out.append((round(float(p / T), 3), round(abs(R.vol(x)), 3)))
    return out
curves = {}
for size in range(1, 9):
    for bits in product((0, 1), repeat=size):
        if sum(bits) % 2 == 0 or not neck(bits): continue
        R = Run(bits)
        if R.turn == 180: continue
        if CONTROL: R.n *= 3
        v, eps = start(R, rng); c = curve(R, v, eps) * R.n; cur, w = close(R, v, eps, 2 * np.pi / R.n)
        done = cur * R.n / 2 / np.pi; vol = abs(R.vol(w)); closed = done > 1 - 1e-9 and vol > 1e-2
        (hyp if closed else flat).append(bits); curves[bits] = c
        if closed: vols[bits] = vol
        print(f"{nm(bits):17s} turn {R.turn:3d} axis {R.n} curve x axis {c:8.4f} open {abs(R.vol(v)):.4f} closed", f"{vol:.4f} double {2 * vol:.4f}" if closed else "no volume")
        if not closed and done < .999 and not CONTROL: print("   the matrices run away; (part closed, volume):", lost(R, v, eps))
print("runs with a hand", len(hyp) + len(flat), "with a volume", len(hyp), "without:", [nm(b) for b in flat])
if vols:
    print("volumes from %.4f to %.4f; of the two-sided double from %.4f to %.4f" % (min(vols.values()), max(vols.values()), 2 * min(vols.values()), 2 * max(vols.values())))
    print("different volumes:", len({round(x, 6) for x in vols.values()}))
six = all(curves[b] > 6 for b in hyp) and all(curves[b] <= 6 for b in flat)
print("curve times axis above six just on those with a volume:", six)
ok = len(hyp) == 23 and len(flat) == 5 and six
if not CONTROL:
    print("one family, L done k times and P: ", end="")
    for k in (3, 5, 7, 9, 11, 13):
        R = Run((0,) * (k - 1) + (1,)); v, eps = start(R, rng); cur, w = close(R, v, eps, 2 * np.pi / R.n); print(k, "%.4f" % abs(R.vol(w)), end="; ")
    print()
    tot = 0
    for N in range(1, 17):
        s = 0
        for x in range(1 << N):
            b = tuple(x >> i & 1 for i in range(N - 1, -1, -1))
            if sum(b) % 2 and all((((x << i) | (x >> (N - i))) & ((1 << N) - 1)) >= x for i in range(1, N)):
                A, B = (1, 1), (1, 2)
                for y in reversed(b): A, B = (mul(B, A), A) if y else (mul(A, B), B)
                Cc = mul(A, B); t = sum(q[0] for i, q in enumerate((A, B, Cc)) if q[1] == i + 1)
                s += t != -1                                   # trace 3, 1, 0: a hand; -1: a half turn
        tot += s
        if N in (4, 8, 12, 16): print("up to", N, "adds:", tot, "runs with a hand, every volume below", round(1.0149417 * N, 2))
sys.exit(0 if ok else 1)
