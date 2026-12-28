"""MATTERS_OWN_TERMS.md: matter with an own spin and a direction (its label) in a space of three directions (spin): which terms of its own law with one difference are there at a place, what the letter makes of matter at a place that is turned, and what the tables are place by place for any wave of the letter.
Exact up to rounding; no measured number.     python3 matters_own_terms.py [--control]     control: a law that joins label and space"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import one_alone as O
CONTROL = "--control" in sys.argv; rng = np.random.default_rng(89); cx = lambda *n: rng.normal(size=n) + 1j * rng.normal(size=n)
s, lev, eps = np.array(O.s2) / 2, O.lev, O.eps2; I2, I3 = np.eye(2), np.eye(3); one = -1j * lev; FO = np.array([O.FORMS(e) for e in I3])           # FO[k, f]: the four forms for a letter along k
kr = lambda a, b, c: np.kron(np.kron(a, b), c)
S, J = [kr(x, I2, I3) for x in s], [kr(I2, x, I3) + kr(I2, I2, y) for x, y in zip(s, one)]                                                         # turns of space, turns of the label; 2 x 2 x 3 = 12 states
w, v = np.linalg.eigh(sum(x @ x for x in J)); P = [v[:, abs(w - j * (j + 1)) < 1e-9] for j in (.5, 1.5)]; P = [p @ p.conj().T for p in P]
bad = 0
def terms(alone):
    """all V1, V2, V3 that may go with the three differences: a direction under a turn of all; or, alone, a direction under a turn of space and nothing under a turn of the label"""
    E = np.eye(12); com = lambda A: np.kron(A, E) - np.kron(E, A.T); rows = []
    for a in range(3):
        turn = np.kron(one[a], np.eye(144)); rows += [np.kron(I3, com(S[a])) + turn, np.kron(I3, com(J[a]))] if alone else [np.kron(I3, com(S[a] + J[a])) + turn]
    e, u = np.linalg.eigh(sum(r.conj().T @ r for r in rows)); return u[:, e < 1e-9]
if CONTROL: join = np.array([sum(lev[k, a, b] * np.kron(eps @ (2 * s[a]), np.kron(eps @ (2 * s[b]), I3)) for a in range(3) for b in range(3)) for k in range(3)])
Y = np.array([np.kron(eps, k) for k in np.einsum("f,kfaibj->kaibj", cx(4), FO).reshape(3, 6, 6)]) + (.3 * join if CONTROL else 0)                  # the law's term for a letter along k
heard = max(np.linalg.norm(S[a].T @ Y[k] + Y[k] @ S[a]) for a in range(3) for k in range(3)); lab = max(np.linalg.norm(J[a].T @ Y[k] + Y[k] @ J[a] + sum(one[a][l, k] * Y[l] for l in range(3))) for a in range(3) for k in range(3)); off0 = max(heard, lab) / np.linalg.norm(Y)
print("0. the law of all the tables, four numbers, space by itself and label by itself (the letter's with it): hears a turn by %.0e of itself" % off0); bad += off0 > 1e-9
all_, alone = terms(False), terms(True); mot = np.array([np.concatenate([(p @ (2 * S[k])).ravel() for k in range(3)]) for p in P]).T; off = np.linalg.norm(mot - alone @ (alone.conj().T @ mot)) / np.linalg.norm(mot)
print("1. matter's own terms with one difference at a place: %d if only a turn of all together is free, %d if the label can be turned by itself; these are the motion for the label 1/2 and for 3/2 (off by %.0e)" % (all_.shape[1], alone.shape[1], off)); bad += alone.shape[1] != 2 or off > 1e-9
for name, X in (("a wave's length", np.eye(12)), ("the motion along one direction", 2 * S[0])):
    M = sum(y.conj().T @ X.conj() @ y for y in Y); B = np.array([(p @ X).ravel() for p in P]).T; c = np.linalg.lstsq(B, M.ravel(), rcond=None)[0]; off = np.linalg.norm(B @ c - M.ravel()) / np.linalg.norm(M)
    print("2. what the letter makes at a turned place of %s: %.2f times it on the label 1/2, %.2f on 3/2, and besides %.0e of it" % (name, c[0].real, c[1].real, off)); bad += off > 1e-9
n = 200; sg = np.array([x @ eps for x in np.array(O.s2)]); up = lambda T: np.einsum("pmi,mta->ptai", T, sg) / 2 ** .5; law = cx(4)
def tensor(): T = rng.normal(size=(n, 3, 3)); T = T + T.transpose(0, 2, 1); return T - np.einsum("pii->p", T)[:, None, None] * I3 / 3
A, B, wv, phi = tensor(), tensor(), rng.normal(size=(n, 3)), rng.normal(size=(n, 3)); size = np.einsum("ita,p->ptai", sg, np.ones(n)) / 6 ** .5; step = np.einsum("pm,mts,isu,ua->ptai", wv, np.array(O.s2), np.array(O.s2), eps) / 6 ** .5
at = lambda Q, U: np.einsum("ptai,ts,paibj,psbj->p", Q, eps, np.einsum("f,kfaibj,pk->paibj", law, FO, phi), U, optimize=True)
AB, BA, wB, Bw, wBf = at(up(A), up(B)), at(up(B), up(A)), at(step, up(B)), at(up(B), step), np.einsum("pi,pij,pj->p", wv, B, phi); corner = max(np.abs(at(up(A), size)).max(), np.abs(at(size, up(A))).max()) / np.abs(AB).max()
r = lambda x, y: np.linalg.norm(x - y * (np.vdot(y, x) / np.vdot(y, y))) / np.linalg.norm(x); turned = np.abs(AB + BA).max() / np.abs(AB).max()
print("3. place by place, the letter's wave drawn at random at each of %d places: size with a bending %.0e of bending with bending; the block with the bendings changed over is minus itself to %.0e; the rows of the d- and of the e-table go with w B phi to %.0e and %.0e" % (n, corner, turned, r(wB, wBf), r(Bw, wBf))); bad += max(corner, turned, r(wB, wBf), r(Bw, wBf)) > 1e-9
print("as expected" if not bad else "%d NOT AS EXPECTED" % bad); sys.exit(1 if bad else 0)
