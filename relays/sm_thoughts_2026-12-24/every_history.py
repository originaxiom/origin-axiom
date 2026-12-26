"""A_RELATION_THAT_EVERY_HISTORY_KEEPS.md: what of the masses that a letter with a direction gives does not hang on the history, and what not on the law either. In letters; tried on tables drawn at random and on tables made from the waves of real histories. No measured number is used or known to this program. python3 every_history.py [RUN ...]"""
import sys
import numpy as np
import one_alone as O
rng = np.random.default_rng(135); cplx = lambda *n: rng.normal(size=n) + 1j * rng.normal(size=n)
def seen(D, E):
    """from the tables (ten first) what could be asked: squares of the masses of the d- and of the e-kinds, and how the one heavy u-kind, whose Q is the closed step (first place), is shared among the d-kinds"""
    w, v = np.linalg.eigh(D @ D.conj().T); return w, np.linalg.eigvalsh(E @ E.conj().T), np.abs(v[0]) ** 2
def inside(m, t):
    """the numbers inside the d-table, out of its masses squared m and the shares t"""
    a = 1 / np.sum(t / m); first = np.sum(t * m); s = np.sum(m) - first; d2 = np.prod(m) / a; b = first - a; e2 = m[0] * m[1] + m[0] * m[2] + m[1] * m[2]; return a, b, s, d2, (e2 - a * s - d2) / b
def any_law(m, l, t):
    """nothing, for every history and every law"""
    a, b, s, d2, nu = inside(m, t); al = np.prod(l) / d2; g = np.sum(l) - s - al; e2 = l[0] * l[1] + l[0] * l[2] + l[1] * l[2]; return (e2 - al * s - g * nu - d2) / e2
def plain_law(m, l, t):
    """two nothings, for every history and every law without differences"""
    a, b, s, d2, nu = inside(m, t); f = lambda x: x[0] * x[1] + x[0] * x[2] + x[1] * x[2]; return np.log(np.prod(l) / np.prod(m)), (f(l) - f(m) - (np.sum(l) - np.sum(m)) * nu) / f(l)
def tables(a, a2, b, g, n, C): return np.block([[np.array([[a]]), b * n[None]], [np.zeros((2, 1)), C]]), np.block([[np.array([[a2]]), np.zeros((1, 2))], [g * n[:, None], -C.T]])
worst = [0, 0, 0]; off = [9, 9, 9]
for _ in range(2000):
    n = rng.normal(size=2); C = rng.normal(size=(2, 2)) * cplx(1); a, a2, b, g = cplx(4); D, E = tables(a, a2, b, g, n, C); x = seen(D, E); worst[0] = max(worst[0], abs(any_law(*x))); y = plain_law(*x); off[1:] = [min(p, abs(q)) for p, q in zip(off[1:], y)]
    D, E = tables(a, -a, b, g, n, C); x = seen(D, E); y = plain_law(*x); worst[1:] = [max(p, abs(q)) for p, q in zip(worst[1:], y)]
    D, E = cplx(3, 3), cplx(3, 3); off[0] = min(off[0], abs(any_law(*seen(D, E))))
print("2000 histories and laws drawn at random: the relation for every law is off by at most %.0e; the two for laws without differences by %.0e and %.0e" % tuple(worst))
print("cross-check: for tables of no such form the first is never nothing (closest %.0e), nor are the two if the law has differences (closest %.0e and %.0e)" % tuple(off))
# terms of the law at the two special points (sm3, M63): each point brings bendings of its own, for d and for e with other numbers; the last part and the size-with-step number are the same for both if the law has no differences
short, long_, both = 0, 9, [9, 9]
for _ in range(2000):
    n1, n2, n3 = rng.normal(size=(3, 2)); C1, C2, C3 = rng.normal(size=(3, 2, 2)); z = cplx(12); C = z[0] * C1 + z[1] * C2 + z[2] * C3; nd, ne = z[3] * n1 + z[4] * n2 + z[5] * n3, z[6] * n1 + z[7] * n2 + z[8] * n3
    D, E = np.block([[np.array([[z[9]]]), nd[None]], [np.zeros((2, 1)), C]]), np.block([[np.array([[-z[9]]]), np.zeros((1, 2))], [ne[:, None], -C.T]]); x = seen(D, E); short = max(short, abs(plain_law(*x)[0])); long_ = min(long_, abs(any_law(*x)))
    E[0, 0] = z[10]; y = seen(D, E); both = [min(both[0], abs(plain_law(*y)[0])), min(both[1], abs(any_law(*y)))]
