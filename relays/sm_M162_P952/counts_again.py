"""The counts of SU(5) for the letter once round, from the tensors themselves: ten = pairs of letters, five-bar, neutral; letter 5 (u-kinds, neutral) and 5-bar (d- and e-kinds).  Letters 0 1 2 without the sign, 3 4 with it; what gives mass stands along letter 4.  Legs and what goes between them, beside the entry itself, for the letter with the sign (-) and without (+).  python3 counts_again.py"""
import itertools, numpy as np
pairs = list(itertools.combinations(range(5), 2)); P = {p: i for i, p in enumerate(pairs)}
def eps(q):
    q = list(q)
    if len(set(q)) < 5: return 0
    s = 1
    for i in range(5):
        while q[i] != i: j = q[i]; q[i], q[j] = q[j], q[i]; s = -s
    return s
U = np.zeros((10, 10, 5)); D = np.zeros((10, 5, 5)); N = np.zeros((1, 5, 5))
for a, b in itertools.product(pairs, pairs):
    for e in range(5): U[P[a], P[b], e] = eps(a + b + (e,))
for (a, b), i in P.items(): D[i, a, b], D[i, b, a] = 1, -1
for a in range(5): N[0, a, a] = 1
assert np.allclose(U, U.transpose(1, 0, 2))
ch = {"-": [3, 4], "+": [0, 1, 2]}; x = 4
def show(name, A, B, tree, legs, between):
    print("%-10s" % name, "; ".join("%s %s" % (k, tuple(int(round(float(v[c]))) if abs(v[c] - round(float(v[c]))) < 1e-12 else float(v[c]) for c in "-+")) for k, v in list(legs.items()) + list(between.items())))
for name, A, B in (("d", P[(0, 4)], 0), ("e", P[(3, 4)], 3)):
    t = D[A, B, x]; one = lambda f: {c: sum(f(e) for e in ch[c]) for c in ch}
    legs = {"ten by u": one(lambda e: (U[A, :, e] ** 2).sum()), "ten by d,e": one(lambda e: (D[A, :, e] ** 2).sum()), "five-bar by d,e": one(lambda e: (D[:, B, e] ** 2).sum()), "five-bar by neutral": one(lambda e: (N[:, B, e] ** 2).sum())}
    # ten - u - k, what gives mass by u*, i, five-bar by d,e ; five-bar - neutral - k, by neutral*, i, ten by d,e
    btw = {"between by u": one(lambda e: np.einsum("k,ik,i->", U[A, :, e], U[:, :, x], D[:, B, e]) / t), "between by neutral": one(lambda e: np.einsum("k,ki,i->", N[:, B, e], N[:, :, x], D[A, :, e]) / t)}
    show(name, A, B, t, legs, btw)
