"""The holonomy of the two-sided closing N of an unturned run, found from the group < a, b | psi(psi(a)) = a, psi(psi(b)) = b >
alone. No matrix, shape or trace is taken from SnapPy.

What is used about N. The turn T of the closed space is a symmetry of N that reverses orientation; on the group it is psi.
So the holonomy rho, after psi, is the complex conjugate of rho up to conjugation (Mostow's theorem, cited):
        rho(psi(x)) = e(x) C conj(rho(x)) C^-1     for a matrix C and a sign character e (two lifts of one representation).
Written with g -> (g*)^-1, which is conj followed by a fixed conjugation:  rho psi = e C (rho*)^-1 C^-1.  Doing it twice,
rho psi psi = S rho S^-1 with S = C (C*)^-1: S is what the turn done twice does. The representations of the group of N
among these are those with S = +-1; T fixes a point of hyperbolic space exactly when C is +- a positive Hermitian matrix,
and then S = 1. (B2064, section 1: on N the turn fixes two points.)

Step 1 (a search in double precision; three ways, none of which is claimed to find every solution).
 (i) Curves. In the form a -> [[al, 1], [0, 1/al]], b -> [[be, 0], [t, 1/be]] the three traces (tr a, tr b, tr a b) after
     psi are asked to be the conjugates of what they were, with the signs e: six real equations in six real unknowns whose
     solutions are curves (on each, S turns about the axis of a b a^-1 b^-1 by a varying angle). Points on the curves are
     found by Levenberg-Marquardt from random starts (exact derivatives), each curve is followed (tangent step, Newton
     correction) and every point where S passes through +1 is kept.
 (ii) On a run that is its own reverse the same, with two conditions of half the length in place of the one: the run's
     reversal theta is an automorphism of the group of N (symmetries.py, exact), so the holonomy after theta is the holonomy
     or its mirror image, up to the signs of a lift; and psi theta is the automorphism of the run's last letters after
     d : a -> a^-1, b -> a b a^-1. These are far less stiff (largest singular value about 1e2 in place of 1e4).
 (iii) The equations at the fixed point. In a frame whose origin is the point T fixes, rho(psi a) = e_a (rho(a)*)^-1 and the
     same for b, solved directly from random starts.

Step 2 (which solution is the geometric one). For each solution with a character that is not real: the two relators are
solved as 2 x 2 matrices by Gauss-Newton in mpmath at 60 digits; the frame is moved to the fixed point of T; a Dirichlet
polyhedron is built there (polyhedron.py, no SnapPy) and Poincare's theorem is checked on it; its volume is computed.
SnapPy is used for one number only: the volume of N, to recognise the solution.

Kept: the character (tr a, tr b, tr a b) to 30 places, made unique by the choice of lift (real parts of tr a and tr b
positive) and of mirror image (imaginary part of tr a positive), and the pair of signs e. Only numbers that the equations
fix are kept; nothing that depends on the random starts (the seeds are fixed all the same).

Outputs: holonomy.tsv, holonomy_out.txt. Run: python3 find_holonomy.py [run ...]   (no argument: the eleven runs of nine and
eleven adds; the kept files are written only then)."""
import pathlib, sys, time, warnings
warnings.filterwarnings('ignore')
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import numpy as np
import mpmath as mp
from scipy.optimize import least_squares
import k7lib as K
import polyhedron as PH

RUNS = ['LLFLLFLLF', 'FFLFLFFLL', 'LFFLFFFFF', 'FFFFFFFFF',
        'FFFLFLLLFLL', 'FFFLLFLLLFL', 'FFFFLLLFLLL', 'FFLLFLFLFLL', 'FFFFLFLFLFL', 'FFFLLLLLLLL', 'FFLLLLFLLLL']
STARTS = 300            # random starts for the points on the curves, per pair of signs and per batch
DIRECT = 150            # random starts for the equations at the fixed point, per pair of signs
BATCHES = 3             # further batches only while no solution has been recognised; one batch where SnapPy's volume is 0
SEED = 20261225
SIGNS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]

