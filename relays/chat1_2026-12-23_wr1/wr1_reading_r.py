#!/usr/bin/env python3
"""W-R1: the reading R of B2036, tested. Conditions and expectations: relays/cards/CHAT1_W-R1_the_reading_R_tested.md, committed
before the first run. Data-free; this seat's own code. The waves and their phases are not computed.
    python3 relays/chat1_2026-12-23_wr1/wr1_reading_r.py
"""
import itertools

import numpy as np

# F_4 = {0, 1, w, w^2} as 0..3 (bits: a + b w)
ADD = lambda x, y: x ^ y
MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
TR = [0, 0, 1, 1]                                                            # x + x^2
V = list(itertools.product(range(4), repeat=2))
SL = [g for g in itertools.product(range(4), repeat=4) if ADD(MUL[g[0]][g[3]], MUL[g[1]][g[2]]) == 1]
app = lambda g, v: (ADD(MUL[g[0]][v[0]], MUL[g[1]][v[1]]), ADD(MUL[g[2]][v[0]], MUL[g[3]][v[1]]))
B = lambda u, v: TR[ADD(MUL[u[0]][v[1]], MUL[u[1]][v[0]])]
plus = lambda u, v: (ADD(u[0], v[0]), ADD(u[1], v[1]))


def forms():
    basis = [(1, 0), (2, 0), (0, 1), (0, 2)]
    out = []
    for vals in itertools.product((0, 1), repeat=4):
        q = {}
        for c in itertools.product((0, 1), repeat=4):
            v, s = (0, 0), 0
            for k in range(4):
                if c[k]:
                    s ^= vals[k] ^ B(v, basis[k])
                    v = plus(v, basis[k])
            q[v] = s
        assert all(q[plus(u, v)] ^ q[u] ^ q[v] == B(u, v) for u in V for v in V)
        out.append(tuple(q[v] for v in V))
    return out


Q = forms()
IX = {v: i for i, v in enumerate(V)}
odd = [k for k, q in enumerate(Q) if sum(q) == 10]                           # Arf 1: ten ones
even = [k for k, q in enumerate(Q) if sum(q) == 6]


def perm(g):
    """q -> q o g^-1"""
    inv = (g[3], g[1], g[2], g[0])                                           # characteristic 2, determinant 1
    return tuple(Q.index(tuple(q[IX[app(inv, v)]] for v in V)) for q in Q)


PERM = {g: perm(g) for g in SL}


def orbits(ps, S):
    S, out = set(S), []
    while S:
        o, todo = set(), [min(S)]
        while todo:
            x = todo.pop()
            if x not in o:
                o.add(x)
                todo += [p[x] for p in ps]
        out.append(len(o))
        S -= o
    return sorted(out)


def weyl(q0):
    """labels: form -> even subset of five, from q0; and the test that a permutation lies in 2^4 : S_5"""
    vec = {}
    for k, q in enumerate(Q):                                                # Q[k] = q0 + B(v, .)
        v = next(v for v in V if all(q[IX[u]] == Q[q0][IX[u]] ^ B(v, u) for u in V))
        vec[k] = v
    five = [v for v in V if v != (0, 0) and Q[q0][IX[v]] == 0]               # singular vectors: five for an odd q0
    lab = {}
    if len(five) == 5:
        sub = {}
        for r in range(0, 6, 2):
            for s in itertools.combinations(range(5), r):
                # the singular vectors are the 4-subsets, so f_i <-> all but i, and {i, j} <-> f_i + f_j
                v = (0, 0)
                if r == 2:
                    v = plus(five[s[0]], five[s[1]])
                if r == 4:
                    v = five[next(i for i in range(5) if i not in s)]
                sub[v] = frozenset(s)
        lab = {k: sub[vec[k]] for k in vec}
    return lab, len(five)


def in_weyl(p, lab):
    """does p act on the even subsets as x -> sigma(x) + c ?"""
    inv = {s: k for k, s in lab.items()}
    f = {lab[k]: lab[p[k]] for k in lab}
    c = f[frozenset()]
    g = {s: f[s] ^ c for s in f}
    pairs = [frozenset(x) for x in itertools.combinations(range(5), 2)]
    if any(len(g[x]) != 2 for x in pairs):
        return False
    return all(g[x ^ y] == g[x] ^ g[y] for x in g for y in g)


# ---------------------------------------------------------------- the exterior algebra: Spin(10) on 32 states
def fermi():
    a = []
    for i in range(5):
        M = np.zeros((32, 32), complex)
        for s in range(32):
            if s >> i & 1:
                M[s ^ (1 << i), s] = (-1) ** bin(s & ((1 << i) - 1)).count("1")
        a.append(M)
    return a


