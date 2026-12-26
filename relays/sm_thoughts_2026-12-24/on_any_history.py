"""IN_EQUAL_PAIRS.md, section 3: the same on a curved history, where the waves are not known. What is used of them is only this: the history's spin has a turning-over J that commutes with the motion, J J = -1, and with it the waves W0 (letters without the sign) and Wx (with it) go into themselves. Everything else is drawn at random. No data. python3 on_any_history.py"""
import numpy as np
rng = np.random.default_rng(131); sv = lambda M: np.sort(np.linalg.svd(M, compute_uv=False))[::-1]
draw = lambda a, b: rng.normal(size=(a, b)) + 1j * rng.normal(size=(a, b)); S = lambda n: np.kron(np.eye(n), np.array([[0, 1], [-1, 0]]))
def off(d): d = np.sort(d)[::-1]; return max([abs(d[i] - d[i + 1]) for i in range(0, len(d) - 1, 2)] + ([d[-1]] if len(d) % 2 else [])) / d[0]
def show(name, tables): print("  %-86s" % name + "off from equal pairs by at most %.0e" % max(off(sv(T)) for T in tables))
print("the force along the history, one doublet; N waves for each label and t tens in the letters")
def whole(N, t):                                  # a field that is not its own opposite: tens that stay as they are, and tens that were ten-bars; the force is its own adjoint
    O = draw(N, N); tau = draw(t, t); Z = np.zeros((N * t, N * t)); return np.block([[Z, np.kron(O, tau)], [np.kron(O.conj().T, tau.T), Z]])
show("a field that is not its own opposite", [whole(N, t) for N in (1, 2, 3) for t in (1, 2, 3)])
def real(N, t): b = draw(t, t); return np.kron(draw(N, N), b - b.T)         # its own opposite, the letters real (E6, E7, E8): two tens and a five, out of a bracket
show("its own opposite, letters real, as the partner of the force", [real(N, t) for N in (1, 2, 3) for t in (2, 3, 4, 5)])
def quat(m, t):                                   # its own opposite, the letters not real (the 20 of six letters), the label real: then J J = -1 on the waves, and what joins them commutes with J
    q = draw(2 * m, 2 * m); q = (q + S(m) @ q.conj() @ S(m).T) / 2; b = draw(t, t); return np.kron(q, b + b.T)
show("its own opposite, letters of the other sort, as the 20 of six letters", [quat(m, t) for m in (1, 2) for t in (1, 2, 3)])
print("a field of its own that stands still, with a sign of its own; tens with label l and sign s, n of them, N waves each")
def still(N, n1, n2): k = draw(n1, n2); U = lambda: np.linalg.qr(draw(N, N))[0]; a, b = N * n1, N * n2; return np.block([[np.zeros((a, a)), np.kron(U(), k)], [np.kron(U(), -k.T), np.zeros((b, b))]])
show("any numbers of tens of the two signs", [still(N, a, b) for N in (1, 2, 3) for a in (1, 2, 3) for b in (1, 2, 3) if a + b])
T = still(1, 1, 2); print("  the three masses for one ten without the sign and two with it, one wave each:", np.round(sv(T) / sv(T)[0], 3) + 0.)
def points(N): k = draw(1, 1); a, b = draw(N, N), draw(N, N); return np.block([[np.zeros((N, N)), k[0, 0] * a], [-k[0, 0] * b, np.zeros((N, N))]])
print("cross-check, with terms of the law at the two points of a curved history, where the waves with and without the sign differ: off by up to %.1f" % max(off(sv(points(3))) for _ in range(9)))