# ---------------------------------------------------------------- step 1: the curves
def mats_d(p):
    """a, b in the triangular form and their derivatives by al, be, t."""
    al, be, t = p[0] + 1j * p[1], p[2] + 1j * p[3], p[4] + 1j * p[5]
    A = np.array([[al, 1], [0, 1 / al]])
    B = np.array([[be, 0], [t, 1 / be]])
    Z = np.zeros((2, 2), dtype=complex)
    dA = [np.array([[1, 0], [0, -1 / al ** 2]]), Z, Z]
    dB = [Z, np.array([[1, 0], [0, -1 / be ** 2]]), np.array([[0, 0], [1, 0]], dtype=complex)]
    return A, B, dA, dB

def push(run, A, B, dA, dB):
    """(rho psi a, rho psi b) and their derivatives."""
    X, Y, dX, dY = A, B, list(dA), list(dB)
    for c in reversed(K.letters(run)):
        if c == 'L':
            dY = [dY[j] @ X + Y @ dX[j] for j in range(3)]
            Y = Y @ X
        else:
            X, Y, dX, dY = Y, X, dY, dX
    return X, Y, dX, dY

def curve_equations(p, run, eta):
    """The six real equations 'traces after psi = e * conjugate traces' and their 6 x 6 Jacobian."""
    A, B, dA, dB = mats_d(p)
    with np.errstate(all='ignore'):
        X, Y, dX, dY = push(run, A, B, dA, dB)
        T = np.array([np.trace(X), np.trace(Y), np.trace(X @ Y)])
        c = np.array([eta[0] * np.trace(A), eta[1] * np.trace(B), eta[0] * eta[1] * np.trace(A @ B)])
        D = np.array([[np.trace(dX[j]) for j in range(3)], [np.trace(dY[j]) for j in range(3)],
                      [np.trace(dX[j] @ Y + X @ dY[j]) for j in range(3)]])
        E = np.array([[eta[0] * np.trace(dA[j]) for j in range(3)], [eta[1] * np.trace(dB[j]) for j in range(3)],
                      [eta[0] * eta[1] * np.trace(dA[j] @ B + A @ dB[j]) for j in range(3)]])
    f = T - np.conj(c)
    Ju, Jv = D - np.conj(E), 1j * (D + np.conj(E))
    J = np.zeros((6, 6))
    J[:3, 0::2], J[3:, 0::2], J[:3, 1::2], J[3:, 1::2] = Ju.real, Ju.imag, Jv.real, Jv.imag
    return np.concatenate([f.real, f.imag]), J

def theta(g):
    """(g*)^-1 for a matrix of determinant 1."""
    return np.array([[g[1, 1].conjugate(), -g[1, 0].conjugate()], [-g[0, 1].conjugate(), g[0, 0].conjugate()]])

def turn_twice(p, run, eta):
    """S = C (C*)^-1 in the frame of the axis of a b a^-1 b^-1 is diag(e^{i phi}, e^{-i phi}).
    Returns (cos phi, sin phi, tr a b a^-1 b^-1, tr S)."""
    A, B, _, _ = mats_d(p)
    X, Y = K.pair_map(run, A, B, np.matmul)
    TA, TB = eta[0] * theta(A), eta[1] * theta(B)
    M = np.zeros((8, 4), dtype=complex)
    for col in range(4):
        C = np.zeros((2, 2), dtype=complex)
        C[col // 2, col % 2] = 1
        M[:, col] = np.concatenate([(X @ C - C @ TA).ravel(), (Y @ C - C @ TB).ravel()])
    C = np.linalg.svd(M)[2][-1].conj().reshape(2, 2)
    C = C / np.sqrt(np.linalg.det(C))
    S = C @ theta(C)
    Ai = np.array([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]])
    Bi = np.array([[B[1, 1], -B[0, 1]], [-B[1, 0], B[0, 0]]])
    l = A @ B @ Ai @ Bi
    w, V = np.linalg.eig(l)
    i = int(np.argmax(np.abs(w)))
    V = V[:, [i, 1 - i]]
    Sd = np.linalg.solve(V, S @ V)
    return Sd[0, 0].real, Sd[0, 0].imag, np.trace(l).real, np.trace(S).real

def real_character(x, y, z, tol=1e-6):
    """The character of a representation into SU(2) or SL(2, R), up to the signs of a lift."""
    return max(abs((x * x).imag), abs((y * y).imag), abs((z * z).imag), abs((x * y * z).imag)) < tol

