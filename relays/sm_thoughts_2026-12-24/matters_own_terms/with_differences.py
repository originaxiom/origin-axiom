"""MATTERS_OWN_TERMS.md: the letter's wave moved, the bendings light: does a law along the history with two differences, or with four, still give the block of the bendings changed over as minus itself?
By hand: yes, with any even number. A moved letter has waves of two sorts. The one without divergence joins with two light bendings in one way only (ONE_WAY.md), and that way changes its sign; the gradient f joins as f A B, which does not change its sign, but asks for an odd number of differences, and the turn lets only an even number through.
Here on the histories' own waves, for the light letter and for a moved one, B w: its sign is right and it is no light wave. Control: one difference, A B div, with a letter that the turn does not let through, the gradient of f = A B.     python3 with_differences.py RUN chi ..."""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, ".."), os.path.join(H, "..", "another_road")]
import one_alone as O, another_road as R
lev = O.lev; h = 1e-2
def study(run, chi, lmax=15):
    X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = R.clean(O.cell(run, X, sg)); P, w = R.places(D, 16, 32, 7); w = w / w.sum(); E = O.frames(P)
    CA, CB, Cw = O.solve(D, chi, 3, lmax)[0][:, :2], O.solve(D, (0, 0), 3, lmax)[0][:, :2], O.solve(D, chi, 0, lmax)[0][:, :1]
    def waves(Z, F): ten = lambda C: np.einsum("pmnj,pma,pnb->pabj", O.field(D, C, Z, 3, 2, lmax), F, F, optimize=True); return ten(CA), ten(CB), np.einsum("pmj,pma->paj", O.field(D, Cw, Z, 0, 1, lmax), F)[..., 0]
    def moved(k, r):                                                                  # a step r along direction k, the frame carried along
        Z = np.cosh(r) * P + np.sinh(r) * E[:, :, k]; F = E.copy(); F[:, :, k] = np.sinh(r) * P + np.cosh(r) * E[:, :, k]; return Z, F
    here = waves(P, E); n = [1 / np.sqrt(np.einsum("p,p...->...", w, (np.abs(here[i]) ** 2).reshape(len(P), -1, here[i].shape[-1] if i < 2 else 1).sum(1)).mean()) for i in range(3)]
    def fields(Z, F): a, b, st = waves(Z, F); return a * n[0], b * n[1], st * n[2]
    V = lambda q: np.einsum("pab,pb->pa", q[1][..., 0], q[2])                         # B w: it has the right sign, and is no light wave
    a, b, st = fields(P, E); near = [[fields(*moved(k, r)) for r in (h, -h)] for k in range(3)]; d = lambda i: np.stack([(near[k][0][i] - near[k][1][i]) / (2 * h) for k in range(3)], 1); dA, dB, dw = d(0), d(1), d(2)                      # p, direction, a, b, j
    tr = max(np.abs(np.einsum("paabj->pbj", x)).max() / np.abs(x).max() for x in (dA, dB)); cu = max(np.abs(np.einsum("cka,pkabj->pcbj", lev, x)).max() / np.abs(x).max() for x in (dA, dB)); print("%s, %d%d | the waves are light: divergence %.0e, curl %.0e of their differences" % (run, *chi, tr, cu), flush=True)
    phis = {"the light letter": (st, dw), "B w": (V((a, b, st)), np.stack([(V(near[k][0]) - V(near[k][1])) / (2 * h) for k in range(3)], 1))}; I = lambda s, *t: np.einsum("p," + s, w, *t, optimize=True); bw = phis["B w"][1]; curl, div = np.sqrt(I("pc,pc->", *[np.einsum("cka,pka->pc", lev, bw)] * 2)), np.sqrt(I("p,p->", *[np.einsum("pkk->p", bw)] * 2))
    print("     B w: curl %.2f, divergence %.2f, size %.2f" % (curl, div, np.sqrt(I("pa,pa->", phis["B w"][0], phis["B w"][0]))))
    for name, (ph, dph) in phis.items():
        s_ = np.sqrt(I("pa,pa->", ph, ph)); ph, dph = ph / s_, dph / s_; none = I("abc,padi,pdbj,pc->ij", lev, a, b, ph); t2, t3 = I("abc,pkadi,pdbj,pkc->ij", lev, dA, b, dph), I("abc,padi,pkdbj,pkc->ij", lev, a, dB, dph); big = max(np.abs(t2).max(), np.abs(t3).max(), 1e-3)
        # four differences: (D D A)(D B) D phi and changed over; what the order of the differences leaves is the curving's: [Dk, Dl] A = - (d_ka A_lb - d_la A_kb + d_kb A_al - d_lb A_ak)
        com = lambda T: -(np.einsum("ka,pldj->pkladj", np.eye(3), T) - np.einsum("la,pkdj->pkladj", np.eye(3), T) + np.einsum("kd,palj->pkladj", np.eye(3), T) - np.einsum("ld,pakj->pkladj", np.eye(3), T)); four = I("abc,pkladi,pkdbj,plc->ij", lev, com(a), dB, dph) - I("abc,pkadi,pkldbj,plc->ij", lev, dA, com(b), dph)
        print("     %-17s block without differences %.3f | with two, on A %.3f, on B %.3f, *what is not minus itself* %.4f | with four %.3f" % (name, np.abs(none).max(), np.abs(t2).max(), np.abs(t3).max(), np.abs(t2 - t3).max(), np.abs(four).max()), flush=True)
    lap = 2 * np.einsum("pkab,pkab->p", dA[..., 0], dB[..., 0]) - 6 * np.einsum("pab,pab->p", a[..., 0], b[..., 0]); gr = np.einsum("pkab,pab->pk", dA[..., 0], b[..., 0]) + np.einsum("pab,pkab->pk", a[..., 0], dB[..., 0]); print("     control, one difference and a letter that the turn does not let through: %.3f" % (np.abs(I("pabi,pabj,p->ij", a, b, lap)).max() / np.sqrt(I("pk,pk->", gr, gr))))
if __name__ == "__main__":
    for j in range(1, len(sys.argv), 2): study(sys.argv[j], tuple(int(x) for x in sys.argv[j + 1]))
