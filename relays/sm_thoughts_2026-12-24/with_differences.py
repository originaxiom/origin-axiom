"""WHAT_GIVES_MASS_ON_ONE_PAGE.md, theorem C, tried on the waves themselves: terms of the law with two differences, on a curved history. If three sorts of waves can be joined in one way only, every such term is a fixed multiple of the one without differences, the same for every history. The multiples expected by hand are printed beside. No data. python3 with_differences.py [RUN]"""
import sys
import numpy as np
import one_alone as O
def tensors(D, C, X, E, lam, lmin, lmax, h=3e-3):
    """first and second changes of a closed step's number (lam 0: the step, its difference), or second and third of a bending's (lam 3: the bending, its difference), in frames"""
    f = lambda Y: O.basis(Y, lam, lmin, lmax, lam > 0) @ C; e = [np.einsum("pm->pm", E[:, :, a]) * h for a in range(3)]
    def d1(g, a): return lambda Y: (g(Y + e[a]) - g(Y - e[a])) / (2 * h)
    if lam == 0: return np.stack([d1(f, a)(X) for a in range(3)], 1), np.stack([np.stack([d1(d1(f, b), a)(X) for b in range(3)], 1) for a in range(3)], 1)
    H = np.zeros((len(X), 3, 3, C.shape[1])); T = np.zeros((len(X), 3, 3, 3, C.shape[1]))
    for a in range(3):
        for b in range(a, 3):
            H[:, a, b] = H[:, b, a] = d1(d1(f, b), a)(X)
            for c in range(b, 3):
                t = d1(d1(d1(f, c), b), a)(X)
                for q in {(a, b, c), (a, c, b), (b, a, c), (b, c, a), (c, a, b), (c, b, a)}: T[(slice(None),) + q] = t
    return H, T
run = sys.argv[1] if len(sys.argv) > 1 else "LFLFFFF"; lmax = 13; X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); D = O.cell(run, X, sg); P = O.inner_points(D, 9000, 9); E = O.frames(P); lev = O.lev
F0 = O.solve(D, (0, 0), 3, lmax)[0][:, :2]; h, dh = tensors(D, F0, P, E, 3, 2, lmax); chi = [c for c in ((0, 1), (1, 0), (1, 1)) if O.after(run, c) == c][0]; Cs = O.solve(D, chi, 0, lmax)[0][:, :1]; Fs = O.solve(D, chi, 3, lmax)[0][:, :2]
w, dw = tensors(D, Cs, P, E, 0, 1, lmax); w, dw = w[..., 0], dw[..., 0]; k, dk = tensors(D, Fs, P, E, 3, 2, lmax)
print("%s, sign %s: is the difference of the step the same read both ways, off by %.0e; is a bending's difference without a trace, off by %.0e; the step's square of differences over its square: %.3f (2 by theorem), a bending's: %.3f (3)" % (run, chi, np.abs(dw - dw.transpose(0, 2, 1)).max(), np.abs(np.einsum("paacj->pcj", dh)).max(), np.mean(np.sum(dw ** 2, (1, 2))) / np.mean(np.sum(w ** 2, 1)), np.mean(np.sum(dh[..., 0] ** 2, (1, 2, 3))) / np.mean(np.sum(h[..., 0] ** 2, (1, 2)))))
def line(name, terms, base, expect):
    v = np.array(terms).ravel(); b = np.array(base).ravel(); c = v @ b / (b @ b); print("  %-74s %+.3f times it (by hand %+g), what is left over %.3f of it" % (name, c, expect, np.linalg.norm(v - c * b) / np.linalg.norm(b)))
J = np.einsum("abc,pami,pbmj,pc->pij", lev, k, h, w).mean(0); I1 = np.einsum("abc,pnami,pbmj,pnc->pij", lev, dk, h, dw).mean(0); I2 = np.einsum("abc,pami,pnbmj,pnc->pij", lev, k, dh, dw).mean(0); I3 = np.einsum("abc,pnami,pnbmj,pc->pij", lev, dk, dh, w).mean(0)
print("a bending with the sign, a bending without, and the closed step: the term without differences, four numbers:", np.round(J.ravel(), 3))
line("differences on the first bending and the step", I1, J, 1); line("differences on the second bending and the step", I2, J, 1); line("differences on both bendings", I3, J, 2); line("what is alike when the two bendings change places", I2 - I1, J, 0)
q = np.einsum("pabj,pa,pb->pj", h, w, w).mean(0); q1 = np.einsum("pabj,pna,pnb->pj", h, dw, dw).mean(0); q2 = np.einsum("pnabj,pa,pnb->pj", dh, w, dw).mean(0)
print("the closed step twice and a bending: the term without differences, two numbers:", np.round(q, 3))
line("differences on both steps", q1, q, .5); line("differences on the bending and one step", q2, q, 1.5)
z = np.einsum("pabj,pab->pj", k, dw).mean(0); print("a bending with the sign, the size, and the closed step with one difference: %s (0 by theorem; the size of what is averaged is %.2f)" % (np.round(z, 3), np.mean(np.sqrt(np.sum(k[..., 0] ** 2, (1, 2)) * np.sum(dw ** 2, (1, 2))))))