def curve_points(eqs, run, eta, n, rng):
    """Points on the curves with a b a^-1 b^-1 loxodromic, S a rotation, and a character that is not real. The random
    starts are spread over three sizes of al, be and three sizes of t."""
    pts = []
    for i in range(n):
        su, st = (0.4, 0.8, 1.2)[i % 3], (1.0, 2.5, 5.0)[(i // 3) % 3]
        u = rng.normal(size=4) * su
        e1, e2 = np.exp(u[0] + 1j * u[1]), np.exp(u[2] + 1j * u[3])
        p0 = np.array([e1.real, e1.imag, e2.real, e2.imag, *(rng.normal(size=2) * st)])
        try:
            sol = least_squares(lambda p: eqs(p)[0], p0, jac=lambda p: eqs(p)[1],
                                method='lm', xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=200)
        except Exception:
            continue
        if not np.all(np.isfinite(sol.fun)) or np.linalg.norm(sol.fun) > 1e-9:
            continue
        A, B, _, _ = mats_d(sol.x)
        if real_character(np.trace(A), np.trace(B), np.trace(A @ B)):
            continue
        try:
            c, s, kap, trS = turn_twice(sol.x, run, eta)
        except Exception:
            continue
        if -60 < kap < -2 and abs(trS) < 2:
            pts.append((kap, sol.x))
    return [p for _, p in sorted(pts, key=lambda t: -t[0])]

def character_key(p):
    """(tr a, tr b, tr ab) as six reals, with the lift and the mirror image chosen so that Re tr a, Re tr b, Im tr a >= 0:
    the same for the eight copies of one curve."""
    A, B, _, _ = mats_d(p)
    x, y, z = np.trace(A), np.trace(B), np.trace(A @ B)
    if x.real < 0:
        x, z = -x, -z
    if y.real < 0:
        y, z = -y, -z
    if x.imag < 0:
        x, y, z = x.conjugate(), y.conjugate(), z.conjugate()
    return np.array([x.real, x.imag, y.real, y.imag, z.real, z.imag])

def correct(q, eqs, iters=12, tol=1e-10):
    """Newton's method back to the curve (least-norm steps). Converged when the equations are met to tol, or when the step
    has shrunk to rounding (the curves are stiff: the largest singular value of the Jacobian reaches 1e5)."""
    for _ in range(iters):
        f, J = eqs(q)
        if not np.all(np.isfinite(f)):
            return q, False
        if np.linalg.norm(f) < tol:
            return q, True
        step = np.linalg.lstsq(J, f, rcond=1e-10)[0]
        n = np.linalg.norm(step)
        if n > 0.5:
            return q, False
        q = q - step
        if n < 1e-13 * (1 + np.linalg.norm(q)):
            return q, bool(np.linalg.norm(eqs(q)[0]) < 1e-7)
    return q, bool(np.linalg.norm(eqs(q)[0]) < tol)

def tangent(p, eqs, prev):
    tan = np.linalg.svd(eqs(p)[1])[2][-1]
    if prev is not None and tan @ prev < 0:
        tan = -tan
    return tan

def follow(p, eqs, run, eta, direction, nsteps=4000, h0=0.02):
    """Follow the curve from p. Returns (the points met where S = +1 and the character is not real, the characters passed)."""
    out, path = [], [character_key(p)]
    h = h0
    tan = tangent(p, eqs, None) * direction
    try:
        c0, s0, k0, _ = turn_twice(p, run, eta)
    except Exception:
        return out, path
    for _ in range(nsteps):
        ok = False
        while h > 1e-8:
            q, okc = correct(p + h * tan, eqs)
            if okc:
                d = q - p
                tan2 = tangent(q, eqs, tan)
                if np.linalg.norm(d) < 2 * h and d @ tan > 0.5 * h and tan2 @ tan > 0.9:
                    ok = True
                    break
            h /= 2
        if not ok:
            return out, path
        try:
            c1, s1, k1, _ = turn_twice(q, run, eta)
        except Exception:
            return out, path
        if s0 * s1 < 0 and c0 > 0 and c1 > 0:
            lo, hi, slo, m = 0.0, 1.0, s0, q
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                m, _ = correct(p + mid * (q - p), eqs)
                sm = turn_twice(m, run, eta)[1]
                if sm * slo < 0:
                    hi = mid
                else:
                    lo, slo = mid, sm
                if abs(sm) < 1e-12:
                    break
            A, B, _, _ = mats_d(m)
            if not real_character(np.trace(A), np.trace(B), np.trace(A @ B), 1e-4):
                out.append(m)
        p, tan, c0, s0 = q, tan2, c1, s1
        path.append(character_key(p))
        h = min(h * 1.5, h0 * 2)
        if np.linalg.norm(p) > 80 or k1 > -2.0 + 1e-5 or k1 < -60:
            return out, path
    return out, path

# ---------------------------------------------------------------- step 1 on a run that is its own reverse
# With d : a -> a^-1, b -> a b a^-1 and t the automorphism of the first j letters, theta = t^-1 d is an automorphism of the
# group of N (symmetries.py; exact). By Mostow's theorem the holonomy after theta is the holonomy or its mirror image. With
# psi = t' t (t' the automorphism of the letters after the j-th), psi theta = t' d. So the holonomy obeys two conditions with
# words of about half the length of psi, which are far less stiff:
#       traces after theta  = the traces (theta keeps orientation) or their conjugates (it reverses it),
#       traces after t' d   = the conjugates of the traces, or the traces, in the other order.
# Their common solutions are again curves, and the turn done twice is followed on them as before.
D0 = {'a': 'A', 'b': 'abA'}

def reversal(run):
    """(theta as words, j, theta keeps orientation) or None. theta = t^-1 d."""
    c = K.letters(run)
    shifts = [j for j in range(len(c)) if c[j:] + c[:j] == c[::-1]]
    if not shifts:
        return None
    j = shifts[0]
    inv = {'L': {'a': 'a', 'b': 'bA'}, 'P': K.SUBST['P']}
    tinv = {'a': 'a', 'b': 'b'}
    for letter in reversed(c[:j]):
        tinv = K.compose(inv[letter], tinv)
    theta = K.compose(tinv, D0)
    (m11, m12), (m21, m22) = K.exponent_matrix(theta)
    return theta, j, (m11 * m22 - m12 * m21) == -1

def inv_d(M, dM):
    Mi = np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])
    return Mi, [-Mi @ d @ Mi for d in dM]