print("with terms at the two special points, without differences: the relation of the products is off by at most %.0e; the long one is never nothing (closest %.0e); with differences besides neither holds (closest %.0e and %.0e)" % (short, long_, *both))
def par(): return rng.normal(size=2), rng.normal(size=(2, 2)), rng.normal(size=4)
def flat(p): D, E = tables(p[0], p[1], p[2], p[3], np.array([1., 0]), p[4:8].reshape(2, 2)); m, l, t = seen(D, E); return np.concatenate([m, l, t[:2]])
p = rng.normal(size=8); J = np.array([(flat(p + h) - flat(p - h)) / 2e-6 for h in np.eye(8) * 1e-6]); Jp = np.vstack([J[0] - J[1] * 0, J[2:]]); q = p.copy(); q[1] = -q[0]; K = np.array([(flat(q + h) - flat(q - h)) / 2e-6 for h in np.eye(8) * 1e-6]); K = np.vstack([K[0] - K[1], K[2:]])
print("eight things that could be asked; free, history and law together: %d for every law, %d without differences; so %d and %d relations that hang on neither" % (np.linalg.matrix_rank(J, tol=1e-5), np.linalg.matrix_rank(K, tol=1e-5), 8 - np.linalg.matrix_rank(J, tol=1e-5), 8 - np.linalg.matrix_rank(K, tol=1e-5)))
def history(run, lmax=13, places=5000):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); chi = [c for c in ((0, 1), (1, 0), (1, 1)) if O.after(run, c) == c][0]; P = O.inner_points(D, places, 9); F = O.frames(P); B = lambda c: O.unit(np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, lmax)[0][:, :2], P, 3, 2, lmax), F, F)); s2, eps2 = np.array(O.s2), O.eps2
    sig = np.array([x @ eps2 for x in s2]); up = lambda T: np.einsum("pmiq,mta->ptaiq", T, sig); step = O.unit(np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, lmax)[0][:, :1], P, 0, 1, lmax), F)); U = O.unit(np.concatenate([np.einsum("ita,pq->ptaiq", sig, np.ones((places, 1)) if len(P) == places else np.ones((len(P), 1))), up(B((0, 0)))], -1)); Q = O.unit(np.concatenate([np.einsum("pmq,mts,isu,ua->ptaiq", step, s2, s2, eps2), up(B(chi))], -1))
    # square the waves to one another as the closed step, the size and the bendings are, so that the first place is the closed step or the size
    def first(W, ref): c = np.einsum("ptai,ptaiq->q", ref.conj(), W); c = c / np.linalg.norm(c); u, _, _ = np.linalg.svd(np.column_stack([c.conj(), np.eye(3)])); return W @ np.column_stack([c.conj(), u[:, 1:]])
    Q = first(Q, np.einsum("pm,mts,isu,ua->ptai", step[..., 0], s2, s2, eps2)); U = first(U, np.einsum("ita,p->ptai", sig, np.ones(len(P)))); c = cplx(4); phi = step[..., 0]; return O.table(Q, U, phi, c, False), O.table(U, Q, phi, c, False), O.table(Q, U, phi, c, True)
for run in sys.argv[1:] or ["LFLFFFF", "LLFLLFLF", "FFFFFL"]:
    Md, Me, Mu = history(run); u, d, v = np.linalg.svd(Mu); x = seen(Md, Me); two = plain_law(*x); Mg = Me.copy(); Mg[0, 0] *= 1.7 - .4j; y = seen(Md, Mg)
    print("%-9s the heavy u-kind's Q is the closed step to %.0e; a law without differences: the two relations off by %.0e, %.0e; with its size-and-step number changed, as differences do: the one for every law off by %.0e (the first of the two by %.2f)" % (run, 1 - abs(u[0, 0]) ** 2, abs(two[0]), abs(two[1]), abs(any_law(*y)), abs(plain_law(*y)[0])))
