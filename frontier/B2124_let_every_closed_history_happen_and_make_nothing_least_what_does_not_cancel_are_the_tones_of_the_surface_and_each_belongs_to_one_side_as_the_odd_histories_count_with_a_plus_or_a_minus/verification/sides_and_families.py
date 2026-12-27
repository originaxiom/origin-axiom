"""B2124, sections 1b and 5: the four sides, and what is left if each history counts as often as it has families. Main's own. No data.
An exchange may count with a plus or a minus, and so may an add; more signs that respect doing one after the other, and treat the two records alike, there are not. How many families a history has, in the plainer reading of line 10 of the argument (a sign on the two records, any but none; sm3), is how many of the three signs it keeps: 3, 1 or 0, told by its matrix by two.
python3 sides_and_families.py [T] : all closed histories with a trace up to T"""
import sys
import numpy as np
from what_cannot_cancel import peaks


def count(T):                                                       # by the trace: [exchanges odd][adds odd], and by [exchanges odd] times the number of signs kept
    W, F = np.zeros((2, 2, T + 1)), np.zeros((2, T + 1)); st = [[1, 0, 0, 1, 0, 0]]
    while st:
        s = st[-1]; s[4] += 1; a, b, c, d, k, q = s; x, z = a * k + b, c * k + d
        if x + c > T: st.pop(); continue
        m = len(st); W[m % 2, (q + k) % 2, x + c] += 2 / m; X, Y, Z, V = x % 2, a % 2, z % 2, c % 2; F[m % 2, x + c] += 2 / m * ((X == 1 and Z == 0) + (Y == 0 and V == 1) + ((X + Y) % 2 == 1 and (Z + V) % 2 == 1)); st.append([x, a, z, c, 0, (q + k) % 2])
    W[0, :, :3] = 0; F[0, :3] = 0; return W, F


def turned(E, O, r):                                                # the two sums, even and odd, turned by the pitch; and the part of the constant wave
    t = np.arange(len(E)); le = 2 * np.arccosh(np.maximum(t, 3) / 2); lo = 2 * np.arcsinh(t / 2); L = le[-1]; win = lambda u: np.where(u < L, np.cos(np.pi * u / (2 * L))**2, 0.0)
    e = E * le / (2 * np.sinh(le / 2)) * win(le); o = np.where(t > 0, O * lo / np.maximum(2 * np.cosh(lo / 2), 1), 0) * win(lo); u = np.linspace(0, L, 20001); w = win(u) * np.cosh(u / 2) * (u[1] - u[0]); f = lambda a, l: np.array([np.sum(a * np.cos(x * l)) for x in r]); return f(e, le), f(o, lo), 2 * f(w, u)


def four(W, r):
    out = {}
    for add in (1, -1):
        e, o, one = turned(W[0, 0] + add * W[0, 1], W[1, 0] + add * W[1, 1], r)
        for ex in (1, -1): out[add, ex] = (e + ex * o) / 2 - (one if (add, ex) == (1, 1) else 0)
    return out


def families(F, r): e, o, one = turned(F[0], F[1], r); return {ex: (e + ex * o) / 2 - (one if ex == 1 else 0) for ex in (1, -1)}


def tops(r, y, least, up): y = y - np.median(y[r > 5]); return [round(float(r[i]), 2) for i in range(1, len(r) - 1) if r[i] < up and y[i] == y[max(0, i - 20):i + 21].max() and y[i] > least]


if __name__ == "__main__":
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 1500; r = np.arange(3, 20.001, .01); W, F = count(T)
    for (add, ex), y in four(W, r).items(): print("an add counts %+d, an exchange %+d: %s" % (add, ex, tops(r, y, 3.6, 12.5) if add < 0 else peaks(r, y, 4)))
    for ex, y in families(F, r).items(): print("each history as often as it has families, an exchange %+d: %s" % (ex, tops(r, y, 5.2 if ex > 0 else 4, 12.4)))
