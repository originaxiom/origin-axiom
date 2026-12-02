"""sm3 (fam1-v1-unset-06): banking recomputation for Q0147 (the curved-cusp mirror wall at tau_c = 2 i sqrt(3)), the
parts decidable from its card.

My uniformising solver (../Q0163/end_mine.py, double precision; c by the three reality conditions) and e^phi =
|u'|/Im u (conf.py); the polar quadrature nodes over the centred cell (kl.py 40 40 -> kl_nodes_40_40.npz, pinned), the
inner disk in sigma = ln(rho/r), whose deepest nodes (r below 1e-6, where r underflows) are summed in sigma; psi_j,
J_1, the Szego kernel, A_a^(s), K_R^(s), W, H and B as the card writes them (bs.py).
Plain run: DECISIVE lines, exit 0. --control builds A_a^(+1) with J_3^(-1) in place of J_3^(+1) (the mirror bit read
the wrong way); B(+1) then fails the card's value, exit 1.
"""
import sys, os, hashlib, warnings
warnings.filterwarnings("ignore")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import conf
import bs
import kl

NODES = os.path.join(HERE, "kl_nodes_40_40.npz")
NODES_SHA = "d9d51b26f28560d3"
TAU = bs.TAU
W3 = np.exp(2j * np.pi / 3)
CARD_EPHI = {1: [1.102275607927251, 0.795031802667754, 0.726056374961621],
             0: [1.102275607927251, 0.795177787694450, 0.726076557371520]}
CARD_K = {"k00": 1.311524477810308, "k11": 0.626985506236556, "k01": 0.007494857811598, "k12": 0.000075024558686}


def J3(s):
    return np.diag([1, W3 ** s, W3 ** (2 * s)]) @ bs.PC if s else bs.PC


def build(s, eph, j3=None):
    """A_a^(s) and K_R^(-1/2), with J_3 replaceable (the control and R2) and z_k shiftable (R3)"""
    A, KRm = bs.couplings(s, eph)
    if j3 is not None:
        Ji = np.linalg.inv(J3(s))
        A = [A[0], j3 @ Ji @ A[1], j3 @ Ji @ A[2]]
    return A, KRm


def build_shifted(s, U, dz):
    zk = [(s * k + (k + 1) * TAU) / 6 + dz for k in range(3)]
    Psi = np.array([[bs.psi(j, z) for z in zk] for j in range(3)])
    p = (s + TAU) / 6
    sh = ([-z - s / 12 for z in zk], [z + 0.5 for z in zk], [z + s / 6 for z in zk])
    A = [Psi @ np.diag([bs.szego(z, p) for z in sh[0]]),
         J3(s) @ Psi @ np.diag([bs.szego(z, p) for z in sh[1]]),
         J3(s) @ Psi @ np.diag([bs.szego(z, p) for z in sh[2]])]
    eph = np.array([U.density(z)[0] for z in zk])
    return A, np.diag(np.sqrt(eph))


