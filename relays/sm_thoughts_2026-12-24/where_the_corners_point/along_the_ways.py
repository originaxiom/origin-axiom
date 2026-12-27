"""WHERE_THE_CORNERS_POINT.md: how much each bending with the sign pulls along the short closed ways, times how much the closed step goes along them; and its angle to C p, the row of the closed step seen through the block of the bendings.
python3 along_the_ways.py RUN ..."""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, ".."), os.path.join(H, "..", "another_road")]
import one_alone as O, another_road as R, where_the_sign_is_heard as W
ETA = O.ETA
def back(D, x, t):
    """the place x and direction t taken into the cell by the motions of the faces; with the record of what was used"""
    F = [(ETA @ L.T @ ETA, np.array(e)) for L, e in D["elems"]]; rec = np.zeros(2, int)
    for _ in range(400):
        c = [(g @ x)[0] for g, _ in F]; j = int(np.argmin(c))
        if c[j] >= x[0] - 1e-10: return x, t, rec
        x, t, rec = F[j][0] @ x, F[j][0] @ t, rec + F[j][1]
    raise RuntimeError
def look(run, longest=.85, lmax=15, many=32):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); D["vol"] = 1.; P, w = R.places(D); w = w / w.sum(); E = O.frames(P); t0 = O.trace(run); rad = D["radius"]; G, rec = W.ball(D, 2 * np.arcsinh(np.sqrt(np.sinh(longest / 2) ** 2 * np.cosh(rad) ** 2 + np.sinh(rad) ** 2)), t0); G, rec = G[1:], rec[1:]
    tr1 = np.einsum("nii->n", G) / 2; tr2 = np.einsum("nij,nji->n", G, G) / 2; s = np.sqrt(np.maximum(2 * (tr2 + 2) / 2 - tr1 ** 2, 0)); ch, cs = (tr1 + s) / 2, np.clip((tr1 - s) / 2, -1, 1); l = np.arccosh(np.maximum(ch, 1)); k = (l <= longest) & (l > 1e-3); G, rec, l, cs = G[k], rec[k], l[k], cs[k]
    for chi in ((0, 1), (1, 0), (1, 1)):
        if O.after(run, chi) != chi: continue
        U = lambda f: (lambda x, v: v / np.sqrt(x))(*np.linalg.eigh(np.einsum("p,pin,pim->nm", w, f.reshape(len(f), -1, f.shape[-1]), f.reshape(len(f), -1, f.shape[-1]))))
        FA, FB, Fw = O.solve(D, chi, 3, lmax)[0][:, :2], O.solve(D, (0, 0), 3, lmax)[0][:, :2], O.solve(D, chi, 0, lmax)[0][:, :1]; ten = lambda C: np.einsum("pmnj,pma,pnb->pabj", O.field(D, C, P, 3, 2, lmax), E, E); a, b, st = ten(FA), ten(FB), np.einsum("pmj,pma->paj", O.field(D, Fw, P, 0, 1, lmax), E); NA, NB, Nw = U(a), U(b), U(st); a, b, st = a @ NA, b @ NB, (st @ Nw)[..., 0]
        p = np.einsum("p,pabj,pa,pb->j", w, b, st, st); C = np.einsum("p,abc,padi,pdbj,pc->ij", w, O.lev, a, b, st); Cp = C @ p; u, x, vt = np.linalg.svd(C); Cp = Cp / np.linalg.norm(Cp); perp = np.array([-Cp[1], Cp[0]]); light = u[:, 1] * np.sign(u[:, 1] @ Cp); perp = perp * np.sign(perp @ light);                    # from C p through the block's light direction is plus
        ang = lambda v: np.degrees(np.arctan2(v @ perp, v @ Cp) if v @ Cp >= 0 else np.arctan2(-v @ perp, -v @ Cp)); seen = {}; tot = np.zeros(2); rows = []
        for g, r, ll, c in sorted(zip(G, rec, l, cs), key=lambda z: z[2]):
            ev, V = np.linalg.eig(g); i, j = int(np.argmax(ev.real)), int(np.argmin(np.where(np.abs(ev.imag) < 1e-9, ev.real, 9))); n1, n2 = V[:, i].real, V[:, j].real; n1, n2 = n1 * np.sign(n1[0]), n2 * np.sign(n2[0]); q = 2 * n1 @ ETA @ n2; n1, n2 = n1 / np.sqrt(q), n2 / np.sqrt(q); mid = .5 * np.log(n2[0] / n1[0])                      # the way: e^s n1 + e^-s n2, nearest to the middle at s = mid
            near = np.exp(mid) * n1 + np.exp(-mid) * n2
            if near[0] > np.cosh(rad) * 1.0001: continue
            ss = mid + (np.arange(many) + .5) / many * ll; pts, tan, sign = [], [], []
            for z in ss: xx = np.exp(z) * n1 + np.exp(-z) * n2; tt = np.exp(z) * n1 - np.exp(-z) * n2; y, tt, rr = back(D, xx, tt); pts.append(y); tan.append(tt); sign.append(-1. if (rr @ np.array(chi)) % 2 else 1.)
            pts, tan, sign = np.array(pts), np.array(tan), np.array(sign); At = np.einsum("pmnj,pm,pn->pj", O.field(D, FA, pts, 3, 2, lmax), tan, tan) @ NA * sign[:, None]; wt = np.einsum("pmj,pm->pj", O.field(D, Fw, pts, 0, 1, lmax), tan)[:, 0] * Nw[0, 0] * sign; al = (At * wt[:, None]).mean(0); key = (round(ll, 3), int(r @ np.array(chi)) % 2, tuple(np.round(np.outer(al, al).ravel(), 3)))
            if key in seen: continue
            seen[key] = 1; rows.append((ll, "with the sign" if (r @ np.array(chi)) % 2 else "without", al, c))
        mean = lambda f: np.abs(f).mean(); print("%s, %d%d | C p lies %.0f degrees from the block's light direction" % (run, *chi, np.degrees(np.arccos(min(1, abs(Cp @ u[:, 1]))))), flush=True)
        for ll, nm, al, c in rows[:9]: weight = 1 / (ll * ll * (np.cosh(ll) - c)); print("     way %.3f %-13s alpha %.3f long, %+4.0f degrees from C p (through the light direction +)" % (ll, nm, np.linalg.norm(al), ang(al)))
        for nm in ("without", "with the sign", ""): M = sum((np.outer(al, al) / (ll * ll * (np.cosh(ll) - c)) for ll, n_, al, c in rows if nm in n_ and (nm != "without" or n_ == "without")), np.zeros((2, 2))); v = np.linalg.eigh(M)[1][:, 1]; print("     all ways up to %.1f %s: main direction %+4.0f degrees" % (longest, nm or "together", ang(v)))
if __name__ == "__main__":
    for r in sys.argv[1:]: look(r)
