"""M146, second question: is every light wave even about both points that the turn keeps? Then only an even number of differences of it is there, the size has spin 0 alone, the closed step 1, 3, ..., a bending 2, 4, ...: and size with a bending and the step is nothing at the points for any law.
Tried at places drawn at random about each point, and at the place opposite.     python3 even.py RUN ..."""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); T_ = os.path.join(H, "..", "sm_thoughts_2026-12-24"); sys.path[:0] = [T_, os.path.join(T_, "another_road")]
import one_alone as O, at_the_two_points as A2, another_road as R
rng = np.random.default_rng(5)
for run in sys.argv[1:]:
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); Y = A2.points(D); chi = [c for c in ((0, 1), (1, 0), (1, 1)) if O.after(run, c) == c][0]; out = []
    for y in Y:
        d = rng.normal(size=(60, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; r = rng.uniform(.04, .12, 60)[:, None]; B = O.boost_to(y); Z = [np.column_stack([np.cosh(r), s * np.sinh(r) * d]) @ B.T for s in (1, -1)]; res = []
        for c, lam in ((chi, 0), (chi, 3), ((0, 0), 3)):
            n = 2 if lam else 1; C = O.solve(D, c, lam, 21)[0][:, :n]; g = []
            for z in Z: F = np.array([(O.boost_to(x)) for x in z]); f = O.field(D, C, z, lam, 2 if lam else 1, 21); t = f.reshape(60, -1, n); E = O.ETA; q = np.einsum("pmnj,mk,nl,pkli->pji", f, E, E, f) if lam else -np.einsum("pmj,mk,pki->pji", f, E, f); g.append(q)
            res.append(np.abs(g[0] - g[1]).max() / np.abs(g[0]).max())
        out.append(res)
    print("%-9s squares of the light waves at a place and at the one opposite, about the near point: step %.0e, bendings with the sign %.0e, without %.0e | about the far point: %.0e %.0e %.0e" % (run, *out[0], *out[1]), flush=True)
