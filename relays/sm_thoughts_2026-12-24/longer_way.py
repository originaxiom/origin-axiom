"""THE_LONGER_WAY.md: what heavy waves bring to the two other u-kinds, by the law without differences: at a place, by the matrices, and on a real history, by solving for the heavy waves on the cell. No data. python3 longer_way.py [RUN [degree [places]]]"""
import itertools
import sys
import numpy as np
import one_alone as O
s2, eps2, lev = O.s2, O.eps2, O.lev; one2 = np.eye(2)
# matter's values: history's spin t, own spin a, direction i, as 12 numbers; fixed maps from a number, a direction, a bending
flat = lambda T: T.reshape(12, *T.shape[3:])
SIZE = flat(np.array([[[(s2[i] @ eps2)[t, a] for i in range(3)] for a in range(2)] for t in range(2)])) / np.sqrt(6)
STEP = flat(np.array([[[[(s2[n] @ s2[i] @ eps2)[t, a] for n in range(3)] for i in range(3)] for a in range(2)] for t in range(2)])) / np.sqrt(6)                    # a direction on the 1/2
U0 = flat(np.array([[[[eps2[t, a] * (i == n) for n in range(3)] for i in range(3)] for a in range(2)] for t in range(2)])); DIR3 = (2 * U0 - (STEP * np.sqrt(6) - U0)) / np.sqrt(12)      # a direction on the 3/2
BEND = lambda H: np.einsum("...mi,mta->...tai", H, np.array([x @ eps2 for x in s2])).reshape(*H.shape[:-2], 12)
assert np.allclose(STEP.conj().T @ STEP, np.eye(3)) and np.allclose(DIR3.conj().T @ DIR3, np.eye(3)) and np.allclose(DIR3.conj().T @ STEP, 0) and np.allclose(SIZE.conj() @ STEP, 0)
G = [np.kron(1j * s2[m], np.eye(6)) for m in range(3)]                                                                   # the motion is the sum of these times the differences
epsL = np.kron(eps2, np.eye(3)); hat = np.kron(eps2, epsL); KU = [sum(sg * O.FORMS(e)[k] for k, sg in ((2, 1), (3, -1))).reshape(6, 6) / 2 for e in np.eye(3)]
assert all(np.allclose(k, -k.T) for k in KU)
V = np.array([np.kron(one2, np.linalg.inv(epsL) @ k) for k in KU]); vee = lambda w, F: np.einsum("mij,pm,pj->pi", V, w, F); star = lambda w, F: np.einsum("mji,pm,pj->pi", V.conj(), w, F)
rng = np.random.default_rng(1); r3 = lambda: rng.normal(size=(1, 3)); sym = lambda: (lambda H: (H + H.T) / 2 - np.trace(H) / 3 * np.eye(3))(rng.normal(size=(3, 3)))[None]
P12 = STEP @ STEP.conj().T + np.outer(SIZE, SIZE.conj()); P32 = np.eye(12) - P12; w = r3()
print("at a place: V leaves the 1/2 for the 3/2 and back: %s; the size goes to a direction only: %s; a number and a bending are never joined: %s; the difference of a closed step on the 3/2 is a bending's kind only: %s" % (
    all(np.allclose(P12 @ v @ P12, 0) and np.allclose(P32 @ v @ P32, 0) for v in V), np.allclose(vee(w, SIZE[None]) @ (np.eye(12) - DIR3 @ DIR3.conj().T).T, 0), all(abs((BEND(sym()) @ hat @ vee(w, SIZE[None])[0])[0]) < 1e-12 for _ in range(5)),
    np.allclose(DIR3.conj().T @ sum(G[m] @ DIR3 @ sym()[0].T[m] for m in range(3)) * 0 + DIR3.conj().T @ (lambda T: sum(G[m] @ DIR3 @ T[m] for m in range(3)))(sym()[0]), 0)))
class Poly:
    """polynomials in the three numbers of the ball, of even or odd degree, with first and second changes"""
    def __init__(s, deg, parity, scale=.6): s.e = np.array([(i, j, k) for i in range(deg + 1) for j in range(deg + 1 - i) for k in range(deg + 1 - i - j) if (i + j + k) % 2 == parity]); s.c = scale
    def _p(s, x, n):
        out = np.ones((len(x), len(s.e)))
        for a in range(3): e = s.e[:, a]; k = n[a]; f = np.ones(len(e)); 
        for a in range(3):
            e = s.e[:, a]; k = n[a]; f = np.prod([np.maximum(e - q, 0) for q in range(k)], axis=0) if k else 1.; out *= f * (x[:, a:a + 1] / s.c) ** np.maximum(e - k, 0) / s.c ** k
        return out
    def val(s, x): return s._p(x, (0, 0, 0))
    def d(s, x): return [s._p(x, tuple(int(a == b) for b in range(3))) for a in range(3)]
    def dd(s, x): return [[s._p(x, tuple(int(a == c) + int(b == c) for c in range(3))) for b in range(3)] for a in range(3)]