A = fermi()
GAM = [x + x.conj().T for x in A] + [1j * (x - x.conj().T) for x in A]
SO10 = [GAM[i] @ GAM[j] / 2 for i in range(10) for j in range(i + 1, 10)]    # anti-Hermitian
EV = [s for s in range(32) if bin(s).count("1") % 2 == 0]
VAC = np.eye(32)[:, 0].astype(complex)


def second(U):
    """the action of U in U(5) on the exterior algebra: minors"""
    out = np.zeros((32, 32), complex)
    for s in range(32):
        for t in range(32):
            i, j = [k for k in range(5) if s >> k & 1], [k for k in range(5) if t >> k & 1]
            if len(i) == len(j):
                out[s, t] = np.linalg.det(U[np.ix_(i, j)]) if i else 1
    return out


def kernel(alg, conds):
    """real combinations of alg killed by every (linear) condition"""
    # by the normal matrix (the first run's full SVD ran out of memory after test 3)
    N = np.zeros((len(alg), len(alg)))
    for c in conds:
        R = np.array([np.concatenate([c(X).ravel().real, c(X).ravel().imag]) for X in alg])
        N += R @ R.T
    w, U = np.linalg.eigh(N)
    return [sum(c * X for c, X in zip(U[:, i], alg)) for i in range(len(alg)) if w[i] < 1e-12]


keep = lambda w: (lambda X: X @ w)
line = lambda w: (lambda X: X @ w - w * np.vdot(w, X @ w))
com = lambda M: (lambda X: X @ M - M @ X)


def pm(p, ph=(1, 1, 1, 1, 1)):
    U = np.zeros((5, 5), complex)
    for i, j in enumerate(p):
        U[j, i] = ph[i]
    return U


def suN(n):
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            E = np.zeros((n, n), complex)
            E[i, j], E[j, i] = 1, -1
            out += [E, 1j * np.abs(E)]
    return out + [1j * np.diag([1.0 if k == i else -1.0 if k == i + 1 else 0 for k in range(n)]).astype(complex) for i in range(n - 1)]


