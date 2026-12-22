"""Q0206, banking seat V1 (fam1-v1-unset-04): this seat's own computation, in finite models of its own construction.

1. Spectator constraint: for psi in H tensor C^2 the integrated spectator su(2) charges vanish and ||psi|| = eps iff
   psi = (eps/sqrt 2) q with q's two columns orthonormal; pointwise, the spectator charges vanish iff the pointwise Gram
   matrix is scalar.
2. Plane-graph kinetic trace: (1/2) tr(Q* D Q) for the orthonormalised columns of I + L equals
   (1/2) tr[(I + L*L)^(-1)(D_S + L* D_perp L)] at a D-invariant plane S; its Hessian is L -> D_perp L - L D_S, with kernel
   (M_1 cap S-perp) + (M_2 cap S-perp) and invertible on the normal fibre.
3. Small-eta reduction on the Grassmannian, by Newton on the normal fibre: a stationary frame of
   H_eta(Q) = (1/2) tr(Q* D Q) + eta C(q_Q) solves (D + N) psi = psi Lambda with Lambda Hermitian; with the traceless part
   of Lambda absorbed by a parallel spectator potential it solves (D + N + a_K) psi = omega psi with one common frequency;
   the reduced energy is (lambda_1 + lambda_2)/2 + eta C + O(eta^2); the stationary source is locally charged and
   integrated-neutral.
4. Counting: the odd fibre of H is 2 (spin) x 64 (Spin(13) spinor) = 128, the semispin 128 of Spin(16) restricted to
   Spin(13) x Spin(3) = 64 x 2; 129 vectors of one positive norm cannot be pairwise orthogonal in C^128.
--control omits the parallel potential a_K: the common-frequency equation then fails (exit 1).
"""
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import sqrtm

CONTROL = "--control" in sys.argv[1:]
fails = []
rng = np.random.default_rng(20261223)
sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]

P, f = 6, 2                 # points and fibre dimension of H (the model's stand-in for 128)
n = P * f


def gram_pt(Q):             # pointwise Gram matrices g(x)_{ij} = <Q_i(x), Q_j(x)>, Q: n x 2
    A = Q.reshape(P, f, 2)
    return np.einsum("xki,xkj->xij", A.conj(), A)


def spect_charge(Q):        # pointwise spectator charges rho_a(x) = tr(g(x) sigma_a^T)/2 for psi = q_Q (up to the 1/2)
    g = gram_pt(Q)
    return np.array([[np.trace(g[x] @ s.T).real / 2 for s in sig] for x in range(P)])   # P x 3


# ---------- 1 ----------
ok1 = True
for _ in range(20):
    Q, _ = np.linalg.qr(rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2)))
    eps = 0.37
    psi = eps / np.sqrt(2) * Q
    tot = (psi.conj().T @ psi)
    integ = [np.trace(tot @ s.T).real for s in sig]
    ok1 &= max(abs(t) for t in integ) < 1e-14 and abs(np.linalg.norm(psi) - eps) < 1e-14
    # conversely a frame with non-scalar Gram has nonzero integrated charge
    Qb = Q @ np.diag([1.0, 0.5])
    tb = Qb.conj().T @ Qb
    ok1 &= max(abs(np.trace(tb @ s.T)) for s in sig) > 1e-3
# pointwise: charges vanish iff scalar Gram
g0 = np.eye(2) * 0.8
ok1 &= max(abs(np.trace(g0 @ s.T)) for s in sig) < 1e-15
for _ in range(20):
    X = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); g1 = X.conj().T @ X
    tl = g1 - np.trace(g1) / 2 * np.eye(2)
    ok1 &= (max(abs(np.trace(g1 @ s.T)) for s in sig) > 1e-6) == (np.abs(tl).max() > 1e-6)
print("DECISIVE: spectator constraint: integrated neutrality at norm eps iff psi = (eps/sqrt2) q with orthonormal columns; "
      "pointwise charge zero iff scalar pointwise Gram: %s" % ("holds" if ok1 else "FAILS"))
