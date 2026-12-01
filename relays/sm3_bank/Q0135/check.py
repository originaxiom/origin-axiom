"""sm3 (fam1-v1-unset-06): banking recomputation for Q0135, the parts the card defines: E2 on the bilinear pencil
A(h, u, w) = u h^T + h u^T - (u . h) I_3 + w [h]_x (sympy for the identities, numpy for the bounds). Singular values are
taken in ascending order sigma_1 <= sigma_2 <= sigma_3 (as the card's sigma_2 sigma_3 at a zero determinant requires).
The curved block B_{0,1}^act is not defined on the card, so E1, E3, E4 are not computed. Residuals are printed as bounds
only. Plain run: DECISIVE lines, exit 0. --control plants A with + (u . h) I_3; the determinant identity and the floor
then fail and the run exits 1.
"""
import sys
import numpy as np
import sympy as sp


def bound(x):
    for n in (12, 10, 8):
        if x < 10.0 ** -n:
            return "below 1e-%d" % n
    return "above 1e-8"


def cross(h):
    return sp.Matrix([[0, -h[2], h[1]], [h[2], 0, -h[0]], [-h[1], h[0], 0]])


def A_sym(h, u, w, control):
    uh = (u.T * h)[0]
    return u * h.T + h * u.T + (1 if control else -1) * uh * sp.eye(3) + w * cross(h)


def A_num(h, u, w, control=False):
    hx = np.array([[0, -h[2], h[1]], [h[2], 0, -h[0]], [-h[1], h[0], 0]])
    return np.outer(u, h) + np.outer(h, u) + (1 if control else -1) * (u @ h) * np.eye(3) + w * hx


