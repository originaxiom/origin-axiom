"""Q0218's word sets (sm3): the move-count words from splitmix64, the primitive Lyndon words, the level-5 filter, and the
length-weighted geodesic averages of frame C's 7-vector on them"""
import itertools
import numpy as np
import geod

MASK = (1 << 64) - 1


def splitmix64(seed):
    x = seed & MASK
    while True:
        x = (x + 0x9E3779B97F4A7C15) & MASK
        z = x
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        yield z ^ (z >> 31)


def trace(w):
    M = geod.word_mat(w)
    return M[0][0] + M[1][1]


def level5(w):
    return (2 - trace(w)) % 5 != 0


def move_words(seed=2026120199, n=32, length=240, bit="low"):
    g, out = splitmix64(seed), []
    while len(out) < n:
        w = "".join("R" if ((next(g) & 1) if bit == "low" else (next(g) >> 63)) else "L" for _ in range(length))
        if "L" in w and "R" in w and level5(w):
            out.append(w)
    return out


def lyndon(maxlen):
    out = []
    for n in range(2, maxlen + 1):
        for t in itertools.product("LR", repeat=n):
            w = "".join(t)
            if "L" in w and "R" in w and all(w < w[k:] + w[:k] for k in range(1, n)):
                out.append(w)
    return out


def per_geodesic(I, ws):
    per, ls = [], []
    for w in ws:
        p, wt, tot, ell = geod.pieces(w)
        z = geod.reduce(p)
        per.append((I(z.real, z.imag) * wt).sum(axis=1) / wt.sum())
        ls.append(wt.sum())
    return np.array(per), np.array(ls)


def weighted(I, ws):
    per, ls = per_geodesic(I, ws)
    return (per * ls[:, None]).sum(0) / ls.sum()


def move_option(I, ws):
    per, ls = per_geodesic(I, ws)
    tot = (per * ls[:, None]).sum(0)
    est = tot / ls.sum()
    n = len(ls)
    jk = np.array([(tot - per[i] * ls[i]) / (ls.sum() - ls[i]) for i in range(n)])
    return est, np.sqrt((n - 1) / n * ((jk - jk.mean(0)) ** 2).sum(0))
