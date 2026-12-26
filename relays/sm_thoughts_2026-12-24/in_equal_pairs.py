"""IN_EQUAL_PAIRS.md: three ticks, the sign that two letters carry, matter with any label, and any law that hears no turn of space and none of the label. Which tables of masses can a light doublet give? From the seven-dimensional matrices up; that matter anticommutes is put in by antisymmetrising the whole law, and nowhere else. No data. python3 in_equal_pairs.py"""
import itertools
import numpy as np
rng = np.random.default_rng(130); kr = lambda *m: __import__("functools").reduce(np.kron, m)
s0 = np.eye(2, dtype=complex); s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
g4 = [kr(s[0], s0), kr(s[1], s[0]), kr(s[1], s[1]), kr(s[1], s[2])]; g5 = g4[0] @ g4[1] @ g4[2] @ g4[3]                      # four wide directions, all with square 1
G = [kr(g, s0) for g in g4] + [kr(g5, x) for x in s]                                                                      # and the three of the history
assert all(np.allclose(G[i] @ G[j] + G[j] @ G[i], 2 * (i == j) * np.eye(8)) for i in range(7) for j in range(7))
def null(M, tol=1e-9): u, d, v = np.linalg.svd(M); return v[np.sum(d > tol):].conj().T
C = null(np.vstack([np.kron(np.eye(8), g.T) + np.kron(g.T, np.eye(8)) for g in G])); assert C.shape[1] == 1; C = C[:, 0].reshape(8, 8); C /= np.abs(C).max()      # C g = - g^T C: the one form that no turn of the seven directions changes
half = [G[4 + (m + 1) % 3] @ G[4 + (m + 2) % 3] for m in range(3)]                                                        # the half-turns of the history on spinors: square -1
hand = 1j * G[4] @ G[5] @ G[6]; hand = hand if np.allclose(hand, hand.conj().T) else 1j * hand                            # the turn T on spinors is the hand
def spin(j):
    m = np.arange(j, -j - 1, -1); p = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1).astype(complex); return [(p + p.conj().T) / 2, (p - p.conj().T) / 2j, np.diag(m).astype(complex)]
def turns(js):
    out = []
    for m in range(3):
        B = []
        for j in js: J = spin(j)[m]; w, v = np.linalg.eigh(J); B.append(v @ np.diag(np.exp(1j * np.pi * w)) @ v.conj().T)
        n = sum(len(b) for b in B); R = np.zeros((n, n), complex); k = 0
        for b in B: R[k:k + len(b), k:k + len(b)] = b; k += len(b)
        out.append(R)
    return out
assert np.allclose(half[0] @ half[1] @ half[2], np.eye(8)) and np.allclose(turns([.5, 1.5])[0] @ turns([.5, 1.5])[1] @ turns([.5, 1.5])[2], np.eye(6))      # the three half-turns in a row are nothing, for the history's spin and for the label: else no wave is light
A, B, D = 0, 1, 2; chi = lambda a: [1 if m == a else -1 for m in range(3)]; triv = [1, 1, 1]                                # the sign on the records is that of the first direction
tens = list(itertools.combinations(range(5), 2)); weak = lambda P: sum(x > 2 for x in P)
def perm(p): return 0 if len(set(p)) < len(p) else (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i + 1, len(p)))
five = np.array([[perm(P + Q + (3,)) for Q in tens] for P in tens], float)                                                # two tens and a five whose value is in letter 4
fortyfive = np.array([[perm(P + Q + (3,)) * (weak(P) - weak(Q)) for Q in tens] for P in tens], float)                     # the same light doublet, out of the 45: two tens read the other way round change the sign
assert np.allclose(five, five.T) and np.allclose(fortyfive, -fortyfive.T)
iQ, iu = tens.index((0, 4)), tens.index((1, 2)); id_, iL = 0, 4; ie = tens.index((3, 4))
def light(R, sign):
    """light waves of the one hand whose letters have this sign under the half-turns: 8 x label, one of the two spins of the wide directions"""
    n = len(R[0]); I = np.eye(n); P = kr((np.eye(8) + hand) / 2, I); up = kr(s[2], s0, s0) @ np.eye(8)
    J = kr(-1j * G[1] @ G[2], I)
    for m in range(3): U = kr(half[m], R[m]) * sign[m]; P = P @ (np.eye(8 * n) + U) / 2
    assert np.allclose(P @ P, P); out = []
    for z in (1, -1): w = null(np.eye(8 * n) - P @ (np.eye(8 * n) + z * J) / 2); out.append(w)
    return out
