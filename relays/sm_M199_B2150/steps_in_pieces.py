"""M199, question 3, tables that take hold of the spin, the first way: the lowest levels of steps on the closed ring run's room, by small pieces (heavy_halves.py), with nothing or a sign on the records.
python3 steps_in_pieces.py [how often halved]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, "..", "sm_thoughts_2026-12-31", "who_pulls_whom"); sys.path.insert(0, W)
src = open(os.path.join(W, "heavy_halves.py")).read(); exec(compile(src[:src.index("# M: the lowest real wave that the turn takes to its opposite")], "heavy_halves", "exec"))
wl = np.array([2 * np.cross(dl[i], dl[j]) for i, j in ED]); Cu = sp.csr_matrix((np.einsum("tq,ea,tqab,fb->tef", dV * np.linalg.det(gi), wl, gg, wl, optimize=True).ravel() * se, (ie, je)), shape=(ne, ne)); lump = np.asarray(M0.sum(1)).ravel()
def thin(G, q): a = lift(G, q).real.tocsr(); return a[:, np.nonzero(np.asarray(abs(a).sum(0)).ravel() > 0)[0]]
for nm, q in (("no phase", (0, 0)), ("a sign", (1, 0)), ("a second sign", (0, 1))):
    q = np.array(q) * (t // 2); a, b = thin(Gv, q), thin(Ge, q); A, m1, Gd = (b.T @ Cu @ b).tocsr(), (b.T @ M1 @ b).tocsr(), (b.T @ M1 @ D0 @ a).tocsr(); lm = np.asarray(a.power(2).T @ lump).ravel(); n0, n1 = a.shape[1], b.shape[1]; sh = .05
    F = Fast(sp.bmat([[A + sh * m1, Gd], [Gd.T, -sp.diags(lm)]])); act = sla.LinearOperator((n1, n1), matvec=lambda x: A @ x + Gd @ ((Gd.T @ x) / lm), dtype=float)          # curl of curl, and the slope of the source: so no step is lost
    w, v = sla.eigsh(act, 14, m1, sigma=-sh, OPinv=sla.LinearOperator((n1, n1), matvec=lambda x: F.solve(np.concatenate([x, np.zeros(n0)]))[:n1].real, dtype=float)); F.free(); c = np.array([v[:, k] @ (A @ v[:, k]) for k in range(14)]) / np.array([v[:, k] @ (m1 @ v[:, k]) for k in range(14)]); o = np.argsort(w)
    print("halved %d, %-14s steps without source, curl of curl: %s | slopes of a wave: %s" % (HALVE, nm, " ".join("%.3f" % w[k] for k in o if c[k] > .5 * w[k] or w[k] < .1), " ".join("%.3f" % w[k] for k in o if c[k] <= .5 * w[k] and w[k] >= .1)), flush=True)
