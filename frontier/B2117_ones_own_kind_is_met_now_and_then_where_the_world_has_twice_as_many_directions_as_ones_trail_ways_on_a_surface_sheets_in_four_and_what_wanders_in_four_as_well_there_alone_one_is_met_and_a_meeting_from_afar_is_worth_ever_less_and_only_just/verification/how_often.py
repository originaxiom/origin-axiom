"""Exact: how often two wandering ways of n steps meet that begin at one place, on the grid with d directions. The two together are one way of i + j steps, so the count is the sum of the chances to be back.
And what worth_out.txt (the runs of worth.c) says of the worth of one meeting. Data-free.   python3 how_often.py"""
import pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent


def back(d, N):
    """the chance that a way of 2 k steps is back where it began, k = 0 .. N/2; the steps are shared out among the directions one direction at a time"""
    M = N // 2; lg = np.cumsum(np.concatenate([[0.0], np.log(np.arange(1, N + 1))])); one = np.array([lg[2 * m] - 2 * lg[m] for m in range(M + 1)]); cur = one.copy()
    for _ in range(d - 1):
        nxt = np.empty(M + 1)
        for k in range(M + 1): m = np.arange(k + 1); t = lg[2 * k] - lg[2 * m] - lg[2 * (k - m)] + cur[m] + one[k - m]; top = t.max(); nxt[k] = top + np.log(np.exp(t - top).sum())
        cur = nxt
    return np.exp(cur - 2 * np.arange(M + 1) * np.log(2 * d))


def meetings(d, ns):
    p = back(d, 2 * max(ns)); out = []
    for n in ns: k = np.arange(1, n + 1); s = 2 * k; out.append(float((np.where(s <= n, s + 1, 2 * n - s + 1) * p[k]).sum()))
    return out


def worth():
    """d -> n -> (mean number of meetings, [(what they are worth, its error) for K = 0.1, 0.5, 2, no end])"""
    T = {}
    for l in (HERE / "worth_out.txt").read_text().splitlines():
        a, b = l.split("|"); d, n, _, m = a.split(); v = [float(x) for x in b.split()]; T.setdefault(int(d), {})[int(n)] = (float(m), list(zip(v[::2], v[1::2])))
    return T


if __name__ == "__main__":
    ns = (64, 256, 1024)
    print("1. two ways of n steps from one place meet so often (the beginning not counted); the last column, from 256 to 1024: times, and more by")
    for d in (1, 2, 3, 4, 5, 6): r = meetings(d, ns); print("   %d directions | %s | x %.3f, + %.3f" % (d, " ".join("%9.3f" % x for x in r), r[2] / r[1], r[2] - r[1]))
    print("   in four directions the count goes up by (4/pi^2) log 4 = %.3f at every fourfold" % (4 / np.pi**2 * np.log(4)))
    T = worth(); print("2. two ways that begin about sqrt(n) apart: what all their meetings are worth, if one costs K = 0.1, 0.5, 2, without end")
    for d in sorted(T): [print("   %d directions, %4d steps | %7.4f meetings | %s" % (d, n, m, "  ".join("%.5f +- %.5f" % x for x in v))) for n, (m, v) in sorted(T[d].items())]
    print("3. in four directions: one over what a single meeting is worth, and how much is added at each fourfold")
    for j, K in enumerate(("0.1", "0.5", "2", "no end")):
        g = [T[4][n][0] / T[4][n][1][j][0] for n in sorted(T[4])]; print("   K = %-6s | %s | added %s" % (K, " ".join("%6.2f" % x for x in g), " ".join("%.2f" % (b - a) for a, b in zip(g, g[1:]))))