def main(control):
    h = sp.Matrix(sp.symbols("h0:3"))
    u = sp.Matrix(sp.symbols("u0:3"))
    w = sp.symbols("w")
    A = A_sym(h, u, w, control)
    det_ok = sp.expand(A.det() - (h.T * h)[0] * (u.T * h)[0] * ((u.T * u)[0] + w ** 2)) == 0
    S = A - w * cross(h)
    trace_ok = sp.expand((S.T * cross(h)).trace()) == 0          # S symmetric, [h]_x antisymmetric (conj taken on S)
    rng = np.random.default_rng(11)
    # the null case h . h = 0
    null_err, prod_err = 0.0, 0.0
    for _ in range(200):
        a, b = rng.normal(size=3), rng.normal(size=3)
        b = b - (b @ a) / (a @ a) * a
        b = b / np.linalg.norm(b) * np.linalg.norm(a)
        hn = a + 1j * b                      # h . h = |a|^2 - |b|^2 + 2i a.b = 0
        un = rng.normal(size=3) + 1j * rng.normal(size=3)
        wn = complex(rng.normal(), rng.normal())
        An = A_num(hn, un, wn, control)
        # A h = 0 and A^dag conj(h) = 0: A maps span{conj h, h x conj h} onto span{h, h x conj h}; the 2 x 2 block in the
        # orthonormal bases {conj h, n} -> {h, n}, n = h x conj h normalised
        nh = np.linalg.norm(hn)
        nv = np.cross(hn, np.conj(hn))
        nv = nv / np.linalg.norm(nv)
        Din = np.stack([np.conj(hn) / nh, nv], axis=1)
        Dout = np.stack([hn / nh, nv], axis=1)
        d2 = np.linalg.det(Dout.conj().T @ An @ Din)
        target = -(np.vdot(hn, hn).real) * (un @ un + wn * wn)
        null_err = max(null_err, abs(d2 - target) / abs(target), float(np.abs(An @ hn).max()))
        sv = np.sort(np.linalg.svd(An, compute_uv=False))
        prod_err = max(prod_err, abs(sv[1] * sv[2] - np.vdot(hn, hn).real * abs(un @ un + wn * wn)) / abs(target))
    # the floor, over random r, u, w
    floor = lambda r: max(0.0, (np.sqrt(1 + r) - 3 * np.sqrt(2) * np.sqrt(1 - r)) / (3 * (np.sqrt(1 + r) + np.sqrt(2) * np.sqrt(1 - r))))
    viol, tested = 0, 0
    for _ in range(20000):
        r = rng.uniform(0, 1) if rng.random() < 0.8 else rng.uniform(17 / 19, 1)
        al = 0.5 * np.arccos(r)
        hn = np.array([np.cos(al), 1j * np.sin(al), 0])
        un = rng.normal(size=3) + 1j * rng.normal(size=3)
        wn = complex(rng.normal(), rng.normal()) * rng.choice([1, 0.1, 10])
        sv = np.sort(np.linalg.svd(A_num(hn, un, wn, control), compute_uv=False))
        tested += 1
        if sv[1] / sv[2] < floor(r) - 1e-12:
            viol += 1
    thr = sp.solve(sp.Eq(1 + sp.Symbol("r"), 18 * (1 - sp.Symbol("r"))), sp.Symbol("r"))
    at1 = floor(1.0)
    # sigma_3 bounds for a real unit e
    bviol = 0
    for _ in range(5000):
        e = rng.normal(size=3)
        e = e / np.linalg.norm(e)
        un = rng.normal(size=3) + 1j * rng.normal(size=3)
        wn = complex(rng.normal(), rng.normal())
        N = np.sqrt(np.linalg.norm(un) ** 2 + abs(wn) ** 2)
        s3 = np.linalg.svd(A_num(e, un, wn, control), compute_uv=False).max()
        if not (N - 1e-12 <= s3 <= np.sqrt(2) * N + 1e-12):
            bviol += 1
    # the Pauli map
    sig = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
    pauli_err, op_viol = 0.0, 0
    for _ in range(2000):
        M = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        um = np.array([0.5 * np.trace(s @ M) for s in sig])
        wm = 0.5j * np.trace(M)
        pauli_err = max(pauli_err, abs(um @ um + wm * wm + np.linalg.det(M)))
        a, b = rng.normal(size=3), rng.normal(size=3)
        b = b - (b @ a) / (a @ a) * a
        b = b / np.linalg.norm(b) * np.linalg.norm(a)
        h0 = (a + 1j * b) / (np.sqrt(2) * np.linalg.norm(a))    # unit null vector
        if np.linalg.svd(A_num(h0, um, wm, control), compute_uv=False).max() > np.sqrt(2) * np.linalg.svd(M, compute_uv=False).max() + 1e-12:
            op_viol += 1
    print("DECISIVE: E2 symbolic over generic (h, u, w): det A = (h . h)(u . h)(u . u + w^2) %s; tr(S_sym^dag (w [h]_x)) = 0 %s"
          % (det_ok, trace_ok))
    print("DECISIVE: E2 at h . h = 0 (200 random): A h = 0, and the block {conj h, n} -> {h, n} (n = h x conj h) has determinant "
          "-(h^dag h)(u . u + w^2) (relative) %s; "
          "sigma_2 sigma_3 = (h^dag h)|u . u + w^2| %s" % (bound(null_err), bound(prod_err)))
    print("DECISIVE: E2 floor: %d random (r, u, w), violations %d; positive exactly for r > %s; value at r = 1: 1/3 %s; "
          "N <= sigma_3(A(e, u, w)) <= sqrt 2 N for real unit e: violations %d of 5000; Pauli map u . u + w^2 = -det M %s, "
          "||A(h_0, M)||_op <= sqrt 2 ||M||_op: violations %d of 2000"
          % (tested, viol, thr[0], abs(at1 - 1 / 3) < 1e-15, bviol, bound(pauli_err), op_viol))
    ok = (det_ok and trace_ok and null_err < 1e-10 and prod_err < 1e-10 and viol == 0 and thr == [sp.Rational(17, 19)]
          and abs(at1 - 1 / 3) < 1e-15 and bviol == 0 and pauli_err < 1e-10 and op_viol == 0)
    print("DECISIVE: the E2 statements computed here hold: %s; E1, E3, E4 (on the curved block, not defined on the card) and "
          "E2's overlap ceiling (its overlap, configurations and K_L, K_R not defined) are not decided" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
