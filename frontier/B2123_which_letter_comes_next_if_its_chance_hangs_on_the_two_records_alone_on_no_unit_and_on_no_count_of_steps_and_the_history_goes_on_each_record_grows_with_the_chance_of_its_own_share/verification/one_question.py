"""B2123, section 2: sm3's one question on a line of surfaces (row 2464), by main's own program. Straight ahead from a point, no direction liked better. T is the angle that there is round the point: 0 a hole, a full turn a point like all others.
Two rings x (kept) and y (newer), z laid down last, told by their traces, x x + y y + z z - x y z = 4 sin^2(T/4) (one handle, one point); the ways between x and y have together twice the angle of x y + (e^(i T/2) - 1) z. The next ring is x y - z; an add keeps x, a tick keeps y."""
import random
from mpmath import mp, mpf, mpc, arg, expj, sin, pi, sqrt, findroot, log
mp.dps = 60


def alike(T): return findroot(lambda a: 3 * a * a - a**3 - 4 * sin(T / 4)**2, (mpf(2), mpf(3)), solver='anderson')      # three rings alike
def share(x, y, z, T): return 2 * arg(x * y + (expj(T / 2) - 1) * z)
def after(s, add): x, y, z = s; n = x * y - z; return (x, n, y) if add else (y, n, x)


def whole(T):                                                       # is it handed on whole? eight letters, all of them
    S, worst = [(alike(T),) * 3], mpf(0)
    for _ in range(8):
        for s in S: a, b, c = (share(*w, T) for w in (s, after(s, True), after(s, False))); worst = max(worst, abs(a - b - c) / a)
        S = [after(s, w) for s in S for w in (True, False)]
    return worst


def ticks(T, N, rnd, most=400):                                     # how many ticks before the endless row, in the mean, from three rings alike
    n = 0
    for _ in range(N):
        s = (alike(T),) * 3 if not n and not _ else first; first = s if not _ else first; w = share(*s, T)
        for _ in range(most):
            a = after(s, True); p = share(*a, T) / w
            if 1 - p < mpf(10)**-9: break
            if rnd.random() < p: s = a
            else: s = after(s, False); n += 1
            w = share(*s, T)
    return n / N


if __name__ == "__main__":
    full = 2 * pi
    for f in ('0.1', '0.5', '0.9', '0.999'): print("angle left %s of a full turn: handed on whole through eight letters, to one in 1e40: %s" % (f, whole(mpf(f) * full) < mpf(10)**-40))
    T = mpf('0.000001'); s = (alike(T),) * 3; s = after(after(s, True), False); x, y, z = s; p = share(*after(s, True), T) / share(*s, T); print("next to nothing left, as sm3's squares: %s" % (abs(p - y * y / (x * x + y * y)) < mpf(10)**-9))
    T = (1 - mpf(10)**-24) * full; s = (alike(T),) * 3
    for w in (True, False, True, True, False, True, True, False, False, True, False, True): s = after(s, w)
    x, y, z = s; l = lambda t: 2 * log((t + sqrt(t * t - 4)) / 2); p = share(*after(s, True), T) / share(*s, T); print("next to a full turn, as the share of the lengths, after twelve letters: off by %s" % mp.nstr(abs(p - l(y) / (l(x) + l(y))), 2))
    rnd = random.Random(8); mp.dps = 30; print("ticks before the endless row, in the mean:", ", ".join("%s: %.2f" % (f, ticks(mpf(f) * full, 1500, rnd)) for f in ('0.0001', '0.5', '0.9', '0.99')))
