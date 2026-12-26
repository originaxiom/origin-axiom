"""how large is the closed step, counted by what it gains going once along the ring that the add leaves alone?  By hand: size / gain^2 = (2 |k + c|^2 / Im c) (log |k + c| + a constant), two rings in the double run, ring = 2 pi i / (k + c).   step_on_the_ring.py RUN lmax"""
import sys, json
sys.path.insert(0, "..")
import numpy as np, one_alone as O, cell_sharp as C, sharp as H
run, lmax = sys.argv[1], int(sys.argv[2]); ETA = O.ETA
if run in O.FOUND: X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg)
else: Z, sg = json.load(open("shape_%s.json" % run)); X = [complex(*z) for z in Z]
D = next(D for D in (C.cell(run, X, tuple(sg), r, short=3.2, say=lambda *a, **k: None) for r in (4.8, 5.4)) if D); chi = (0, 1); T, L4, P = H.seen(run, H.sharpen(run, X, tuple(sg))[0], tuple(sg)); a = L4[0][0]
from own_points import even_points
vol, Y = even_points(D, 15, 9); co, d, lmin = O.solve(D, chi, 0, lmax); c = co[:, :1]; E = O.frames(Y); s = np.einsum("pmj,pma->paj", O.field(D, c, Y, 0, 1, lmax), E)[..., 0]; c = c / np.sqrt((s ** 2).sum(1).mean())
z, sign, walls = [], [], []
for (L, e), F in zip(D["elems"], O.face_points(D, 60, 3)): q = F @ (ETA @ L.T @ ETA).T; x = -1 if (chi[0] * e[0] + chi[1] * e[1]) % 2 else 1; j = O.basis(F, 0, lmin, lmax, False) @ c - x * (O.basis(q, 0, lmin, lmax, False) @ c); z.append(np.median(j)); sign.append(x); walls.append(L)
q = a[:, 0].copy(); gain, x = 0., 1
for _ in range(400):
    w = [(ETA @ L.T @ ETA @ q)[0] for L in walls]; j = int(np.argmin(w))
    if q[0] < 1 + 1e-6: break
    gain += x * z[j]; x *= sign[j]; q = ETA @ walls[j].T @ ETA @ q
assert q[0] < 1 + 1e-4 and x == 1
tr = 2 * np.cosh(0); A = O.pages("L", *O.pair(np.array(X)))[0][0]; l = 2 * np.arccosh(np.trace(A) / 2 + 0j); l = l if l.real > 0 else -l; l = l if abs(l.imag) <= np.pi else l - 2j * np.pi * np.sign(l.imag); l = l if l.imag > 0 else l.conjugate(); k = len(run) - len(run.lstrip("L")); kc = 2j * np.pi / l; m = abs(kc); G = vol / gain ** 2
print("%-13s k = %d  |k + c| %.4f  Im c %.3f | size over gain squared %.3f | divided by 2 |k + c|^2 / Im c: %.4f | less the logarithm: %.4f" % (run, k, m, kc.imag, G, G * kc.imag / 2 / m ** 2, G * kc.imag / 2 / m ** 2 - np.log(m)), flush=True)