run = sys.argv[1] if len(sys.argv) > 1 else "FFFFFL"; deg = int(sys.argv[2]) if len(sys.argv) > 2 else 12; lmax = 13
X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); chi = [c for c in ((0, 1), (1, 0), (1, 1)) if O.after(run, c) == c][0]
Cs = O.solve(D, chi, 0, lmax)[0][:, :1]; Fs = O.solve(D, chi, 3, lmax)[0][:, :2]; ball = lambda P: P[:, 1:] / (1 + P[:, :1])
def step_at(P): return np.einsum("pmj,pma->pa", O.field(D, Cs, P, 0, 1, lmax), O.frames(P))
P = O.inner_points(D, int(sys.argv[3]) if len(sys.argv) > 3 else 9000, 9); E = O.frames(P); nrm = np.sqrt(np.mean(np.sum(step_at(P) ** 2, 1))); om = step_at(P) / nrm; mean2 = np.mean(np.sum(om ** 2, 1)); x = ball(P)
# places on both sides of the faces, and where the face's motion takes them, with the turn of the frames
A0, A1, R, S = [], [], [], []
for (L, e), F in zip(D["elems"], O.face_points(D, max(34, deg * deg // 4), 12)):
    Q = F @ (O.ETA @ L.T @ O.ETA).T; A1.append(F); A0.append(Q); R.append(np.einsum("pma,mn,nk,pkb->pab", O.frames(F), -O.ETA, L, O.frames(Q))); S.append(np.full(len(F), -1. if (chi[0] * e[0] + chi[1] * e[1]) % 2 else 1.))
A0, A1, R, S = np.concatenate(A0), np.concatenate(A1), np.concatenate(R), np.concatenate(S); x0, x1 = ball(A0), ball(A1); q = lambda x: 1 - np.sum(x ** 2, 1); inside = np.concatenate([P[:4200], A0[::3]]); xi = ball(inside)
even = Poly(deg, 0); n = len(even.e)
def fit(rows, rhs):
    w = np.linalg.norm(rows, axis=0); Q, U = np.linalg.qr(rows / w); sol = np.linalg.lstsq(U, Q.conj().T @ rhs, rcond=1e-11)[0] / w; return sol, np.linalg.norm(rows @ sol - rhs) / np.linalg.norm(rhs)
def heavy_step(source):
    """Y with (square of differences + 1) Y = source, a direction with the sign; coordinate numbers p, frame numbers q/2 p"""
    B, d, dd = even.val(xi), even.d(xi), even.dd(xi); qq = q(xi)[:, None]; Z = np.zeros_like(B); rows = []
    for j in range(3):
        row = []
        for i in range(3):
            xj, xx = xi[:, j:j + 1], xi[:, i:i + 1]
            a = -(1 / 4) * (2 * qq * (-2 * xj) * d[i] + qq ** 2 * dd[j][i] - 4 * xj * xx * B + 2 * qq * ((i == j) * B + xx * d[j]))                      # the change of what flows off
            lap = sum(dd[k][k] for k in range(3)) if i == j else Z; b = -(qq / 4) * (qq * (lap - dd[j][i]) - 2 * ((sum(xi[:, k:k + 1] * d[k] for k in range(3)) if i == j else Z) - xx * d[j]))
            row.append((a + b + (3 * B if i == j else Z)) * qq / 2)
        rows.append(np.hstack(row))
    M = np.vstack(rows); rhs = source.T.ravel(); B0, B1 = even.val(x0) * q(x0)[:, None] / 2, even.val(x1) * q(x1)[:, None] / 2
    T = np.vstack([np.hstack([(B1 if i == j else 0 * B1) - (S * R[:, j, i])[:, None] * B0 for i in range(3)]) for j in range(3)]) * 3; return fit(np.vstack([M, T]), np.concatenate([rhs, np.zeros(len(T))]))
def frame_and_change(sol, x):
    """frame numbers of a direction and its differences, from the coordinate numbers"""
    p = np.stack([even.val(x) @ sol[i * n:(i + 1) * n] for i in range(3)], 1); dp = np.stack([np.stack([d @ sol[i * n:(i + 1) * n] for i in range(3)], 1) for d in even.d(x)], 1); qq = q(x)[:, None]; Y = qq / 2 * p; dY = qq[:, None] / 2 * dp - np.einsum("pa,pc->pac", x, p); ds = 2 * x / qq
    return Y, qq[:, None] / 2 * (dY + np.einsum("p,ac->pac", np.sum(Y * ds, 1), np.eye(3)) - np.einsum("pa,pc->pac", Y, ds))
def move(Mat, T): return np.einsum("mij,jn,pmn->pi", np.array(G), Mat, T)
oi = step_at(inside) / nrm; test, r0 = heavy_step(oi); Yt, _ = frame_and_change(test, x); print("%s, sign %s, polynomials to degree %d. The solver on a case that is known (a third of the closed step): off by %.0e, left over %.0e" % (run, chi, deg, np.abs(Yt - om / 3).max(), r0))
c1 = (DIR3.conj().T @ vee(np.eye(3), np.repeat(SIZE[None], 3, 0)).T)[0, 0]; h = 2e-3
def bend_step(P): E = O.frames(P); return np.stack([np.einsum("pma,pm->pa", E, (np.einsum("pmj->pm", O.field(D, Cs, P + h * E[:, :, a], 0, 1, lmax)) - np.einsum("pmj->pm", O.field(D, Cs, P - h * E[:, :, a], 0, 1, lmax))) / (2 * h * nrm)) for a in range(3)], 1)
dom = bend_step(P); rho1 = c1 * move(DIR3, dom) / 3; two = star(om, rho1); f = np.sum(om ** 2, 1) - mean2; k2 = two @ STEP.conj(); half = np.einsum("pmn,pn->pm", dom, om); c2 = np.vdot(half.ravel(), k2.ravel()) / np.vdot(half.ravel(), half.ravel()); m1 = np.array(STEP.conj().T @ np.array([G[m] @ SIZE for m in range(3)]).T)[0, 0]
print("third power: what V* leaves is %.3f%+.3fi times half the change of the step's square, off by %.0e; with a number on the size it is met by a number: %.3f%+.3fi of the square" % (c2.real, c2.imag, np.abs(k2 - c2 * half).max(), (c2 / m1 / 2).real, (c2 / m1 / 2).imag))
bend = O.unit(np.einsum("pmnj,pma,pnb->pabj", O.field(D, Fs, P, 3, 2, lmax), E, E)); XB = np.stack([BEND(bend[..., j]) for j in range(2)], 1); w2 = (c2 / m1 / 2) * f[:, None] * SIZE[None]; e3 = np.einsum("pji,ik,pk->pj", XB, hat, vee(om, w2)); print("   the size with the two bendings at the third power: %s, and at no place more than %.0e" % (np.round(np.abs(e3.mean(0)), 6), np.abs(e3).max()))
fi = np.sum(oi ** 2, 1) - mean2; Ysol, r1 = heavy_step(fi[:, None] * oi); g2 = c1 * c2 / m1 / 2
def four(x, w): Y, T = frame_and_change(Ysol, x); F = star(w, g2 * move(DIR3, T)); return F @ SIZE.conj(), F @ STEP.conj(), np.abs(F - (F @ SIZE.conj())[:, None] * SIZE - F @ STEP.conj() @ STEP.T).max()
g, J, out = four(xi, oi); t = np.exp(-1j * np.angle(J.ravel()[np.argmax(np.abs(J))])); Jr = (t * J); gr = t * g
a0 = np.array([[SIZE.conj() @ G[m] @ STEP[:, k] for k in range(3)] for m in range(3)]); a1 = np.array([[[STEP[:, c].conj() @ G[m] @ STEP[:, k] for k in range(3)] for m in range(3)] for c in range(3)]); c0 = a0[0, 0]; cc = a1[2, 0, 1]
def second_wave():
    """a number f and a direction A with the motion of (f on the size, A on the 1/2) equal to (g, J)"""
    B, d = even.val(xi), even.d(xi); qq = q(xi)[:, None]; Z = np.zeros_like(B); div = [(qq ** 2 * d[i] + 2 * qq * xi[:, i:i + 1] * B) / 4 for i in range(3)]; curl = lambda c, i: sum(lev[c, a, i] * d[a] for a in range(3)) * qq ** 2 / 4 * (1. + 0 * qq)
    rows = [np.hstack([Z] + [c0 * div[i] for i in range(3)])] + [np.hstack([m1 * qq / 2 * d[c]] + [cc * (curl(c, i) if i != c else Z) for i in range(3)]) for c in range(3)]; M = np.vstack(rows); rhs = np.concatenate([gr] + [Jr[:, c] for c in range(3)]); B0, B1 = even.val(x0), even.val(x1); h0, h1 = q(x0)[:, None] / 2, q(x1)[:, None] / 2; T = [np.hstack([B1 - B0] + [0 * B0] * 3)] + [np.hstack([0 * B0] + [(B1 * h1 if i == j else 0 * B1) - R[:, j, i][:, None] * B0 * h0 for i in range(3)]) for j in range(3)]; T = np.vstack(T + [np.hstack([even.val(x).mean(0)[None] * 30, np.zeros((1, 3 * n))])]) * 3
    return fit(np.vstack([M, T.astype(complex)]), np.concatenate([rhs, np.zeros(len(T))]))
sol, r2 = second_wave(); A4 = np.stack([(even.val(x) * q(x)[:, None] / 2) @ sol[(i + 1) * n:(i + 2) * n] for i in range(3)], 1) / t; e5 = np.einsum("pji,ik,pk->pj", XB, hat, vee(om, A4 @ STEP.T)); mean = e5.mean(0); err = np.sqrt((np.abs(e5 - mean) ** 2).mean(0) / len(e5)); scale = np.sqrt(np.mean(np.sum(np.abs(A4) ** 2, 1)))
print("fifth power: the two heavy waves close to %.0e and %.0e; V* leaves nothing outside the 1/2 (%.0e)" % (r1, r2, out)); print("   the size with the two bendings, over the size of the heavy wave: %s, from sampling alone %s; together %.3f" % (np.round(np.abs(mean) / scale, 4), np.round(err / scale, 4), np.linalg.norm(mean) / scale))
