#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0089. Riley's m004 holonomy and its longitude at the cusp tau_c = 2 i sqrt 3; the theta basis psi_j
and the Szego kernel there; the imaginary-axis wall; the Galois-signed readout Y_u, Y_d, Y_e with its ranks, singular ratios, lepton-down
split and Jarlskog J; the F_3-averaged ratios. mpmath and the standard library. (The Szego kernel's overall constant depends on the
theta_1' convention; every quantity decided here is invariant under it.)

    python3 relays/claims/banking/code/sm2_Q0089_cusp.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0089_cusp.py --control  # the Jacobi-Heisenberg phase dropped (J_H the plain shift): the readout values must fail
"""
import sys
import mpmath as mp
CONTROL = "--control" in sys.argv
mp.mp.dps = 50
ok = {}
w = mp.exp(2j * mp.pi / 3)
M = lambda rows: mp.matrix(rows)
a = M([[1, 1], [0, 1]]); b = M([[1, 0], [-w, 1]])
ai, bi = mp.inverse(a), mp.inverse(b)
riley = mp.norm(a * bi * ai * b * a - b * a * bi * ai * b) < mp.mpf(10) ** -40
l = b * ai * bi * a * a * bi * ai * b
lw = M([[-1, -2 - 4 * w], [0, -1]])
comm = mp.norm(a * l - l * a)
tau = 2 + 4 * w
print("DECISIVE: Riley's relation %s; l = [[-1, -2 - 4w], [0, -1]] %s; [a, l] = I %s; tau_c = 2 + 4w = %s, tau_c^2 = %s"
      % (riley, mp.norm(l - lw) < 1e-40, comm < 1e-40, mp.nstr(tau, 12), mp.nstr(tau ** 2, 12)))
ok["holonomy"] = riley and mp.norm(l - lw) < 1e-40 and comm < 1e-40 and abs(tau ** 2 + 12) < 1e-40
q = mp.exp(1j * mp.pi * tau)
th1 = lambda z: mp.jtheta(1, mp.pi * z, q)
th1p0 = mp.pi * mp.jtheta(1, 0, q, 1)
S = lambda z, p: th1p0 * th1(z + p) / (2 * mp.pi * th1(z) * th1(p))
psi = lambda j, z: mp.fsum(mp.exp(1j * mp.pi * (3 * tau) * (n + mp.mpf(j) / 3) ** 2 + 2j * mp.pi * (3 * n + j) * z) for n in range(-10, 11))
def herm(Y): return Y * Y.H
def J_of(Hu, Hd):
    eu, Uu = mp.eighe(Hu); ed, Ud = mp.eighe(Hd)
    ou = sorted(range(3), key=lambda i: eu[i]); od = sorted(range(3), key=lambda i: ed[i])
    Uu = mp.matrix([[Uu[r, c] for c in ou] for r in range(3)]); Ud = mp.matrix([[Ud[r, c] for c in od] for r in range(3)])
    V = Uu.H * Ud
    return mp.im(V[0, 0] * V[1, 1] * mp.conj(V[0, 1]) * mp.conj(V[1, 0]))
def detcp(Hu, Hd): return mp.det(-1j * (Hu * Hd - Hd * Hu))
def svr(Y):
    s = sorted(mp.svd_c(Y, compute_uv=False)); return s[0] / s[-1], sum(1 for x in s if x > mp.mpf(10) ** -30)
# the imaginary-axis wall
zim = [(k + 1) * tau / 6 for k in range(3)]
Yu_w = mp.matrix([[psi(j, zim[k]) * S(-zim[k] + tau / 4, tau / 6) for k in range(3)] for j in range(3)])
Yd_w = mp.matrix([[psi(j, zim[k]) * S(zim[k] + tau / 4, tau / 6) for k in range(3)] for j in range(3)])
wall = abs(detcp(herm(Yu_w), herm(Yd_w)))
print("DECISIVE: imaginary-axis wall |det(-i [H_u, H_d])| = %s" % mp.nstr(wall, 3))
ok["wall"] = wall < mp.mpf(10) ** -40
def readout(s):
    p6 = mp.mpf(s) / 6 + tau / 6
    z = [mp.mpf(s) * k / 3 + (k + 1) * tau / 6 for k in range(3)]
    Psi = mp.matrix([[psi(j, z[k]) for k in range(3)] for j in range(3)])
    diag = lambda vals: mp.diag(vals)
    Du = diag([S(-z[k] - mp.mpf(s) / 12, p6) for k in range(3)]); Dd = diag([S(z[k] + mp.mpf(1) / 2, p6) for k in range(3)])
    De = diag([S(z[k] + mp.mpf(s) / 6, p6) for k in range(3)])
    shift = mp.matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    JH = shift if CONTROL else mp.diag([1, mp.exp(2j * mp.pi * s / 3), mp.exp(4j * mp.pi * s / 3)]) * shift
    return Psi * Du, JH * Psi * Dd, JH * Psi * De
Y = {s: readout(s) for s in (1, -1)}
rat = {s: [svr(y) for y in Y[s]] for s in (1, -1)}
r = [x[0] for x in rat[1]]; ranks = [x[1] for x in rat[1]]
split = abs(r[2] - r[1]) / r[1]
Jp = J_of(herm(Y[1][0]), herm(Y[1][1])); Jm = J_of(herm(Y[-1][0]), herm(Y[-1][1]))
dc = detcp(herm(Y[1][0]), herm(Y[1][1]))
print("DECISIVE: s = +1: ranks %s, s3/s1 for (u, d, e) %s, lepton-down split %s; s = -1: s3/s1 %s"
      % (ranks, [mp.nstr(x, 4) for x in r], mp.nstr(split, 4), [mp.nstr(x[0], 4) for x in rat[-1]]))
print("DECISIVE: Jarlskog J(+1) = %s, J(-1) = %s, |J(+1) + J(-1)| = %s; det(-i [H_u, H_d]) at s = +1: %s"
      % (mp.nstr(Jp, 10), mp.nstr(Jm, 10), mp.nstr(abs(Jp + Jm), 3), mp.nstr(dc, 6)))
want = [mp.mpf("0.0002680"), mp.mpf("0.0004929"), mp.mpf("0.0005132")]
ok["readout"] = ranks == [3, 3, 3] and all(abs(x - y) < mp.mpf("0.0000001") for x, y in zip(r, want)) and all(x < mp.mpf(10) ** -3 for x in r) \
                and split > mp.mpf("0.04") and abs(split - mp.mpf("0.0412")) < mp.mpf("0.00005") and abs(abs(Jp) - mp.mpf("0.01145556")) < mp.mpf(10) ** -8 \
                and abs(Jp + Jm) < mp.mpf(10) ** -40
F3 = mp.matrix([[mp.exp(2j * mp.pi * x * y / 3) / mp.sqrt(3) for y in range(3)] for x in range(3)])
def avg_ratio(y):
    H = herm(y); A = (H + F3 * H * F3.H + F3 * F3 * H * (F3 * F3).H) / 3
    e = sorted(mp.re(x) for x in mp.eighe((A + A.H) / 2)[0]); return mp.sqrt(e[0] / e[-1])
avg = [avg_ratio(y) for y in Y[1]]
print("DECISIVE: H_f averaged over {I, F_3, F_3^2}: s3/s1 for (u, d, e) %s" % [mp.nstr(x, 4) for x in avg])
ok["average"] = all(abs(x - mp.mpf(v)) < mp.mpf("0.00005") for x, v in zip(avg, ("0.2013", "0.1102", "0.1102")))
print("NOT COMPUTED: the 72 pre-assembly Haar U(3)^5 trials (the card does not say where the five unitaries act)")
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
