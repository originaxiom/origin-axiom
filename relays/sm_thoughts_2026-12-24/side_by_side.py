"""WHAT_GIVES_MASS_ON_ONE_PAGE.md: the three ways to have three families, side by side, on three ticks and on a curved history, for one letter with a direction and a law that hears no turn of space and none of the label, each by itself; what is open if the two are turned together only; and how many numbers of the law stand against how many things that could be asked. By whole spins and exact ranks. No data. python3 side_by_side.py"""
import itertools
import numpy as np
rng = np.random.default_rng(133); eps = np.array([[0, 1], [-1, 0]], complex); s = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
def spin(j):
    m = np.arange(j, -j - 1, -1); p = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1).astype(complex); return [(p + p.conj().T) / 2, (p - p.conj().T) / 2j, np.diag(m).astype(complex)]
def direct(B):
    n = sum(map(len, B)); M = np.zeros((n, n), complex); k = 0
    for b in B: M[k:k + len(b), k:k + len(b)] = b; k += len(b)
    return M
def null(M, tol=1e-9): u, d, v = np.linalg.svd(M); return v[np.sum(d > tol):].conj().T
def span(P): u, d, v = np.linalg.svd(P); return u[:, :np.sum(d > .5)]
turnby = lambda J, m: (lambda w, v: v @ np.diag(np.exp(1j * np.pi * w)) @ v.conj().T)(*np.linalg.eigh(J[m]))
def forms(groups, d):
    """forms (x, y, v) on spaces that hear no turn of any of the groups; each group is a list of (Jx, Jy, Jv)"""
    rows = [];
    for g in groups:
        for m in range(3): rows.append(sum(np.kron(np.kron(a, b), c) for a, b, c in ((g[0][m].T, np.eye(d[1]), np.eye(d[2])), (np.eye(d[0]), g[1][m].T, np.eye(d[2])), (np.eye(d[0]), np.eye(d[1]), g[2][m].T))))
    N = null(np.vstack(rows)); return [N[:, i].reshape(d) for i in range(N.shape[1])]
S = [x / 2 for x in s]; V = spin(1); Z = lambda n: [np.zeros((n, n), complex)] * 3
LABELS = (("three plain copies", [.5, .5, .5]), ("a direction (1/2 and 3/2)", [.5, 1.5]), ("own spin 5/2", [2.5]))
def law(js, joint):
    """all forms on (history's spin x label)^2 x direction: turned each by itself, or only together; those that a five leaves for two tens (the whole on spin and label is symmetric, for the wide spin changes its sign and matter anticommutes)"""
    J = [direct([spin(j)[m] for j in js]) for m in range(3)]; l = len(J[0]); one = np.eye(l); sp = [np.kron(x, one) for x in S]; la = [np.kron(np.eye(2), x) for x in J]
    if not joint:                                                                         # on the history's spin there is one form that hears no turn; on the label they are found
        K = forms([(J, J, V)], (l, l, 3)); K = [k - k.transpose(1, 0, 2) for k in K]; r = np.array([k.ravel() for k in K]); u, d, v = np.linalg.svd(r, full_matrices=False); K = [v[i].reshape(l, l, 3) for i in range(np.sum(d > 1e-9))] if len(r) else []; return None, [np.einsum("ab,ijk->aibjk", eps, k).reshape(2 * l, 2 * l, 3) for k in K], J, l
    F = forms([([a + b for a, b in zip(sp, la)],) * 2 + (V,)], (2 * l, 2 * l, 3)); T = [f + f.transpose(1, 0, 2) for f in F]; r = np.array([t.ravel() for t in T]); u, d, v = np.linalg.svd(r, full_matrices=False); return F, [v[i].reshape(2 * l, 2 * l, 3) for i in range(np.sum(d > 1e-9))], J, l
def flat(js, sym, J, l):
    """three ticks: waves are the same everywhere; the doublet's direction is the first"""
    H = [np.kron(turnby(S, m), turnby(J, m)) for m in range(3)]; P = lambda c: (np.eye(2 * l) + sum(c[m] * H[m] for m in range(3))) / 4; U, Q = span(P([1, 1, 1])), span(P([1, -1, -1])); return Q.T @ np.einsum("abk,k", sum(rng.normal() * t for t in sym), np.array([1, 0, 0])) @ U if sym else np.zeros((3, 3))
def basis_xyz():
    """the direction as a spin 1: its values along the three axes"""
    return np.array([[-1, 1j, 0], [0, 0, np.sqrt(2)], [1, 1j, 0]]).T.conj() / np.sqrt(2)
