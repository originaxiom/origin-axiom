#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0016: an own recomputation, sharing nothing with the producer's code.
From the card's definitions: Y_f[a, b] = Tr(sigma_a H_f sigma_b M_f)/2 (a, b = 1, 2, 3, Pauli matrices), M_u, M_d complex
2 x 2 channels, h a complex 3-vector; rho = max over f of s2/s1 of Y_f; r = |h.h|/|h|^2, t = r/(1 + sqrt(1 - r^2));
s_L = |det[r_u, r_d]| for the top right singular vectors of M_u, M_d; a = |<u_u|u_d>| for the top left singular vectors of
Y_u, Y_d; S and F as on the card. Reading (i): H_u = conj(h).sigma, H_d = h.sigma; (ii): H_u = H_d = h.sigma.
This seat's own sampler (seed 4242, its own modes), then an adversarial search: random restarts of a Nelder-Mead
minimisation of rho - F over the 22 real parameters.
    python3 relays/claims/banking/q0016_own.py                 the decisive run
    python3 relays/claims/banking/q0016_own.py --plant-4f      the failing control: the floor 4F in place of F in
                                                               reading (i), which must be violated
Exit 0 when reading (i) has no violation and reading (ii) has some, both by sampling and by the search; 1 otherwise."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits (M71 point 4)"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
import numpy as np
from scipy.optimize import minimize

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-4f"]):
    print("usage: no argument, or --plant-4f"); sys.exit(2)
K = 4.0 if ARGS == ["--plant-4f"] else 1.0
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]


def hs(h):
    return sum(h[i] * SIG[i] for i in range(3))


def yuk(H, M):
    return np.array([[np.trace(SIG[a] @ H @ SIG[b] @ M) / 2 for b in range(3)] for a in range(3)])


def floor(t, S):
    if t <= S / (2 * (1 + S)):
        return S * S / (2 * (1 + 2 * S))
    if t <= S:
        return S * t / (1 + 2 * t)
    return t * t / (1 + 2 * t)


def margin(h, Mu, Md, reading):
    Hd = hs(h)
    Hu = hs(np.conj(h)) if reading == 1 else Hd
    Yu, Yd = yuk(Hu, Mu), yuk(Hd, Md)
    U1, s1, _ = np.linalg.svd(Yu); U2, s2, _ = np.linalg.svd(Yd)
    if s1[0] < 1e-14 or s2[0] < 1e-14:
        return None
    rho = max(s1[1] / s1[0], s2[1] / s2[0])
    r = abs(h @ h) / np.vdot(h, h).real
    r = min(r, 1.0)
    t = r / (1 + np.sqrt(1 - r * r))
    _, _, Vu = np.linalg.svd(Mu); _, _, Vd = np.linalg.svd(Md)
    ru, rd = Vu[0].conj(), Vd[0].conj()                    # top right singular vectors
    sL = abs(ru[0] * rd[1] - ru[1] * rd[0])
    a = abs(np.vdot(U1[:, 0], U2[:, 0]))
    th = np.arccos(min(1.0, (1 + sL) / (3 - sL))) - np.arccos(min(1.0, a))
    S = np.sin(max(0.0, th) / 2)
    F = floor(t, S)
    return rho - K * F, (rho, K * F, t, a)


