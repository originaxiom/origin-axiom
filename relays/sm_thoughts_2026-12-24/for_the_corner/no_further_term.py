"""WHAT_SOMEBODY_NEEDS_FOR_THE_CORNER.md, point 6: which terms with two differences or one field of the force can what gives mass, K, have with itself?  K's direction is one of the label.  Counted: invariants (a) if the law turns space and label each by itself, (b) if only both together.
A term is K* K with two differences (two directions of space) or with the force's field along the space (a direction of space, by eps).     python3 no_further_term.py"""
import numpy as np
L = np.array([[[0, 0, 0], [0, 0, -1], [0, 1, 0]], [[0, 0, 1], [0, 0, 0], [-1, 0, 0]], [[0, -1, 0], [1, 0, 0], [0, 0, 0]]], float); I = np.eye(3)
def count(kinds, together):
    """kinds: a string of 's' (direction of space) and 'l' (of the label); the number of joint invariants of so(3) x so(3), or of the one so(3)"""
    n = len(kinds); d = 3 ** n; gens = []
    for a in range(3):
        for groups in ((("s", "l"),) if together else (("s",), ("l",))):
            G = np.zeros((d, d))
            for k, t in enumerate(kinds):
                if t in groups: M = np.eye(1); 
                else: continue
                for j in range(n): M = np.kron(M, L[a] if j == k else I)
                G += M
            gens.append(G)
    return d - np.linalg.matrix_rank(np.vstack(gens), tol=1e-9)
for name, k in (("K* K, the cost", "ll"), ("K* K and two differences", "llss"), ("K* K and the force's field along the space", "lls")): print("%-46s each by itself %d | only together %d" % (name, count(k, False), count(k, True)))
