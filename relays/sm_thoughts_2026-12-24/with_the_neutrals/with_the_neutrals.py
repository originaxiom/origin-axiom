"""WITH_THE_NEUTRALS.md: what every history says of the neutral states. In letters: laws and tables are drawn at random, waves are the histories' own. No measured number is used or known to this program.
python3 with_the_neutrals.py [RUN ...]"""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import one_alone as O
rng = np.random.default_rng(2712); cplx = lambda *n: rng.normal(size=n) + 1j * rng.normal(size=n); cubic = lambda r, x: np.prod(x - np.asarray(r))
def two_places(m, t):
    """the two places at which t1/(x - m1) + t2/(x - m2) + t3/(x - m3) is nothing"""
    p = sum(t[i] * np.poly(np.delete(m, i)) for i in range(3)); return np.sort(np.roots(p).real)
def parts(l, k): return np.array([(l[i] - k[0]) * (l[i] - k[1]) / np.prod(l[i] - np.delete(l, i)) for i in range(3)])
def look(Md, Me):
    """tables, ten first. d-kinds: masses squared, and the heavy u-kind's shares (its Q is the first row); e-kinds: masses squared, turn of the L's, with the closed step's parts real and not negative"""
    m, v = np.linalg.eigh(Md @ Md.conj().T); l, V = np.linalg.eigh(Me.conj().T @ Me); V = V * np.exp(-1j * np.angle(V[0])); return m, np.abs(v[0]) ** 2, l, V
def light(Dn, W, V): n = V.T @ Dn @ np.linalg.solve(W, Dn.T) @ V; return (n + n.T) / 2
def fit(n, l, s):
    """the best A, B, G in n_ij = A l_i d_ij + (B (l_i + l_j) + G) s_i s_j, and what is left over"""
    ij = [(i, j) for i in range(3) for j in range(i, 3)]; M = np.array([[l[i] * (i == j), (l[i] + l[j]) * s[i] * s[j], s[i] * s[j]] for i, j in ij]); y = np.array([n[i, j] for i, j in ij]); sc = np.abs(M).max(0); c = np.linalg.lstsq(M / sc, y, rcond=None)[0]; return c / sc, np.linalg.norm(M / sc @ c - y) / np.linalg.norm(y)
def asked(n):
    """nine numbers that do not hear how the L's are written: six sizes and three phases"""
    return np.concatenate([np.abs(n[np.triu_indices(3)]), [np.angle(n[i, i] * n[j, j] * n[i, j].conj() ** 2) for i, j in ((0, 1), (0, 2), (1, 2))]])
def turns(H, k=0):
    """if N has no weight of its own: three masses squared, four of the turn: out of the table times itself turned over, six sizes and one phase"""
    return np.concatenate([np.abs(H[np.triu_indices(3)]), [np.angle(H[0, 1] * H[1, 2] * H[2, 0])]])
def rank(f, x): J = np.array([(f(x + h) - f(x - h)) / 2e-6 for h in np.eye(len(x)) * 1e-6]); return np.linalg.matrix_rank(J / np.abs(J).max(0), tol=1e-5)
# 1. what a neutral state can weigh by itself: all terms at a place with matter twice and no letter
half = np.array(O.s2) / 2; I2, I3 = np.eye(2), np.eye(3); kr = lambda a, b, c: np.kron(np.kron(a, b), c); one = -1j * O.lev
s, t, v = [kr(half[i], I2, I3) for i in range(3)], [kr(I2, half[i], I3) for i in range(3)], [kr(I2, I2, one[i]) for i in range(3)]; J = [a + b for a, b in zip(t, v)]; S = [a + b for a, b in zip(s, J)]
def weights(gens):
    prs = [(a, b) for a in range(12) for b in range(a, 12)]; B = np.zeros((78, 12, 12)); B[range(78), [p[0] for p in prs], [p[1] for p in prs]] = 1; B = np.maximum(B, B.transpose(0, 2, 1)); B /= np.sqrt((B ** 2).sum((1, 2)))[:, None, None]; M = np.concatenate([(np.einsum("ca,kcb->kab", G, B) + np.einsum("cb,kac->kab", G, B)).reshape(78, -1) for G in gens], 1).T; x, vh = np.linalg.svd(M)[1:]; return np.einsum("qk,kab->qab", vh[x < 1e-9].conj(), B)
