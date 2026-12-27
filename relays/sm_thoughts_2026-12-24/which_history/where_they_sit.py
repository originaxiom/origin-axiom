"""Where do the light waves of a closed history sit?  The ring is where the hole was closed (the loop round both records); the turn's two special points are on it, half a round apart, and the cell is made about one of them.
For each wave: its share within a distance r of the ring, beside the share of the volume; and the numbers of the tables.   where_they_sit.py RUN sign_a sign_b"""
import sys, json
sys.path.insert(0, "..")
import numpy as np, one_alone as O
rows = json.load(open("../../sm_M136_B2122/rows.json"))
for r, (X, sg) in rows.items(): O.FOUND.setdefault(r, ([complex(*z) for z in X], tuple(sg)))
run, chi = sys.argv[1], (int(sys.argv[2]), int(sys.argv[3])); lmax = int(sys.argv[4]) if len(sys.argv) > 4 else 13; ETA = O.ETA
assert O.after(run, chi) == chi
X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); G, A, B, _, _ = O.turn(run, X, sg); P = D["P"]; Pi = ETA @ P.T @ ETA
R = Pi @ O.lorentz(A @ B @ np.linalg.inv(A) @ np.linalg.inv(B)) @ P; w, v = np.linalg.eig(R); i = int(np.argmax(np.abs(w))); ell = float(np.log(np.abs(w[i]))); x = float(np.degrees(np.arccos(np.clip((np.trace(R) - 2 * np.cosh(ell)) / 2, -1, 1)))); a, b = v[:, i].real, v[:, int(np.argmin(np.abs(w)))].real
a, b = a / a[0], b / b[0]; m = a + b; m /= np.sqrt(m @ ETA @ m); u = a - b; u /= np.sqrt(-(u @ ETA @ u)); off = np.arccosh(max(1, m[0]))      # the axis: m, the point of it nearest to the middle, and its direction u
n = 24000; Y = O.inner_points(D, n, 9); vol = O.volume(D, 200000)[0]; E = O.frames(Y)
near = [(np.eye(4))] + [g for g, _ in D["group"] if g[0, 0] < np.cosh(2 * D["radius"] + .3)]; far = np.full(len(Y), 9e9)
for g in near:
    gm, gu = g @ m, g @ u; c = Y @ ETA @ gm; s = -(Y @ ETA @ gu); far = np.minimum(far, np.sqrt(np.maximum(c * c - s * s, 1)))       # cosh of the distance from that line
far = np.arccosh(far); size = np.ones(len(Y)) / np.sqrt(len(Y)); step = O.field(D, O.solve(D, chi, 0, lmax)[0][:, :1], Y, 0, 1, lmax); step = np.einsum("pmj,pma->paj", step, E); bend = lambda c: (lambda C, d, l0: (np.einsum("pmnj,pma,pnb->pabj", O.field(D, C[:, :2], Y, 3, 2, lmax), E, E), d[:4]))(*O.solve(D, c, 3, lmax))
(b0, d0), (b1, d1) = bend((0, 0)), bend(chi)
def unit(F): F = F.reshape(len(F), -1, F.shape[-1]); g = np.einsum("pin,pim->nm", F, F); w, v = np.linalg.eigh(g); return F @ (v / np.sqrt(w))
step, b0, b1 = unit(step), unit(b0), unit(b1); cuts = [.3, .5, .75, 1., 1.25, 1.5]; share = lambda f: [float((f * (far < r)).sum()) for r in cuts]; one = share(np.ones(len(Y)) / len(Y))
# the most localised combination of the two bendings: eigenvalues of the share within .75
def two(F, r): g = np.einsum("pin,pim,p->nm", F, F, (far < r).astype(float)); return np.linalg.eigvalsh(g)[::-1]
sym = lambda F: F.reshape(len(F), 3, 3, -1); s = step[:, :, 0] * np.sqrt(len(Y)); b0, b1 = sym(b0) * np.sqrt(len(Y)), sym(b1) * np.sqrt(len(Y)); p = np.einsum("pi,pj,pijk->k", s, s, b0) / len(Y)      # step, step and a bending without the sign
lev = O.lev; q = np.einsum("pijk,pj,pil->kl", b1, s, np.einsum("ijk,pj,pklm->pilm", lev, s, b0).reshape(len(Y), 9, 2)[:, :3] * 0) if False else None
c1 = np.einsum("pijm,pjkn,pi,pk->mn", b1, b0, s, s * 0 + 1) * 0 if False else np.einsum("pijm,pijn,pk,pk->mn", b1, b0, s, s) * 0
out = dict(run=run, sign="%d%d" % chi, vol=vol, ell=ell, turning=x, off=off, cuts=cuts, volume=one, step=share((step ** 2).reshape(len(Y), -1).sum(1)), b0=[two(b0.reshape(len(Y), 9, 2) / np.sqrt(len(Y)), r).tolist() for r in cuts], b1=[two(b1.reshape(len(Y), 9, 2) / np.sqrt(len(Y)), r).tolist() for r in cuts], closing=[d0.tolist(), d1.tolist()], p=p.tolist(), far=float(far.max()))
json.dump(out, open("sit_%s_%d%d.json" % (run, *chi), "w")); f = lambda v: " ".join("%.2f" % z for z in v)
print("%-10s sign %d%d  volume %6.3f  ring %.4f turning %6.1f (off the middle %.0e; farthest place from it %.2f) | within %s of the ring: volume %s | step %s | bendings %s ; %s | with the sign %s ; %s | closings %.4f %.4f, next %.3f %.3f" % (run, *chi, vol, ell, x, off, far.max(), f(cuts), f(one), f(out["step"]), f([z[0] for z in out["b0"]]), f([z[1] for z in out["b0"]]), f([z[0] for z in out["b1"]]), f([z[1] for z in out["b1"]]), d0[1], d1[1], d0[2], d1[2]), flush=True)
