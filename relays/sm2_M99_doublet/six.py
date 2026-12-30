#!/usr/bin/env python3
"""M99: six letters, whole numbers and fractions. numpy, sympy. python3 six.py
Letters 0 1 2 (strong), 3 4 (weak, they carry the sign on the records), 5 (the sixth). The turn: minus on the five. A state is a set of letters, an even number of them."""
import itertools, numpy as np, sympy as sp
n = 6; SG, TU = [1, 1, 1, -1, -1, 1], [-1] * 5 + [1]; ST = [s for s in range(64) if bin(s).count("1") % 2 == 0]; IX = {s: i for i, s in enumerate(ST)}
def E(i, j):                                                # a+_i a_j on the even states
    M = np.zeros((32, 32), int)
    for s in ST:
        if s >> j & 1:
            t = s ^ (1 << j); sg = (-1) ** bin(s & ((1 << j) - 1)).count("1")
            if not t >> i & 1: M[IX[t | 1 << i], IX[s]] = sg * (-1) ** bin(t & ((1 << i) - 1)).count("1")
    return M
def pair(i, j):                                             # a+_i a+_j
    M = np.zeros((32, 32), int)
    for s in ST:
        if i != j and not (s >> j & 1) and not (s >> i & 1): sg = (-1) ** bin(s & ((1 << j) - 1)).count("1"); t = s | 1 << j; M[IX[t | 1 << i], IX[s]] = sg * (-1) ** bin(t & ((1 << i) - 1)).count("1")
    return M
name = lambda s: {(0, 0): "neutral", (2, 0): "u", (1, 1): "Q", (0, 2): "e", (2, 2): "d", (3, 1): "L"}[(bin(s & 7).count("1"), bin(s >> 3 & 3).count("1"))] if not s >> 5 & 1 else {(1, 0): "d'", (0, 1): "L'", (3, 0): "e'", (2, 1): "Q'", (1, 2): "u'", (3, 2): "neutral'"}[(bin(s & 7).count("1"), bin(s >> 3 & 3).count("1"))]
print("1. what the six-letter force leaves; a change i <- j has the sign SG_i SG_j and the turn TU_i TU_j")
of = lambda s, t: [(i, j) for i in range(n) for j in range(n) if i != j and SG[i] * SG[j] == s and TU[i] * TU[j] == t]
print("   even and even (a constant wave, a force): %d changes and 5 that change nothing: %d in all" % (len(of(1, 1)), len(of(1, 1)) + 5)); print("   with the sign and turned (on the one step): %s: one doublet and its opposite" % of(-1, -1)); print("   turned, without the sign (there is no such step): %s: the coloured ones, nothing light" % of(1, -1)); print("   with the sign, not turned: %d changes: the twelve that are heavy" % len(of(-1, 1)))
H = E(3, 5); H = H + H.T; tur = [np.prod([TU[k] for k in range(6) if s >> k & 1]) for s in ST]
print("2. what the doublet joins (value on letter 3): ", sorted({tuple(sorted((name(ST[a]), name(ST[b])))) for a, b in zip(*np.nonzero(H))}), "; it always changes the turn, the hand:", all(tur[a] != tur[b] for a, b in zip(*np.nonzero(H))), "; every strength is", sorted(set(abs(H[H != 0]).tolist())))
print("   untouched:", sorted({name(ST[a]) for a in range(32) if not H[a].any()}))
print("3. modulo six: letters in a pair that would weigh together (a left one with a left one): d: Q + d = %d, e: e + L = %d, u: Q + u = %d, neutral with L: %d, neutral with itself: %d. Whatever is made of the force has 0 modulo 6" % (2 + 4, 2 + 4, 2 + 2, 0 + 4, 0))
q = sp.symbols("q0:6"); Q = lambda s: sum(q[k] for k in range(6) if s >> k & 1); eq = [q[0] - q[1], q[1] - q[2], sum(q), q[3] - q[5]]; sol = sp.solve(eq, q, dict=True)[0]; free = sorted({v for e in sol.values() for v in e.free_symbols}, key=str); print("4. charges that stay when the doublet has its value on letter 3 (colour whole):", {str(k): v for k, v in sol.items()}, "free:", free)
val = lambda s: sp.simplify(sp.sympify(Q(s)).subs(sol))
for lab, sub in (("electric", {}),):
    tab = {name(s) + ("" if name(s) not in ("Q", "L") else ("(3)" if s >> 3 & 1 else "(4)")): val(s) for s in ST if not s >> 5 & 1}; print("   ", tab)
el = {q[k]: v for k, v in zip(range(6), (sp.Rational(-1, 3),) * 3 + (0, 1, 0))}; print("    electric charge is among them (letters: colour -1/3, letter 4: +1):", all(e.subs(el) == 0 for e in eq)); k6 = sp.symbols("k"); f = [v for v in free]
v2 = sp.Matrix([sol.get(x, x) for x in q]); B = sp.Matrix([[sp.diff(c, y) for y in f] for c in v2]); print("    dimension", B.rank(), "; at right angles to the electric one:", (lambda w: list(w))(sp.Matrix([0] * 6) + (lambda e, bs: next(b - e * (b.dot(e) / e.dot(e)) for b in bs if (b - e * (b.dot(e) / e.dot(e))) != sp.zeros(6, 1)))(sp.Matrix([sp.Rational(-1, 3)] * 3 + [0, 1, 0]), [B[:, i] for i in range(B.cols)])))
W = (E(3, 4) + E(4, 3)); T6 = np.zeros((6, 6)); g = 1.; hx = np.zeros((6, 6)); hx[3, 5] = hx[5, 3] = .5; w1 = np.zeros((6, 6)); w1[3, 4] = w1[4, 3] = .5
C = w1 @ hx - hx @ w1; print("5. with the value h on the real field of the generator (trace 1/2): weight of W = g h root(2 tr) of the commutator = %.3f g h; weight of the pair that it joins = %.3f g h, on the wave that is the same everywhere with the step" % (np.sqrt(2 * abs(np.trace(C.conj().T @ C))), .5))
print("6. if pairs may be made as well (all 66): forces that stay: %d + %d + 6 = %d ; doublets on the step: %d, the coloured none" % (len(of(1, 1)), sum(2 for i in range(6) for j in range(i) if SG[i] * SG[j] == 1 and TU[i] * TU[j] == 1), len(of(1, 1)) + 2 * sum(1 for i in range(6) for j in range(i) if SG[i] * SG[j] == 1 and TU[i] * TU[j] == 1) + 6, (len(of(-1, -1)) + 2 * sum(1 for i in range(6) for j in range(i) if SG[i] * SG[j] == -1 and TU[i] * TU[j] == -1)) // 4)); P = pair(3, 5); P = P + P.T; print("   the second joins:", sorted({tuple(sorted((name(ST[a]), name(ST[b])))) for a, b in zip(*np.nonzero(P))}))
