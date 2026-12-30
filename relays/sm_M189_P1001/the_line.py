"""WHAT_I_HEAR_IN_THE_SIX.md, section 3, point 3: in a closed room of an odd run, is the line of the remainder a b A B folded, with the two special points for its ends?
Three closed runs, each shape solved anew from its traces. Says yes or no, and gives no size.   python3 the_line.py      --control: another way, a b, is asked instead, and the turn does not take it back"""
import sys
import numpy as np
from scipy.optimize import least_squares
BAD = "--control" in sys.argv; ETA = np.diag([1., -1, -1, -1]); CONJ = np.diag([1., 1, -1, 1]); I = np.eye(2)
PAULI = [np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex), np.array([[1, 0], [0, -1]], complex)]
lorentz = lambda g: np.array([[np.trace(PAULI[i] @ g @ PAULI[j] @ g.conj().T).real / 2 for j in range(4)] for i in range(4)]); inv = lambda M: ETA @ M.T @ ETA
# L = add, F = add then exchange; the traces of a, b, a b where the search begins, and the two signs with which the turn gives them back
RUNS = {"LLFLLFLLF": ([1.334469+0.413113j, -1.334469+0.413113j, -0.975736+2.44029j], (1, 1)), "LFLFLF": ([0.978318+0.676097j, -0.978318+0.676097j, -0.707107+1.870829j], (-1, -1)),
        "LLFLLFLF": ([-1.363682-0.314543j, 0.979282-1.104393j, -0.775791+2.863305j], (1, 1))}
def turn(run, X, sg):
    x, y, z = X; u = (z + np.sqrt(z * z - 4 + 0j)) / 2; A = np.array([[x, -1], [1, 0]], complex); B = np.array([[0, u], [-1 / u, y]], complex); a, b = A, B
    for m in run: a, b = (a, b @ a) if m == "L" else (b @ a, a)
    M = np.vstack([np.kron(a, I) - sg[0] * np.kron(I, A.conj().T), np.kron(b, I) - sg[1] * np.kron(I, B.conj().T)]); G = np.linalg.svd(M)[2][-1].conj().reshape(2, 2); return G / np.sqrt(np.linalg.det(G) + 0j), A, B, a, b
def off(v, run, sg):
    Y = v[:3] + 1j * v[3:]; G, A, B, a, b = turn(run, Y, sg); S = G @ G.conj()
    r = np.concatenate([[np.trace(a) - sg[0] * Y[0].conj(), np.trace(b) - sg[1] * Y[1].conj(), np.trace(a @ b) - sg[0] * sg[1] * Y[2].conj()], (S - np.sign(np.trace(S).real) * I).ravel()]); return np.concatenate([r.real, r.imag])
good = True
for run, (X, sg) in RUNS.items():
    s = least_squares(off, np.concatenate([np.real(X), np.imag(X)]), args=(run, sg), method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15); G, A, B, _, _ = turn(run, s.x[:3] + 1j * s.x[3:], sg)
    T = lorentz(G) @ CONJ; a, b = lorentz(A), lorentz(B); c = a @ b if BAD else a @ b @ inv(a) @ inv(b); size = np.abs(c).max()
    w, v = np.linalg.eig(T); i = [k for k in range(4) if abs(w[k] - 1) < 1e-6 and (v[:, k].conj() @ ETA @ v[:, k]).real > 1e-9][0]; p = v[:, i].real; p /= np.sqrt(p @ ETA @ p) * np.sign(p[0])
    half = p + c @ p; half /= np.sqrt(half @ ETA @ half); way = lambda x, y: np.arccosh(max(1., x @ ETA @ y))
    e = [np.abs(s.fun).max(), np.abs(T @ T - np.eye(4)).max() / np.abs(T).max() ** 2, np.abs(T @ c @ T - inv(c)).max() / size, np.abs(c @ T @ half - half).max() / np.abs(half).max(), abs(way(p, c @ c @ p) / way(p, c @ p) - 2)]
    yes = max(e) < 1e-6 and way(p, c @ p) > 1e-3; good &= yes
    print("%-10s closed to %.0e; done twice nothing to %.0e | the turn takes the %s back to %.0e | the half-way point is the turn's second, to %.0e | both on one line, to %.0e | %s" % (run, e[0], e[1], "way a b" if BAD else "remainder", e[2], e[3], e[4], "yes" if yes else "NO"))
print("so the remainder's line is folded at the two special points:", "yes, on all three" if good else "no")
sys.exit(0 if good else 1)
