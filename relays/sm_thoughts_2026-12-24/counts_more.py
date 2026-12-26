"""WHY_IT_SHOULD_COUNT_MORE.md: the tick's own space. All rings of the two records up to some letters, each counting by e to the minus twice the size that it has in that space; how often do they meet the simple rings of the surface?
Two numbers are tried: so much of the weaving that the tick makes for ever, so much of the one that it unmakes. Beside it the crowd of an even surface, with the sizes that rings have there.   python3 counts_more.py [letters]      --control: the even surface's sizes in the place of the history's"""
import sys, time
import numpy as np
from scipy.optimize import nnls
K = (1 + 5 ** .5) / 2
def pair(x, y, z): u = (z + np.sqrt(z * z - 4 + 0j)) / 2; return np.array([[x, -1], [1, 0]], complex), np.array([[0, u], [-1 / u, y]], complex)
TESTS = [("b", None)] + [("ab", k) for k in range(-3, 4)] + [("ba", k) for k in (-3, -2, 2, 3)]                      # b, a b^k and b a^k: the simple rings that are tried
def slope(t): return (0, 1) if t[0] == "b" else (1, t[1]) if t[0] == "ab" else (t[1], 1)                              # how many a and how many b
WILL = np.array([abs(p * 1 - q * K) for p, q in map(slope, TESTS)]); WAS = np.array([abs(p * 1 + q / K) for p, q in map(slope, TESTS)])
WAS = WAS * np.sqrt(5) ** -.5; WILL = WILL * np.sqrt(5) ** -.5                                                         # the two weavings, each meeting the other once
def words(n, mats):
    """rings of n letters, written from one of their a: letters 0 a, 1 b, 2 a back, 3 b back; the product of the matrices goes along"""
    W = np.zeros((1, 1), np.uint8); M = mats[0][None]; yield W, M
    for i in range(1, n):
        P, Q = [], []
        for x in range(4): k = W[:, -1] != (x + 2) % 4; P.append(np.column_stack([W[k], np.full(k.sum(), x, np.uint8)])); Q.append(M[k] @ mats[x])
        W, M = np.concatenate(P), np.concatenate(Q); yield W, M
def meet(W, swap, k):
    """how often each ring meets a b^k (or b a^k if a and b are changed over): the ring is a^+- b^m a^+- b^m' ..., and in a b^k and b as the two ways round the powers m change by k"""
    n = W.shape[1]; L = W ^ 1 if swap else W; tot = np.zeros(len(L), np.int32); first = np.zeros(len(L), np.int8); last = np.zeros(len(L), np.int8); e = np.zeros(len(L), np.int8); m = np.zeros(len(L), np.int32)
    isa = (L % 2) == 0; start = np.argmax(isa, 1); has = isa.any(1); idx = np.arange(len(L))
    for j in range(n + 1):
        x = L[idx, (start + j) % n]; a = (x % 2) == 0; sg = np.where(x < 2, 1, -1)
        if j:
            c = a; v = m - k * (e == 1) + k * (sg == -1); v = np.where(c, v, 0); s = np.sign(v).astype(np.int8); tot += np.abs(v); ch = (s != 0) & (last != 0) & (s != last); tot -= ch; first = np.where((s != 0) & (first == 0), s, first); last = np.where(s != 0, s, last)
        m = np.where(a, 0, m + sg); e = np.where(a, sg, e)
    tot -= (first != 0) & (first != last); return np.where(has, tot, np.abs(np.where(L < 2, 1, -1).sum(1)))
def meets(W, t):
    if t[0] == "b":                                                                                                   # letters a, less the changes of their hand
        s = np.where(W % 2 == 0, np.where(W < 2, 1, -1), 0); last = s[:, 0].copy(); tot = (s != 0).sum(1)
        for j in list(range(1, W.shape[1])) + [0]: c = (s[:, j] != 0) & (s[:, j] != last); tot = tot - c; last = np.where(s[:, j] != 0, s[:, j], last)
        return tot
    return meet(W, t[0] == "ba", t[1])
