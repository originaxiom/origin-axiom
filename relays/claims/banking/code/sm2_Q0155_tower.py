#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0155 (refiling part of Q0051), the levels I can compute on the orbits themselves. Standard
library and numpy.

    python3 relays/claims/banking/code/sm2_Q0155_tower.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0155_tower.py --control  # collisions taken mod 81 instead of mod 243: the rank is then not 7, exit 1

G_k = <L, R> on O_{3^k}, the orbit of (3, 3, 3) under L, R and their inverses mod 3^k; L_k = ker(G_k ->> G_{k-1}), the card's
F_3^(d_k).
  * k = 3, 4, 5: |G_k| by closure (as permutations), d_k = log_3(|G_k| / |G_{k-1}|) with |G_2| = 24.
  * k = 6, on O_729 (52 488 points): random words in L, R (fixed seeds); two words whose actions on O_243 coincide differ by an
    element of L_6, which moves each point of O_729 by a translation in 243 (Z/3)^3. The F_3-rank of these translation vectors,
    over all points, is a lower bound for d_6 that saturates once enough collisions are found; the rank is printed with the
    number of collisions used. The words have length 400: shorter random walks do not mix on G_5 (a first run with length
    80, and a probe with lengths 1..300, collided far more often than uniform sampling would and gave rank 5; at length 400
    the collision count is near the uniform expectation and the rank is 7).
Not computed: d_7 .. d_11, the cubing ranks above k = 6 and |G_11| = 24 * 3^68. The card proves them through its frozen
certificate (an SLP of 2350 nodes and GF(3) RREF rows) on the producer's branch, which a banking seat does not read and
whose content the card does not state.
"""
import sys, random, hashlib
import numpy as np

CONTROL = "--control" in sys.argv
ok = {}
def orbit(N):
    f = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
         lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]))
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for g in f:
            u = g(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    perms = [np.array([ix[g(v)] for v in O], dtype=np.int32) for g in f]
    return O, ix, perms
def group_order(perms):
    I = np.arange(len(perms[0]), dtype=np.int32); G = {I.tobytes()}; fr = [I]
    while fr:
        nx = []
        for p in fr:
            for g in perms[:2]:
                q = g[p]
                if q.tobytes() not in G: G.add(q.tobytes()); nx.append(q)
        fr = nx
    return len(G)
orders = {2: 24}
for k in (3, 4, 5):
    O, ix, perms = orbit(3 ** k); orders[k] = group_order(perms)
d = {}
for k in (3, 4, 5):
    r = orders[k] // orders[k - 1]; e = 0
    while 3 ** e < r: e += 1
    d[k] = e if 3 ** e == r and orders[k] % orders[k - 1] == 0 else None
print("|G_k| for k = 2..5: %s; d_3, d_4, d_5 = %s" % ([orders[k] for k in (2, 3, 4, 5)], [d[k] for k in (3, 4, 5)]))
ok["d_3..d_5"] = [d[k] for k in (3, 4, 5)] == [2, 2, 3]
# ---------------------------------------------------------------- k = 6 on O_729
O6, ix6, P6 = orbit(729)
O5, ix5, _ = orbit(81 if CONTROL else 243)
mod = 81 if CONTROL else 243
red = np.array([ix5[tuple(c % mod for c in v)] for v in O6], dtype=np.int32)
first = {}
for i, r in enumerate(red):
    first.setdefault(int(r), i)
lift = np.array([first[r] for r in range(len(O5))], dtype=np.int32)
Lp, Rp, Lip, Rip = P6
A6 = np.array(O6, dtype=np.int64)
def word_perm(w):
    p = np.arange(len(O6), dtype=np.int32)
    for c in w: p = (Lp, Rp, Lip, Rip)[c][p]
    return p
rng = random.Random(20261202)
seen = {}; vecs = []; collisions = 0
for t in range(3000):
    w = [rng.randrange(4) for _ in range(400)]
    p = word_perm(w)
    key = hashlib.sha256(red[p[lift]].tobytes()).digest()
    if key in seen:
        q = word_perm(seen[key])
        qinv = np.empty_like(q); qinv[q] = np.arange(len(q), dtype=np.int32)
        kel = qinv[p]                                     # q^-1 p: trivial mod `mod`
        delta = ((A6[kel] - A6) % 729) // mod             # the translation per point
        vecs.append((delta % 3).reshape(-1)); collisions += 1
    else:
        seen[key] = w
def rank_f3(rows):
    M = np.array(rows, dtype=np.int64) % 3; r = 0; ncol = M.shape[1]
    for c in range(ncol):
        piv = None
        for i in range(r, M.shape[0]):
            if M[i, c]: piv = i; break
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        M[r] = (M[r] * (1 if M[r, c] == 1 else 2)) % 3
        for i in range(M.shape[0]):
            if i != r and M[i, c]: M[i] = (M[i] - M[i, c] * M[r]) % 3
        r += 1
        if r == M.shape[0]: break
    return r
nz = [v for v in vecs if v.any()]
cols = np.nonzero(np.array(nz).any(axis=0))[0] if nz else np.array([], dtype=int)
rk = rank_f3([v[cols] for v in nz]) if nz else 0
print("k = 6: %d collisions on O_%d from 3000 random words, %d non-trivial; F_3-rank of their translations on O_729: %d" % (collisions, mod, len(nz), rk))
ok["d_6"] = rk == 7 and collisions >= 30
print("DECISIVE: |G_3|, |G_4|, |G_5| = 216, 1944, 52488 by closure, so d_3, d_4, d_5 = 2, 2, 3: %s" % ok["d_3..d_5"])
print("DECISIVE: on O_729, kernel elements of G_6 ->> G_5 found by collision span an F_3-space of dimension 7 (d_6 = 7), from at least 30"
      " collisions: %s" % ok["d_6"])
print("NOT COMPUTED: d_7 .. d_11, the cubing ranks above k = 6 and |G_11| = 24 * 3^68 (the producer's frozen certificate, not on main)")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: d_3 .. d_6 reproduce on the orbits; d_7 .. d_11 rest on the producer's frozen certificate" if good
                      else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