if not ok1:
    fails.append("constraint")

# ---------- model operator with two degenerate eigenvalues ----------
lam1, lam2 = 0.4, 1.1
U, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
ev = np.array([lam1, lam1, lam2, lam2, -2.0, -1.3, 2.2, 2.9, -3.1, 3.6, -4.0, 4.4])
D = U @ np.diag(ev) @ U.conj().T
M1, M2 = U[:, 0:2], U[:, 2:4]

# ---------- 2 ----------
u1, u2 = M1[:, 0], M2[:, 0]
S = np.stack([u1, u2], 1)
Pperp = np.eye(n) - S @ S.conj().T
Bp = np.linalg.svd(Pperp)[0][:, : n - 2]
DS = S.conj().T @ D @ S
Dp = Bp.conj().T @ D @ Bp
def kin_direct(L):          # L: (n-2) x 2 coordinates in S-perp
    Y = S + Bp @ L
    Qo = Y @ np.linalg.inv(sqrtm(Y.conj().T @ Y))
    return 0.5 * np.trace(Qo.conj().T @ D @ Qo).real
def kin_formula(L):
    return 0.5 * np.trace(np.linalg.inv(np.eye(2) + L.conj().T @ L) @ (DS + L.conj().T @ Dp @ L)).real
ferr = 0.0
for _ in range(10):
    L = 0.3 * (rng.normal(size=(n - 2, 2)) + 1j * rng.normal(size=(n - 2, 2)))
    ferr = max(ferr, abs(kin_direct(L) - kin_formula(L)))
# Hessian: second derivative of kin_formula at 0 in direction L equals Re tr(L*(Dp L - L DS))
herr = 0.0
for _ in range(10):
    L = rng.normal(size=(n - 2, 2)) + 1j * rng.normal(size=(n - 2, 2))
    L = L / np.linalg.norm(L)
    h = 1e-3
    fd = (kin_formula(h * L) - 2 * kin_formula(0 * L) + kin_formula(-h * L)) / h**2
    an = np.trace(L.conj().T @ (Dp @ L - L @ DS)).real
    herr = max(herr, abs(fd - an))
# kernel of L -> Dp L - L DS on complex maps: column j is killed iff in (D - lam_j) kernel within S-perp
m = (n - 2) * 2
Hop = np.zeros((m, m), complex)
for k in range(m):
    E = np.zeros(m, complex); E[k] = 1
    L = E.reshape(n - 2, 2)
    Hop[:, k] = (Dp @ L - L @ DS).reshape(-1)
sv = np.linalg.svd(Hop, compute_uv=False)
kdim = int((sv < 1e-10).sum())
# normal fibre: columns orthogonal to M_j: smallest singular value there bounded by the spectral gaps
Nf_basis = []
for j, Mj in enumerate((M1, M2)):
    W = np.linalg.svd(Bp.conj().T @ (np.eye(n) - Mj @ Mj.conj().T) @ Bp)[0]
    rk = np.linalg.matrix_rank(Bp.conj().T @ (np.eye(n) - Mj @ Mj.conj().T) @ Bp, tol=1e-10)
    Nf_basis.append(W[:, :rk])
smin = min(np.linalg.svd((Dp - DS[j, j] * np.eye(n - 2)) @ Nf_basis[j], compute_uv=False).min() for j in range(2))
gap = min(abs(e - l) for e in ev[4:] for l in (lam1, lam2))
ok2 = ferr < 1e-10 and herr < 1e-5 and kdim == 2 and smin > 0.99 * min(gap, abs(lam1 - lam2)) - 1e-9
print("DECISIVE: plane graph: kinetic trace formula (bound 1e-10), Hessian L -> D_perp L - L D_S (bound 1e-5), complex "
      "kernel dimension %d = tangent of CP^1 x CP^1, invertible on the normal fibre with bound the spectral gap: %s"
      % (kdim, "holds" if ok2 else "FAILS"))
