"""M133, third program: is N(c) nought before the room is closed as well?  The angle round the axis goes from 0 to a whole turn (2 pi = closed).
Two decimals of floating numbers less than the others: about ten figures.  python3 before_the_closing.py"""
import sys
import numpy as np
sys.argv = ["x"]
from rooms import run_of, bits_of
from spaces import Run, start, close

P = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def real4(m, turn=False):
    return np.array([[np.trace(q @ m @ (p.conj() if turn else p) @ m.conj().T).real / 2 for p in P] for q in P])


def number(rows, phases, fracs):
    f, R = run_of(rows), Run(bits_of(rows))
    R.n = 1
    s = start(R, np.random.default_rng(1))
    for fr in fracs:
        cur, w = close(R, s[0], s[1], 2 * np.pi * fr)
        M, _ = R.mats(w)
        G = {1: M[1] + 0j, 2: M[2] + 0j}
        rowsm = []
        for k in (1, 2):
            H = np.eye(2)
            for x in f[k]:
                H = H @ G[x]
            rowsm.append(np.kron(np.eye(2), G[k].conj().T) - np.kron(H * s[1][k - 1], np.eye(2)))
        u, sv, vh = np.linalg.svd(np.vstack(rowsm))
        U = vh[-1].conj().reshape(2, 2)
        U = U / np.sqrt(np.linalg.det(U) + 0j)
        A, T = {k: real4(G[k]) for k in G}, real4(U, True)
        Ti = np.linalg.inv(T)
        out = []
        for c in phases:
            tot = 0
            for k in (1, 2):
                m, z = Ti.copy(), 1
                for x in f[k]:
                    if x == k:
                        tot += np.trace(m) * z
                    m, z = m @ A[x], z * np.exp(2j * np.pi * c[x - 1])
            out.append(tot)
        print("   angle %.2f of a turn, volume %.4f, trace of the turn %+.4f:  N(c) = %s" % (cur / 2 / np.pi, 2 * abs(R.vol(w)), np.trace(T), ", ".join("%+.9f" % x.real for x in out)), flush=True)



for rows, phases in (((1, 1, 1, 2, 3), ((0, 0), (.25, .75), (.375, .625))), ((1, 1, 1, 2, 2), ((0, 0), (.25, 0), (.25, .5))), ((1, 1, 2, 2, 2), ((0, 0), (.25, .25), (1 / 3, 2 / 3)))):
    print(rows, "phases", phases)
    number(rows, phases, (0.1, 0.4, 0.7, 1.0))