def main(control):
    assert hashlib.sha256(open(NODES, "rb").read()).hexdigest().startswith(NODES_SHA)
    U = conf.Uni(TAU, 0.69)
    MA, MB = U.MA, U.MB
    x, y, z = np.trace(MA), np.trace(MB), np.trace(MA @ MB)
    mark = x * x + y * y + z * z - x * y * z
    card_tr = (2.13324570636365858, 5.74908397764583818, 6.13210435541854401)
    ok_c = abs(U.c - 0.6906751175680207382) < 1e-12
    ok_tr = all(abs(a - b) < 1e-10 for a, b in zip((x, y, z), card_tr)) and max(abs(x.imag), abs(y.imag), abs(z.imag)) < 1e-10
    print("DECISIVE: the end at tau_c = 2 i sqrt(3): c_star within 1e-12 of the card's: %s; the traces (x, y, z) real and "
          "within 1e-10 of the card's: %s; Markoff residual below 1e-11: %s" % (ok_c, ok_tr, abs(mark) < 1e-11))

    eph = {s: np.array([U.density((s * k + (k + 1) * TAU) / 6)[0] for k in range(3)]) for s in (1, -1, 0)}
    n_ok = sum(abs(eph[s][k] - CARD_EPHI[abs(s)][k]) < 1e-10 for s in (1, -1, 0) for k in range(3))
    print("DECISIVE: the conformal factors e^phi(z_k^(s)) within 1e-10 of the card's: %d of 9 (s = +1, -1, 0)" % n_ok)

    d = np.load(NODES)
    zq, dq, wq = d["z"], d["d"], d["w"]
    deep = np.abs(zq) < 1e-6
    gt, wt = np.polynomial.legendre.leggauss(40)
    vs, wv = 0.5 * (gt + 1), 0.5 * wt
    rr = kl.RHO * np.exp(-kl.CC * (1 / vs - 1))
    area = (dq[~deep] ** 2 * wq[~deep]).sum() + 2 * np.pi * wv[rr < 1e-6].sum() / kl.CC
    keep = (np.abs(zq) > 0) & np.isfinite(dq * wq)          # K_L's weight d w ~ r / sigma: nodes with 0 < r < 1e-6 count
    K = bs.KL(zq[keep], dq[keep], wq[keep])
    real_sym = np.abs(K.imag).max() < 1e-14 and np.abs(K - K.T).max() < 1e-14
    S2 = abs(K[1, 1] - K[2, 2]) < 1e-14 and abs(K[0, 1] - K[0, 2]) < 1e-14
    Kr = K.real
    mine = {"k00": Kr[0, 0], "k11": Kr[1, 1], "k01": abs(Kr[0, 1]), "k12": abs(Kr[1, 2])}
    nK = sum(abs(mine[k] - CARD_K[k]) < 1e-9 for k in CARD_K)
    print("DECISIVE: Gauss-Bonnet area within 1e-10 of 2 pi: %s; K_L real symmetric to 1e-14: %s, S_2 (1 <-> 2) invariant "
          "to 1e-14: %s; k00, k11, k01, k12 within 1e-9 of the card's: %d of 4" % (abs(area - 2 * np.pi) < 1e-10, real_sym, S2, nK))
    comm = np.linalg.norm(Kr @ J3(1) - J3(1) @ Kr)
    print("DECISIVE: cond(K_L) = %.8f (> 2: %s), ||[K_L, J_3^(+1)]||_F = %.8f; both within 1e-8 of the card's: %s"
          % (np.linalg.cond(Kr), np.linalg.cond(Kr) > 2, comm,
             abs(np.linalg.cond(Kr) - 2.092352908) < 1e-8 and abs(comm - 0.968375551) < 1e-8))

    def B(A, KRm):
        H = bs.Hs(Kr, A, KRm)
        return bs.B_of(H[0], H[1]), H
    Ap, Rp = build(1, eph[1], j3=J3(-1) if control else None)
    Am, Rm = build(-1, eph[-1])
    A0, R0 = build(0, eph[0])
    bp, Hp = B(Ap, Rp)
    bm, Hm = B(Am, Rm)
    b0, H0 = B(A0, R0)
    ok_b = abs(bp / 2.03839384e-4 - 1) < 1e-8
    # exact zeros: with K_L real, A^(0) is real up to a global phase (z_k^(0) on the imaginary axis, Re p^(0) = 1/2,
    # J_3^(0) = P_cyc) and A^(-1) = -conj A^(+1) (the Szego ratio is odd under w -> -conj w); so H^(0) and
    # H^(+1) + H^(-1) are real symmetric, their eigenvectors real, and B = Im(real) = 0 exactly
    real0 = max(np.abs(h.imag).max() / np.abs(h).max() for h in H0) < 1e-13
    conj_pm = max(np.abs(a - np.conj(b)).max() / np.abs(a).max() for a, b in zip(Hm, Hp)) < 1e-13
    print("DECISIVE: B(+1) within a relative 1e-8 of the card's 2.03839384e-4: %s; |B(+1) + B(-1)| below 1e-13: %s; "
          "H^(0) real and H^(-1) = conj H^(+1) to 1e-13, so B(0) and the mirror-even pair vanish exactly: %s"
          % (ok_b, abs(bp + bm) < 1e-13, real0 and conj_pm))

    b2, _ = B(*build(1, eph[1], j3=bs.PC))
    b3, _ = B(*build_shifted(1, U, TAU / 12))
    print("DECISIVE: replacement toggles, B at R2 (q_twist 0) %.5e, at R3 (z_k + tau_c/12) %.5e, at R4 (s = 0) 0 exactly; "
          "R1 (tau_c -> 2 i) not computed" % (b2, b3))
    print("DECISIVE: not decidable from the card or its named premises: the 72 deterministic non-unitary GL(3, C)^4 "
          "transformations, the transport-invariant Rayleigh ratios on one fixed section triplet and their > 17% shift, "
          "and what makes a replacement choice active; the card is returned")
    return ok_b


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
