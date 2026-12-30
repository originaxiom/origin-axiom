"""P-992: is it enough that a term at a point be blind to the three half-turns?  All of matter there: spin x own spin x direction (12).
Light waves: u's are s_j x e_j, Q's are s_i s_A x e_i.  Exact small matrices.   python3 blind_to_half_turns.py"""
import itertools
import numpy as np
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; one = np.eye(2); e = np.eye(3)
u = [np.kron(s[j].reshape(-1), e[j]) for j in range(3)]; Q = lambda A: [np.kron((s[i] @ s[A]).reshape(-1), e[i]) for i in range(3)]
turn = [np.kron(np.kron(s[a], s[a].T), np.diag([1 if k == a else -1 for k in range(3)])) for a in range(3)]                     # half-turn about step a, on the three together
rng = np.random.default_rng(7); K = rng.normal(size=(12, 12)) + 1j * rng.normal(size=(12, 12))
def blind(M):
    for g in turn: M = (M + g @ M @ g.conj().T) / 2
    return M
fall = lambda M: max(abs(np.vdot(q, M @ v)) for A in range(3) for q in Q(A) for v in u)
print("any term at all: %.2f" % fall(K)); B = blind(K); print("the same made blind to the three half-turns: %.0e; it still has %d free numbers" % (fall(B), np.linalg.matrix_rank(np.array([blind(np.eye(144)[k].reshape(12, 12).astype(complex)).reshape(-1) for k in range(144)]))))
w = np.kron(np.eye(4), np.diag([1., 2., 5.])); print("the three steps weighed 1, 2, 5: blind to the half-turns %s; %.0e" % (all(np.allclose(g @ w @ g.conj().T, w) for g in turn), fall(w)))
m = np.kron(np.eye(4), np.outer(e[0], e[1])); print("one step taken into another: blind %s; %.2f" % (all(np.allclose(g @ m @ g.conj().T, m) for g in turn), fall(m)))
