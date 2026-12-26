"""M138, question 2 of WHEN_IS_IT_NO.md: is there a term that joins two different signs?  On a curved history that keeps all three signs each family of u, d and e is a closed step with its own sign.  Here: the three closed steps at one of the two special points of the turn (the middle of the cell; the half-turn h takes it to the other).
If all three are something there, a term of the law at that point may join any two of them, for at a single place nothing goes round.   python3 signs_at_the_points.py RUN lmax"""
import sys, json
sys.path[:0] = ["../sm_thoughts_2026-12-24", "../sm_thoughts_2026-12-24/without_the_waves"]
import numpy as np, one_alone as O
from own_points import even_points
run, lmax = sys.argv[1], int(sys.argv[2]); ETA = O.ETA; signs = [(0, 1), (1, 0), (1, 1)]; assert all(O.after(run, c) == c for c in signs)
if run in O.FOUND: X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg)
else:
    import cell_sharp; Z, sg = json.load(open("../sm_thoughts_2026-12-24/without_the_waves/shape_%s.json" % run)); D = next(D for D in (cell_sharp.cell(run, [complex(*z) for z in Z], tuple(sg), r, short=3.2, say=lambda *a, **k: None) for r in (4.8, 5.4)) if D)
vol, Y = even_points(D, 14, 9); E = O.frames(Y); here = np.array([[1., 0, 0, 0]]); at, even = [], []; all_ = []
for c in signs:
    co, d, lmin = O.solve(D, c, 0, lmax); co = co[:, :1]; s = np.einsum("pmj,pma->paj", O.field(D, co, Y, 0, 1, lmax), E)[..., 0]; n_ = np.sqrt((s ** 2).sum(1).mean()); all_.append(s / n_); co = co / n_; f = lambda Q: (O.basis(Q, 0, 1, lmax, False) @ co)[:, 0]; at.append(O.field(D, co, here, 0, 1, lmax)[0, 1:, 0])
    Q = Y[Y[:, 0] < 1.25][:400]; R = Q * np.array([1, -1, -1, -1]); u, v = f(Q), f(R); even.append(np.abs(u + v - (u + v).mean()).max() / np.abs(u - v).max())                      # the turn is x -> -x here: the step's own function is odd under it, but for a number
S = np.array(all_); along = np.einsum('ijk,pi,pj,pk->', O.lev, S[0], S[1], S[2]) / S.shape[1]; A = np.array(at); G = A @ A.T; n = np.sqrt(np.diag(G)); C = G / np.outer(n, n)
print("%-12s volume %.3f | the three steps at the special point, mean square 1 all over: lengths %s | odd under the turn to %s | their mutual cosines: 01 with 10 %.3f, 01 with 11 %.3f, 10 with 11 %.3f | volume that the three span there %.3f, and in the mean along the history %.3f" % (run, vol, " ".join("%.3f" % x for x in n), " ".join("%.0e" % x for x in even), C[0, 1], C[0, 2], C[1, 2], np.linalg.det(A), along), flush=True)
