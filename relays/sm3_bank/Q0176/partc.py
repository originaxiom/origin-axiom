"""sm3 (fam1-v1-unset-06), Q0176 part C: W_6^2 on the odd half of the cusp orbit mod 81 and mod 243, split by the mirror."""
import numpy as np
from flint import fmpz_mat, fmpz_poly, fmpq


def orbit(N, planted=False):
    """the 6-move orbit of (3, 3, 3) with its 2-colouring (None if a move joins equal colours)"""
    s = 1 if planted else -1
    L = lambda t: (t[0], t[2], (t[0] * t[2] + s * t[1]) % N)
    R = lambda t: (t[2], t[1], (t[1] * t[2] - t[0]) % N)
    C = lambda t: (t[1], t[2], t[0])
    Ci = lambda t: (t[2], t[0], t[1])
    mv = [L, R, lambda t: C(L(Ci(t))), lambda t: C(R(Ci(t))), lambda t: Ci(L(C(t))), lambda t: Ci(R(C(t)))]
    col = {(3, 3, 3): 0}
    todo = [(3, 3, 3)]
    for t in todo:
        for m in mv:
            u = m(t)
            if u not in col:
                col[u] = 1 - col[t]
                todo.append(u)
    two = all(col[m(t)] == 1 - col[t] for t in col for m in mv)
    return col, mv, C, two


def halves(N, planted=False):
    """the integer matrices of W^2 on tau-even and tau-odd functions on the C-orbits of O^-"""
    col, mv, C, two = orbit(N, planted)
    rep = lambda t: min(t, C(t), C(C(t)))
    reps = [sorted({rep(t) for t in col if col[t] == c}) for c in (0, 1)]
    ix = [{t: i for i, t in enumerate(r)} for r in reps]
    free = all(C(t) != t for t in reps[1])
    A = np.zeros((len(reps[1]), len(reps[0])), np.int64)          # odd -> even
    B = np.zeros((len(reps[0]), len(reps[1])), np.int64)
    for c, M in ((1, A), (0, B)):
        for i, t in enumerate(reps[c]):
            for m in mv:
                M[i, ix[1 - c][rep(m(t))]] += 1
    W2 = A @ B
    tau = [ix[1][rep((t[1], t[0], t[2]))] for t in reps[1]]
    assert np.array_equal(W2[np.ix_(tau, tau)], W2)
    fixed = [i for i, j in enumerate(tau) if i == j]
    pair = [(i, j) for i, j in enumerate(tau) if i < j]
    first = fixed + [i for i, _ in pair]
    P = np.zeros((len(tau), len(first)), np.int64)                 # even functions: f constant on tau-orbits
    for k, i in enumerate(first):
        P[i, k] = P[tau[i], k] = 1
    even = (W2 @ P)[first]
    D = np.zeros((len(tau), len(pair)), np.int64)
    for k, (i, j) in enumerate(pair):
        D[i, k], D[j, k] = 1, -1
    odd = (W2 @ D)[[i for i, _ in pair]]
    return dict(points=len(col), half=sum(col.values()), two=two, free=free, dim=len(tau), fixed=len(fixed),
                pairs=len(pair), even=even, odd=odd)


def poly(h):
    return fmpz_mat(h["even"].tolist()).charpoly() * fmpz_mat(h["odd"].tolist()).charpoly()


def sturm(f):
    """a Sturm chain over Z (each remainder scaled by a positive factor)"""
    ch = [f, f.derivative()]
    while ch[-1].degree() > 0:
        a, b = ch[-2], ch[-1]
        lc, e = b.leading_coefficient(), a.degree() - b.degree() + 1
        m = lc ** e if (lc > 0 or e % 2 == 0) else lc ** (e + 1)
        r = pseudo(a * m, b)
        if r == 0:
            break
        r = -r
        ch.append(fmpz_poly([c // r.content() for c in r.coeffs()]))
    return ch


def pseudo(a, b):
    """the remainder of a by b when every step divides exactly"""
    a = a.coeffs()
    bc = b.coeffs()
    n, lc = len(bc) - 1, bc[-1]
    while len(a) - 1 >= n and any(a):
        q, r = divmod(a[-1], lc)
        assert r == 0
        k = len(a) - 1 - n
        if q:
            for i in range(n + 1):
                a[k + i] -= q * bc[i]
        a.pop()
        while a and a[-1] == 0:
            a.pop()
    return fmpz_poly(a) if a else fmpz_poly([0])


def sign_at(f, num, den):
    v, d = 0, 1
    for c in reversed(f.coeffs()):                                 # Horner over the common denominator
        v = v * num + c * d
        d *= den
    return (v > 0) - (v < 0)


def changes(ch, num, den):
    s = [x for x in (sign_at(f, num, den) for f in ch) if x]
    return sum(1 for a, b in zip(s, s[1:]) if a != b)


def count_from(fac, num, den, top=36):
    """roots with multiplicity in the closed interval [num/den, top], for (irreducible factor, exponent) pairs"""
    n = 0
    for f, e, ch in fac:
        k = changes(ch, num, den) - changes(ch, top, 1)            # (num/den, top]
        k += sign_at(f, num, den) == 0
        n += e * k
    return n
