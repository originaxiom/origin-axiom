"""How many families, if matter's label is a sign on the two records and not a direction? Whole numbers, own code.
python3 when_is_it_no.py [--control]   (the control lets the label be any of the four signs, no sign among them: exit 1)"""
import itertools, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(HERE, os.pardir, "M69"))
from words import lift

CONTROL = "--control" in sys.argv
LABELS = [(1, 0), (0, 1), (1, 1)] + ([(0, 0)] if CONTROL else [])


def rank(M):
    """exact rank over a large prime (all entries are whole)"""
    p = 1000003
    A = [[int(x) % p for x in r] for r in M]
    r, n = 0, len(A[0]) if A else 0
    for c in range(n):
        k = next((i for i in range(r, len(A)) if A[i][c]), None)
        if k is None:
            continue
        A[r], A[k] = A[k], A[r]
        v = pow(A[r][c], p - 2, p)
        A[r] = [x * v % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        r += 1
    return r


def net(word, labels):
    """light waves of forms with the label: left hand less right hand, and how many of each"""
    h = lift(tuple(int(c == "F") for c in word))
    d = len(labels)
    H = np.array([[sum(1 for x in h[k] if abs(x) == j) % 2 for k in (1, 2)] for j in (1, 2)])
    Ra, Rb = (np.diag([(-1) ** q[i] for q in labels]) for i in (0, 1))
    # T g T = h(g): T takes the part with the sign q to the part with q after h
    go = [labels.index(tuple(np.array(q) @ H % 2)) for q in labels]
    P = np.zeros((d, d), int)
    for i, j in enumerate(go):
        P[i, j] = 1
    out = {}
    for tau in (1, -1):
        R = {1: Ra, 2: Rb, "t": tau * P}
        if not (np.array_equal(P @ P, np.eye(d, dtype=int))):
            return None                                       # done twice the run turns the labels: the label would need the run done thrice
        iv = {k: np.rint(np.linalg.inv(v)).astype(int) for k, v in R.items()}

        def fox(w):
            Z, m = np.zeros((d, 3 * d), int), np.eye(d, dtype=int)
            for x in w:
                k = 2 if x == "t" else abs(x) - 1
                g = "t" if x == "t" else abs(x)
                if x == "t" or x > 0:
                    Z[:, k * d:(k + 1) * d] += m
                    m = m @ R[g]
                else:
                    m = m @ iv[g]
                    Z[:, k * d:(k + 1) * d] -= m
            return Z, m
        rel = [fox(("t", "t"))[0]]
        for k in (1, 2):
            (A, x), (B, y) = fox(("t", k)), fox(tuple(h[k]) + ("t",))
            assert np.array_equal(x, y)
            rel.append(A - B)
        cob = np.vstack([np.eye(d, dtype=int) - R[k] for k in (1, 2, "t")])
        rc = rank(cob.tolist())
        out[tau] = (d - rc, 3 * d - rank(np.vstack(rel).tolist()) - rc)          # still sections, closed steps
    even = out[1][0] + out[-1][1]                              # degree 0 even under T, and degree 2, which is a step odd under T
    odd = out[1][1] + out[-1][0]
    return even, odd


table, bad = {}, []
seen = set()
for n in range(1, 10):
    for w in itertools.product("LF", repeat=n):
        w = min("".join(w[i:] + w[:i]) for i in range(n))
        if w in seen or w.count("F") % 2 == 0:
            continue
        seen.add(w)
        h = lift(tuple(int(c == "F") for c in w))
        H = np.array([[sum(1 for x in h[k] if abs(x) == j) % 2 for k in (1, 2)] for j in (1, 2)])
        kept = sum(tuple(np.array(q) @ H % 2) == q for q in ((1, 0), (0, 1), (1, 1)))
        r = net(w, LABELS)
        if r is None:
            table.setdefault((kept, "the label comes back only after three runs"), []).append(w)
            continue
        table.setdefault((kept, r), []).append(w)
        if r[0] - r[1] != kept:
            bad.append((w, kept, r))
for (k, r), v in sorted(table.items(), key=str):
    print("signs kept %d; waves of the one hand and the other: %s; %d runs, the first %s" % (k, r, len(v), ", ".join(v[:4])))
ok = not bad
print("on every run where the label comes back, the net number of families is the number of kept signs:", ok, "" if ok else bad[:3])
curved = [w for (k, r), v in table.items() if k == 3 for w in v]
print("runs that keep all three:", len(curved), "of", len(seen), "; F F F among them:", "FFF" in curved)
print("ALL:", ok and "FFF" in curved)
sys.exit(0 if ok and "FFF" in curved else 1)