if not ok2:
    fails.append("hessian")

# ---------- 3: the reduction with a charge vertex and Gauss inverse ----------
Tint = []                                   # internal even vertices on the H fibre (besides the spectator su(2))
Lap = np.diag(np.full(P, 2.0)) - np.diag(np.ones(P - 1), 1) - np.diag(np.ones(P - 1), -1)
Lap[0, 0] = Lap[-1, -1] = 1.0               # graph Laplacian: kernel = constants (the parallel scalars)
Gx = np.linalg.pinv(Lap)                    # bounded inverse on the complement of the parallel scalars


def rho_all(Q):                             # spectator charges of q_Q = (Q_1 e_1 + Q_2 e_2)/sqrt 2: tr(g(x) sigma_a^T)/2
    return spect_charge(Q) / 1.0


def Cq(Q):
    R = rho_all(Q) / 2.0                    # the 1/sqrt2 normalisation of q_Q squared
    Rp = R - R.mean(0)
    return 0.5 * sum(Rp[:, a] @ Gx @ Rp[:, a] for a in range(3))


def Nop(Q):                                 # gradient of C: d C[dQ] = Re tr(dQ* N(Q)) with N(Q) acting on the frame
    R = rho_all(Q) / 2.0
    Phi = Gx @ (R - R.mean(0))              # potentials on the complement of constants
    A = Q.reshape(P, f, 2)
    out = np.zeros_like(A)
    for x in range(P):
        K = sum(Phi[x, a] * sig[a].T for a in range(3)) / 2.0
        out[x] = A[x] @ K.T * 0 + A[x] @ K
    return out.reshape(n, 2)


def Heta(Q, eta):
    return 0.5 * np.trace(Q.conj().T @ D @ Q).real + eta * Cq(Q)


# check N is the gradient
Q0, _ = np.linalg.qr(rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2)))
gerr = 0.0
for _ in range(6):
    dQ = rng.normal(size=(n, 2)) + 1j * rng.normal(size=(n, 2))
    h = 1e-6
    fd = (Cq(Q0 + h * dQ) - Cq(Q0 - h * dQ)) / (2 * h)
    an = np.trace(dQ.conj().T @ Nop(Q0)).real
    gerr = max(gerr, abs(fd - an))


def base(a):                                # a plane with one line in each eigenspace
    t1, p1, t2, p2 = a
    l1 = M1 @ np.array([np.cos(t1), np.sin(t1) * np.exp(1j * p1)])
    l2 = M2 @ np.array([np.cos(t2), np.sin(t2) * np.exp(1j * p2)])
    return np.stack([l1, l2], 1)


def stationary(S0, eta):
    """Newton for the critical point of H_eta in the Grassmann chart Q = orth(S0 + Bp L), L: S0-perp coordinates"""
    Bq = np.linalg.svd(np.eye(n) - S0 @ S0.conj().T)[0][:, : n - 2]
    d = (n - 2) * 2
    def frame(w):
        L = (w[:d] + 1j * w[d:]).reshape(n - 2, 2)
        Y = S0 + Bq @ L
        return Y @ np.linalg.inv(sqrtm(Y.conj().T @ Y))
    def grad(w):                            # chart gradient from the analytic Stiefel gradient by the chain rule (numeric)
        g = np.zeros_like(w); h = 1e-6
        for k in range(len(w)):
            e = np.zeros_like(w); e[k] = h
            g[k] = (Heta(frame(w + e), eta) - Heta(frame(w - e), eta)) / (2 * h)
        return g
    w = np.zeros(2 * d)
    for _ in range(15):
        g0 = grad(w)
        if np.abs(g0).max() < 1e-10:
            break
        J = np.zeros((len(w), len(w))); h = 1e-4
        for k in range(len(w)):
            e = np.zeros_like(w); e[k] = h
            J[:, k] = (grad(w + e) - grad(w - e)) / (2 * h)
        w = w - np.linalg.lstsq(J, g0, rcond=None)[0]
    return frame(w)


