"""For how many directions do the changes of the rods have a law made of the product, the difference d, the divergence and the measure alone? (SM seat, at main's invitation M114.) Exact. No value is compared with a measured one. python3 only_three.py"""
import itertools
import numpy as np
import sympy as sp
# A change of degree p is a p-form with one direction. Products add the degrees of forms and of directions; d adds one form; taking a change that keeps the measure back to what it is the divergence of adds one direction, and can be done once to each.
# The measure makes a number of n forms with n directions, and of nothing else.
print("1. terms with two changes and one difference, by the number n of directions: which degrees meet")
for n in range(1, 9):
    out = [(p, q, b) for b in (0, 1, 2) for p in range(n + 1) for q in range(p, n + 1) if 2 + b == n and p + q + 1 == n]
    print("   n = %d:" % n, ", ".join("%d with %d" % (p, q) for p, q, b in out) or "none", "| the rods (degree one) with one another:", any(p == q == 1 for p, q, _ in out), "| terms of the rods with no difference: of order", n, "| x to -x turns the space over:", n % 2 == 1)
# 2. n = 3: the term, on a wave with the wave number k: b is what K is the divergence (here the curl) of
def eps(n): e = np.zeros((n,) * n, dtype=int); [e.__setitem__(p, round(np.linalg.det(np.eye(n)[list(p)]))) for p in itertools.permutations(range(n))]; return e
e3 = eps(3); k = np.array([2, -1, 3]); M = np.einsum("jli,mno,i,o->jmln", e3, e3, k, k).reshape(9, 9)
shift = [np.outer(v, k).ravel() for v in np.eye(3, dtype=int)] + [np.outer(k, v).ravel() for v in np.eye(3, dtype=int)]
print("2. n = 3: the term is symmetric in its two changes:", (M == M.T).all(), "| rank %d of 9" % np.linalg.matrix_rank(M), "| mere shifts, on either side, drop out:", all((M @ s == 0).all() for s in shift), "| and nothing else does:", np.linalg.matrix_rank(np.array(shift)) == 9 - np.linalg.matrix_rank(M), "| signs of its values:", sorted(set(np.sign(np.round(np.linalg.eigvalsh(M.astype(float)), 6)).astype(int).tolist())))
e4 = eps(4); k4 = np.array([1, 2, -1, 3])
print("   n = 4: two rods would need two differences, k and k again on forms that change sign:", int(np.abs(np.einsum("abcd,c,d->ab", e4, k4, k4)).max()), "- a difference of a difference")
# 3. the term of order three is the determinant; with five letters and their measure
h = sp.symbols("k1:4"); K = sp.diag(*h); print("3. on three ticks the term of order three is six times", sp.factor(K.det()))
rep = {0: "1", 1: "5", 2: "10", 3: "10bar", 4: "5bar", 5: "1'"}
tri = [t for t in itertools.combinations_with_replacement(range(6), 3) if sum(t) == 5]; mass = [t for t in tri if sum(m % 2 == 0 for m in t) == 2]
print("   with the measure on five letters three changes meet if they have five letters together:", [" ".join(rep[m] for m in t) for t in tri]); print("   two of matter (even) and one that is not:", [" ".join(rep[m] for m in t) for t in mass], "| 10 with 5bar, which d and e would need:", any(set((2, 4)) <= set(t) for t in tri))
H = sp.symbols("H1:4"); S = sp.Matrix(3, 3, lambda i, j: 0 if i == j else H[3 - i - j]); l = sp.symbols("l"); print("   the strengths of the three copies are the roots of", sp.expand(S.charpoly(l).as_expr()), "= 0: they add up to nothing (B2084 has it)")
# 4. if a place may be compared with a direction there is a term of second order for every number of directions: the trace of K K. For K a divergence, the shifts drop out of it
for n in (2, 3, 4, 5):
    rng = np.random.default_rng(n); kk = rng.integers(-3, 4, n); kk[0] = 1; B = rng.integers(-3, 4, (n, n, n)); B = B - B.transpose(1, 0, 2); A = np.einsum("k,kij->ij", kk, B); xi = np.append(-kk[1:] @ (v := rng.integers(-3, 4, n - 1)), v)
    print("4. n = %d: K keeps the measure: %s, the trace of K K is %d, and with a shift added %d" % (n, not (kk @ A).any(), np.trace(A @ A), np.trace((A + np.outer(xi, kk)) @ (A + np.outer(xi, kk)))))
