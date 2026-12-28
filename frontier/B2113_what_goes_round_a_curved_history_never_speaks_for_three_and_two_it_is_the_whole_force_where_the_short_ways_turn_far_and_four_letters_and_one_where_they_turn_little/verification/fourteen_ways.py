"""B2113, section 3: on L F L F F F F the run keeps three signs. All ways of giving five letters to no sign or to one of the three, all signs multiplied being none, and what each costs at one loop with the
argument's list, by the same closed ways and the same sums as cheapest.py. In the units of the table; the larger the cheaper.      python3 fourteen_ways.py"""
import itertools, pathlib, sys
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cheapest as C
SIGNS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def by_class():
    """(force, matter) of the closed ways, sorted by how often they go round the one record and the other, odd or even"""
    X, out = C.ways()["LFLFFFF"], {}
    for a, b in itertools.product((0, 1), repeat=2):
        Y = X[(X[:, 3] % 2 == a) & (X[:, 4] % 2 == b)].copy(); Y[:, 3], Y[:, 4] = 1, 0          # marked as odd, so that cheapest.sums takes all of them
        out[a, b] = C.sums(Y, (1, 0))[:2]
    return out


def table():
    S, rows = by_class(), []
    for n in itertools.product(range(6), repeat=4):
        if sum(n) != 5 or (n[1] + n[3]) % 2 or (n[2] + n[3]) % 2: continue
        worth = 0.0
        for (a, b), (F, M) in S.items():
            odd = [(s[0] * a + s[1] * b) % 2 for s in SIGNS]; t = sum(k * (-1)**o for k, o in zip(n, odd)); turned = any(k and o for k, o in zip(n, odd)); worth += ((t * t - 1) * F - (0 if turned else 64) * M) / 2
        rows.append((worth, n))
    return sorted(rows, reverse=True)


if __name__ == "__main__":
    T = table(); print("%d ways; letters without a sign, and with 01, 10, 11; how much dearer than the cheapest" % len(T))
    for w, n in T: print("%d %d %d %d | %.0f" % (*n, T[0][0] - w))
