#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0007: an own recomputation from the claim card's definitions, sharing nothing
with the producer's code. Every orbit of L, R (and inverses) on (Z/N)^3 at N = 27, 25, 5, 7, 11, 13, 49, by leaf; on each
orbit up to 2400 points, W = the six-move sum, p_neutral on the C-invariant functions and S on the charged sector q = 1,
both exactly (S over GF(p), p == 1 mod 3, joined by CRT past 2 * 7^d_1), and the categories (a), (a'), (b), (c).
    python3 relays/claims/banking/q0007_own.py             the decisive run
    python3 relays/claims/banking/q0007_own.py --control   the failing control: W from five moves (X^-1 left out)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from collections import Counter
import numpy as np
from flint import fmpz_mat, fmpz_poly, fmpq_poly, nmod_mat, fmpz, fmpq

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
LIMIT = 2400


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


PRIMES = []


def prime(i):
    p = PRIMES[-1] if PRIMES else (1 << 62)
    while len(PRIMES) <= i:
        p -= 1
        while not (p % 3 == 1 and fmpz(p).is_prime()):
            p -= 1
        PRIMES.append(p)
    return PRIMES[i]


def cube_root(p):
    a = 2
    while True:
        w = pow(a, (p - 1) // 3, p)
        if w != 1:
            return w
        a += 1


def maps(N):
    n3 = N ** 3
    idx = np.arange(n3)
    x, y, z = idx // (N * N), (idx // N) % N, idx % N
    enc = lambda a, b, c: (a % N) * N * N + (b % N) * N + (c % N)
    L = enc(x, z, x * z - y); R = enc(z, y, y * z - x); C = enc(y, z, x); X = enc(y, y * z - x, z)
    inv = lambda P: np.argsort(P)
    leaf = (x * x + y * y + z * z - x * y * z) % N
    return dict(L=L, R=R, Li=inv(L), Ri=inv(R), X=X, Xi=inv(X), C=C, leaf=leaf)


def orbits(M, n3):
    lab = -np.ones(n3, dtype=np.int64); out = []
    for s in range(n3):
        if lab[s] >= 0:
            continue
        k = len(out); lab[s] = k; stack = [s]; members = [s]
        while stack:
            v = stack.pop()
            for g in (M["L"], M["R"]):
                u = int(g[v])
                if lab[u] < 0:
                    lab[u] = k; stack.append(u); members.append(u)
        out.append(np.array(sorted(members)))
    return out, lab


def analyse(M, O):
    n = len(O); loc = {int(v): i for i, v in enumerate(O)}
    keep = all(int(M[g][v]) in loc for v in O for g in ("C", "X", "Xi", "Li", "Ri"))
    if not keep:
        return dict(keep=False)
    moves = ["L", "R", "Li", "Ri", "X"] + ([] if CONTROL else ["Xi"])
    W = np.zeros((n, n), dtype=np.int64)
    for g in moves:
        img = np.array([loc[int(M[g][v])] for v in O])
        W[img, np.arange(n)] += 1
    c = np.array([loc[int(M["C"][v])] for v in O])
    seen = np.zeros(n, dtype=bool); corb = []
    for v in range(n):
        if not seen[v]:
            o = [v]; seen[v] = True; u = c[v]
            while u != v:
                o.append(int(u)); seen[u] = True; u = c[u]
            corb.append(o)
    d = len(corb); three = [o for o in corb if len(o) == 3]; d1 = len(three)
    Wn = np.zeros((d, d), dtype=np.int64)
    for k, o in enumerate(corb):
        col = W[:, o].sum(axis=1)
        for k2, o2 in enumerate(corb):
            Wn[k2, k] = col[o2[0]]
    pn = fmpz_mat(Wn.tolist()).charpoly()
    S = fmpz_poly([1])
    if d1:
        bound = fmpz(2) * fmpz(7) ** d1; mods = fmpz(1); res = None; i = 0
        while mods <= bound:
            p = prime(i); i += 1; wq = cube_root(p)
            A = [[0] * d1 for _ in range(d1)]
            for k, o in enumerate(three):
                vec = {}
                for t, v in enumerate(o):                            # b_o = sum_t w^-t e_{C^t v}
                    cf = pow(wq, (-t) % 3, p)
                    for u in np.nonzero(W[:, v])[0]:
                        vec[int(u)] = (vec.get(int(u), 0) + cf * int(W[u, v])) % p
                for k2, o2 in enumerate(three):
                    A[k2][k] = vec.get(o2[0], 0)
            cp = [int(t) for t in nmod_mat(A, p).charpoly().coeffs()]
            if res is None:
                res = [fmpz(t) for t in cp]
            else:
                inv = pow(int(mods % p), -1, p)
                res = [r + mods * (((fmpz(t) - r) * inv) % p) for r, t in zip(res, cp)]
            mods *= p
        S = fmpz_poly([int(r) if 2 * r < mods else int(r - mods) for r in res])
    xq = fmpq_poly([0, 1])
    h = fmpq_poly([fmpq(int(a) * 2 ** k, 2 ** d) for k, a in enumerate(pn.coeffs())])
    Sq = fmpq_poly([int(a) for a in S.coeffs()])
    if h == (xq * xq - 9) * xq * Sq:
        cat = "a"
    elif h == Sq:
        cat = "a'"
    elif d1 > 0 and h % Sq == 0:
        cat = "b"
    else:
        cat = "c"
    return dict(keep=True, sym=bool((W == W.T).all()), d=d, d1=d1, cat=cat, trivial_b=(d1 == 0))


halving = []
total = 0; left_out = []; not_kept = 0; sym_all = True; s1 = 0
per = {}
for N in (27, 25, 5, 7, 11, 13, 49):
    M = maps(N)
    orbs, _ = orbits(M, N ** 3)
    cats = Counter()
    for O in orbs:
        total += 1
        if len(O) > LIMIT:
            left_out.append((N, len(O))); continue
        r = analyse(M, O)
        if not r["keep"]:
            not_kept += 1; cats["not kept"] += 1; continue
        sym_all &= r["sym"] or CONTROL
        s1 += r["trivial_b"]
        cats[r["cat"]] += 1
        if r["cat"] in ("a", "a'", "b"):
            halving.append((N, int(M["leaf"][O[0]]), len(O), r["cat"]))
    per[N] = (len(orbs), dict(sorted(cats.items())))
    show("mod %d: orbits, and their categories (orbits above %d points not analysed)" % (N, LIMIT), per[N], True)
show("orbits in all; left out above 2400 points (N, size); orbits not kept by C or X; W symmetric on every orbit; "
     "orbits with no size-3 C-orbit (S = 1)", (total, sorted(left_out), not_kept, sym_all, s1),
     total == 417 and len(left_out) == 21 and all(n == 49 for n, _ in left_out))
sisters = [h for h in halving if h[0] == 27 and h[1] == 0 and h[2] == 72]
show("the orbits holding the halving, (a), (a') or (b), as (N, leaf, size, category)", sorted(halving),
     len(halving) == 3 and len(sisters) == 3)
sys.exit((1 if not ok else 0) if CONTROL else 0)
