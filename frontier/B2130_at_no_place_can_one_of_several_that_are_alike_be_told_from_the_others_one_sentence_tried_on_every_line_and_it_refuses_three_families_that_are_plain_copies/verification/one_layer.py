"""The author's question of 2026-12-29: is there one layer beneath 'which history' and 'why does the force part so'?  Three things looked at by main before anything is said.  Exact but for ranks.   python3 one_layer.py"""
import itertools, collections
import numpy as np
def spinor(n): return list(itertools.product((1, -1), repeat=n))            # weights (+-1/2)^n, doubled
if __name__ == "__main__":
    # 1. the letters and the directions of the history's motions side by side: one spinor of all
    c = collections.Counter()
    for w in spinor(7):
        hand = 1 if w.count(-1) % 2 == 0 else -1
        if hand == 1: c[("left" if w[0] * w[1] == 1 else "right", "even" if w[2:].count(-1) % 2 == 0 else "odd")] += 1
    print("1. five pairs of letters beside the two pairs of the history's motions, one spinor of one hand of all fourteen:", dict(c), "= own spin of two values beside the sixteen even products, and the opposite beside the odd")
    # 2. five letters as a direction and a spin of the history: which force is left if they are carried as such?
    rng = np.random.default_rng(5)
    def su2():
        a = rng.normal(size=4); a /= np.linalg.norm(a); return np.array([[a[0] + 1j * a[1], a[2] + 1j * a[3]], [-a[2] + 1j * a[3], a[0] - 1j * a[1]]])
    P = [np.array(m) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
    def vec(u): return np.array([[(P[i] @ u @ P[j] @ u.conj().T).trace().real / 2 for j in range(3)] for i in range(3)])
    def free(gs): n = len(gs[0]); M = np.vstack([np.kron(g, np.eye(n)) - np.kron(np.eye(n), g.T) for g in gs]); return n * n - np.linalg.matrix_rank(M, tol=1e-9)
    five = lambda u: np.block([[vec(u), np.zeros((3, 2))], [np.zeros((2, 3)), u]])
    full = np.diag([1, 1, 1, -1, -1]); q = [1j * p for p in P]
    print("2. a full turn on a direction and a spin: %s, a minus on just two of five" % np.diag(five(-np.eye(2)).real).astype(int).tolist())
    print("   force left (with the common phase) if only that minus is heard: %d = 9 + 4; if the five are carried by a curved space: %d; on flat three ticks: %d" % (free([full.astype(complex)]), free([five(su2()), five(su2())]), free([five(x) for x in q])))