def main():
    print("1. forms: %d odd, %d even; SL(2, F_4): %d elements, orbits on the odd %s, on the even %s" % (
        len(odd), len(even), len(SL), orbits(PERM.values(), odd), orbits(PERM.values(), even)))
    ok = []
    for q0 in odd:
        st = [g for g in SL if PERM[g][q0] == q0]
        mm = lambda g, h: tuple(ADD(MUL[g[2 * i]][h[j]], MUL[g[2 * i + 1]][h[2 + j]]) for i in (0, 1) for j in (0, 1))
        inv2 = sum(1 for g in st if g != (1, 0, 0, 1) and mm(g, g) == (1, 0, 0, 1))
        ok.append((len(st), inv2, orbits([PERM[g] for g in st], odd), orbits([PERM[g] for g in st], even)))
    print("   stabiliser of each odd one (order, involutions, orbits):", set(map(str, ok)))
    q0 = odd[0]
    st = [g for g in SL if PERM[g][q0] == q0]
    print("   PLANT, an even origin: order %d, singular vectors %d (five are needed)" % (sum(1 for g in SL if PERM[g][even[0]] == even[0]), weyl(even[0])[1]))
    lab, _ = weyl(q0)
    parity = all((k in odd) == (len(s) in (0, 4)) for k, s in lab.items())
    inside = [g for g in SL if in_weyl(PERM[g], lab)]
    print("2. labels put the odd ones on the empty set and the 4-subsets: %s; of the 60 permutations, in W(D_5): %d; these are the stabiliser: %s; "
          "the object's own share of W(D_5): %d of 1920" % (parity, len(inside), set(inside) == set(st), len(st)))
    # the meridian: an involution of D_5, on the five axes
    g = next(g for g in st if any(PERM[g][k] != k for k in odd) and all(PERM[g][PERM[g][k]] == k for k in range(16)))
    axes = {next(i for i in range(5) if i not in lab[k]): k for k in odd if k != q0}
    back = {k: i for i, k in axes.items()}
    p = tuple(back[PERM[g][axes[i]]] for i in range(5))
    rot = next(g for g in st if PERM[g] != tuple(range(16)) and all(PERM[g][k] != k for k in odd if k != q0))
    pr = tuple(back[PERM[rot][axes[i]]] for i in range(5))
    P, Rm = second(pm(p)), second(pm(pr))
    print("   the meridian on the five axes: %d fixed, determinant %d" % (sum(p[i] == i for i in range(5)), round(np.linalg.det(pm(p)).real)))
    both = kernel(SO10, [keep(VAC), com(P)])
    print("   what is left of Spin(10): keep the wave %d, commute with the meridian %d, both %d (B2036: 24, 21, 12)" % (
        len(kernel(SO10, [keep(VAC)])), len(kernel(SO10, [com(P)])), len(both)))
    five = suN(5)
    host5 = len(kernel(five, [com(pm(p))]))
    big = np.array([[P[s, t] for t in EV] for s in EV])
    e0 = np.eye(16)[:, EV.index(0)].astype(complex)
    print("3. inside SU(5), commuting with the meridian, nothing kept: %d; inside SU(16), the wave kept and the meridian: %d" % (
        host5, len(kernel(suN(16), [keep(e0), com(big)]))))
    # hypercharge: the centre of the 12
    cen = kernel(both, [com(X) for X in both])
    Y = 1j * cen[0]
    ev = np.linalg.eigvalsh(np.array([[Y[s, t] for t in EV] for s in EV]))
    small = min(abs(x) for x in ev if abs(x) > 1e-9)
    vals = sorted(np.round(ev / small).astype(int).tolist())
    vals = vals if vals.count(-4) == 3 else sorted(-v for v in vals)
    sharp = [s for s in EV if np.linalg.norm(Y[:, s] - Y[s, s] * np.eye(32)[:, s]) < 1e-9]
    print("4. centre %d-dimensional, 6Y on the sixteen %s; lines with a definite charge: %d of 16, of sizes %s" % (
        len(cen), {v: vals.count(v) for v in sorted(set(vals))}, len(sharp), sorted(bin(s).count("1") for s in sharp)))
    cyc = [i for i in range(5) if p[i] != i]
    fix = next(i for i in range(5) if p[i] == i)
    first = (cyc[0], p[cyc[0]])
    other = [i for i in cyc if i not in first]

    def lifted(a, b, c):
        ph = [1] * 5
        ph[first[0]], ph[other[0]], ph[fix] = a, b, c
        return pm(p, ph)
    dim = lambda a, b: len(kernel(five, [com(lifted(a, b, 1 / (a * b)))]))
    z = lambda k, n: np.exp(2j * np.pi * k / n)
    tab = {}
    for k in range(8):
        for m in range(8):
            d = dim(z(k, 8), z(m, 8))
            tab[d] = tab.get(d, 0) + 1
    twelve = [(k, m) for k in range(24) for m in range(24) if dim(z(k, 24), z(m, 24)) == 12]
    rule = all(k == m and (k - 2 * (-(k + m))) % 24 == 0 for k, m in twelve)
    print("5. inside SU(5): permutation lift %d, a = b = -1: %d, generic %d; eighth-root phases: dimension -> how many of 64 %s; of 576 lifts by 24th "
          "roots, 12 at %d, all with a = b = c^2: %s; PLANT a = -1, b = 1: %d" % (
              dim(1, 1), dim(-1, -1), dim(z(1, 7), z(1, 11)), dict(sorted(tab.items())), len(twelve), rule, dim(-1, 1)))
    whole = kernel(SO10, [keep(VAC), com(P), com(Rm)])
    print("6. keep the wave and commute with the whole image D_5: %d; is it abelian: %s" % (
        len(whole), all(np.abs(X @ Z - Z @ X).max() < 1e-9 for X in whole for Z in whole)))
    ln = kernel(SO10, [line(VAC)])
    num = [sum(a.conj().T @ a for a in A)]
    # an element of u(5): its trace on C^5 read from the one-particle states of the 32
    one = [1 << i for i in range(5)]
    worst = 0
    for X in ln:
        vac = X[0, 0]
        tr = sum(X[s, s] for s in one) - 5 * vac                             # one-particle energies above the vacuum's
        worst = max(worst, abs(vac + tr / 2))
    print("7. keep the wave's line only: %d; on it the wave's phase is minus half the trace, to %.0e" % (len(ln), worst))
    G = [np.eye(32, dtype=complex)]
    todo = list(G)
    while todo:
        x = todo.pop()
        for h in (P, Rm):
            y = x @ h
            if not any(np.abs(y - u).max() < 1e-9 for u in G):
                G.append(y)
                todo.append(y)
    av = sum(G) / len(G)
    E = np.array([[av[s, t] for t in EV] for s in EV])
    w, U = np.linalg.eigh((E + E.conj().T) / 2)
    kept = [U[:, i] for i in range(16) if w[i] > 0.5]
    full = []
    for u in kept:
        x = np.zeros(32, complex)
        x[EV] = u
        full.append(x)
    rest = [bin(s).count("1") for s in EV if s and max(abs(x[s]) for x in full) > 1e-9]
    left = kernel(SO10, [keep(x) for x in full] + [com(P)])
    print("8. the image has %d elements and keeps %d independent vectors of the sixteen exactly, outside the wave on the subsets of sizes %s; keeping "
          "them all and commuting with the meridian leaves %d" % (len(G), len(kept), sorted(set(rest)), len(left)))


if __name__ == "__main__":
    main()