def project(K, R, c): return (K + sum(c[m] * R[m].T @ K @ R[m] for m in range(3))) / 4                                    # what of a form on the label goes with the sign c under the label's half-turns
def draw(n): return rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
def u_table(R, letters, terms):
    """the table of the u-kinds from a law: a sum of (step matrix, sign of the label form); the whole form is antisymmetrised, since matter anticommutes"""
    n = len(R[0]); M = 0; Q, U = light(R, chi(A)), light(R, triv)
    for g, c in terms:
        F = C @ g; K = project(draw(n), R, c); a = letters[iQ, iu]; b = letters[iu, iQ]                                    # entry (Q, u) of X - X^T for X = F x letters x K
        M = M + Q[0].T @ (kr(F, K) * a - kr(F, K).T * b) @ U[1]
    return M
sv = lambda M: np.sort(np.linalg.svd(M, compute_uv=False))[::-1]
def pairs(d): return max([abs(d[i] - d[i + 1]) for i in range(0, len(d) - 1, 2)] + ([d[-1]] if len(d) % 2 else [])) / max(d[0], 1e-300) if d[0] > 1e-9 else 0.
def free(f, k): T = np.array([f().ravel() for _ in range(k)]); return np.linalg.matrix_rank(T, tol=1e-8)
one = np.eye(8)
SORTS = (("a field of its own, with any label, five", five, [(one, chi(A))]), ("the force along the history, five", five, [(G[4 + A], triv)]), ("both at once, five", five, [(one, chi(A)), (G[4 + A], triv)]),
         ("a field of its own, 45 (light coloured ones beside it)", fortyfive, [(one, chi(A))]), ("a step and a direction at once, five", five, [(G[4 + D], chi(B)), (G[4 + B], chi(D))]))
LABELS = (("own spin 1/2", [.5]), ("own spin 3/2", [1.5]), ("own spin 5/2", [2.5]), ("own spin 1/2 with a direction", [.5, 1.5]), ("three times own spin 1/2", [.5] * 3), ("own spin 7/2", [3.5]), ("own spins 5/2 and 3/2", [2.5, 1.5]))
print("families, by the label, without and with the sign:", ", ".join("%s: %d, %d" % (w, light(turns(js), triv)[0].shape[1], light(turns(js), chi(A))[0].shape[1]) for w, js in LABELS))
for name, letters, terms in SORTS:
    print(name)
    for w, js in LABELS:
        R = turns(js); N = light(R, triv)[0].shape[1]; worst = max(pairs(sv(u_table(R, letters, terms))) for _ in range(12)); ex = sv(u_table(R, letters, terms)); fr = free(lambda: u_table(R, letters, terms), N * N + 3)
        print("  %-30s families %d | free numbers %2d of %2d | off from equal pairs by at most %.0e | one law: %s" % (w, N, fr, N * N, worst, " ".join("%.3f" % x for x in (ex / ex[0] if ex[0] > 1e-9 else 0 * ex))))
