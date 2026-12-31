"""Does the neutral pair come at all in a small room (EXPECT_A_SMALL_ROOM.md)? The loops of the neutral pair and of the doublet, from the waves of matter on the ring run's room, with the law stopped at L.
Every family has a neutral pair of its own, for one exchange never leads from one family to another; so the first family is asked, with M in the two directions that its own waves single out, and with the ring's own shape.
python3 small_room.py [how often halved] --shape=most|least|ring      needs heavy_halves.py, fast.py beside it"""
import sys
src = open("heavy_halves.py").read(); exec(compile(src[:src.index("for g in GS:\n    psi, res")], "heavy_halves", "exec"))
import scipy.sparse.linalg as sla
from fast import PyPardisoSolver
N1, N0 = int(arg("steps", "150")), int(arg("still", "50")); norm = np.sqrt((dV * (Mn[tets] @ P.T) ** 2).sum() / vol); Mn = Mn / norm; weigh(); q_ = ((dV * np.einsum("tqa,tqa->tq", dMo, dMo)).sum() / vol)
bend = float(arg("bend", ".0125" if HALVE == 1 else ".003"))                                          # what the cut adds to a level: a part of itself that grows with it; from the lowest odd wave at three cuts
true = lambda l: (np.sqrt(1 + 4 * bend * np.maximum(l, 0)) - 1) / (2 * bend)
def waves(q):
    a, b = lift(Gv, q), lift(Ge, q); H = lambda A, l, r: l.conj().T @ A @ r; Gd = H(M1 @ D0, b, a); lm = np.asarray(np.abs(a).power(2).T @ lump).ravel(); m0, m1 = H(M0, a, a), H(M1, b, b); n0, n1 = Gv[3], Ge[3]; sh = .05
    F0 = Fast(H(S0, a, a) + sh * m0); l0, v0 = sla.eigsh(H(S0, a, a), N0, m0, sigma=-sh, OPinv=sla.LinearOperator((n0, n0), matvec=F0.solve, dtype=complex)); F0.free()
    A = H(Cu, b, b); F1 = Fast(sp.bmat([[A + sh * m1, Gd], [Gd.conj().T, -sp.diags(lm)]])); act = sla.LinearOperator((n1, n1), matvec=lambda x: A @ x + Gd @ ((Gd.conj().T @ x) / lm), dtype=complex)
    l1, v1 = sla.eigsh(act, N1, m1, sigma=-sh, OPinv=sla.LinearOperator((n1, n1), matvec=lambda x: F1.solve(np.concatenate([x, np.zeros(n0)]))[:n1], dtype=complex)); F1.free()
    l = np.concatenate([l0, l1]); X = np.zeros((N0 + N1,) * 2, complex); xx = v0.conj().T @ (H(X_.T, a, b) @ v1); X[:N0, N0:] = 1j * xx; X[N0:, :N0] = -1j * xx.conj().T; X[N0:, N0:] = -1j * (v1.conj().T @ (H(Y_, b, b) @ v1)); ff = np.concatenate([np.einsum("ik,ik->k", v0.conj(), H(M0mm, a, a) @ v0).real, np.einsum("ik,ik->k", v1.conj(), H(M1mm, b, b) @ v1).real])
    return true(l), np.abs(X) ** 2, ff
def loops(l, X2, ff, L):
    """the loops of M and of H with the law stopped at L, over the waves that were found, and beyond them by the first two terms"""
    ts = np.geomspace(1 / L ** 2, 60, 700); top = l.max(); dl_ = l[:, None] - l[None]; near = np.abs(dl_) < 1e-6; lt = np.geomspace(top, top + 60 * L * L, 900); dens = 4 * vol / (4 * np.pi ** 2) * np.sqrt(np.maximum(lt - 1, 0)); hh, mm = [], []
    for s in ts:
        e = np.exp(-s * l); I_ = np.where(near, e[:, None], (e[None] - e[:, None]) / np.where(near, 1, s * dl_)); tail = np.trapezoid(dens * np.exp(-s * lt), lt)
        hh.append((e.sum() + tail) / s ** 2); mm.append((s * (e * ff).sum() - s * s / 2 * (X2 * I_).sum() + s * tail * (1 - s * q_ / 2)) / s ** 3)
    return np.trapezoid(mm, ts), np.trapezoid(hh, ts)
out = {}
for nm, q in (("Q and u", (signs[0] + root) % t), ("e", signs[0])):
    l, X2, ff = waves(q); k = int(np.argmin(l)); out[nm] = (l, X2, ff); s = np.sort(l); cnt = 4 * vol / (6 * np.pi ** 2)
    print("%-8s waves found %d, up to a level of %.1f (books: %.0f so far); the lowest %s; the light half stays light: %.3f against %.3f (%.0f s)" % (nm, len(l), s[-1], cnt * max(s[-1] - 1, 0) ** 1.5, " ".join("%.2f" % x for x in s[:5]), ff[k], sum(X2[k, m] / l[m] for m in range(len(l)) if m != k), time.time() - t0), flush=True)
heavy = np.sqrt(min(np.sort(v[0])[1] for v in out.values())); print("M of shape '%s' has the level %.2f (by its slope); the first heavy level of matter is %.2f" % (SHAPE, q_, heavy)); print("  law stopped at | in first heavy levels | R, reckoned | by hand, two terms | first is")
R_ = []; Ls = [1.4, 1.8, 2.2, 2.6, 3., 3.4, 3.8, 4.4, 5., 6.]; qt = float(true(np.array([ew[cand[0] if SHAPE != "ring" else cand[2]]]))[0])
for L in Ls:
    mq, hq = loops(*out["Q and u"], L); me, he = loops(*out["e"], L); r = (.9 * mq + .1 * me) / hq; R_.append(r); print("  %-14.1f | %-21.2f | %-11.3f | %-18.3f | %s" % (L, L / heavy, r, 1 - 5 / 6 * qt / L ** 2, "the neutral pair" if 1.5 * r > 1 else "the doublet"))
k = next((i for i in range(1, len(Ls)) if R_[i] > 2 / 3 >= R_[i - 1]), None); print("the border, R = two thirds: %s" % ("at L = %.2f, that is %.2f first heavy levels" % ((lambda x: (x, x / heavy))(np.interp(2 / 3, [R_[k - 1], R_[k]], [Ls[k - 1], Ls[k]]))) if k else "none in this range"))
