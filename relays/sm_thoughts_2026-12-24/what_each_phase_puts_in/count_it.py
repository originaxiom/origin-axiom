"""WHAT_EACH_PHASE_PUTS_IN.md: the four ways in which a phase keeps y(3/2,3/2) small: how many phases, whether a sign will do, whether the sums vanish that a force would need, what else is forbidden, and which of the law's own forms are of that kind.  Letters and whole numbers.     python3 count_it.py"""
import os, sys, itertools
import numpy as np
from sympy import Matrix, Rational
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import one_alone as O
# phases of ten 1/2, ten 3/2, five-bar 1/2, five-bar 3/2, letter
terms = {"u(1/2,1/2)": (2, 0, 0, 0, 1), "u(1/2,3/2)": (1, 1, 0, 0, 1), "u(3/2,3/2)": (0, 2, 0, 0, 1), "y(1/2,1/2)": (1, 0, 1, 0, -1), "y(1/2,3/2)": (1, 0, 0, 1, -1), "y(3/2,1/2)": (0, 1, 1, 0, -1), "y(3/2,3/2)": (0, 1, 0, 1, -1)}
ways = {"T": ["y(1/2,1/2)", "y(1/2,3/2)"], "F": ["y(1/2,1/2)", "y(3/2,1/2)"], "R": ["y(1/2,3/2)", "y(3/2,1/2)"], "S": ["y(1/2,1/2)"]}; must = "u(1/2,1/2)"
force = Matrix([[3, 6, 1, 2, 0]]); space = Matrix([[10, 20, 5, 10, 0]])                # a ten counts 3, a five-bar 1; label 1/2 is one family, 3/2 two
full = Matrix([terms[k] for k in terms]).nullspace(); print("phases that the whole law keeps:", len(full), "| ten, ten, five-bar, five-bar, letter:", list(full[0] / full[0][0]), "| its sum with the force:", (force * full[0])[0])
for w, let in ways.items():
    M = Matrix([terms[k] for k in [must] + let]); N = M.nullspace(); more = len(N) - 1; bad = [k for k in terms if any((Matrix([terms[k]]) * n)[0] != 0 for n in N)]
    sums = [(force * n)[0] for n in N]; clean = Matrix(list(M.tolist()) + [list(force)]).nullspace(); clean = [n for n in clean if (Matrix([terms["y(3/2,3/2)"]]) * n)[0] != 0]
    signs = [c for c in itertools.product((0, 1), repeat=5) if all(np.dot(terms[k], c) % 2 == 0 for k in [must] + let) and np.dot(terms["y(3/2,3/2)"], c) % 2]; exact = [c for c in signs if not any(np.dot(terms[k], c) % 2 == 0 for k in bad if k[0] == "y")]
    odd = lambda c: (3 * c[0] + 6 * c[1] + c[2] + 2 * c[3]) % 2
    print("%s lets through %s | phases more than the whole law: %d | forbids: %s" % (w, ", ".join(let), more, ", ".join(bad)))
    print("     a sign that lets just these of d and e through: %s" % ("; ".join("minus on " + ", ".join(n for n, x in zip(("ten 1/2", "ten 3/2", "five-bar 1/2", "five-bar 3/2", "letter"), c) if x) + (" (its count is odd: the force breaks it)" if odd(c) else " (even)") for c in exact[:2]) if exact else "none"))
    print("     as a phase, its sum with the force: %s" % ("can be nothing: " + str(list(clean[0])) + ", with the space's own bending %s" % (space * clean[0])[0] if clean else "never nothing"))
    chains = [("u" if j else "u", j) for j in (0, 1)]; un = ["u(1/2,3/2)", "u(1/2,1/2)"], ["u(3/2,3/2)", "u(1/2,3/2)"]; own = ["y(3/2,1/2)", "y(1/2,1/2)", "y(1/2,3/2)"]
    print("     the letter going round: every chain that fills the light block has a forbidden link: %s" % all(any(k in bad for k in c + ["y(1/2,3/2)"]) for c in un) + (", the d-kinds' own as well: %s" % any(k in bad for k in own)))
# the law's four forms, each alone
one = -1j * O.lev; s2 = np.array(O.s2); I3 = np.eye(3); J = [np.kron(x / 2, I3) + np.kron(np.eye(2), y) for x, y in zip(s2, one)]; e, v = np.linalg.eigh(sum(x @ x for x in J)); P = [(lambda u: u @ u.conj().T)(v[:, abs(e - j * (j + 1)) < 1e-9]) for j in (.5, 1.5)]; F = np.array([O.FORMS(k) for k in I3]).reshape(3, 4, 6, 6); size = lambda M: np.linalg.norm(M)
names = ("own spins to nothing, directions with the letter", "own spins with the letter, directions to nothing", "five-bar's own spin with its own direction", "ten's own spin with its own direction")
print("the law's forms, each alone: how much of it is y(1/2,1/2), y(1/2,3/2), y(3/2,1/2), y(3/2,3/2)")
for f in range(4): q = [size([P[a].T @ F[k, f] @ P[b] for k in range(3)]) / size(F[:, f]) for a in (0, 1) for b in (0, 1)]; print("   %-50s %s" % (names[f], "  ".join("%.3f" % x if x > 1e-9 else "  -  " for x in q)))