def proj(op, val): w, u = np.linalg.eigh(op); u = u[:, np.abs(w - val) < 1e-9]; return u @ u.conj().T
J2, S2 = sum(x @ x for x in J), sum(x @ x for x in S); size, bend = proj(J2, .75) @ proj(S2, 0), proj(J2, 3.75) @ proj(S2, 6)
for name, gens in (("label and space each by itself", s + J), ("both only together", S)):
    T = weights(gens); r = lambda a, b: np.linalg.matrix_rank(np.array([(a.T @ x @ b).ravel() for x in T]), tol=1e-9); print("1. the law hears no turn of %s: %d terms at a place; size with size %d, size with bending %d, bending with bending %d" % (name, len(T), r(size, size), r(size, bend), r(bend, bend)))
# 2. the long relation in one line, against the older form
def old(m, l, t):
    a = 1 / np.sum(t / m); f = np.sum(t * m); s_ = np.sum(m) - f; d2 = np.prod(m) / a; b = f - a; e2 = lambda x: x[0] * x[1] + x[0] * x[2] + x[1] * x[2]; nu = (e2(m) - a * s_ - d2) / b; al = np.prod(l) / d2; g = np.sum(l) - s_ - al; return (e2(l) - al * s_ - g * nu - d2) / e2(l)
def one_line(m, l, t): k = two_places(m, t); q = [cubic(l, x) / cubic(m, x) for x in k]; return (q[0] - q[1]) / (abs(q[0]) + abs(q[1]))
def tables(a, a2, b, g, p, C): return np.block([[np.array([[a]]), b * p[None]], [np.zeros((2, 1)), C]]), np.block([[np.array([[a2]]), np.zeros((1, 2))], [g * p[:, None], -C.T]])
w = [0, 0, 0]; off = 9
for _ in range(2000):
    p, C = rng.normal(size=2), rng.normal(size=(2, 2)) * cplx(1); Md, Me = tables(*cplx(4), p, C); m, tt, l, V = look(Md, Me); k = two_places(m, tt); w = [max(x, y) for x, y in zip(w, (abs(one_line(m, l, tt)), abs(old(m, l, tt)), np.abs(parts(l, k) - np.abs(V[0]) ** 2).max()))]; m, tt, l, V = look(cplx(3, 3), cplx(3, 3)); off = min(off, abs(one_line(m, l, tt)))
print("2. 2000 tables at random: the long relation in one line is off by at most %.0e (in the older form %.0e); the closed step's parts in the L's, out of the two places, by %.0e; for tables of no such form the one line is never nothing (closest %.0e)" % (*w, off))
# 3. the count
l, k = np.array([.7, 1.9, 4.1]), np.array([1.2, 2.8]); st = np.sqrt(parts(l, k)); mk = lambda x: (x[0] + 1j * x[1]) * np.diag(l) + ((x[2] + 1j * x[3]) * (l[:, None] + l) + x[4] + 1j * x[5]) * np.outer(st, st); x0 = rng.normal(size=6)
sym = lambda x: (lambda M: M + M.T)((x[:9] + 1j * x[9:]).reshape(3, 3)); Dm = lambda x: (lambda R: R @ np.diag(l) @ R.conj().T + x[4] * np.outer(st, st))(x[0] * np.eye(3) + (x[1] + 1j * x[2] - x[0]) * np.outer(st, st)); her = lambda x: (lambda M: M @ M.conj().T)((x[:9] + 1j * x[9:]).reshape(3, 3))
print("3. N with weights of its own: nine things, of any table %d are free, of these %d: %d relations. Without: seven things, %d are free, of these %d: %d relations" % ((lambda a, b: (a, b, a - b))(rank(lambda x: asked(sym(x)), rng.normal(size=18)), rank(lambda x: asked(mk(x)), x0)) + (lambda a, b: (a, b, a - b))(rank(lambda x: turns(her(x)), rng.normal(size=18)), rank(lambda x: turns(Dm(x)), rng.normal(size=5)))))
# 4. real histories
def waves(run, lmax=13, places=5000):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); chi = [c for c in ((0, 1), (1, 0), (1, 1)) if O.after(run, c) == c][0]; P = O.inner_points(D, places, 9); F = O.frames(P); B = lambda c: O.unit(np.einsum("pmnj,pma,pnb->pabj", O.field(D, O.solve(D, c, 3, lmax)[0][:, :2], P, 3, 2, lmax), F, F)); s2, eps2 = np.array(O.s2), O.eps2
    sig = np.array([x @ eps2 for x in s2]); up = lambda T: np.einsum("pmiq,mta->ptaiq", T, sig) / 2 ** .5; step = O.unit(np.einsum("pmj,pma->paj", O.field(D, O.solve(D, chi, 0, lmax)[0][:, :1], P, 0, 1, lmax), F))[..., 0]; sz = np.einsum("ita,p->ptai", sig, np.ones(len(P))) / 6 ** .5; st = np.einsum("pm,mts,isu,ua->ptai", step, s2, s2, eps2) / 6 ** .5
    return np.concatenate([st[..., None], up(B(chi))], -1), np.concatenate([sz[..., None], up(B((0, 0)))], -1), step, chi