def word_d(w, A, B, dA, dB):
    Ai, dAi = inv_d(A, dA)
    Bi, dBi = inv_d(B, dB)
    tab = {'a': (A, dA), 'A': (Ai, dAi), 'b': (B, dB), 'B': (Bi, dBi)}
    M, dM = np.eye(2, dtype=complex), [np.zeros((2, 2), dtype=complex)] * 3
    for c in w:
        G, dG = tab[c]
        dM = [dM[j] @ G + M @ dG[j] for j in range(3)]
        M = M @ G
    return M, dM

def traces_d(X, Y, dX, dY):
    T = np.array([np.trace(X), np.trace(Y), np.trace(X @ Y)])
    D = np.array([[np.trace(dX[j]) for j in range(3)], [np.trace(dY[j]) for j in range(3)],
                  [np.trace(dX[j] @ Y + X @ dY[j]) for j in range(3)]])
    return T, D

def real_jacobian(D, E, anti):
    """The Jacobian in (Re p, Im p) of T(p) - c(p) (anti False) or T(p) - conj(c(p)) (anti True)."""
    Ju, Jv = (D - np.conj(E), 1j * (D + np.conj(E))) if anti else (D - E, 1j * (D - E))
    J = np.zeros((6, 6))
    J[:3, 0::2], J[3:, 0::2], J[:3, 1::2], J[3:, 1::2] = Ju.real, Ju.imag, Jv.real, Jv.imag
    return J