# maximise C over the base CP^1 x CP^1
grid = [(a, b, c, d) for a in np.linspace(0.1, 1.5, 5) for b in np.linspace(0, 6, 5) for c in np.linspace(0.1, 1.5, 5)
        for d in np.linspace(0, 6, 5)]
a0 = max(grid, key=lambda a: Cq(base(a)))
r0 = minimize(lambda a: -Cq(base(a)), a0, method="Nelder-Mead", options={"xatol": 1e-11, "fatol": 1e-15, "maxiter": 4000})
Sstar = base(r0.x)
Cmax = Cq(Sstar)
rows = []
for eta in (2e-2, 1e-2):
    Qs = stationary(Sstar, eta)
    Hs = Heta(Qs, eta)
    # distance of the plane from the base maximiser plane, over eta
    dist = np.linalg.norm(Qs @ Qs.conj().T - Sstar @ Sstar.conj().T)
    # Lagrange multiplier on the Stiefel manifold: (D + eta N) Q = Q Lambda, Lambda Hermitian
    G = D @ Qs + eta * Nop(Qs)
    Lam = Qs.conj().T @ G
    lag = np.linalg.norm(G - Qs @ Lam)
    herm = np.linalg.norm(Lam - Lam.conj().T)
    om = np.trace(Lam).real / 2
    tl = (Lam + Lam.conj().T) / 2 - om * np.eye(2)
    aK = 0 * tl if CONTROL else -tl            # the parallel spectator potential absorbs the traceless part
    common = np.linalg.norm(G + Qs @ aK - om * Qs)
    R = rho_all(Qs)
    integ = np.abs(R.sum(0)).max()
    local = np.abs(R).max()
    rows.append(((Hs - (lam1 + lam2) / 2) / eta - Cmax, dist / eta, lag / eta, herm / eta, common / eta, integ, local,
                 np.abs(tl).max()))
coef = max(abs(r[0]) / e for r, e in zip(rows, (2e-2, 1e-2)))
ok3 = (gerr < 1e-6 and Cmax > 1e-4 and coef < 100 and max(r[1] for r in rows) < 100 and max(r[2] for r in rows) < 1e-4
       and max(r[3] for r in rows) < 1e-4 and max(r[4] for r in rows) < 1e-4 and max(r[5] for r in rows) < 1e-10
       and min(r[6] for r in rows) > 1e-3 and min(r[7] for r in rows) > 0.1)
print("DECISIVE: reduction: max C on CP^1 x CP^1 > 1e-4; normal map O(eta); energy (lambda_1+lambda_2)/2 + eta C + "
      "O(eta^2); Hermitian multiplier with traceless part > 0.1 absorbed by the parallel potential, common frequency "
      "(residual/eta < 1e-4); integrated charge < 1e-10, local charge > 1e-3: %s" % ("holds" if ok3 else "FAILS"))
if not ok3:
    fails.append("reduction")

# ---------- 4: counting ----------
spin13 = 2 ** (13 // 2)            # Dirac spinor of Spin(13): 64
semispin16 = 2 ** (16 // 2 - 1)    # semispin of Spin(16): 128
fibre = 2 * spin13                 # 3-dim spinor (2) x S13
V = rng.normal(size=(128, 129)) + 1j * rng.normal(size=(128, 129))
rank = np.linalg.matrix_rank(V.conj().T @ V, tol=1e-8)
ok4 = spin13 == 64 and semispin16 == 128 and semispin16 == spin13 * 2 and fibre == 128 and rank <= 128 < 129
print("DECISIVE: counting: semispin 128 = 64 x 2, odd fibre of H = 2 x 64 = 128, any 129 vectors in C^128 have Gram rank "
      "<= 128, so 129 equal-norm orthogonal vectors are impossible: %s" % ("holds" if ok4 else "FAILS"))
if not ok4:
    fails.append("counting")

if fails:
    print("checks failing: %s" % ", ".join(fails))
    sys.exit(1)
print("all checks hold")