def curved(js, sym, l, places=400):
    """a curved history: waves by their whole spin, drawn at random from place to place, but for the size, which is the same everywhere; the doublet's value is a closed step"""
    J = [direct([spin(j)[m] for j in js]) for m in range(3)]; blocks = []; k = 0
    for j in js: blocks.append((j, k, int(2 * j + 1))); k += int(2 * j + 1)
    Tz = [np.kron(x, np.eye(l)) + np.kron(np.eye(2), y) for x, y in zip(S, J)]; C2 = sum(t @ t for t in Tz)
    def values(j, k, d, L):
        E = np.zeros((l, l)); E[k:k + d, k:k + d] = np.eye(d); w, v = np.linalg.eigh(C2); v = v[:, np.abs(w - L * (L + 1)) < 1e-9]; P = v @ v.conj().T @ np.kron(np.eye(2), E); return span(P) if np.linalg.norm(P) > 1e-9 else None
    def values_in(j):
        one = [np.kron(x, np.eye(int(2 * j + 1))) + np.kron(np.eye(2), y) for x, y in zip(S, spin(j))]; w, v = np.linalg.eigh(sum(t @ t for t in one)); return v[:, np.abs(w - (j + .5) * (j + 1.5)) < 1e-9]
    step = rng.normal(size=(places, 3)); own = {}; vec = step @ basis_xyz().conj()                                                       # one closed step, real, in the basis of spin 1
    Q, U = [], []
    CG = {}
    for j, k, d in blocks:
        if j == .5:
            W1 = values(j, k, d, 1); W0 = values(j, k, d, 0); f = forms([(V, [-x.T for x in [W1.conj().T @ t @ W1 for t in Tz]], Z(1))], (3, 3, 1)); m = f[0][:, :, 0]; Q.append(np.einsum("pa,ab,cb->pc", vec, m, W1)); U.append(np.repeat(W0.T, places, 0))
        else:
            W0 = values_in(j); own.setdefault(j, [[rng.normal(size=(places, W0.shape[1])) + 1j * rng.normal(size=(places, W0.shape[1])) for _ in range(int(j + .5))] for _ in range(2)])      # with the sign and without; the same for every copy
            for lst, waves in zip((Q, U), own[j]):
                for w in waves: f = np.zeros((places, 2, l), complex); f[:, :, k:k + d] = (w @ W0.T).reshape(places, 2, d); lst.append(f.reshape(places, 2 * l))
    B = sum(rng.normal() * t for t in sym) if sym else np.zeros((2 * l, 2 * l, 3)); return np.array([[np.einsum("pa,abk,pb,pk->", q, B, u, vec) for u in U] for q in Q]) / places
def rank(M): d = np.linalg.svd(M, compute_uv=False); return int(np.sum(d > 1e-7 * max(1, d[0]))) if d[0] > 1e-9 else 0
print("u-kinds with a mass, of three:                      three ticks   curved")
for w, js in LABELS:
    F, sym, J, l = law(js, False); G, sg, _, _ = law(js, True); print("  %-28s turned each by itself:  %d            %d      turned only together (a direction of space itself): %d            %d" % (w, rank(flat(js, sym, J, l)), rank(curved(js, sym, l)), rank(flat(js, sg, J, l)), rank(curved(js, sg, l))))
def contents(n, least=.5):
    """all matters with n families: own spins j, each with j + 1/2 of them"""
    if n == 0: yield []; return
    j = least
    while j + .5 <= n:
        for rest in contents(n - int(j + .5), j): yield [j] + rest
        j += 1
def kind(d):
    """how many have a mass, and how many of these have one that no other has"""
    d = d / max(d[0], 1e-300) if d[0] > 1e-9 else 0 * d; m = [x for x in d if x > 1e-6]; return len(m), sum(all(abs(x - y) > 1e-5 for k, y in enumerate(m) if k != i) for i, x in enumerate(m))
print("curved, a law without differences, turned each by itself: every matter with an own spin or several, up to five families: u-kinds with a mass, and with one that no other has")
for n in range(1, 6):
    out = []
    for js in contents(n): F, sym, J, l = law(js, False); m, own_ = kind(np.linalg.svd(curved(js, sym, l), compute_uv=False)); out.append("%s: %d, %d" % (" + ".join("%d/2" % (2 * j) for j in js), m, own_))
    print("  %d famil%s:  %s" % (n, "y  " if n == 1 else "ies", "   |   ".join(out)))
def seen(x, p, c): a, b, g, d, a2 = x; D = np.block([[np.array([[a]]), b * p[None]], [np.zeros((2, 1)), d * c]]); E = np.block([[np.array([[a2]]), np.zeros((1, 2))], [g * p[:, None], d * c.T]]); w, v = np.linalg.eigh(D @ D.T); return np.concatenate([w, np.linalg.eigvalsh(E @ E.T), v[0, :2] ** 2])
p, c = rng.normal(size=2), rng.normal(size=(2, 2)); x = np.array([1.1, .7, .9, 1.3, 1.25]); Jac = np.array([(seen(x + h, p, c) - seen(x - h, p, c)) / 2e-5 for h in np.eye(5) * 1e-5]); r5 = np.linalg.matrix_rank(Jac, tol=1e-5); r4 = np.linalg.matrix_rank(np.vstack([Jac[0] + Jac[4], Jac[1:4]]), tol=1e-5)
print("a direction, curved, to first order: the d- and e-tables make eight things (three masses, three masses, two of mixing with the one u-kind) out of %d numbers of the law, however many differences it has: %d relations for each history; without differences out of %d: %d relations" % (r5, 8 - r5, r4, 8 - r4))