WEIGHT = [np.einsum("ab,ij->aibj", O.eps2, I3), np.einsum("ijk,kab->aibj", O.lev, np.array([O.eps2 @ x for x in O.s2]))]
def alone(U, c): return np.einsum("ptaiq,ts,aibj,psbju->qu", U, O.eps2, c[0] * WEIGHT[0] + c[1] * WEIGHT[1], U) / len(U)
# d and e out of one term of the law; its size-with-step number is another for e, as differences make it; the neutral table has a law of its own
for run in sys.argv[1:] or ["LFLFFFF", "LLFLLFLF", "FFFFFL"]:
    Q, U, phi, chi = waves(run); gram = max(np.abs(np.einsum("ptaiq,ptaiu->qu", W.conj(), W) / len(W) - np.eye(3)).max() for W in (Q, U)); law = cplx(4); Md, Me, Mn = O.table(Q, U, phi, law, False), O.table(U, Q, phi, law, False), O.table(Q, U, phi, cplx(4), False); Me[0, 0] *= 1.7 - .4j; c = cplx(2); W = alone(U, c); ref = W[1:, 1:]; m, tt, l, V = look(Md, Me)
    n = light(Mn, W, V); (A, B, G), left = fit(n, l, np.abs(V[0])); k = two_places(m, tt); known = np.sqrt(np.clip(parts(l, k), 0, None)); left2 = fit(n, l, known)[1]; r = cplx(3, 3); other = fit(V.T @ (r + r.T) @ V, l, known)[1]
    print("4. %-9s sign %d%d | waves square to one another to %.0e | N by itself: size with bending %.0e, the two bendings' weights apart by %.0e, joined by %.0e | light table of the form to %.0e, with the parts out of the charged tables %.0e (a table at random: %.2f) | the one line: %.0e" % (run, *chi, gram, np.abs(W[0, 1:]).max() / abs(W[0, 0]), abs(ref[0, 0] - ref[1, 1]) / abs(ref[0, 0]), abs(ref[0, 1]) / abs(ref[0, 0]), left, left2, other, abs(one_line(m, l, tt))))
