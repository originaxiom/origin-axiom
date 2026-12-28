"""M151: matter is one field that holds the products of an even number of five letters.  What gives mass is a letter: it is added to such a product or taken away.  What does matter's anticommuting leave of a term with matter twice and the letter once, if it does not count the letters, and if it does?   Letters written out; no history, no measured number.     python3 one_field.py"""
import itertools, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sm_thoughts_2026-12-24"))
import one_alone as O
n = 5; Z, I, lo = np.diag([1., -1.]), np.eye(2), np.array([[0., 1.], [0., 0.]])
def chain(k): M = np.array([[1.]]); [M := np.kron(M, Z if j < k else lo if j == k else I) for j in range(n)]; return M
a = [chain(k) for k in range(n)]; ad = [x.T for x in a]; N = sum(p @ q for p, q in zip(ad, a)); cnt = np.diag(N).round().astype(int); even = np.flatnonzero(cnt % 2 == 0); E = np.eye(32)
# the pairing of the field with itself: a matrix B with B a = s a^T B for all letters, that is, a letter taken away on the one side is a letter taken away on the other
def pairing(s):
    rows = []
    for m in a + ad: rows.append(np.kron(E, m.T) - s * np.kron(m.T, E))                                          # B m - s m^T B = 0, B written out by rows
    M = sum(r.T @ r for r in rows); w, v = np.linalg.eigh(M); assert w[0] < 1e-9 < w[1]; B = v[:, 0].reshape(32, 32); return B / np.abs(B).max()
ev = lambda M: M[np.ix_(even, even)]; T = lambda M: np.linalg.norm(M); part = lambda M: (T(M + M.T) / 2, T(M - M.T) / 2); num = cnt[even]
print("1. a letter added, or taken away, between two copies of the field (products of an even number):")
for s in (1, -1):
    B = pairing(s); f = np.diag((N.diagonal() - 2.5))                                                            # f counts the letters
    for name, ops in (("added", ad), ("taken away", a)):
        q = np.array([part(ev(B @ m)) for m in ops]).max(0); c = np.array([part(ev(B @ (m @ f + f @ m) / 1.)) for m in ops]).max(0); print("   %-10s, not counting: what stays as it is %.2f, what changes its sign %.0e | with a count: %.2f and %.2f" % (name, *q, *c)); 
        same = lambda M, i, j: M * np.outer(num == i, num == j); blocks = {}
        for m in ops:
            for i, j in itertools.combinations_with_replacement((0, 2, 4), 2):
                if T(same(ev(B @ m), i, j)) > 1e-9: blocks[i, j] = max(blocks.get((i, j), 0), np.abs(same(ev(B @ m), i, j)).max())
        print("        joins (numbers of letters): %s" % ", ".join("%d with %d, strength %.2f" % (*k, v) for k, v in blocks.items()))
    break
# with the label: the whole has to change its sign (matter anticommutes); in time and the three directions the pairing changes it, in space's spin as well
s2, lev, I3 = np.array(O.s2), O.lev, np.eye(3); one = -1j * lev; J = [np.kron(x / 2, I3) + np.kron(np.eye(2), y) for x, y in zip(s2, one)]; w, v = np.linalg.eigh(sum(x @ x for x in J)); P = {j: (lambda u: u @ u.conj().T)(v[:, abs(w - j * (j + 1)) < 1e-9]) for j in (.5, 1.5)}; F = np.array([O.FORMS(e) for e in I3]).reshape(3, 4, 6, 6).transpose(1, 0, 2, 3); L = {.5: "1/2", 1.5: "3/2"}
def left(sign):
    """the law's label terms K with K turned over = sign K; how many, and in which places"""
    S = np.array([(f + sign * f.transpose(0, 2, 1)) / 2 for f in F]).reshape(4, -1); u, d, vt = np.linalg.svd(S, full_matrices=False); K = vt[d > 1e-9].reshape(-1, 3, 6, 6); return K, {(L[p], L[q]): round(max(T([P[p].T @ m @ P[q] for m in k]) for k in K), 2) for p in P for q in P}
print("2. the label: letters part that stays as it is wants a label that changes its sign, and the other way round")
for nm, sg in (("not counting", -1), ("what the count adds", 1)): K, where = left(sg); print("   %-20s %d number(s) of the law; places (first label, second label): %s" % (nm, len(K), where))
K, _ = left(-1); k = K[0]; r = T([P[1.5].T @ m @ P[.5] for m in k] + np.array([P[.5].T @ m @ P[1.5] for m in k]).transpose(0, 2, 1)); print("   and y(3/2,1/2) = - y(1/2,3/2), turned over: off by %.0e" % r)
# 3. charges of the two labels: does the whole keep 1/2 against 3/2?
print("3. the charge + 1 for label 1/2 and - 1 for 3/2, for all matter alike: the term that does not count has %s; the sum with the force, 1/2 one family and 3/2 two: %d" % ("none" if all(T((P[.5] - P[1.5]).T @ m + m @ (P[.5] - P[1.5])) < 1e-9 for m in k) else "SOME", (3 + 1) * (1 - 2)))
