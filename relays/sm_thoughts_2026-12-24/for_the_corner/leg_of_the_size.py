"""WHAT_SOMEBODY_NEEDS_FOR_THE_CORNER.md, a second road for the largest piece of the force's corner: the leg of the size, with the part of the force that goes along the space.  Places at random, matter by its heat kernel on hyperbolic space (label 1/2: a function and a one-form, D (f, v) = (div v, grad f + i curl v)), the force by the kernel of true one-forms, summed over the closed ways, those that turn space over as well.  No wave of matter or of the force is used; the light ones and U = (the inverse of the cost) of (bending with the sign) x step come from the_letter_goes_round_again/on_the_leg.py, prep.
R(T) for a leg of weight one, over |p|:  python3 leg_of_the_size.py RUN chi prep.npz T [samples] [seed]"""
import os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, "..", d) for d in ("the_letter_goes_round_again", "the_letter_goes_round", "the_letters_weight")]
import goes_round as G
from goes_round import O, ETA, frames, powers, lev, W_
from on_the_leg import cell, moves, inv
TURN = np.diag([1., -1, -1, -1]); Mb = np.zeros((3, 4, 4), complex)                                 # sigma_b on (function, one-form)
for b in range(3): Mb[b, 0, 1 + b] = Mb[b, 1 + b, 0] = 1; Mb[b, 1:, 1:] = 1j * lev[b].T               # sigma_b sigma_c = delta + i eps_bcd sigma_d: row d, column c
def leg(run, chi, src, T, N, seed, h=2e-3):
    D = cell(run); z_ = np.load(src); vol, inner, cu, C, p_, d2 = (z_[k] for k in ("vol", "inner", "cu", "C", "p", "d2")); d2 = int(d2); Gm, rec = moves(D, chi); rng = np.random.default_rng(seed); x = inner[rng.integers(0, len(inner) - 700, N)]; E = frames(x); f = np.clip(rng.uniform(size=N), 2e-3, 1 - 2e-3); s, t = f * T, (1 - f) * T
    r3 = rng.normal(size=(N, 3)) * np.sqrt(2 * s)[:, None]; r = np.maximum(np.linalg.norm(r3, axis=1), 5e-3); n = r3 / np.linalg.norm(r3, axis=1)[:, None]; en = np.einsum("pma,pa->pm", E, n); z = np.cosh(r)[:, None] * x + np.sinh(r)[:, None] * en; wt = (np.sinh(r) / r) ** 2 * (4 * np.pi * s) ** 1.5 * np.exp(r * r / (4 * s)); z0, g, sz = G.home(D, Gm, rec, z); Ez0 = frames(z0); Ez = inv(g) @ Ez0; away = np.sinh(r)[:, None] * x + np.cosh(r)[:, None] * en; dot = lambda u, F: -np.einsum("pm,mn,pna->pa", u, ETA, F)
    # the motion at x on what spreads from z (as in on_the_leg.py)
    k = G.scalar(s, r); dk = k * (1 / r - 1 / np.tanh(r) - r / (2 * s)); e_ = np.exp(-r * r / (4 * s)) / (2 * np.sqrt(np.pi) * s ** 1.5); Pf = -(r * e_ / np.tanh(r) - (1 - r * r / (2 * s)) * e_) / (4 * np.pi); nx, nz = -n, -dot(away, Ez); PT = G.between(E, Ez, x, z, np.ones(N), np.ones(N)); Nn = np.zeros((N, 4, 4), complex); Nn[:, 0, 1:] = dk[:, None] * nz; Nn[:, 1:, 0] = dk[:, None] * nx; Nn[:, 1:, 1:] = 1j * (Pf / np.sinh(r))[:, None, None] * np.einsum("kab,pa,pbl->pkl", lev, nx, PT)
    # D U at z, U a one-form without the sign
    U = lambda y: (powers(y, d2) @ cu).reshape(len(y), 3, 4)[:, :, 2:]; dU = np.stack([(U(np.cosh(h) * z0 + np.sinh(h) * Ez0[:, :, q]) - U(np.cosh(h) * z0 - np.sinh(h) * Ez0[:, :, q])) / (2 * h) for q in range(3)], 1); turn = np.stack([np.einsum("pma,mn,pnb->pab", -frames(np.cosh(h) * z0 + np.sinh(h) * Ez0[:, :, q]), ETA, Ez0) + np.einsum("pma,mn,pnb->pab", frames(np.cosh(h) * z0 - np.sinh(h) * Ez0[:, :, q]), ETA, Ez0) for q in range(3)], 1) / (2 * h); dU = dU + np.einsum("pqab,paj->pqbj", turn, U(z0)); DU = np.concatenate([np.einsum("pqqj->pj", dU)[:, None].astype(complex), 1j * np.einsum("kqa,pqaj->pkj", lev, dU)], 1)
    cut = min(3.4, np.sqrt(4 * T * 11)); els, er = W_.ball(D, cut + 1.8 * D["radius"], O.trace(run)); odd = (er @ np.array(chi)) % 2; Dl = np.zeros((5, N, 3, 3))
    for c in np.array_split(np.arange(N), max(1, N * len(els) // 5000000)):
        for turned in (0, 1):
            top = els @ TURN if turned else els; img = np.einsum("gmn,pn->pgm", top, z0[c]); ch = np.einsum("pm,mn,pgn->pg", x[c], ETA, img); p, q = np.nonzero(ch < np.cosh(cut)); rr = np.maximum(np.arccosh(np.maximum(ch[p, q], 1 + 1e-12)), 1e-2); a, b = G.oneform(t[c[p]], rr); W = G.between(E[c[p]], np.einsum("gmn,gna->gma", top[q], Ez0[c[p]]), x[c[p]], img[p, q], a, b); sg = sz[c[p]] * (1 - 2 * odd[q])
            same = np.zeros(len(p), bool) if turned else np.abs(img[p, q] - z[c[p]]).max(1) < 1e-6; np.add.at(Dl[2 * turned], c[p[~same]], W[~same]); np.add.at(Dl[2 * turned + 1], c[p[~same]], (W * sg[:, None, None])[~same]); np.add.at(Dl[4], c[p[same]], W[same])
    # - < sigma_a size | D e^(-s) | sigma_b D U > G_ab ; the size is the function one, sigma_a makes the one-form e_a of it
    return C, p_, -vol * np.einsum("p,pam,bmn,pnj,wpab->wpj", wt, Nn[:, 1:, :], Mb, DU, Dl, optimize=True) / np.linalg.norm(p_)
if __name__ == "__main__":
    run, chi, f, T = sys.argv[1], tuple(int(c) for c in sys.argv[2]), sys.argv[3], float(sys.argv[4]); N, seed = int(sys.argv[5]) if len(sys.argv) > 5 else 12000, int(sys.argv[6]) if len(sys.argv) > 6 else 1
    C, p, v = leg(run, chi, f, T, N, seed); u, _, vt = np.linalg.svd(C); i = int(np.argmin(np.abs(vt @ p))); al = np.array([u[:, 1 - i], u[:, i]]); v = v @ al.T; sh = lambda q: "other %+.4f%+.4fi (%.4f)  lone %+.4f%+.4fi (%.4f)" % tuple(x for k in (0, 1) for x in (q[:, k].mean().real, q[:, k].mean().imag, q[:, k].std() / len(q) ** .5))
    print("%s %s T %.3f, %d draws: |p| %.4f" % (run, sys.argv[2], T, N, np.linalg.norm(p)))
    for nm, q in (("straight back, has to be nothing", v[4]), ("without the sign, without turning space", v[0] / 2), ("without the sign, whole", (v[0] + v[2]) / 2), ("with the sign, without turning space", v[1] / 2), ("with the sign, whole", (v[1] + v[3]) / 2)): print("   %-40s %s" % (nm, sh(q)))