KEPT = {("LFLFLFFF", "01"): "the reversal keeps it", ("FFFFFL", "11"): "the reversal keeps it", ("LFLFFFF", "11"): "the reversal keeps it", ("LFLFFFF", "01"): "the reversal changes it over", ("LLFLFFFF", "01"): "there is no reversal"}                             # the table of ONE_FAMILY_STANDS_ALONE.md
# histories that are their own reverse: p and c from sums over the whole cell (the_three_u_kinds/corners.json), since places at random are too coarse here
for c in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the_three_u_kinds", "corners.json"))):
    p, C = np.array(c["at_once_p"]), np.array(c["at_once_C"]).T; a, a2, b, g, x, y, z = cplx(7); Md, Me = tables(a, a2, b, g, p, C); Mn = np.block([[np.array([[x]]), y * p[None]], [np.zeros((2, 1)), z * C]]); m, tt, l, V = look(Md, Me); n = light(Mn, np.diag(cplx(2)[[0, 1, 1]]), V); i = int(np.argmin(np.abs(V[0]))); run = c["run"].replace(" ", ""); b1 = p / np.linalg.norm(p); b2 = np.array([-b1[1], b1[0]]); K = C.T @ C
    print("   %-9s sign %s, %-28s | does what p sees join the bending beside it: %.0e | the closed step's least part in an L %.0e; what joins this L to the two others in the light table, over its own place there: %.0e" % (run, c["sign"], KEPT[run, c["sign"]], abs(b1 @ K @ b2) / np.sqrt((b1 @ K @ b1) * (b2 @ K @ b2)), np.abs(V[0][i]) ** 2, max(abs(n[i, j]) for j in range(3) if j != i) / abs(n[i, i])))
# 5. terms of the law at the two points: each brings the bendings' own values there, for every table with other numbers
bad = 9
for _ in range(2000):
    p, C = rng.normal(size=(3, 2)), rng.normal(size=(3, 2, 2)); mix = lambda: np.einsum("i,ij->j", cplx(3), p); mixC = lambda: np.einsum("i,ijk->jk", cplx(3), C); cc = mixC(); Md = np.block([[cplx(1, 1), mix()[None]], [np.zeros((2, 1)), cc]]); Me = np.block([[cplx(1, 1), np.zeros((1, 2))], [mix()[:, None], -cc.T]]); Mn = np.block([[cplx(1, 1), mix()[None]], [np.zeros((2, 1)), mixC()]]); m, tt, l, V = look(Md, Me); bad = min(bad, fit(light(Mn, np.diag(cplx(2)[[0, 1, 1]]), V), l, np.abs(V[0]))[1])
print("5. with terms at the two points the light table is never of this form (closest %.0e)" % bad)
# 6. all that could be asked to first order along the history, and how much of it is free, history and law together
def everything(x, plain):
    z = x[:4] + 1j * x[4:8]; z = np.array([z[0], z[0] if plain else z[1], z[2], z[3]]); p, C = x[8:10], x[10:14].reshape(2, 2); y = x[14:19] + 1j * x[19:24]; Md, Me = tables(*z, p, C); Mn = np.block([[np.array([[y[0]]]), y[1] * p[None]], [np.zeros((2, 1)), y[2] * C]]); m, tt, l, V = look(Md, Me); return np.concatenate([[x[24] ** 2 * p @ p], m, tt[:2], l, asked(light(Mn, np.diag(y[[3, 4, 4]]), V))])
for plain in (False, True):
    r = [rank(lambda x: everything(x, plain), rng.normal(size=25)) for _ in range(5)]; print("6. a law %s differences: one u-kind, three d-kinds, two shares, three e-kinds, nine of the neutral states: 18 things; free, history and law together: %s; relations that hang on neither: %d" % ("without" if plain else "with", ", ".join(str(int(q)) for q in sorted(set(r))), 18 - max(r)))
# 7. the same on one given history: p and c are its own, and only the law's numbers are free
def on_one(x, plain, p, C): return everything(np.concatenate([x[:8], p, (x[23] * C).ravel(), x[8:22], x[22:23]]), plain)
for run, sign, p, C in [(c["run"].replace(" ", ""), c["sign"], np.array(c["at_once_p"]), np.array(c["at_once_C"]).T) for c in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "the_three_u_kinds", "corners.json")))]:
    if KEPT[run, sign] == "the reversal keeps it": continue                                                         # there one share is nothing and the count is another one
    p, C = p / np.linalg.norm(p), C / np.linalg.norm(C); r = [max(rank(lambda x: on_one(x, plain, p, C), rng.normal(size=24)) for _ in range(5)) for plain in (False, True)]; print("7. on %s, sign %s: of the 18 things %d are free with differences in the law, %d without; relations: %d and %d" % (run, sign, *r, 18 - r[0], 18 - r[1]))