def crowd(traces, power, top):
    A, B = pair(*traces); mats = np.array([A, B, np.linalg.inv(A), np.linalg.inv(B)]); tot = np.zeros(len(TESTS)); out = []
    for n, (W, M) in enumerate(words(top, mats), 1):
        k = W[:, -1] != 2
        W1, M1 = W[k], M[k]; t = M1[:, 0, 0] + M1[:, 1, 1]; r = np.abs((t + np.sqrt(t * t - 4 + 0j)) / 2); r = np.maximum(r, 1 / r); w = np.where(r > 1 + 1e-6, r ** (-2. * power), 0.) / (W1 % 2 == 0).sum(1)
        tot = tot + np.array([(w * meets(W1, t)).sum() for t in TESTS]); tr = B[0, 0] + B[1, 1]; rb = np.abs((tr + np.sqrt(tr * tr - 4 + 0j)) / 2); rb = max(rb, 1 / rb); tot = tot + rb ** (-2. * power * n) * n * np.array([abs(p) for p, q in map(slope, TESTS)]); out.append(tot.copy())
    return out
def lengths(traces):
    A, B = pair(*traces); P = np.linalg.matrix_power; Ai, Bi = np.linalg.inv(A), np.linalg.inv(B); pw = lambda X, Xi, k: P(X, k) if k >= 0 else P(Xi, -k); out = []
    for t in TESTS: M = B if t[0] == "b" else A @ pw(B, Bi, t[1]) if t[0] == "ab" else B @ pw(A, Ai, t[1]); out.append(2 * np.arccosh(abs(np.trace(M)) / 2))
    return np.array(out)
if __name__ == "__main__":
    arg = [x for x in sys.argv[1:] if not x.startswith("--")]; top = int(arg[0]) if arg else 11; t0 = time.time(); x = (3 + 1j * 3 ** .5) / 2; OWN = (x, x.conjugate(), x.conjugate()); EVEN = (2 * 2 ** .5, 2 * 2 ** .5, 4.); own = crowd(EVEN if "--control" in sys.argv else OWN, 2, top); even = crowd(EVEN, 1, top); two = np.stack([WILL, WAS], 1); ln = lengths(EVEN)
    f = lambda c, m, a: np.sqrt(np.mean(((m @ a - c) / c) ** 2))
    print("%-8s | the crowd of the history: A, B, off by | tried with the lengths on the even surface | the crowd of the even surface: by its lengths, by the two weavings" % "letters")
    for n in range(4, top + 1):
        c, e = own[n - 1], even[n - 1]; a = nnls(two / c[:, None], np.ones(len(c)))[0]; b = nnls(ln[:, None] / c[:, None], np.ones(len(c)))[0]; g = nnls(ln[:, None] / e[:, None], np.ones(len(e)))[0]; h = nnls(two / e[:, None], np.ones(len(e)))[0]; print("%-8d | %8.4f %8.4f  %5.1f in 100 | %5.1f in 100 | %5.1f in 100, %5.1f in 100" % (n, *a, 100 * f(c, two, a), 100 * f(c, ln[:, None], b), 100 * f(e, ln[:, None], g), 100 * f(e, two, h)))
    print("rings tried:", " ".join("%s%s" % (t[0], "" if t[1] is None else "^%d" % t[1]) for t in TESTS)); print("their meetings with the history's crowd:", " ".join("%.3f" % v for v in own[-1])); print("A x will be + B x was               :", " ".join("%.3f" % v for v in two @ a)); e8, e5 = (f(own[n - 1], two, nnls(two / own[n - 1][:, None], np.ones(len(TESTS)))[0]) for n in (8, 5)); print("the proportion A over B: %.4f; 1/K is %.4f" % (a[0] / a[1], 1 / K)); sys.exit(0 if e8 < .7 * e5 and e8 < .025 else 1)
