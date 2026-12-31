"""The lowest waves of the ring run's room that the turn takes to their opposite: without a sign (a neutral pair within a family) and with one (a pair across two families).
python3 across_families.py [how often halved: 0, 1, 2]        needs heavy_halves.py, fast.py beside it"""
import sys
src = open("heavy_halves.py").read(); exec(compile(src[:src.index("# M: the lowest real wave that the turn takes to its opposite")], "heavy_halves", "exec"))
_, img = tree.query(V * np.array([1., -1, -1, -1])); signs = [np.zeros(2, int)] + [np.array(x) * (t // 2) for x in ((1, 0), (0, 1), (1, 1))]
for q in signs:
    P0 = lift(Gv, q).real.tocsr(); keep = np.nonzero(np.asarray(abs(P0).sum(0)).ravel() > 0)[0]; P0 = P0[:, keep]
    ew, ev = sla.eigsh((P0.T @ S0 @ P0).tocsc(), 12, (P0.T @ M0 @ P0).tocsc(), sigma=-.1); f = P0 @ ev; par = np.array([(f[img, k] * f[:, k]).sum() / (f[:, k] ** 2).sum() for k in range(12)])
    # waves that lie alike may come mixed: part them by the turn
    odd, even, k = [], [], 0
    while k < 12:
        j = k + 1
        while j < 12 and ew[j] - ew[k] < .02 * max(ew[k], .1): j += 1
        if j - k == 1: (odd if par[k] < 0 else even).append(ew[k])
        else:
            A = f[:, k:j]; m = np.linalg.lstsq(A, A[img], rcond=None)[0]; e = np.linalg.eigvals(m).real; odd += [ew[k:j].mean()] * int((e < 0).sum()); even += [ew[k:j].mean()] * int((e > 0).sum())
        k = j
    print("halved %d, %-12s even under the turn: %s | odd: %s" % (HALVE, "no sign" if not q.any() else "sign %s" % (tuple(int(x) * 2 // t for x in q),), " ".join("%.2f" % x for x in even[:4]), " ".join("%.2f" % x for x in odd[:4])), flush=True)
rt = next(np.array(q) * (t // 3) for q in itertools.product(range(3), repeat=2) if q != (0, 0) and O.np.all([(np.array(O.record_pages(run, t)[-1][k]) @ (np.array(q) * (t // 3)) - (np.array(q) * (t // 3))[k]) % t == 0 for k in (0, 1)]))
for name, q in (("a cube root", rt), ("its opposite", (-rt) % t), ("the root and a sign", (rt + signs[1]) % t)):
    a = lift(Gv, q); keep = np.nonzero(np.asarray(abs(a).sum(0)).ravel() > 0)[0]; a = a[:, keep]; ew = sla.eigsh((a.conj().T @ S0 @ a).tocsc(), 4, (a.conj().T @ M0 @ a).tocsc(), sigma=-.1, return_eigenvectors=False)
    print("halved %d, with %-20s the lowest waves: %s" % (HALVE, name, " ".join("%.2f" % x for x in np.sort(ew))), flush=True)
