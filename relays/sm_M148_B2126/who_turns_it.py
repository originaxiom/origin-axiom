"""M148: which of matter's own terms with one difference at a place keep the size of the label (1/2 or 3/2) and which turn it; what those that turn it do to a bending; and that the force, the curving and the bending of the history make only the first kind.     python3 who_turns_it.py"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sm_thoughts_2026-12-24"))
import one_alone as O
s, lev = np.array(O.s2) / 2, O.lev; I2, I3 = np.eye(2), np.eye(3); one = -1j * lev; kr = lambda a, b, c: np.kron(np.kron(a, b), c); S, own, dirn = ([kr(x, I2, I3) for x in s], [kr(I2, x, I3) for x in s], [kr(I2, I2, y) for y in one]); J = [a + b for a, b in zip(own, dirn)]; E = np.eye(12)
w, v = np.linalg.eigh(sum(x @ x for x in J)); P = [(lambda u: u @ u.conj().T)(v[:, abs(w - j * (j + 1)) < 1e-9]) for j in (.5, 1.5)]
def vectors(gens):
    rows = [np.kron(I3, np.kron(g, E) - np.kron(E, g.T)) + np.kron(one[a], np.eye(144)) for a, g in enumerate(gens)]; e, u = np.linalg.eigh(sum(r.conj().T @ r for r in rows)); return u[:, e < 1e-9].T.reshape(-1, 3, 12, 12)
V = vectors([a + b for a, b in zip(S, J)]); rank = lambda M: int((np.linalg.svd(M.reshape(len(M), -1), compute_uv=False) > 1e-9).sum()); part = lambda a, b: rank(np.array([[P[a] @ q @ P[b] for q in t] for t in V]))
print("terms that may be there: %d; within 1/2: %d, within 3/2: %d, from one to the other: %d and %d" % (len(V), part(0, 0), part(1, 1), part(0, 1), part(1, 0)))
# all that a loop of the force or of a bending history can make of matter: built from turns of space S and turns of own spin and direction together, J
dot = sum(a @ b for a, b in zip(S, J)); cross = lambda A, B: [sum(lev[k, i, j] * A[i] @ B[j] for i in range(3) for j in range(3)) for k in range(3)]; made = []; base = [S, J, cross(S, J), [dot @ q for q in S], [dot @ q for q in J], [q @ dot for q in S], [q @ dot for q in J], [dot @ q @ dot for q in S], [dot @ q @ dot for q in J]]
for q in base:
    for p in (P[0], P[1]): made.append([p @ x for x in q])
made = np.array(made); print("made of turns of space and of turns of the label as a whole: %d of them, and what turns 1/2 into 3/2 in them: %.0e" % (rank(made), max(np.linalg.norm(P[0] @ q @ P[1]) for t in made for q in t)))
two = np.array([own, cross(S, own), [sum(a @ b for a, b in zip(S, own)) @ q for q in S]]); print("made with the own spin alone (as only the law for the masses hears it): %.2f of it turns 1/2 into 3/2" % (max(np.linalg.norm([P[0] @ q @ P[1] for q in t]) / np.linalg.norm(t) for t in two)))
# a bending: spin 2 at the place. What of it comes to the label 1/2, by which way
T2 = sum((a + b) @ (a + b) for a, b in zip(S, J)); e, u = np.linalg.eigh(T2); two_ = u[:, abs(e - 6) < 1e-9]; M = np.array([[P[0] @ q @ two_ for q in t] for t in V]); print("ways in which a bending's value and one difference make something in the label 1/2: %d" % rank(M))
