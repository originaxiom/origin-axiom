#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): an independent recomputation for card Q0016 (the two-sector floor rho >= F of M3, in its two
readings). numpy and the standard library. Written from the card's definitions; my own sampler and seed.

    python3 relays/claims/banking/code/sm2_Q0016_floor.py            # readings (i) and (ii)
    python3 relays/claims/banking/code/sm2_Q0016_floor.py --control  # the floor 4F in place of F in reading (i): must fail

Y_f[a, b] = Tr(sigma_a H_f sigma_b M_f)/2 (Pauli sigma_1..3); rho the larger over f of the ratio of Y_f's second to first
singular value; r = |h.h|/|h|^2, t = r/(1 + sqrt(1 - r^2)); s_L = |r_u ^ r_d| for the top right singular vectors of M_u, M_d;
a = |<u3^u|u3^d>| for the top left singular vectors of Y_u, Y_d; S = sin(max(0, arccos((1 + s_L)/(3 - s_L)) - arccos a)/2);
F = S^2/(2(1 + 2S)) for t <= S/(2(1 + S)), S t/(1 + 2t) for t <= S, t^2/(1 + 2t) otherwise. Reading (i): H_u = conj(h).sigma,
H_d = h.sigma; (ii): H_u = H_d = h.sigma. A violation is rho < F - 1e-9. Six modes of drawing, 50 000 trials each per
reading (300 000 per reading): generic; h nearly null (h.h ~ 0); h nearly real; M nearly rank one; M_u, M_d with equal top
right vectors; with orthogonal ones.
"""
import sys
import numpy as np

CONTROL = "--control" in sys.argv
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], dtype=complex)
rng = np.random.default_rng(97531)
cg = lambda *s: rng.standard_normal(s) + 1j * rng.standard_normal(s)

def draw(mode, n):
    h = cg(n, 3); Mu = cg(n, 2, 2); Md = cg(n, 2, 2)
    e = 10.0 ** rng.uniform(-6, -1, size=(n, 1))
    if mode == "null":
        a = rng.standard_normal((n, 3)); b = rng.standard_normal((n, 3))
        b -= (np.sum(a * b, 1) / np.sum(a * a, 1))[:, None] * a
        b *= (np.linalg.norm(a, axis=1) / np.linalg.norm(b, axis=1))[:, None]
        h = a + 1j * b + e * cg(n, 3)                         # h.h = |a|^2 - |b|^2 + 2i a.b = 0, then perturbed
    elif mode == "real":
        h = rng.standard_normal((n, 3)) + 1j * e * rng.standard_normal((n, 3))
    elif mode == "rank1":
        Mu = cg(n, 2, 1) @ cg(n, 1, 2) + e[:, :, None] * cg(n, 2, 2)
        Md = cg(n, 2, 1) @ cg(n, 1, 2) + e[:, :, None] * cg(n, 2, 2)
    elif mode in ("equal", "orth"):
        V, _ = np.linalg.qr(cg(n, 2, 2))
        Uu, _ = np.linalg.qr(cg(n, 2, 2)); Ud, _ = np.linalg.qr(cg(n, 2, 2))
        su = np.sort(np.abs(rng.standard_normal((n, 2))), 1)[:, ::-1]; sd = np.sort(np.abs(rng.standard_normal((n, 2))), 1)[:, ::-1]
        Vd = V if mode == "equal" else V[:, :, ::-1]
        Mu = Uu @ (su[:, :, None] * np.conj(np.swapaxes(V, 1, 2)))
        Md = Ud @ (sd[:, :, None] * np.conj(np.swapaxes(Vd, 1, 2)))
    return h, Mu, Md

def Y(H, M):
    return 0.5 * np.einsum("aij,njk,bkl,nli->nab", SIG, H, SIG, M)

def check(reading, mode, n, factor=1.0):
    h, Mu, Md = draw(mode, n)
    Hd = np.einsum("ni,ijk->njk", h, SIG)
    Hu = np.einsum("ni,ijk->njk", np.conj(h), SIG) if reading == "i" else Hd
    Yu, Yd = Y(Hu, Mu), Y(Hd, Md)
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd)
    rho = np.maximum(su[:, 1] / su[:, 0], sd[:, 1] / sd[:, 0])
    r = np.abs(np.sum(h * h, 1)) / np.sum(np.abs(h) ** 2, 1)
    t = r / (1 + np.sqrt(np.clip(1 - r * r, 0, None)))
    _, _, Vu = np.linalg.svd(Mu); _, _, Vd = np.linalg.svd(Md)
    ru = np.conj(Vu[:, 0, :]); rd = np.conj(Vd[:, 0, :])            # top right singular vectors
    sL = np.abs(ru[:, 0] * rd[:, 1] - ru[:, 1] * rd[:, 0])
    a = np.abs(np.sum(np.conj(Uu[:, :, 0]) * Ud[:, :, 0], 1))
    S = np.sin(np.maximum(0, np.arccos(np.clip((1 + sL) / (3 - sL), -1, 1)) - np.arccos(np.clip(a, -1, 1))) / 2)
    F = np.where(t <= S / (2 * (1 + S)), S ** 2 / (2 * (1 + 2 * S)), np.where(t <= S, S * t / (1 + 2 * t), t ** 2 / (1 + 2 * t)))
    F = factor * F
    v = rho < F - 1e-9
    k = np.argmin(rho - F)
    return int(v.sum()), (float(rho[k]), float(F[k]), float(a[k]))

modes = ["generic", "null", "real", "rank1", "equal", "orth"]
if CONTROL:
    viol = sum(check("i", m, 1000, 4.0)[0] for m in modes)
    print("DECISIVE: reading (i) with the floor 4F: violations %d of 6000" % viol)
    print("RESULT: the control %s" % ("fails, as it must" if viol else "did not fail"))
    sys.exit(1)
res = {}
for rd in ("i", "ii"):
    tot, worst = 0, None
    for m in modes:
        c, w = check(rd, m, 50000)
        tot += c
        if worst is None or w[0] - w[1] < worst[0] - worst[1]: worst = w
        print("   reading (%s), %-7s: violations %d of 50000" % (rd, m, c))
    res[rd] = (tot, worst)
    print("DECISIVE: reading (%s): violations %d of 300000; closest case rho = %.4f against F = %.4f at |V33| = %.4f"
          % (rd, tot, worst[0], worst[1], worst[2]))
ok = res["i"][0] == 0 and res["ii"][0] > 0
print("RESULT: the card's claim %s" % ("holds" if ok else "does not come out"))
sys.exit(0 if ok else 1)