print("the d- and the e-kinds, a field of its own, five, own spin 1/2 with a direction:")
R = turns([.5, 1.5]); n = len(R[0]); K = project(draw(n), R, chi(A)); Q, Z = light(R, chi(A)), light(R, triv); X = kr(C, K); Md = Q[0].T @ X @ Z[1]; Me = Z[0].T @ X @ Q[1]
print("  d", np.round(sv(Md) / sv(Md)[0], 4), " e", np.round(sv(Me) / sv(Me)[0], 4), " free numbers", free(lambda: Q[0].T @ kr(C, project(draw(n), R, chi(A))) @ Z[1], 12), "of 9")
print("which fields, by the turning of the history (t) and of the label (l), leave one doublet and no coloured partner, up to spin 4 each:")
def signs(sp): J = turns([sp]); P = [np.trace((np.eye(len(J[0])) + sum(c[m] * J[m] for m in range(3))) / 4).real for c in (triv, chi(0), chi(1), chi(2))]; return [int(round(x)) for x in P]
def times(x, y): return [sum(x[i] * y[j] for i in range(4) for j in range(4) if i ^ j == k) for k in range(4)]
print("  (t, l) =", [(t, l) for t in range(5) for l in range(5) if times(signs(t), signs(l))[0] == 0 and times(signs(t), signs(l))[1] == 1])
print("a five with a sign of its own and no direction, the law hearing none of the label's turns, in the history and at a special point:")
def unheard(js):
    n = sum(int(2 * j + 1) for j in js); gen = []
    for m in range(3):
        M = np.zeros((n, n), complex); k = 0
        for j in js: x = spin(j)[m]; M[k:k + len(x), k:k + len(x)] = x; k += len(x)
        gen.append(M)
    return null(np.vstack([np.kron(np.eye(n), g.T) + np.kron(g.T, np.eye(n)) for g in gen])), n
for w, js in LABELS[:6]:
    R = turns(js); B0, n = unheard(js); Q, U = light(R, chi(A)), light(R, triv); big = 0
    for _ in range(20):
        K = (B0 @ (rng.normal(size=B0.shape[1]) + 1j * rng.normal(size=B0.shape[1]))).reshape(n, n); big = max([big] + [np.abs(Q[0].T @ kr(C @ g, K) @ U[1]).max() for g in (one, hand)])
    print("  %-30s its largest mass for a u-kind: %s" % (w, "none" if big < 1e-12 else "%.2f" % big))
print("the direction no more than three values with the three signs, and a five with the first of them (own spin 1/2 three times):")
R = [np.kron(turns([.5])[m], np.diag([chi(a)[m] for a in range(3)])) for m in range(3)]; Q, U = light(R, chi(A)), light(R, triv); k = np.zeros((3, 3)); k[1, 2] = k[2, 1] = 1
for name, K in (("joining the second to the third", np.kron(np.array([[0, 1], [-1, 0]]), k)),): X = kr(C, K); print("  %s: does it stand: %s, u-kinds %s" % (name, all(np.allclose(R[m].T @ K @ R[m], chi(A)[m] * K) for m in range(3)), np.round(sv(Q[0].T @ X @ U[1]) / sv(Q[0].T @ X @ U[1])[0], 3) + 0.))
def left_over(N):
    """real numbers in the two tables that no choice of names for the tens and the five-bars takes away"""
    k = draw(N); k = k - k.T; D0 = draw(N); rows = []; flat = lambda *x: np.concatenate([np.concatenate([y.real.ravel(), y.imag.ravel()]) for y in x])
    for a in range(N):
        for b in range(N):
            for z in (1, 1j):
                t = np.zeros((N, N), complex); t[a, b] += z; t[b, a] -= np.conj(z); O = np.zeros((N, N)); rows += [flat(t.T @ k + k @ t, t.T @ D0), flat(O * k, D0 @ t)]
    return N * (N - 1) + 2 * N * N - np.linalg.matrix_rank(np.array(rows), tol=1e-9)
print("numbers left in the u-table and the d-table together, for three families:", left_over(3), "(one mass for the u-kinds, three for the d- and e-kinds, two of mixing)")
