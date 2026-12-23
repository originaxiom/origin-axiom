"""Note 3's one algebraic step, in explicit matrices: the reflection symmetry of the massless seven-dimensional Dirac operator acts on the four-dimensional side as gamma5.
  python3 -B relays/sm_notes_2026-12-23/gamma5_check.py     (numpy; instant; no input, no data)"""
import sys
import numpy as np
s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]; I2, I4, eta = np.eye(2), np.eye(4), np.diag([1, -1, -1, -1]); g = [np.kron(s[0], I2)]+[np.kron(1j*s[1], x) for x in s]; g5 = 1j*g[0]@g[1]@g[2]@g[3]; ok = []
D = lambda p, k: sum(eta[m, m]*p[m]*np.kron(g[m], I2) for m in range(4))+1j*np.kron(g5, sum(k[j]*s[j] for j in range(3)))   # momentum p on spacetime, k inside
rng = np.random.default_rng(0); worst = bare = 0
for _ in range(200):
    p, k, n = rng.normal(size=4), rng.normal(size=3), rng.normal(size=3); n /= np.linalg.norm(n); sn = sum(n[j]*s[j] for j in range(3)); rk = k-2*(k@n)*n; P, Q = np.kron(g5, sn), np.kron(I4, sn)
    worst = max(worst, abs(P@D(p, k)+D(p, rk)@P).max()); bare = min(abs(Q@D(p, k)-t*D(p, rk)@Q).max() for t in (1, -1)); ok.append(bare > 1e-3)
B = np.kron(g[0], I2); ok += [worst < 1e-12, np.allclose(g5@g5, I4), np.allclose(P.conj().T@B@D(p, rk)@P, B@D(p, k)), np.allclose(P.conj().T@B@P, -B)]
print("(gamma5 x sigma_n) D(p, k) = - D(p, k reflected in n) (gamma5 x sigma_n): worst entry over 200 random cases %.0e" % worst); print("the same without gamma5, with either sign: fails in every case:", all(ok[:200])); print("the action is kept:", ok[-2], "| a seven-dimensional mass term changes sign:", ok[-1]); print("all as the note says:", all(ok)); sys.exit(0 if all(ok) else 1)