def cpx(rng, *shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def draw(rng, mode):
    h, Mu, Md = cpx(rng, 3), cpx(rng, 2, 2), cpx(rng, 2, 2)
    eps = 10 ** rng.uniform(-4, -0.5)
    if mode == 1:                                           # nearly null Higgs: h.h near 0
        x = rng.normal(size=3); y = rng.normal(size=3); y -= (y @ x) / (x @ x) * x; y *= np.linalg.norm(x) / np.linalg.norm(y)
        h = x + 1j * y + eps * cpx(rng, 3)
    elif mode == 2:                                         # nearly real Higgs
        h = np.exp(1j * rng.uniform(0, 2 * np.pi)) * (rng.normal(size=3) + eps * 1j * rng.normal(size=3))
    elif mode == 3:                                         # nearly rank-one channels
        Mu = np.outer(cpx(rng, 2), cpx(rng, 2)) + eps * cpx(rng, 2, 2)
        Md = np.outer(cpx(rng, 2), cpx(rng, 2)) + eps * cpx(rng, 2, 2)
    elif mode == 4:                                         # equal top right vectors
        w = cpx(rng, 2)
        Mu = np.outer(cpx(rng, 2), w) + eps * cpx(rng, 2, 2); Md = np.outer(cpx(rng, 2), w) + eps * cpx(rng, 2, 2)
    elif mode == 5:                                         # orthogonal top right vectors
        w = cpx(rng, 2); wp = np.array([-np.conj(w[1]), np.conj(w[0])])
        Mu = np.outer(cpx(rng, 2), w) + eps * cpx(rng, 2, 2); Md = np.outer(cpx(rng, 2), wp) + eps * cpx(rng, 2, 2)
    return h, Mu, Md


def unpack(p):
    c = p[:11] + 1j * p[11:]
    return c[:3], c[3:7].reshape(2, 2), c[7:].reshape(2, 2)


def pack(h, Mu, Md):
    c = np.concatenate([h, Mu.ravel(), Md.ravel()])
    return np.concatenate([c.real, c.imag])


ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False

TRIALS = 30000
for reading in (1, 2):
    rng = np.random.default_rng(4242 + reading)
    viol, best = 0, (np.inf, None)
    for k in range(TRIALS):
        out = margin(*draw(rng, k % 6), reading)
        if out is None:
            continue
        m, info = out
        viol += m < -1e-9
        if m < best[0]:
            best = (m, info)
    rngs = np.random.default_rng(99 + reading)
    sbest = (np.inf, None)
    for rs in range(60):
        x0 = pack(*draw(rngs, rs % 6))
        f = lambda p: (margin(*unpack(p), reading) or (1.0,))[0]
        res = minimize(f, x0, method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-10, "fatol": 1e-12})
        out = margin(*unpack(res.x), reading)
        if out is not None and out[0] < sbest[0]:
            sbest = out
    qbest = (np.inf, None)
    for rs in range(60):
        x0 = pack(*draw(rngs, rs % 6))
        def g(p):
            out = margin(*unpack(p), reading)
            if out is None or out[1][1] < 1e-6:
                return 10.0
            return out[1][0] / out[1][1]
        res = minimize(g, x0, method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-10, "fatol": 1e-12})
        out = margin(*unpack(res.x), reading)
        if out is not None and out[1][1] >= 1e-6 and out[1][0] / out[1][1] < qbest[0]:
            qbest = (out[1][0] / out[1][1], out[1])
    name = "(i) H_u = conj(h).sigma, H_d = h.sigma" if reading == 1 else "(ii) H_u = H_d = h.sigma"
    want_none = reading == 1
    print("DECISIVE: %s: sampled %d, violations %d, least margin %.3e at (rho, F, t, |V33|) = %s" % (
        name, TRIALS, viol, best[0], tuple(round(float(v), 6) for v in best[1])))
    print("DECISIVE: %s: adversarial search, 60 restarts: least margin at or above -1e-9 %s, below -1e-3 %s" % (
        name, bool(sbest[0] >= -1e-9), bool(sbest[0] < -1e-3)))
    print("DECISIVE: %s: adversarial search on rho / F where F >= 1e-6, 60 restarts: least ratio at or above 1 - 1e-7 %s, "
          "below 0.5 %s" % (name, bool(qbest[0] >= 1 - 1e-7), bool(qbest[0] < 0.5)))
    if want_none:
        good = viol == 0 and sbest[0] >= -1e-9 and qbest[0] >= 1 - 1e-7
    else:
        good = viol > 0 and sbest[0] < -1e-9 and qbest[0] < 1
    show("%s: %s" % (name, "no violation, as claimed" if want_none else "violations found, as claimed"), good, good)
sys.exit(0 if ok else 1)
