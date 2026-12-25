"""Checks for WHY_THREE_COPIES.md (SM seat, for the author's question on P-904). No value is compared with a measured one. python3 order.py"""
import itertools
import numpy as np
rng = np.random.default_rng(904); inv = np.linalg.inv


def unitary(n): q, r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); return q * (np.diag(r) / np.abs(np.diag(r)))
def tr(word, m):
    x = np.eye(len(m[0]), dtype=complex)
    for g in word: x = x @ m[g]
    return np.trace(x)
def first(n, k, longest):
    """the shortest word in k records (each only done, never undone) whose trace differs from that of the word read backwards, in size n; tried on 3 random states"""
    st = [[unitary(n) for _ in range(k)] for _ in range(3)]
    for ln in range(1, longest + 1):
        for w in itertools.product(range(k), repeat=ln):
            if w == min(w[i:] + w[:i] for i in range(ln)) and all(abs(tr(w, m) - tr(w[::-1], m)) > 1e-6 for m in st): return "".join("abcd"[g] for g in w)
    return None
print("1. the shortest thing done with k records that can be told from the same thing done backwards, by any state of size n (words to length 9, 7 for four records):")
for k in (1, 2, 3, 4): print("   %d record%s:" % (k, "s" if k > 1 else " "), {n: first(n, k, 9 if k < 4 else 7) or "none" for n in (1, 2, 3, 4)}, "| things compared:", k + 1)
# with undoing allowed: words in a, b and their inverses, size two and three, to length 8
def sweep(n, longest):
    a, b = unitary(n), unitary(n); m = [a, b, inv(a), inv(b)]; worst, count = 0, 0
    for ln in range(1, longest + 1):
        for w in itertools.product(range(4), repeat=ln): d = abs(tr(w, m) - tr(w[::-1], m)); worst = max(worst, d); count += d > 1e-9
    return worst, count
print("2. all words in two records and their undoings to length 7: size 2: largest difference %.0e, words that tell: %d; size 3: %.2f, %d" % (sweep(2, 7) + sweep(3, 7)))
# 3. n things in a ring: a = which thing, b = the next thing
for n in range(2, 8):
    z = np.exp(2j * np.pi / n); a, b = np.diag(z ** np.arange(n)), np.roll(np.eye(n), 1, axis=0).astype(complex); l = np.trace(a @ b @ inv(a) @ inv(b)) / n
    def conj_to(p, q):
        """is the pair p taken to the pair q by one change of basis?"""
        I = np.eye(n); M = np.vstack([np.kron(I, x) - np.kron(y.T, I) for y, x in zip(p, q)]); _, s, vh = np.linalg.svd(M); X = vh[-1].conj().reshape(n, n).T; return s[-1] < 1e-9 and np.linalg.cond(X) < 1e6
    t = np.exp(1j * np.pi * (n - 1) / n) if n % 2 == 0 else 1; adds = any(conj_to((a, u * a @ b), (a, b)) for u in (1, t, np.conj(t))) and any(conj_to((u * a @ b, b), (a, b)) for u in (1, t, np.conj(t)))
    print("3. %d things in a ring: once round both records is e(%.4f), the other way round e(%.4f): %s; the adds leave the state as it is: %s; the swap gives %s" % (n, np.angle(l) / 2 / np.pi % 1, -np.angle(l) / 2 / np.pi % 1, "the same" if abs(l - np.conj(l)) < 1e-9 else "DIFFERENT", adds, "the same state" if conj_to((b, a), (a, b)) else "its mirror image" if conj_to((b, a), (a.conj(), b.conj())) else "another"))
print("4. ways to go round n things once, up to where one starts, and how many of them are their own reverse:", {n: (len(c := {min(p[i:] + p[:i] for i in range(n)) for p in itertools.permutations(range(n))}), sum(min(q[i:] + q[:i] for i in range(n)) == p for p in c for q in [p[::-1]])) for n in range(1, 6)})
print("5. phases that no change of basis removes, for n copies and two kinds of mass, (n - 1)(n - 2)/2:", {n: (n - 1) * (n - 2) // 2 for n in range(1, 6)})
# 6. exact: size two by the trace polynomials, size three by whole numbers
import sympy as sp
x, y, z = sp.symbols("x y z")
def poly(w):
    """the trace of a word in a, b of determinant one in size two as a polynomial in tr a, tr b, tr ab: carry a word as p + q a + r b + s ab"""
    a2 = lambda v: (-v[1], v[0] + x * v[1], None, None)
    def right(v, g):
        p, q, r, s = v
        if g == 0:                                                                                              # times a: a a = x a - 1; b a = -ab + x b + y a + (z - x y); ab a = a (b a)
            return (sp.expand(-q + r * (z - x * y) - s * (-y) * 0 + s * (-y)), sp.expand(p + x * q + r * y + s * z), sp.expand(r * x + s), sp.expand(-r))
        return (sp.expand(-r), sp.expand(-s), sp.expand(p + y * r), sp.expand(q + y * s))                      # times b: b b = y b - 1; ab b = y ab - a
    v = (sp.Integer(1), sp.Integer(0), sp.Integer(0), sp.Integer(0))
    for g in w: v = right(v, g)
    return sp.expand(2 * v[0] + x * v[1] + y * v[2] + z * v[3])
A2, B2 = sp.Matrix([[2, 3], [1, 2]]), sp.Matrix([[1, 4], [1, 5]]); num = {x: A2.trace(), y: B2.trace(), z: (A2 * B2).trace()}
def mt(w, m):
    r = sp.eye(m[0].rows)
    for g in w: r = r * m[g]
    return r.trace()
W = [w for ln in range(1, 10) for w in itertools.product((0, 1), repeat=ln)]; chk = all(poly(w).subs(num) == mt(w, (A2, B2)) for w in W[:200]); print("6. size two: the trace polynomial agrees with whole numbers on 200 words:", chk, "| words to length 9 whose polynomial differs from that of the word read backwards:", sum(1 for w in W if poly(w) != poly(w[::-1])), "of", len(W))
A3, B3 = sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]]), sp.Matrix([[1, 0, 0], [1, 1, 0], [0, 2, 1]]); w = (0, 0, 1, 0, 1, 1); print("   size three, two whole-number records of determinant", A3.det(), B3.det(), ": trace of aababb =", mt(w, (A3, B3)), ", read backwards =", mt(w[::-1], (A3, B3)))
# 7. how many numbers a state of two records of size n has (two hermitian matrices up to one change of basis): 2 n^2 - (n^2 - 1); for quarks 2 n masses and (n - 1)^2 numbers of mixing
print("7. numbers in a state of two records of size n, and masses + mixing of n copies with two kinds of mass:", {n: (n * n + 1, 2 * n + (n - 1) ** 2) for n in range(1, 5)})
# 8. what the tick and the tick undone do with the three things that two records compare
F = ((1, 1), (1, 0)); Fi = ((0, 1), (1, 1)); pt = [(1, 0), (0, 1), (1, 1)]; ac = lambda M: tuple(pt.index(tuple(sum(M[i][k] * p[k] for k in range(2)) % 2 for i in range(2))) for p in pt); print("8. the tick on the three things:", ac(F), ", the tick undone:", ac(Fi), "- the same:", ac(F) == ac(Fi))