def symmetric_equations(p, run, theta, j, keeps, eta, eps):
    """Twelve real equations: the two half-length conditions above. eps: the signs by which the lift after theta differs
    from the lift (or its conjugate); eta: the signs e of psi. The signs of the second condition follow from the two."""
    A, B, dA, dB = mats_d(p)
    with np.errstate(all='ignore'):
        c, E = traces_d(A, B, dA, dB)
        Wa, dWa = word_d(theta['a'], A, B, dA, dB)
        Wb, dWb = word_d(theta['b'], A, B, dA, dB)
        T1, D1 = traces_d(Wa, Wb, dWa, dWb)
        X, Y, dX, dY = A, B, list(dA), list(dB)
        for letter in reversed(K.letters(run)[j:]):
            if letter == 'L':
                dY = [dY[k] @ X + Y @ dX[k] for k in range(3)]
                Y = Y @ X
            else:
                X, Y, dX, dY = Y, X, dY, dX
        Xi, dXi = inv_d(X, dX)                                # t' d : a -> X^-1, b -> X Y X^-1
        W2 = X @ Y @ Xi
        dW2 = [dX[k] @ Y @ Xi + X @ dY[k] @ Xi + X @ Y @ dXi[k] for k in range(3)]
        T2, D2 = traces_d(Xi, W2, dXi, dW2)
        s1 = np.array([eps[0], eps[1], eps[0] * eps[1]])
        pa, pb = K.parity(theta['a']), K.parity(theta['b'])
        ea = eta[0] ** pa[0] * eta[1] ** pa[1] * eps[0]         # e(theta(a)) eps(a)
        eb = eta[0] ** pb[0] * eta[1] ** pb[1] * eps[1]
        s2 = np.array([ea, eb, ea * eb])
        c1, E1, c2, E2 = s1 * c, s1[:, None] * E, s2 * c, s2[:, None] * E
        r1 = T1 - (c1 if keeps else np.conj(c1))
        r2 = T2 - (np.conj(c2) if keeps else c2)
    f = np.concatenate([r1.real, r1.imag, r2.real, r2.imag])
    J = np.vstack([real_jacobian(D1, E1, not keeps), real_jacobian(D2, E2, keeps)])
    if not np.all(np.isfinite(f)):
        f = np.full(12, 1e30)
    return f, J

# ---------------------------------------------------------------- step 1, second way: the equations at the fixed point
def expm_sl2(u, v, w):
    s2 = u * u + v * w
    s = np.sqrt(s2 + 0j)
    if abs(s) < 1e-8:
        c, sh = 1 + s2 / 2, 1 + s2 / 6
    else:
        c, sh = np.cosh(s), np.sinh(s) / s
    return np.array([[c + sh * u, sh * v], [sh * w, c - sh * u]])

def unpack(p):
    return (expm_sl2(p[0] + 1j * p[1], p[2] + 1j * p[3], p[4] + 1j * p[5]),
            expm_sl2(p[6] + 1j * p[7], p[8] + 1j * p[9], p[10] + 1j * p[11]))

def fixed_point_equations(p, run, eta):
    """rho(psi a) - e_a (rho(a)*)^-1 and the same for b: the frame's origin is the point T fixes."""
    A, B = unpack(p)
    with np.errstate(all='ignore'):
        X, Y = K.pair_map(run, A, B, np.matmul)
    if not (np.all(np.isfinite(X)) and np.all(np.isfinite(Y))):
        return np.full(16, 1e30)
    r = np.concatenate([(X - eta[0] * theta(A)).ravel(), (Y - eta[1] * theta(B)).ravel()])
    return np.concatenate([r.real, r.imag])

def direct_points(run, eta, n, rng):
    """Solutions of the equations at the fixed point from random starts, with a character that is not real: (tr a, tr b,
    tr ab)."""
    found = {}
    for _ in range(n):
        p0 = rng.normal(size=12) * 1.1
        with np.errstate(all='ignore'):
            sol = least_squares(fixed_point_equations, p0, args=(run, eta), method='lm', xtol=1e-15, ftol=1e-15, gtol=1e-15,
                                max_nfev=1500)
        if not np.all(np.isfinite(sol.fun)) or np.linalg.norm(sol.fun) > 1e-9:
            continue
        A, B = unpack(sol.x)
        x, y, z = np.trace(A), np.trace(B), np.trace(A @ B)
        if real_character(x, y, z):
            continue
        kap = (x * x + y * y + z * z - x * y * z - 2).real
        found.setdefault(round(kap, 5), (x, y, z))
    return found

# ---------------------------------------------------------------- step 2: high precision, the frame at the fixed point
def mp_mul(X, Y):
    return X * Y

def normal_form(x, y, z):
    al = (x + mp.sqrt(x * x - 4)) / 2
    be = (y + mp.sqrt(y * y - 4)) / 2
    t = z - al * be - 1 / (al * be)
    return al, be, t

def matrices(al, be, t):
    return mp.matrix([[al, 1], [0, 1 / al]]), mp.matrix([[be, 0], [t, 1 / be]])

def relator_residual(run, v):
    """The eight entries of rho(psi psi a) - rho(a) and rho(psi psi b) - rho(b)."""
    A, B = matrices(*v)
    X, Y = K.pair_map(run, A, B, mp_mul)
    X, Y = K.pair_map(run, X, Y, mp_mul)
    D1, D2 = X - A, Y - B
    return [D1[0, 0], D1[0, 1], D1[1, 0], D1[1, 1], D2[0, 0], D2[0, 1], D2[1, 0], D2[1, 1]]

