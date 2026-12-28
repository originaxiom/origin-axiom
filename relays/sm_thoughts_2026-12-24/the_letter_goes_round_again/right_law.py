"""THE_LETTER_GOES_ROUND.md, with the right law: (1) what two tens and a five allow; (2) every way in which the letter goes out and comes back once, by labels: which entry gets which numbers of the law, and what of it there is at one place; (3) who goes in the leg, by the tensors of SU(5); (4) the four phases again.  Letters only.     python3 right_law.py"""
import os, sys, itertools
import numpy as np
from sympy import Matrix
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import one_alone as O
s2, lev, I3 = np.array(O.s2), O.lev, np.eye(3); one = -1j * lev; J = [np.kron(x / 2, I3) + np.kron(np.eye(2), y) for x, y in zip(s2, one)]; w, v = np.linalg.eigh(sum(x @ x for x in J)); P = {j: (lambda u: u @ u.conj().T)(v[:, abs(w - j * (j + 1)) < 1e-9]) for j in (.5, 1.5)}; F = np.array([O.FORMS(e) for e in I3]).reshape(3, 4, 6, 6); gen = np.einsum("f,kfab->kab", np.random.default_rng(5).normal(size=4), F); L = {.5: "1/2", 1.5: "3/2"}
nm = lambda M: M * 3 ** .5 / np.linalg.norm(M); y = {(a, b): nm(np.array([P[a].T @ g @ P[b] for g in gen])) for a in P for b in P}; y[1.5, .5] = y[.5, 1.5].transpose(0, 2, 1); anti = (gen - gen.transpose(0, 2, 1)) / 2
print("1. two tens and a five: matter anticommutes, so the term changes its sign with the labels: 1/2 with 1/2 %.0e, 3/2 with 3/2 %.0e, 1/2 with 3/2 %.2f" % tuple(np.linalg.norm([P[a].T @ m @ P[b] for m in anti]) for a, b in ((.5, .5), (1.5, 1.5), (.5, 1.5)))); U = nm(np.array([P[.5].T @ m @ P[1.5] for m in anti])); u = {(.5, 1.5): U, (1.5, .5): -U.transpose(0, 2, 1)}
sz = lambda M: float(np.linalg.norm(M)); print("2. once out and back, at one place: how large (over the law's own pieces)")
for a, b in ((1.5, 1.5), (1.5, .5), (.5, 1.5)):
    for m in (.5, 1.5):
        c = 2. - a if m == 2. - a else None
        if c is not None: V = np.array([sum(u[a, m][k] @ np.conj(u[m, 2. - m][q].T).T.conj().T.T if False else u[a, m][k] @ np.conj(u[2. - m, m][q]).T @ y[2. - m, b][k] for k in range(3)) for q in range(3)]); print("   between the legs, by the u-kinds' term, into (%s,%s): u u* y(%s,%s): %.3f" % (L[a], L[b], L[2. - m], L[b], sz(V)))
    for b2 in (.5, 1.5):
        for m in (.5, 1.5):
            if a != b2 or a == b2: S = sum(y[a, m][k] @ np.conj(y[b2, m][k]).T for k in range(3)); print("   leg of the ten, %s to %s by a five-bar %s, then y(%s,%s), into (%s,%s): %.1e" % (L[a], L[b2], L[m], L[b2], L[b], L[a], L[b], sz(S))) if (a, b) == (1.5, 1.5) else None
prs = list(itertools.combinations(range(5), 2)); Yd = np.zeros((10, 5, 5))
for i, (a, b) in enumerate(prs): Yd[i, a, b], Yd[i, b, a] = 1, -1
D, T = [3, 4], [0, 1, 2]; ten = lambda i, inn: np.einsum("ae,ae->", Yd[i][:, inn], Yd[i][:, inn]); fiv = lambda a, inn: np.einsum("ie,ie->", Yd[:, a][:, inn], Yd[:, a][:, inn]); Q, ec = prs.index((0, 3)), prs.index((3, 4))
print("3. the letter in the leg, doublet and triplet: ten of d %d, %d; five-bar of d %d, %d; ten of e %d, %d; five-bar of e %d, %d" % (ten(Q, D), ten(Q, T), fiv(0, D), fiv(0, T), ten(ec, D), ten(ec, T), fiv(3, D), fiv(3, T)))
terms = {"u": (1, 1, 0, 0, 1), "y(1/2,1/2)": (1, 0, 1, 0, -1), "y(1/2,3/2)": (1, 0, 0, 1, -1), "y(3/2,1/2)": (0, 1, 1, 0, -1), "y(3/2,3/2)": (0, 1, 0, 1, -1)}; ways = {"T": ["y(1/2,1/2)", "y(1/2,3/2)"], "F": ["y(1/2,1/2)", "y(3/2,1/2)"], "R": ["y(1/2,3/2)", "y(3/2,1/2)"], "S": ["y(1/2,1/2)"]}; force = Matrix([[3, 6, 1, 2, 0]]); names = ("ten 1/2", "ten 3/2", "five-bar 1/2", "five-bar 3/2", "letter"); print("4. phases that the whole law keeps:", len(Matrix(list(terms.values())).nullspace()))
for k, let in ways.items():
    M = Matrix([terms[q] for q in ["u"] + let]); N = M.nullspace(); bad = [q for q in terms if any((Matrix([terms[q]]) * n)[0] != 0 for n in N)]; clean = [n for n in Matrix(M.tolist() + [list(force)]).nullspace() if (Matrix([terms["y(3/2,3/2)"]]) * n)[0] != 0]
    good = [c for c in itertools.product((0, 1), repeat=5) if all(np.dot(terms[q], c) % 2 == 0 for q in ["u"] + let) and all(np.dot(terms[q], c) % 2 for q in bad)]; cnt = lambda c: 3 * c[0] + 6 * c[1] + c[2] + 2 * c[3]
    print("   %s: phases more than the whole law %d; forbids %s | as a sign: %s | as a phase its sums with the force %s" % (k, len(N) - 1, ", ".join(bad), "; ".join("minus on " + ", ".join(n for n, x in zip(names, c) if x) + " (count %d)" % cnt(c) for c in good) or "none", "can be nothing: ten %s, %s; five-bar %s, %s; letter %s" % tuple(clean[0] * 1) if clean else "never nothing"))
