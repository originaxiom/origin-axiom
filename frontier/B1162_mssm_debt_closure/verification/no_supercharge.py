#!/usr/bin/env python3
"""No supercharge on the carrier C^2 x 27: made on main (P-334, 2026-12-27), since the paper's table names a script for it and none was there.

The claim is the cloud seat's (memo 71); this is another computation of it: the 27 is built from its weights alone, and the maps are found by solving for all of them, modulo a
prime.  A system that has only the solution nought modulo a prime has only that one in characteristic nought, so that the two noughts below are exact.

A supercharge would be a linear map Q, odd for the lock (the parity of 1 + the weight along the root that carries the holonomy), with Q^2 = the meridian, and
  A. commuting with the holonomy of the figure-eight:            the odd maps that do are nought;
  B. or commuting with the whole of E6 instead:                  those maps are M x 1, and (M x 1)^2 is never the meridian;
  C. or the record's own square root of the meridian, the beat:  it is even, and it conjugates numbers.
Not touched: supersymmetry of a theory in space and time.  numpy alone, some seconds."""
import numpy as np

P = 1009                                                               # 1 mod 3, so that it has a cube root of one
CARTAN = [[2, -1, 0, 0, 0, 0], [-1, 2, -1, 0, 0, 0], [0, -1, 2, -1, 0, -1], [0, 0, -1, 2, -1, 0], [0, 0, 0, -1, 2, 0], [0, 0, -1, 0, 0, 2]]


def the27():
    """the weights of the 27 and its raising and lowering matrices; in a minuscule representation each step has the coefficient 1, up to signs that are not needed on a tree of squares"""
    W, i = [(1, 0, 0, 0, 0, 0)], 0
    while i < len(W):
        for k in range(6):
            if W[i][k] == 1:
                v = tuple(W[i][j] - CARTAN[k][j] for j in range(6))
                if v not in W: W.append(v)
        i += 1
    F = [np.zeros((27, 27), dtype=np.int64) for _ in range(6)]
    for k in range(6):
        for i, w in enumerate(W):
            if w[k] == 1: F[k][W.index(tuple(w[j] - CARTAN[k][j] for j in range(6))), i] = 1
    return W, [f.T.copy() for f in F], F


def rank(M):
    M = M % P; r = 0
    for c in range(M.shape[1]):
        nz = np.nonzero(M[r:, c])[0]
        if not len(nz): continue
        p = r + nz[0]; M[[r, p]] = M[[p, r]]; M[r] = M[r] * pow(int(M[r, c]), -1, P) % P
        o = np.nonzero(M[:, c])[0]; o = o[o != r]; M[o] = (M[o] - np.outer(M[o, c], M[r])) % P; r += 1
        if r == M.shape[0]: break
    return r


def commuting(gens_out, gens_in):
    """the dimension of the maps Q with g_out Q = Q g_in for each pair"""
    m, n = gens_out[0].shape[0], gens_in[0].shape[0]
    rows = np.concatenate([(np.kron(a, np.eye(n, dtype=np.int64)) - np.kron(np.eye(m, dtype=np.int64), b.T)) % P for a, b in zip(gens_out, gens_in)])
    return m * n - rank(rows)


def main(say=print):
    W, E, F = the27(); H = [np.diag([w[k] for w in W]) for k in range(6)]
    for i in range(6):                                                 # it is E6: Chevalley's relations
        for j in range(6):
            assert (E[i] @ F[j] - F[j] @ E[i] == (H[i] if i == j else 0)).all() and (H[i] @ E[j] - E[j] @ H[i] == CARTAN[j][i] * E[j]).all()
            if i != j: ad = E[i] @ E[j] - E[j] @ E[i]; assert (ad == 0).all() if CARTAN[i][j] == 0 else (E[i] @ ad == ad @ E[i]).all()
    assert len(W) == 27 and not (E[0] @ E[0]).any()
    w = next(x for x in range(2, P) if (x * x + x + 1) % P == 0)       # a primitive cube root of one
    one = np.eye(27, dtype=np.int64); up = lambda t: (one + t * E[0]) % P; down = lambda t: (one + t * F[0]) % P
    a, b = np.kron([[1, 1], [0, 1]], up(1)) % P, np.kron([[1, 0], [-w, 1]], down(-w)) % P       # the holonomy of the figure-eight, along one root
    A, B = np.array([[1, 1], [0, 1]]), np.array([[1, 0], [-w, 1]]); inv = lambda M: np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]]) % P
    k = inv(A) @ B % P @ A % P @ inv(B) % P; assert ((k @ A - B @ k) % P == 0).all()                    # k a = b k with k = a^-1 b a b^-1: the relation of the figure-eight's group
    parity = np.array([(1 + W[c][0]) % 2 for _ in range(2) for c in range(27)]); even, odd = np.nonzero(parity == 0)[0], np.nonzero(parity == 1)[0]
    cut = lambda M, s: M[np.ix_(s, s)]
    assert all((M[np.ix_(even, odd)] % P == 0).all() and (M[np.ix_(odd, even)] % P == 0).all() for M in (a, b))
    out = {"sectors": (len(even), len(odd))}
    out["odd maps"] = commuting([cut(a, even), cut(b, even)], [cut(a, odd), cut(b, odd)]), commuting([cut(a, odd), cut(b, odd)], [cut(a, even), cut(b, even)])
    out["even maps"] = commuting([cut(a, even), cut(b, even)], [cut(a, even), cut(b, even)]), commuting([cut(a, odd), cut(b, odd)], [cut(a, odd), cut(b, odd)])
    say("sectors of the lock: %d and %d" % out["sectors"]); say("A. odd maps that commute with the holonomy: %d and %d; the control, even maps: %d and %d" % (out["odd maps"] + out["even maps"]))
    out["maps of the 27"] = commuting(E + F, E + F); off = int(((up(1) - one) % P != 0).sum())
    out["off"] = off; say("B. maps of the 27 that commute with E6: %d (the multiples of 1); the meridian on the 27 differs from 1 in %d places" % (out["maps of the 27"], off))
    q = -w * w % P; qbar = (1 - q) % P                                 # q + its conjugate = 1, q times its conjugate = 1
    assert q * qbar % P == 1
    beat, conj = np.kron([[1, q], [0, 1]], up(q)) % P, np.kron([[1, qbar], [0, 1]], up(qbar)) % P
    out["beat"] = bool(((beat @ conj - a) % P == 0).all()), bool((beat[np.ix_(even, odd)] == 0).all() and (beat[np.ix_(odd, even)] == 0).all())
    say("C. the beat with its conjugate gives the meridian: %s; it is even: %s" % out["beat"])
    ok = out["odd maps"] == (0, 0) and out["even maps"] == (72, 225) and out["maps of the 27"] == 1 and off > 0 and out["beat"] == (True, True)
    say("no supercharge in any of the three senses" if ok else "NOT SHOWN"); return out, ok


if __name__ == "__main__":
    raise SystemExit(0 if main()[1] else 1)