def polish(run, x, y, z, digits=60, steps=60):
    """Gauss-Newton on the two relators as matrices, with the step halved while it does not lower the residual.
    Returns (tr a, tr b, tr ab, size of the residual, least singular value of the Jacobian)."""
    mp.mp.dps = digits
    v = list(normal_form(mp.mpc(x), mp.mpc(y), mp.mpc(z)))
    h = mp.mpf(10) ** (-digits // 2)
    def size(f):
        return mp.sqrt(sum(abs(c) ** 2 for c in f))
    f = relator_residual(run, v)
    J = None
    for _ in range(steps):
        J = mp.zeros(8, 3)
        for j in range(3):
            vp = list(v); vp[j] += h
            vm = list(v); vm[j] -= h
            fp, fm = relator_residual(run, vp), relator_residual(run, vm)
            for i in range(8):
                J[i, j] = (fp[i] - fm[i]) / (2 * h)
        JH = J.transpose_conj()
        step = mp.lu_solve(JH * J, JH * mp.matrix(f))
        lam = mp.mpf(1)
        while True:
            w = [v[j] - lam * step[j] for j in range(3)]
            fw = relator_residual(run, w)
            if size(fw) < size(f) or lam < mp.mpf(2) ** -30:
                break
            lam /= 2
        done = max(abs(lam * st) for st in step) < mp.mpf(10) ** (-(digits - 8))
        v, f = w, fw
        if done:
            break
    res = max(abs(c) for c in f)
    sv = mp.svd_c(J, compute_uv=False)
    A, B = matrices(*v)
    return A[0, 0] + A[1, 1], B[0, 0] + B[1, 1], (A * B)[0, 0] + (A * B)[1, 1], res, min(sv)

def mp_theta(g):
    return mp.matrix([[mp.conj(g[1, 1]), -mp.conj(g[1, 0])], [-mp.conj(g[0, 1]), mp.conj(g[0, 0])]])

def frame_at_fixed_point(run, eta, x, y, z, digits=50):
    """Solves the relators again from (x, y, z), then moves the frame so that its origin is the point fixed by T.
    Returns a dict: A, B (mpmath, in the new frame), x, y, z, 'relators' (size of what is left of the two relators),
    'rigid' (least singular value of their Jacobian), 'point' (True if C is +- a positive Hermitian matrix), 'fixed' (what is
    left of rho psi = e (rho*)^-1 in the new frame), 'gap' (second least singular value of the linear system for C)."""
    mp.mp.dps = digits
    x, y, z, res, sv = polish(run, x, y, z, digits=digits)
    A, B = matrices(*normal_form(x, y, z))
    X, Y = K.pair_map(run, A, B, mp_mul)
    TA, TB = eta[0] * mp_theta(A), eta[1] * mp_theta(B)
    M = mp.zeros(8, 4)                              # X C = C TA and Y C = C TB, linear in the four entries of C
    for col in range(4):
        C = mp.zeros(2, 2)
        C[col // 2, col % 2] = 1
        D1, D2 = X * C - C * TA, Y * C - C * TB
        vals = [D1[0, 0], D1[0, 1], D1[1, 0], D1[1, 1], D2[0, 0], D2[0, 1], D2[1, 0], D2[1, 1]]
        for i in range(8):
            M[i, col] = vals[i]
    U, S, V = mp.svd_c(M)
    order = sorted(range(4), key=lambda i: S[i])
    v = V[order[0], :].transpose_conj()
    C = mp.matrix([[v[0], v[1]], [v[2], v[3]]])
    piv = C[0, 0] if abs(C[0, 0]) > abs(C[1, 1]) else C[1, 1]
    C = C / piv * abs(piv)
    det = C[0, 0] * C[1, 1] - C[0, 1] * C[1, 0]
    herm = max(abs(C[0, 1] - mp.conj(C[1, 0])), abs(mp.im(C[1, 1])), abs(mp.im(C[0, 0])))
    is_point = bool(herm < mp.mpf(10) ** -25 * abs(piv) and mp.re(det) > 0)
    out = {'x': x, 'y': y, 'z': z, 'relators': res, 'rigid': sv, 'point': is_point, 'gap': S[order[1]], 'null': S[order[0]]}
    if not is_point:
        out['A'], out['B'], out['fixed'] = A, B, mp.mpf(1)
        return out
    C = C / mp.sqrt(mp.re(det))
    H = mp.matrix([[mp.re(C[0, 0]), C[0, 1]], [mp.conj(C[0, 1]), mp.re(C[1, 1])]])
    h = (H + mp.eye(2)) / mp.sqrt(H[0, 0] + H[1, 1] + 2)          # the positive square root of H
    hi = mp.matrix([[h[1, 1], -h[0, 1]], [-h[1, 0], h[0, 0]]])
    A2, B2 = hi * A * h, hi * B * h
    X2, Y2 = K.pair_map(run, A2, B2, mp_mul)
    D1, D2 = X2 - eta[0] * mp_theta(A2), Y2 - eta[1] * mp_theta(B2)
    out['fixed'] = max(abs(D1[i, j]) for i in range(2) for j in range(2)) + max(abs(D2[i, j]) for i in range(2) for j in range(2))
    out['A'], out['B'] = A2, B2
    return out

def to_np(M):
    return np.array([[complex(M[0, 0]), complex(M[0, 1])], [complex(M[1, 0]), complex(M[1, 1])]])

def canonical(x, y, z):
    """The lift with Re tr a > 0 and Re tr b > 0, and of the two mirror images the one with Im tr a > 0."""
    if mp.re(x) < 0:
        x, z = -x, -z
    if mp.re(y) < 0:
        y, z = -y, -z
    if mp.im(x) < 0:
        x, y, z = mp.conj(x), mp.conj(y), mp.conj(z)
    return x, y, z

# ---------------------------------------------------------------- the one number taken from SnapPy
def snappy_volume(run):
    """The volume of N by SnapPy: the bundle of the run done twice, filled along the slope of T T (the record's route)."""
    import snappy
    from math import gcd
    w, flip = '', False
    for c in K.letters(run) * 2:
        if c == 'P':
            flip = not flip
        else:
            w += 'R' if flip else 'L'
    M = snappy.Manifold('b++' + w)
    def is_longitude(p, q):
        N = M.copy()
        N.dehn_fill((p, q), 0)
        return N.homology().betti_number() == 1
    lon = next((p, q) for p in range(-9, 10) for q in range(-9, 10) if gcd(p, q) == 1 and (p, q) > (0, 0) and is_longitude(p, q))
    tr = M.cusp_neighborhood().translations(0)
    m, l = complex(tr[0]), complex(tr[1])
    Lv = lon[0] * m + lon[1] * l
    slope = next((p, q) for p in range(-30, 31) for q in range(-30, 31) if gcd(p, q) == 1 and (p, q) > (0, 0)
                 and abs(p * lon[1] - q * lon[0]) == 1 and abs(((p * m + q * l) / Lv).real) < 1e-6)
    N = M.copy()
    N.dehn_fill(slope, 0)
    return float(N.volume())

# ---------------------------------------------------------------- one run
def one_run(run):
    """Returns (row of holonomy.tsv or None, line of holonomy_out.txt, log)."""
    log, t0 = [], time.time()
    vol_s = snappy_volume(run)
    log.append('%s: SnapPy volume of N %.6f' % (run, vol_s))
    found = None
    tried = 0

    def look_at(eta, x, y, z):
        """Is this solution the holonomy of N? Returns (eta, frame, volume) or None."""
        try:
            fr = frame_at_fixed_point(run, eta, x, y, z, digits=60)
        except ZeroDivisionError:
            log.append('   signs %s, tr a %.4f%+.4fi: the relators\' Jacobian is singular there: not an isolated solution' % (
                eta, x.real, x.imag))
            return None
        if fr['relators'] > mp.mpf(10) ** -40 or fr['rigid'] < mp.mpf(10) ** -6 or not fr['point'] \
                or real_character(complex(fr['x']), complex(fr['y']), complex(fr['z'])):
            log.append('   signs %s, tr a %.4f%+.4fi: not an isolated solution with a fixed point' % (eta, x.real, x.imag))
            return None
        P, rep = PH.dirichlet(to_np(fr['A']), to_np(fr['B']))
        if P is None:
            log.append('   signs %s, tr a %.4f%+.4fi: %s' % (eta, x.real, x.imag, rep))
            return None
        vol = P.volume(12, 2)
        log.append('   signs %s, tr a %.4f%+.4fi: Poincare passes, volume %.6f' % (eta, x.real, x.imag, vol))
        if vol_s > 1e-3 and abs(vol - vol_s) < 1e-5:
            return (eta, fr, vol)
        return None

    rev = reversal(run)
    for eta in SIGNS:
      for eps in (SIGNS if (rev is not None and vol_s > 1e-3) else [(1, 1)]):
        if found:
            break
        seen, passed = set(), None
        if rev is None:
            eqs = lambda p, eta=eta: curve_equations(p, run, eta)
        else:
            eqs = lambda p, eta=eta, eps=eps: symmetric_equations(p, run, rev[0], rev[1], rev[2], eta, eps)
        for batch in range(BATCHES if vol_s > 1e-3 else 1):
            rng = np.random.default_rng([SEED, SIGNS.index(eta), SIGNS.index(eps), batch])
            cands = []
            for p in curve_points(eqs, run, eta, STARTS, rng):
                key = character_key(p)
                if passed is not None and np.min(np.linalg.norm(passed - key, axis=1)) < 0.02:
                    continue                                   # on a curve already followed
                for d in (1, -1):
                    ms, path = follow(p, eqs, run, eta, d)
                    passed = np.array(path) if passed is None else np.vstack([passed, np.array(path)])
                    for m in ms:
                        A, B, _, _ = mats_d(m)
                        k = round(turn_twice(m, run, eta)[2], 5)
                        if k not in seen:
                            seen.add(k)
                            cands.append((np.trace(A), np.trace(B), np.trace(A @ B)))
            if batch == 0 and vol_s > 1e-3 and eps == (1, 1):
                for key, c in direct_points(run, eta, DIRECT, np.random.default_rng([SEED, SIGNS.index(eta), 99])).items():
                    if key not in seen:
                        seen.add(key)
                        cands.append(c)
            for (x, y, z) in cands:
                tried += 1
                found = look_at(eta, x, y, z)
                if found:
                    break
            if found:
                break
        if found:
            break
    log.append('   %d solutions looked at, %.0f s' % (tried, time.time() - t0))
    if not found:
        return None, '%s\tSnapPy volume of N %.6f\tno solution recognised as the holonomy of N' % (run, vol_s + 0.0), log
    eta, fr, vol = found
    cx, cy, cz = canonical(fr['x'], fr['y'], fr['z'])
    kap = cx * cx + cy * cy + cz * cz - cx * cy * cz - 2
    row = '\t'.join([run, '%+d' % eta[0], '%+d' % eta[1]] + [mp.nstr(v, 30, strip_zeros=False) for c in (cx, cy, cz)
                                                              for v in (mp.re(c), mp.im(c))])
    line = ('%s\tSnapPy volume of N %.6f\tvolume of the polyhedron built here %.6f\tsigns (%+d, %+d)\t'
            'tr a %.6f%+.6fi\ttr b %.6f%+.6fi\ttr a b %.6f%+.6fi\ttr a b a^-1 b^-1 %.6f\t'
            'the relators as matrices at 60 digits: off by less than 1e-45: %s\tleast singular value of their Jacobian above 0.01: %s' % (
                run, vol_s + 0.0, vol + 0.0, eta[0], eta[1],
                float(mp.re(cx)) + 0.0, float(mp.im(cx)) + 0.0, float(mp.re(cy)) + 0.0, float(mp.im(cy)) + 0.0,
                float(mp.re(cz)) + 0.0, float(mp.im(cz)) + 0.0, float(mp.re(kap)) + 0.0,
                fr['relators'] < mp.mpf(10) ** -45, fr['rigid'] > mp.mpf('0.01')))
    return row, line, log

def main(runs):
    import multiprocessing
    results = []
    with multiprocessing.Pool(2) as pool:
        for res in pool.imap(one_run, runs, chunksize=1):
            print('\n'.join(res[2]), flush=True)
            results.append(res)
    return [r for r, _, _ in results if r], [l for _, l, _ in results]

if __name__ == '__main__':
    runs = sys.argv[1:] or RUNS
    rows, lines = main(runs)
    if not sys.argv[1:]:
        head = 'run\tsign e_a\tsign e_b\tRe tr a\tIm tr a\tRe tr b\tIm tr b\tRe tr ab\tIm tr ab\n'
        (HERE / 'holonomy.tsv').write_text(head + '\n'.join(rows) + '\n')
        (HERE / 'holonomy_out.txt').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))
