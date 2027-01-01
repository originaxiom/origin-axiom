"""the ring run: how far it is from each of the two special points back to itself"""
import numpy as np, one_alone as O
run = "LLFLLFLLF"; X0, sg = O.FOUND[run]; X0, _ = O.polish(run, np.array(X0), sg); D = O.cell(run, X0, sg); ETA = O.ETA; d = np.sort([np.arccosh(abs(np.array(L)[0, 0])) for L, e in D["elems"]]); print("from the special point in the middle back to itself: shortest ways", np.round(d[:8], 3))
W = [np.array(L) for L, e in D["elems"]]; G = W + [a @ b for a in W for b in W]; T = np.diag([1., -1, -1, -1]); best = {}
for g in G:                                                                                     # g T turns space over about a point half way to the image: another special point if it is not an image of the middle
    c = g[:, 0] + np.array([1., 0, 0, 0]); c = c / np.sqrt(abs(c @ ETA @ c)); r = np.arccosh(abs(c[0]))
    if r > 1e-6: best[round(r, 3)] = c
c = best[min(best)]; img = [np.arccosh(max(1, abs((g @ c) @ ETA @ c))) for g in G]; img = np.sort([v for v in img if v > 1e-4]); print("the other special point is %.3f away; from it back to itself: %s" % (min(best), np.round(img[:6], 3)))
