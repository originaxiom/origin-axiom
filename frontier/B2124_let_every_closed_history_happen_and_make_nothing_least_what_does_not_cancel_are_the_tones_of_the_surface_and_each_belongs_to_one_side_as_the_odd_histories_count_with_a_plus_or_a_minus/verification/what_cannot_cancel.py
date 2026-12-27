"""B2124: let every closed history happen, each with the root of its chance and turned by its size; what does not cancel? Main's own. No data.
A closed history is a ring of rows a1 .. am, l and r in turn; its matrix is the product of (a 1; 1 0). m even: an even history; m odd: an odd one (the letters change over once more on the way). Each is counted once, a repeated one by its part.
even: size(1) / (2 sinh(size/2));  odd: size(1) / (2 cosh(size/2)), size(1) that of the ring gone round once. Let go softly at the largest size. The part of the constant wave, which is chance itself (B2123), is taken off.
python3 what_cannot_cancel.py [T] : all histories with a trace up to T
python3 what_cannot_cancel.py large FILE COINFILE : the same from the two quick counters, count_fast.c 16000 and coin_fast.c 22 (large_runs_out.txt)"""
import sys
import numpy as np


def count(T):                                                       # by the trace: how many even ones, how many odd ones (2/m over the beginnings)
    E, O = np.zeros(T + 1), np.zeros(T + 1); st = [[1, 0, 0, 1, 0]]
    while st:
        s = st[-1]; s[4] += 1; a, b, c, d, k = s; x, z = a * k + b, c * k + d
        if x + c > T: st.pop(); continue
        m = len(st); (O if m % 2 else E)[x + c] += 2 / m; st.append([x, a, z, c, 0])
    E[:3] = 0; return E, O


def sides(E, O, r):
    t = np.arange(len(E)); le = 2 * np.arccosh(np.maximum(t, 3) / 2); lo = 2 * np.arcsinh(t / 2); L = le[-1]; win = lambda u: np.where(u < L, np.cos(np.pi * u / (2 * L))**2, 0.0)
    e = E * le / (2 * np.sinh(le / 2)) * win(le); o = np.where(t > 0, O * lo / (2 * np.cosh(lo / 2)), 0) * win(lo); u = np.linspace(0, L, 20001); w = win(u) * np.cosh(u / 2) * (u[1] - u[0])
    one = np.array([2 * np.sum(w * np.cos(x * u)) for x in r]); Se, So = (np.array([np.sum(a * np.cos(x * l)) for x in r]) - one for a, l in ((e, le), (o, lo))); return (Se + So) / 2, (Se - So) / 2, Se


def peaks(r, y, least): y = y - np.median(y[r > 7]); return [round(float(r[i]), 2) for i in range(1, len(r) - 1) if r[i] > 8 and y[i] == y[max(0, i - 25):i + 26].max() and y[i] > least]


def coin(N):                                                        # the same with a coin: every word of n letters with the root of 2^-n
    r = np.arange(7, 20.001, .01); S = np.zeros(len(r))
    for n in range(2, N + 1):
        k = np.arange(1, 2**n - 1); a, b, c, d = (np.full(len(k), v, float) for v in (1, 0, 0, 1))
        for i in range(n): q = (k >> i) & 1; a, b, c, d = np.where(q, a, a + b), np.where(q, b + a, b), np.where(q, c, c + d), np.where(q, d + c, d)
        l, j = np.unique(2 * np.arccosh((a + d) / 2), return_counts=True); S += np.cos(np.outer(r, l)) @ (l * j) * np.cos(np.pi * n / (2 * N + 2))**2 * 2**(-n / 2) / n
    return r, S


def bare(N):                                                         # no weight at all: every word of up to N letters once, a soft end in the number of letters (agy-002 had cut them off hard, row 2461)
    r = np.arange(7, 20.001, .01); B = 4000; H = np.zeros(int(B * (N * .9625 + 1)))
    for n in range(2, N + 1):
        k = np.arange(1, 2**n - 1); a, b, c, d = (np.full(len(k), v, float) for v in (1, 0, 0, 1))
        for i in range(n): q = (k >> i) & 1; a, b, c, d = np.where(q, a, a + b), np.where(q, b + a, b), np.where(q, c, c + d), np.where(q, d + c, d)
        np.add.at(H, (2 * np.arccosh((a + d) / 2) * B).astype(int), np.cos(np.pi * n / (2 * N + 2))**6 / n)
    i = np.nonzero(H)[0]; S = np.concatenate([np.cos(np.outer(r[j:j + 200], (i + .5) / B)) @ H[i] for j in range(0, len(r), 200)]); f = S - np.polynomial.chebyshev.chebval((r - 13.5) / 6.5, np.polynomial.chebyshev.chebfit((r - 13.5) / 6.5, S, 6))
    return sorted(round(float(r[m]), 2) for _, m in sorted(((f[m], m) for m in range(1, len(r) - 1) if f[m] == f[max(0, m - 25):m + 26].max()), reverse=True)[:8])


TONES = {"plus": [13.78, 17.74, 19.42], "minus": [9.53, 12.17, 14.36, 16.14, 16.64, 18.18, 19.48]}          # from books (Hejhal; Then), to the second place

def large(counts, words):
    t, E, O = np.loadtxt(counts).T; r = np.arange(5, 20.001, .01); P, M, _ = sides(np.r_[0, E], np.r_[0, O], r); l, H = np.loadtxt(words).T; C = np.array([np.sum(H * np.cos(x * l)) for x in r])
    print("trace up to %d: even histories %.0f, odd %.0f" % (t[-1], E.sum(), O.sum())); print("odd ones with a plus :", peaks(r, P, 4)); print("odd ones with a minus:", peaks(r, M, 4))
    print("a coin for each letter, even ones alone, up to 22 letters:", [round(float(r[i]), 2) for i in range(1, len(r) - 1) if r[i] > 8 and C[i] == C[max(0, i - 25):i + 26].max() and C[i] > 1.8 and C[i] - max(C[max(0, i - 30):i].min(), C[i:i + 31].min()) > 1.5])


if __name__ == "__main__" and sys.argv[1:2] == ["large"]: large(*sys.argv[2:4])
elif __name__ == "__main__":
    T = int(sys.argv[1]) if len(sys.argv) > 1 else 1500; r = np.arange(5, 20.001, .01); E, O = count(T); P, M, _ = sides(E, O, r)
    print("trace up to %d: even histories %.0f, odd %.0f" % (T, E.sum(), O.sum())); print("odd ones with a plus :", peaks(r, P, 4)); print("odd ones with a minus:", peaks(r, M, 4)); print("in books: plus %s, minus %s" % (TONES["plus"], TONES["minus"]))
    print("no weight at all, every word of up to 18 letters once: the eight highest places:", bare(18))
    q, C = coin(16); print("a coin for each letter, even ones alone, up to 16 letters:", [round(float(q[i]), 2) for i in range(1, len(q) - 1) if C[i] == C[max(0, i - 40):i + 41].max() and C[i] > np.median(C) + 1.2 * C.std()])
