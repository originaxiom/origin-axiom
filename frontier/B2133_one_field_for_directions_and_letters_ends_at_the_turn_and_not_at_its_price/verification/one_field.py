"""P-989, made by main: one field for the history's directions and the letters.  Exact small matrices; no data.
1. A single five-form (the letters' own volume) takes away all 40 mixed pieces AND leaves su(5) without the count: 91 -> 6 + 24.  (agy-exp, M163, has that no single generator and no single turning does; that is right, and a form is neither.)
2. The turn turns three of the four motions over, and what keeps the known forces has determinant 1 on the ten: so it takes one hand of fourteen into the other (the SM seat).
3. What a direction with a letter beside costs where the field is the way directions are carried: quadratic form of the force, D a = 0 (the SM seat has - 1, from the field equation; here from the bracket alone)."""
import itertools, numpy as np
def basis(sig):
    n, eta, out, tag = len(sig), np.diag(sig), [], []
    for i, j in itertools.combinations(range(n), 2):
        M = np.zeros((n, n)); M[i, j] = sig[j]; M[j, i] = -sig[i]; assert abs(M.T @ eta + eta @ M).max() == 0; out.append(M); tag.append((i < 4) + (j < 4))
    return out, np.array(tag)
def volume(part):
    """Re or Im of dz1..dz5 on the last ten directions, as a dict of sorted index sets."""
    f = {}
    for pick in itertools.product((0, 1), repeat=5):
        w = 1j ** sum(pick); w = w.real if part == "re" else w.imag
        if w: f[tuple(4 + 2 * k + pick[k] for k in range(5))] = w
    return f
def act(M, f):
    """The change of the form under a motion M, as a dict."""
    out = {}
    for idx, w in f.items():
        for s, i in enumerate(idx):
            for k in np.nonzero(M[i])[0]:
                new = list(idx); new[s] = k
                if len(set(new)) < 5: continue
                o = np.argsort(new); sg = round(np.linalg.det(np.eye(5)[o])); key = tuple(sorted(int(x) for x in new)); out[key] = out.get(key, 0) + w * M[i, k] * sg
    return out
def left(sig, forms):
    B, tag = basis(sig); keys = {}; cols = []
    for M in B:
        c = {}
        for n, f in enumerate(forms):
            for k, v in act(M, f).items(): c[(n,) + k] = v
        cols.append(c)
        for k in c: keys.setdefault(k, len(keys))
    A = np.zeros((len(keys), len(B)))
    for j, c in enumerate(cols):
        for k, v in c.items(): A[keys[k], j] = v
    _, s, vh = np.linalg.svd(A); N = vh[int(np.sum(s > 1e-9)):]; r = lambda t: int(np.linalg.matrix_rank(N[:, tag == t], tol=1e-9))
    J = np.zeros((14, 14))
    for k in range(5): J[4 + 2 * k, 5 + 2 * k] = 1; J[5 + 2 * k, 4 + 2 * k] = -1
    cJ = np.array([np.sum(J * M) / np.sum(M * M) for M in B]); inside = np.linalg.norm(N @ cJ) / np.linalg.norm(cJ)
    return len(N), r(2), r(0), r(1), inside
def gammas(n):
    s1, s2, s3 = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1]); g = []
    for k in range(n // 2):
        for s in (s1, s2):
            M = np.eye(1)
            for m in range(n // 2): M = np.kron(M, s3 if m < k else s if m == k else np.eye(2))
            g.append(M)
    return g
def turn_on_hands(letters):
    """The turn as a product of the gammas of the directions it turns over (three motions, and the letters of sign -1, two real directions each): does it keep or exchange the hand?"""
    g = gammas(14); hand = np.eye(128)
    for x in g: hand = hand @ x
    hand = hand / np.sqrt((hand @ hand)[0, 0] + 0j); T = np.eye(128)
    for i in [1, 2, 3] + [4 + 2 * k + e for k, s in enumerate(letters) if s < 0 for e in (0, 1)]: T = T @ g[i]
    same, other = abs(T @ hand - hand @ T).max(), abs(T @ hand + hand @ T).max(); return "keeps the hand" if same < 1e-12 else "one hand into the other" if other < 1e-12 else "mixed"
def cost(a, K):
    """a[i, b]: way i, direction b, one letter beside.  Curvature F_ij = K (e_i e_j) in the so(3) of directions, all in so(4); 2 <F, a a> over |a|^2."""
    E = lambda b, c: (lambda M: (M.__setitem__((b, c), 1.), M.__setitem__((c, b), -1.), M)[2])(np.zeros((4, 4))); mix = [sum(a[i, b] * E(b, 3) for b in range(3)) for i in range(3)]; q = 0.
    for i, j in itertools.product(range(3), repeat=2):
        if i != j: q += np.sum(K * E(i, j) * (mix[i] @ mix[j] - mix[j] @ mix[i])) / 2
    return q / np.sum(a * a)
if __name__ == "__main__":
    for name, sig in (("fourteen alike", [1.] * 14), ("the history's four as they are, 3 and 11", [1., 1., 1., -1.] + [-1.] * 10)):
        n, m, l, x, c = left(sig, [volume("re")]); print("%-42s one real five-form: left %d = motions %d + letters %d + mixed %d; the count of the letters is %s" % (name, n, m, l, x, "gone" if c < 1e-9 else "still there"))
    for L in ((1, 1, 1, 1, 1), (-1, -1, -1, 1, 1), (1, 1, 1, -1, -1), (-1,) * 5): print("the turn with signs", L, "on the letters:", turn_on_hands(L))
    t = np.random.default_rng(3).normal(size=(3, 3)); t = t + t.T; t -= np.trace(t) / 3 * np.eye(3)
    print("cost, by the bracket: a bending %.3f, the size %.3f (curving - 1); the size on the round space %.3f" % (cost(t, -1), cost(np.eye(3), -1), cost(np.eye(3), 1)))
