"""The sealed count: all odd runs of K at once, each by its own length, with a phase psi = exp(2 pi i k . d) laid over them. B2055's identity over the 24-fold cover: the sum over the runs of GL(2, Z) with the character of the representation induced from K.
A run is a sequence (m1, ..., mk), k odd, of L^m P. It is in K when its lift in the common point's doublet is a number; its class d in the cube's space is added up along the path (four_paths.py)."""
import runpy, io, contextlib, sys, itertools
from math import erfc
import numpy as np
with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path('four_paths.py')
mult, GX, ID3, rep, hom, idx, solve3, A3 = (ns[x] for x in ('mult', 'GX', 'ID3', 'rep', 'hom', 'idx', 'solve3', 'A3'))
pos = {M: n for n, M in enumerate(rep)}; nL = np.array([pos[mult(M, GX['L'])] for M in rep]); nP = np.array([pos[mult(M, GX['P'])] for M in rep])
vec = lambda M, x: np.array([float(t) for t in solve3(A3, tuple(h[idx[(M, x)]] for h in hom))]); vL = np.array([vec(M, 'L') for M in rep]); vP = np.array([vec(M, 'P') for M in rep])
# after m letters L from each position: where, and how much was added (period 4 in the position)
stepL = [(np.arange(24), np.zeros((24, 3)))]
for _ in range(4): q, v = stepL[-1]; stepL.append((nL[q], v + vL[q]))
full = stepL[4][1]; assert (stepL[4][0] == np.arange(24)).all()
def runs(tmax):
    A = np.pi / 4; c = np.cos(A); s = np.sin(A); uL = np.array([[c + 1j * s, 0], [0, c - 1j * s]]); g = np.arccos((0.5 - c * c) / (s * s)); n = np.array([np.sin(g / 2), 0, np.cos(g / 2)])
    Pm = -(n[0] * np.array([[0, 1], [1, 0]]) + n[2] * np.diag([1.0, -1.0])); pw = np.array([np.linalg.matrix_power(uL, m) @ Pm for m in range(1, 9)])      # period 8 in m
    M = np.array([[1, 0, 0, 1]], dtype=np.int64); U = np.eye(2, dtype=complex)[None]; Q = np.array([pos[ID3]]); W = np.zeros((1, 3)); k = 0; out = []
    while len(M):
        k += 1; reps = np.minimum(tmax // np.maximum(M[:, 0], 1), tmax) if k > 1 else np.array([tmax]); i = np.repeat(np.arange(len(M)), reps); m = np.arange(len(i)) - np.repeat(np.cumsum(reps) - reps, reps) + 1
        a, b, cc, d = M[i].T; N = np.stack([m * a + b, a, m * cc + d, cc], 1); keep = N[:, 0] <= tmax; N, m, i = N[keep], m[keep], i[keep]; V = np.einsum('nij,njk->nik', U[i], pw[(m - 1) % 8])
        q0 = Q[i]; r = m % 4; q1 = np.stack([stepL[x][0] for x in range(4)])[r, q0]; w = W[i] + (m // 4)[:, None] * full[q0] + np.stack([stepL[x][1] for x in range(4)])[r, q0]; w = w + vP[q1]; q2 = nP[q1]
        if k % 2:
            tr = N[:, 0] + N[:, 3]; ok = tr <= tmax; h = (1j * np.trace(V[ok], axis1=1, axis2=2)).real; ell = 2 * np.arcsinh(tr[ok] / 2.0); inK = q2[ok] == pos[ID3]; assert (np.abs(np.abs(h[inK]) - 2) < 1e-9).all() and (np.abs(h[~inK]) < 1.9).all()
            out.append((ell, h, ell / k, inK, w[ok]))
        M, U, Q, W = N, V, q2, w
    return [np.concatenate(x) for x in zip(*out)]
def F(t, l, w): return float(np.sum(w / np.cosh(l / 2) * l * np.exp(-l * l / (4 * t)))) / (4 * np.sqrt(np.pi) * t ** 1.5)
def eta(l, w, T, nodes=160):
    x, g = np.polynomial.legendre.leggauss(nodes); r = np.sqrt(T); u = (x + 1) / 2 * r; head = np.sum(g * r * np.array([F(v * v, l, w) if v > 0.05 else 0.0 for v in u])) / np.sqrt(np.pi)
    f1, f2 = F(T - 0.25, l, w), F(T, l, w); L2 = -np.log(abs(f2 / f1)) / 0.25; return head + f2 / (np.sqrt(L2) * np.exp(-T * L2)) * erfc(np.sqrt(T * L2)), f2, L2
R24 = [np.array(M, float) for M in rep]
if __name__ == '__main__':
    tmax = int(sys.argv[1]); l, h, ln, inK, w = runs(tmax); print('sequences to trace %d: %d, of them in K: %d' % (tmax, len(l), inK.sum())); d = np.rint(w[inK]); assert np.abs(w[inK] - d).max() < 1e-6 and (d % 2 == 1).all()
    for T in (2.0, 3.0): print('  B2055 again, one doublet (5/8): T = %.0f  %+.5f' % (T, eta(l, h * ln, T)[0]))
    for name, k in (('no phase', (0, 0, 0)), ('1/20 along an axis', (.05, 0, 0)), ('0.08, 0.05, -0.03', (.08, .05, -.03)), ('0.1, 0.1, 0.1', (.1, .1, .1)), ('2/5 along an axis', (.4, 0, 0)), ('0.45, 0.05, 0', (.45, .05, 0)), ('0.55, 0.45, 0.05', (.55, .45, .05)), ('1/5 along an axis (near a wall)', (.2, 0, 0))):
        ch = sum(np.cos(2 * np.pi * (d @ (M.T @ np.array(k)))) for M in R24); W = h[inK] / 2 * ch * ln[inK]; want = np.prod(np.sign(np.cos(2 * np.pi * np.array(k)))); r = [eta(l[inK], W, T) for T in (2.0, 2.5, 3.0)]
        print('  one line, %-22s: %s   lowest square %.2f   sign expected %+d' % (name, '  '.join('%+.4f' % x[0] for x in r), r[1][2], want))
