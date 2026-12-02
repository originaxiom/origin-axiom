#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0165 (fam3-v1-high-03; roadmap step 5C, frame C's joints C05, the end, and
C06, the channel weights), in part: a second computation in this seat's own code. It imports this seat's frame C
(frame_c_peer.py, written for its step 2 notes; since run 3 a byte-for-byte copy beside this script, with the two end
tables it reads in main_inputs/, all three pinned by SHA-256) and, for E5 only, four functions of main's B1656 (th_mp,
thc_mp, bil_mp, pair_mp, with the constants they use), copied verbatim into b1656_bil.py and checked statement by
statement against the syntax tree of a copy of main's file pinned by SHA-256 in main_frame/. Nothing of the producer's
is read or imported. No value of the frame's outputs is printed: only residuals, separations, ratios and counts. Nothing
is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0165/q0165_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0165/q0165_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-02_peer_q0165/q0165_check.py --plant E3   # one plant alone; exits 1 if caught

THE CARD, as this seat's masked copy shows it: C05 and C06 irreducible, and not mergeable under roadmap rule 5. Its
visible claims checked here: the cusp areas A_cusp(i) = 4 sqrt(2) and A_cusp(omega) = 6; L_2(i) = 2.719257651; the
end's covariance L(-1/tau) = L(tau) + ln|tau| and its mirror invariance at tau_a = 1/4 + (3/2) i; L_max's corner and
L_ell's smoothness across |tau| = 1 on the polar ray at 80 degrees; the twisted Szego kernel identity P_s / R_s = K_s
against B1656's bil() at tau = i; the horoball integrals at tau = i, (1/5, 2/5): the truncation gap 5.6965e-4 and the
Theorem 90 residual 2.2236e-6 at ell = 2, the residual 3.941e-12 and the gap 4.4399e-7 at ell = 1 (L_1 = L_2 + pi);
frame C's modular invariance for ell in {1/2, 1, 2, 3} and for the weights N_s^gamma, gamma in {0, 1/2, 1}. Not
covered: the Jacobian, the iso-slope pair and the rank-2 separation (their numbers are masked), the card's own step
sizes on the ray, its referee's adversarial points, the scrambling.

DEFINITIONS, the card's (its definitions line is unmasked) as this seat computes them. Lame's equation y'' + (wp(z |
tau) / 4 + c) y = 0 on C / (Z + tau Z); c_*(tau) the c at which the monodromy is Fuchsian (real traces). Base point B0 =
-(1 + tau) / 2; Phi_a, Phi_b the transport matrices of (y, y') along B0 -> B0 + 1 and B0 -> B0 + tau (Taylor steps, wp's
Taylor coefficients from wp'' = 6 wp^2 - g_2 / 2); the loop about the puncture 0, Phi_P = Phi_b^-1 Phi_a^-1 Phi_b Phi_a.
At 0 the Frobenius solutions y1 = z^(1/2) phi1, y2 = y1 log z + z^(1/2) phi2 (phi1 = 1 + O(z^2), phi2 = O(z^2), from
wp's Laurent series, g_2 and g_3 from E_4 and E_6), joined to B0 along the ray; M_gamma the monodromy in that basis.
Then w = y2 / y1 = log z + g(z), g = phi2 / phi1; the loop about 0 acts as w -> w + 2 pi i; the group preserves a line
Re w = rho (the fixed points of every hyperbolic element lie on it); the length-ell horocycle is Re w = -L_ell with
L_ell = 2 pi / ell - rho (so (2 pi / lam) Im B = rho in the card's notation), L_2 = pi - rho; A_cusp = 2 pi min |M_21|
over the group's elements outside the cusp's stabiliser (reduced words of length <= 8), L_max = 2 pi / A_cusp - rho. L~
= L + (1/2) ln Im tau. K_s(z) = e^(2 pi i alpha z) theta_1'(0) theta_1(z + w_s) / (theta_1(z) theta_1(w_s)), w_s = alpha
tau + beta, (alpha, beta) = c_s - (1/2, 1/2) for the channel's characteristic c_s (this seat's table); a0_s = 2 pi i
alpha + theta_1'(w_s) / theta_1(w_s); c_s's closed form F_u(alpha, beta) + pi ln Im tau - 2 pi (gamma_E + ln pi)
(B1919's, as in frame_c_peer); N_exact(L) the integral of |K_s|^2 over the square cell [-1/2, 1/2]^2 minus the horoball
{ln(1/r) - Re g(z) > L} at tau = i (polar Gauss-Legendre, 4 angular pieces, 64 x 64 nodes per piece); N_trunc = 2 pi L +
c_s, N_T90 = N_trunc - pi |a0_s|^2 exp(-2 L). Frame C: this seat's F-bar (frame_c_peer.fbar_mp) with theta_2 on its
analytic branch (the bug PEER_Q0164 reports, fixed here), the end L given, u_s = N_s^gamma R_s with N_s = 2 pi L + c_s -
pi |a0_s|^2 e^(-2L) (gamma = 1/2 is frame C), the seven outputs of W- averaged over the 24 points of order 5. The live
point, masked on the card, read as PEER_Q0164's card states it: tau_0 = 23/100 + 137/100 i, L = 5/2 at ell = 2; L_ell =
5/2 + 2 pi (1/ell - 1/2).

WHAT THIS SEAT KNEW BEFORE: Lame's equation, its monodromy and the invariant form (its PEER_Q0147 check); frame C and
the canonical end from B1927's and B1667's tables (its step 2 notes, PEER_Q0163 and Q0149); the end's covariance (its
V1's V-COV); frame C at tau_0 with L = 5/2 and the level separations (PEER_Q0164); B1919's closed form of c_s; B1656's
bil() (read while writing this); mpmath's principal q^(1/4) in jtheta(1 or 2), recorded in this seat's notes since
October and the cause of PEER_Q0164's C2 failure. Read before writing this condition, in main's B1667 table: L_2(i) =
2.7192576281, cusp areas 5.6568542495 at i and 5.9999999999 at omega, traces (2.83, 2.83, 4) and (3, 3, 6). Not blind to
the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it if and only if E1 to E7
all hold (34 digits for the uniformisation, 30 for the integrals, 40 for the frame):
  E1. At tau = i and tau = e^(i pi / 3), with c = 0 (the accessory parameter the symmetry z -> i z, resp. z -> e^(i pi
      / 3) z, forces): the traces of M_a, M_b, M_a M_b are real within 1e-25; M_P = [[-1, -2 pi i], [0, -1]] within
      1e-25; the six fixed points of M_a, M_b, M_a M_b have one real part within 1e-25; (|tr M_a|, |tr M_b|) =
      (2 sqrt 2, 2 sqrt 2), resp. (3, 3), within 1e-25; A_cusp = 4 sqrt(2), resp. 6, within 1e-20.
  E2. |L_2(i) - 2.719257651| <= 5e-10 (the card's printed digits).
  E3. At tau_a = 1/4 + (3/2) i, -conj(tau_a) and -1/tau_a, each with its own c_* (Newton from 0, all three traces real
      within 1e-25, fixed points on one line within 1e-20): |L_2(-1/tau_a) - L_2(tau_a) - ln|tau_a|| < 1e-20 and
      |L_2(-conj tau_a) - L_2(tau_a)| < 1e-20.
  E4. On tau(t) = e^(t + 4 pi i / 9), t in {0, +-h, +-2h, +-4h}, h = 1/100, d_k = L~(kh) + L~(-kh) - 2 L~(0): for
      L~_max, d_2/d_1 and d_4/d_2 in [1.97, 2.03]; for L~_2, both in [3.90, 4.06] (the card's bands).
  E5. At tau = i, for every non-zero channel of the 24 points and two sectors: max over 8 points z on |z| = 1/4 of
      |P_s(z) / R_s - K_s(z)| / |K_s(z)| < 1e-20, P_s main's pair_mp(bil_mp(x, y, z, tau), s), x = (q_l a, 2 q_l b),
      y = (q_r a, 2 q_r b), R_s P_s's residue (the mean of z P_s(z) over 16 points on |z| = 1/1000).
  E6. At tau = i, L_h = L_2(i) (ell = 2) and L_2(i) + pi (ell = 1): some unit-i channel at (1/5, 2/5) or (1/5, 3/5), in
      either sector, has |N_trunc - N_exact| = 5.6965e-4 and |N_T90 - N_exact| = 2.2236e-6 at ell = 2 and |N_T90 -
      N_exact| = 3.941e-12 at ell = 1, each within 1e-3 relative (E6a); and the same channel has |N_trunc - N_exact| =
      4.4399e-7 at ell = 1 within 1e-3 relative (E6b).
  E7. At tau_0, for ell in {1/2, 1, 2, 3} (gamma = 1/2) and for gamma in {0, 1} (ell = 2): the 24-point W- average at
      T tau_0 (L) and at S tau_0 (L + ln|tau_0|) equals that at tau_0 (L) within 1e-20, every output finite.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or computation; the note says which.
Information: L_2(i) against main's B1667 value; A_cusp from words of length <= 6; the identity L_2 - L_max = pi (1 - 2 /
A_cusp), which holds by the definitions; the residues against this seat's closed form R_s; the quadrature's change from
64 to 96 nodes; each channel's gap ratio e^(2 pi) gap(ell = 1) / gap(ell = 2); at tau_0 the separations ell = 2 against
1, 3 and 1/2 (the card's 0.087965, 0.069484, 0.13818), gamma = 1/2 against 0 and 1, and the frame with against without
the Theorem 90 term (the card's 0.0016642), each the largest difference of the seven outputs.

PRIOR, by hand: E1 holds (the symmetric tori; textbook traces). E2 fails by about 2.3e-8 if main's B1667 value is
right. E3 holds. E4 holds (B1927's corner). E5 holds (B1653's construction). E6: N_exact = 2 pi L + c_s - pi |a0|^2
e^(-2L) + O(e^(-4L)) (the horoball's first-order wobble and the 1/z term integrate to zero), so the ell = 1 gap is the
ell = 2 gap divided by about e^(2 pi): near 1.06e-6 if the ell = 2 gap is 5.6965e-4, not 4.4399e-7. E6a may hold, E6b
should fail, unless this seat misreads the quantity. E7 holds (N_s is a modular scalar attached to each channel).

RUN 2. Run 1 (outputs q0165_run1_*) printed E1 to E6 and stopped in E7 at a conversion error (mpf of a Fraction, in the
ends L_ell). Run 2 changes that one expression and nothing else; the condition above is unchanged.

RUN 3. Main's sandboxed rerun returned run 2's script at intake: it changed sys.path, called exec and compile (to take
main's B1656 functions), and imported frame_c_peer from another folder. Run 3 changes only that: frame_c_peer.py and its
two tables are copied beside this script and pinned, and the B1656 statements are copied verbatim into b1656_bil.py and
checked against the pinned file's syntax tree. The computation and the condition are unchanged.

PLANTS (--control: all at once; --plant E#: one alone; exit 1 if caught): E1 c = 1/100 at tau = i; E2 L_2 read from
rho + pi in place of pi - rho; E3 the S image's end shifted by -ln|tau_a|; E4 the corner ratios taken from L~_2; E5
K_s built with beta + 1/5; E6 the Theorem 90 term with exp(-L) in place of exp(-2 L); E7 the end not shifted under S.
"""
import ast
import hashlib
import pathlib
import sys
from fractions import Fraction as Fr

import mpmath as mpm

import b1656_bil
import frame_c_peer as F

HERE = pathlib.Path(__file__).resolve().parent
PINS = {"frame_c_peer.py": "07bddfd37603ed492e32441983c7278ea614d2fd40aafcb85e1b155be2d89bbf",
        "main_inputs/grid.json": "11d822f4357d1cb562078b3673826b228ab43ed3547bb414c7282d7b88b1dc29",
        "main_inputs/the_canonical_cusp.json": "688152749777970f21a85b3278a39ae33884b9ae99623d5eec541f41de34a774"}
for _name, _sha in PINS.items():
    if hashlib.sha256((HERE / _name).read_bytes()).hexdigest() != _sha:
        raise SystemExit("%s does not match its pin" % _name)

PARTS = ["E1", "E2", "E3", "E4", "E5", "E6", "E7"]
if "--control" in sys.argv:
    PLANT = set(PARTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
MAIN_B1656 = HERE / "main_frame" / "the_electrons_zero_v1.py"
MAIN_B1656_SHA = "e07a852de9b96b61d516bfbbb6a346174793a96052e5d9a4736055da6d549b99"
CARD = {"L2i": "2.719257651", "gap2": "5.6965e-4", "res2": "2.2236e-6", "res1": "3.941e-12", "gap1": "4.4399e-7"}
DPS_U, DPS_I, DPS_F = 34, 30, 40


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  (information) " + text, flush=True)


# ---------------------------------------------------------------- the torus and Lame's equation
class Torus:
    def __init__(self, tau):
        self.tau = mpm.mpc(tau)
        self.q = mpm.exp(1j * mpm.pi * self.tau)
        qq = mpm.exp(2j * mpm.pi * self.tau)
        self.E2 = 1 - 24 * mpm.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mpm.inf])
        E4 = 1 + 240 * mpm.nsum(lambda n: n ** 3 * qq ** n / (1 - qq ** n), [1, mpm.inf])
        E6 = 1 - 504 * mpm.nsum(lambda n: n ** 5 * qq ** n / (1 - qq ** n), [1, mpm.inf])
        self.g2 = 4 * mpm.pi ** 4 * E4 / 3
        self.g3 = 8 * mpm.pi ** 6 * E6 / 27
        self.lap = [None, self.g2 / 20, self.g3 / 28]     # wp = 1/z^2 + sum_k lap[k] z^(2k)
        for k in range(3, 130):
            self.lap.append(mpm.mpf(3) / ((2 * k + 3) * (k - 2)) *
                            mpm.fsum(self.lap[m] * self.lap[k - 1 - m] for m in range(1, k - 1)))
        self.rconv = min(abs(m + n * self.tau) for m in range(-3, 4) for n in range(-3, 4) if (m, n) != (0, 0))

    def wp(self, z):
        t = [mpm.jtheta(1, mpm.pi * z, self.q, d) for d in range(3)]
        return -mpm.pi ** 2 * (t[2] * t[0] - t[1] ** 2) / t[0] ** 2 - mpm.pi ** 2 * self.E2 / 3

    def wp1(self, z):
        t = [mpm.jtheta(1, mpm.pi * z, self.q, d) for d in range(4)]
        return -mpm.pi ** 3 * (t[3] * t[0] ** 2 - 3 * t[2] * t[1] * t[0] + 2 * t[1] ** 3) / t[0] ** 3

    def pole_distance(self, z):
        n0 = int(mpm.nint(mpm.im(z) / mpm.im(self.tau)))
        best = mpm.inf
        for n in (n0 - 1, n0, n0 + 1):
            m0 = int(mpm.floor(mpm.re(z - n * self.tau)))
            for m in range(m0 - 1, m0 + 3):
                best = min(best, abs(z - (m + n * self.tau)))
        return best

    def step(self, c, a, h, Y, N=80):
        p = [self.wp(a), self.wp1(a)]
        for n in range(N - 1):
            conv = mpm.fsum(p[k] * p[n - k] for k in range(n + 1))
            p.append((6 * conv - (self.g2 / 2 if n == 0 else 0)) / ((n + 2) * (n + 1)))
        qk = [pk / 4 for pk in p]
        qk[0] += c
        out = mpm.matrix(2, 2)
        for col in range(2):
            y = [Y[0, col], Y[1, col]]
            for n in range(N - 1):
                y.append(-mpm.fsum(qk[k] * y[n - k] for k in range(n + 1)) / ((n + 2) * (n + 1)))
            out[0, col] = mpm.fsum(y[n] * h ** n for n in range(N + 1))
            out[1, col] = mpm.fsum(n * y[n] * h ** (n - 1) for n in range(1, N + 1))
        return out

    def transport(self, c, z0, z1):
        Y = mpm.eye(2)
        a = z0
        while abs(z1 - a) > mpm.mpf(10) ** (-mpm.mp.dps + 5):
            hmax = mpm.mpf("0.3") * self.pole_distance(a)
            h = z1 - a
            if abs(h) > hmax:
                h = h / abs(h) * hmax
            Y = self.step(c, a, h, Y)
            a = a + h
        return Y

    def frob(self, c, K=120):
        Q = [c] + [self.lap[j] / 4 for j in range(1, K + 1)]
        a, b = [mpm.mpf(1)], [mpm.mpf(0)]
        for k in range(1, K + 1):
            a.append(-mpm.fsum(Q[j] * a[k - 1 - j] for j in range(k)) / (4 * k * k))
            b.append((-4 * k * a[k] - mpm.fsum(Q[j] * b[k - 1 - j] for j in range(k))) / (4 * k * k))
        return a, b


def series(co, z, der=False):
    """sum co[k] z^(2k) and its z-derivative"""
    z2 = z * z
    v = mpm.fsum(co[k] * z2 ** k for k in range(len(co)))
    if not der:
        return v
    d = mpm.fsum(2 * k * co[k] * z ** (2 * k - 1) for k in range(1, len(co)))
    return v, d


def uniformise(T, c, maxlen=8):
    """the monodromy in the Frobenius basis at 0 and what follows from it"""
    tau = T.tau
    B0 = -(1 + tau) / 2
    Pa = T.transport(c, B0, B0 + 1)
    Pb = T.transport(c, B0, B0 + tau)
    PP = Pb ** -1 * Pa ** -1 * Pb * Pa
    a, b = T.frob(c)
    zm = B0 / abs(B0) * T.rconv * mpm.mpf("0.3")
    Pm = T.transport(c, B0, zm)
    lz = mpm.log(zm)
    sq = mpm.exp(lz / 2)
    p1, d1 = series(a, zm, True)
    p2, d2 = series(b, zm, True)
    y1, y1d = sq * p1, sq * (p1 / (2 * zm) + d1)
    y2 = y1 * lz + sq * p2
    y2d = y1d * lz + y1 / zm + sq * (p2 / (2 * zm) + d2)
    Fm = mpm.matrix([[y1, y2], [y1d, y2d]])
    C = Pm ** -1 * Fm
    Ci = C ** -1
    Ma, Mb, MP = Ci * Pa * C, Ci * Pb * C, Ci * PP * C
    tr = [Ma[0, 0] + Ma[1, 1], Mb[0, 0] + Mb[1, 1], (Ma * Mb)[0, 0] + (Ma * Mb)[1, 1]]
    target = mpm.matrix([[-1, -2j * mpm.pi], [0, -1]])
    mp_err = max(abs(MP[i, j] - target[i, j]) for i in range(2) for j in range(2))
    fps = []
    for M in (Ma, Mb, Ma * Mb):
        A2, B1, C0 = M[1, 0], M[0, 0] - M[1, 1], -M[0, 1]
        disc = mpm.sqrt(B1 * B1 - 4 * A2 * C0)
        fps += [(-B1 + disc) / (2 * A2), (-B1 - disc) / (2 * A2)]
    rho = mpm.fsum(mpm.re(f) for f in fps) / len(fps)
    spread = max(abs(mpm.re(f) - rho) for f in fps)
    # A_cusp: 2 pi min |M_21| over reduced words, by length
    gens = [(0, Ma), (1, Ma ** -1), (2, Mb), (3, Mb ** -1)]
    inv = {0: 1, 1: 0, 2: 3, 3: 2}
    level = [(g, M) for g, M in gens]
    best = {}
    cur = mpm.inf
    for L in range(1, maxlen + 1):
        for g, M in level:
            v = abs(M[1, 0])
            if v > mpm.mpf(10) ** -20:
                cur = min(cur, v)
        best[L] = 2 * mpm.pi * cur
        if L < maxlen:
            level = [(h, M * Mh) for g, M in level for h, Mh in gens if h != inv[g]]
    return {"tr": tr, "mp_err": mp_err, "rho": rho, "spread": spread, "A": best[maxlen], "A6": best.get(6),
            "L2": mpm.pi - rho, "Lmax": 2 * mpm.pi / best[maxlen] - rho, "frob": (a, b), "Ma": Ma, "Mb": Mb}


def solve_c(T, c0=0, tol=None):
    tol = tol or mpm.mpf(10) ** -(mpm.mp.dps - 6)
    c = mpm.mpc(c0)
    B0 = -(1 + T.tau) / 2
    h = mpm.mpf(10) ** -12

    def trs(cc):
        Pa = T.transport(cc, B0, B0 + 1)
        Pb = T.transport(cc, B0, B0 + T.tau)
        return Pa[0, 0] + Pa[1, 1], Pb[0, 0] + Pb[1, 1]
    for _ in range(40):
        ta, tb = trs(c)
        if max(abs(mpm.im(ta)), abs(mpm.im(tb))) < tol:
            return c
        ta2, tb2 = trs(c + h)
        da, db = (ta2 - ta) / h, (tb2 - tb) / h
        J = mpm.matrix([[mpm.im(da), mpm.re(da)], [mpm.im(db), mpm.re(db)]])
        d = mpm.lu_solve(J, mpm.matrix([-mpm.im(ta), -mpm.im(tb)]))
        dc = mpm.mpc(d[0], d[1])
        if abs(dc) > mpm.mpf(1) / 4:
            dc = dc / abs(dc) / 4
        c = c + dc
    return None


# ---------------------------------------------------------------- the kernel and the horoball integral
def gl(n):
    xs, ws = [], []
    for i in range(1, n + 1):
        x = mpm.cos(mpm.pi * (i - mpm.mpf(1) / 4) / (n + mpm.mpf(1) / 2))
        for _ in range(100):
            p0, p1 = mpm.mpf(1), x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1)
            dx = p1 / dp
            x -= dx
            if abs(dx) < mpm.mpf(10) ** -(mpm.mp.dps + 2):
                break
        p0, p1 = mpm.mpf(1), x
        for k in range(2, n + 1):
            p0, p1 = p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k
        dp = n * (x * p1 - p0) / (x * x - 1)
        xs.append(x)
        ws.append(2 / ((1 - x * x) * dp * dp))
    return xs, ws


def kernel(tau, al, be, plant=False):
    """K_s for the characteristic (al, be) + (1/2, 1/2); returns K(z) and a0"""
    q = mpm.exp(1j * mpm.pi * tau)
    alm = F._f2m(al)
    bem = F._f2m(be) + (mpm.mpf(1) / 5 if plant else 0)
    w = alm * tau + bem
    t1p = mpm.pi * mpm.jtheta(1, 0, q, 1)
    tw = mpm.jtheta(1, mpm.pi * w, q)
    C0 = t1p / tw
    alr = F._f2m(al % 1)
    wr = alr * tau + F._f2m(be)
    a0 = 2j * mpm.pi * alr + mpm.pi * mpm.jtheta(1, mpm.pi * wr, q, 1) / mpm.jtheta(1, mpm.pi * wr, q)

    def K(z):
        return mpm.exp(2j * mpm.pi * alm * z) * C0 * mpm.jtheta(1, mpm.pi * (z + w), q) / mpm.jtheta(1, mpm.pi * z, q)
    return K, a0


def horoball_N(K, gco, L, n):
    """the integral of |K|^2 over the square cell at tau = i minus the horoball {ln(1/r) - Re g > L}"""
    xs, ws = gl(n)
    a, b = gco
    pieces = [(-mpm.pi / 4, mpm.pi / 4, lambda t: 1 / (2 * mpm.cos(t))),
              (mpm.pi / 4, 3 * mpm.pi / 4, lambda t: 1 / (2 * mpm.sin(t))),
              (3 * mpm.pi / 4, 5 * mpm.pi / 4, lambda t: -1 / (2 * mpm.cos(t))),
              (5 * mpm.pi / 4, 7 * mpm.pi / 4, lambda t: -1 / (2 * mpm.sin(t)))]
    tot = mpm.mpf(0)
    for ta, tb, Rf in pieces:
        for xi, wi in zip(xs, ws):
            th = (tb - ta) / 2 * xi + (tb + ta) / 2
            e = mpm.expj(th)
            r = mpm.exp(-L)
            for _ in range(60):
                z = r * e
                p1, d1 = series(a, z, True)
                p2, d2 = series(b, z, True)
                g, gd = p2 / p1, (d2 * p1 - p2 * d1) / p1 ** 2
                Fv = -mpm.log(r) - mpm.re(g) - L
                Fd = -1 / r - mpm.re(gd * e)
                dr = Fv / Fd
                r -= dr
                if abs(dr) < mpm.mpf(10) ** -(mpm.mp.dps + 2):
                    break
            s_lo, s_hi = -mpm.log(Rf(th)), -mpm.log(r)
            inner = mpm.mpf(0)
            for xj, wj in zip(xs, ws):
                s = (s_hi - s_lo) / 2 * xj + (s_hi + s_lo) / 2
                rr = mpm.exp(-s)
                inner += wj * abs(K(rr * e)) ** 2 * rr * rr
            tot += wi * (tb - ta) / 2 * inner * (s_hi - s_lo) / 2
    return tot


# ---------------------------------------------------------------- main's B1656 functions, by their syntax tree
def load_b1656():
    """b1656_bil's statements, each checked verbatim against the pinned main file's syntax tree"""
    raw = MAIN_B1656.read_bytes()
    if hashlib.sha256(raw).hexdigest() != MAIN_B1656_SHA:
        raise SystemExit("main's B1656 copy does not match its pin")
    text = raw.decode()
    tree = ast.parse(text)
    keep_names = {"QI", "QJ", "QK", "EPS", "UNITS", "I", "EC"}
    keep_defs = {"th_mp", "thc_mp", "bil_mp", "pair_mp"}
    segs = []
    for node in tree.body:
        if isinstance(node, ast.Assign) and all(isinstance(t, ast.Name) and t.id in keep_names for t in node.targets):
            segs.append(ast.get_source_segment(text, node))
        elif isinstance(node, ast.FunctionDef) and node.name in keep_defs:
            segs.append(ast.get_source_segment(text, node))
    copy = (HERE / "b1656_bil.py").read_text()
    if len(segs) != 11 or not copy.endswith("\n".join(segs) + "\n"):
        raise SystemExit("b1656_bil.py is not the pinned file's statements verbatim")
    return vars(b1656_bil)


# ---------------------------------------------------------------- frame C, extended
def fbar_ext(x, y, L, gamma=mpm.mpf(1) / 2, t90=True, dps=DPS_F):
    """frame_c_peer.fbar_mp with theta_2 on its analytic branch, the end L given, weights N_s^gamma, and the Theorem
    90 term optional; 14 numbers in F.KEYS order"""
    mpm.mp.dps = dps
    X, Y_ = mpm.mpf(x), mpm.mpf(y)
    t = mpm.mpc(X, Y_)
    L = mpm.mpf(L)
    q = mpm.exp(1j * mpm.pi * t)
    fix = mpm.exp(1j * mpm.pi * t / 4) / mpm.exp(mpm.log(q) / 4)
    t1p = mpm.pi * mpm.jtheta(1, 0, q, 1) * fix
    th = {}
    for n in (2, 3, 4):
        f = fix if n == 2 else 1
        th[n] = (mpm.jtheta(n, 0, q) * f, -mpm.jtheta(n, 0, q, 2) / 8 * f)
    num = [(-th[2][0] ** 2, -2 * th[2][0] * th[2][1]), (-th[4][0] ** 2, -2 * th[4][0] * th[4][1]),
           (1j * th[3][0] ** 2, 2j * th[3][0] * th[3][1])]
    den = th[2][0] * th[3][0] * th[4][0]
    dden = th[2][1] * th[3][0] * th[4][0] + th[2][0] * th[3][1] * th[4][0] + th[2][0] * th[3][0] * th[4][1]
    qq = mpm.exp(2j * mpm.pi * t)
    e2 = 1 - 24 * mpm.nsum(lambda n: n * qq ** n / (1 - qq ** n), [1, mpm.inf])
    DR = [(dv / den - v * dden / den ** 2) + e2 * (v / den) / 24 for v, dv in num]
    I = mpm.mpc(0, 1)
    qi, qj = mpm.matrix([[I, 0], [0, -I]]), mpm.matrix([[0, 1], [-1, 0]])
    qk = qi * qj
    eps = qj
    S = DR[0] * qi + DR[1] * qj + DR[2] * qk
    St = eps * mpm.matrix([[mpm.conj(S[i, j]) for j in range(2)] for i in range(2)]) * eps.T
    blocks = [qj, qi, qk]
    ED = {s: F._mat(F.EDUAL[s]) for s in F.UNITS}
    by_pt = {}
    for ch in F.CH:
        if ch["zero"]:
            u = 0
        else:
            e = mpm.exp(-2 * I * mpm.pi * F._f2m(ch["x0"]))
            kap = {"1": -I * e, "i": mpm.mpf(-1), "j": -e, "k": I}[ch["s"]]
            R = kap * F._thc_mp(*ch["c"], t) * F._thc_mp(*ch["d"], t) / t1p
            al, be = ch["c"][0] - F.H, ch["c"][1] - F.H
            alr = al % 1
            z = F._f2m(alr) * t + F._f2m(be)
            a0 = 2 * I * mpm.pi * F._f2m(alr) + mpm.pi * mpm.jtheta(1, mpm.pi * z, q, 1) / mpm.jtheta(1, mpm.pi * z, q)
            c = F._F_u_mp(al, be, X, Y_) + mpm.pi * mpm.log(Y_) - 2 * mpm.pi * (mpm.euler + mpm.log(mpm.pi))
            if t90:
                c -= mpm.pi * abs(a0) ** 2 * mpm.exp(-2 * L)
            arg = 2 * mpm.pi * L + c
            u = mpm.power(arg, gamma) * R if arg > 0 else 0
        key = (ch["pt"], ch["sec"])
        by_pt[key] = by_pt.get(key, mpm.zeros(2, 2)) + u * ED[ch["s"]]
    acc = None
    for (a, b) in F.POINTS:
        out, Us = {}, {}
        for sec in F.SECT:
            Mw = by_pt[((a, b), sec)]
            for r, Sr in (("S", S), ("St", St)):
                Ym = mpm.matrix(3, 3)
                for ia, Ba in enumerate(blocks):
                    for ib, Bb in enumerate(blocks):
                        Tm = Ba.T * eps * Sr * Bb
                        Ym[ia, ib] = sum((Tm[m, n] * Mw[m, n] for m in range(2) for n in range(2)), mpm.mpc(0))
                U, sv, _ = mpm.svd_c(Ym)
                order = sorted(range(3), key=lambda i: -sv[i])
                s = [sv[i] for i in order]
                out["%s|%s" % (sec, r)] = [s[1] / s[0], s[2] / s[0]]
                Us[(sec, r)] = mpm.matrix([[U[rr, order[2 - cc]] for cc in range(3)] for rr in range(3)])
        for ru, rd in (("St", "S"), ("S", "St")):
            Uu = Us[("up", ru)]
            V = mpm.matrix([[mpm.conj(Uu[j, i]) for j in range(3)] for i in range(3)]) * Us[("down", rd)]
            out["ckm|%s|%s" % (ru, rd)] = [abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2])]
        vec = [v for k in F.KEYS for v in out[k]]
        acc = vec if acc is None else [p + w for p, w in zip(acc, vec)]
    return [v / len(F.POINTS) for v in acc]


def wm(x, y, L, **kw):
    return F.pick(fbar_ext(x, y, L, **kw), "W-")


def diff(u, v):
    return max(abs(p - q) for p, q in zip(u, v))


# ---------------------------------------------------------------- the parts
def main():
    res = {}
    mpm.mp.dps = DPS_U
    tol25, tol20 = mpm.mpf(10) ** -25, mpm.mpf(10) ** -20

    # E1
    Ti = Torus(mpm.mpc(0, 1))
    zt = mpm.mpc("0.11", "0.07")
    info("wp at 0.11 + 0.07i, theta form against Laurent series: %.1e"
         % float(abs(Ti.wp(zt) - 1 / zt ** 2 - series([0] + Ti.lap[1:60], zt) / 1)))
    Ui = uniformise(Ti, mpm.mpf(1) / 100 if "E1" in PLANT else 0)
    w6 = mpm.exp(1j * mpm.pi / 3)
    Tw = Torus(w6)
    Uw = uniformise(Tw, 0)
    ok = True
    for U, pair, A in ((Ui, 2 * mpm.sqrt(2), 4 * mpm.sqrt(2)), (Uw, mpm.mpf(3), mpm.mpf(6))):
        im = max(abs(mpm.im(t)) for t in U["tr"])
        pr = max(abs(abs(U["tr"][0]) - pair), abs(abs(U["tr"][1]) - pair))
        ok = (ok and im < tol25 and U["mp_err"] < tol25 and U["spread"] < tol25 and pr < tol25
              and abs(U["A"] - A) < tol20)
        info("traces' |Im| %.1e; M_P error %.1e; fixed points' spread %.1e; pair error %.1e; |tr M_a M_b| - "
             "{4 or 3, 6}: %.1e; A_cusp error %.1e (words <= 6: %.1e)"
             % (float(im), float(U["mp_err"]), float(U["spread"]), float(pr),
                float(min(abs(abs(U["tr"][2]) - v) for v in (4, 3, 6))), float(abs(U["A"] - A)),
                float(abs(U["A6"] - A))))
    res["E1"] = bool(ok)
    say("E1 at i and e^(i pi/3), c = 0: real traces, M_P, one invariant line, the trace pairs, A_cusp = 4 sqrt 2 and 6 "
        "(errors %.1e, %.1e): %s" % (float(abs(Ui["A"] - 4 * mpm.sqrt(2))), float(abs(Uw["A"] - 6)), res["E1"]))
    info("L_2 - L_max - pi (1 - 2 / A_cusp) at i: %.1e (an identity of the definitions)"
         % float(abs(Ui["L2"] - Ui["Lmax"] - mpm.pi * (1 - 2 / Ui["A"]))))

    # E2
    Ui0 = Ui if "E1" not in PLANT else uniformise(Ti, 0)
    L2i = Ui0["L2"] if "E2" not in PLANT else Ui0["rho"] + mpm.pi
    d2 = L2i - mpm.mpf(CARD["L2i"])
    res["E2"] = bool(abs(d2) <= mpm.mpf("5e-10"))
    say("E2 L_2(i) minus the card's 2.719257651: %.3e: %s" % (float(d2), res["E2"]))
    info("L_2(i) minus main's B1667 value 2.7192576281085956: %.2e" % float(Ui0["L2"] - mpm.mpf("2.7192576281085956")))
    L2i = Ui0["L2"]

    # E3
    ta = mpm.mpc(mpm.mpf(1) / 4, mpm.mpf(3) / 2)
    vals = {}
    for name, tv in (("a", ta), ("mirror", -mpm.conj(ta)), ("S", -1 / ta)):
        T = Torus(tv)
        c = solve_c(T)
        if c is None:
            vals[name] = None
            continue
        U = uniformise(T, c)
        vals[name] = (U, c)
    if any(v is None for v in vals.values()):
        res["E3"] = False
        say("E3 Newton did not converge: False")
    else:
        ims = max(abs(mpm.im(t)) for v in vals.values() for t in v[0]["tr"])
        spr = max(v[0]["spread"] for v in vals.values())
        shift = mpm.log(abs(ta)) * (-1 if "E3" in PLANT else 1)
        cov = abs(vals["S"][0]["L2"] - vals["a"][0]["L2"] - shift)
        mir = abs(vals["mirror"][0]["L2"] - vals["a"][0]["L2"])
        res["E3"] = bool(ims < tol25 and spr < tol20 and cov < tol20 and mir < tol20)
        say("E3 at tau_a: traces' |Im| %.1e, spread %.1e; covariance %.1e, mirror %.1e: %s"
            % (float(ims), float(spr), float(cov), float(mir), res["E3"]))
        ca, cm, cS = vals["a"][1], vals["mirror"][1], vals["S"][1]
        info("c_*(-conj tau) - conj c_*(tau): %.1e; c_*(-1/tau) - tau^2 c_*(tau): %.1e"
             % (float(abs(cm - mpm.conj(ca))), float(abs(cS - ta ** 2 * ca))))

    # E4
    h = mpm.mpf(1) / 100
    ang = 4 * mpm.pi / 9
    Lt = {}
    c = mpm.mpc(0)
    for k in (0, 1, -1, 2, -2, 4, -4):
        tv = mpm.exp(k * h + 1j * ang)
        T = Torus(tv)
        c = solve_c(T, c)
        U = uniformise(T, c)
        corr = mpm.log(mpm.im(tv)) / 2
        Lt[k] = (U["Lmax"] + corr, U["L2"] + corr, U["spread"])

    def ratios(i):
        d = {k: Lt[k][i] + Lt[-k][i] - 2 * Lt[0][i] for k in (1, 2, 4)}
        return d[2] / d[1], d[4] / d[2]
    rc = ratios(1 if "E4" in PLANT else 0)
    rs = ratios(1)
    res["E4"] = bool(all(1.97 <= v <= 2.03 for v in rc) and all(3.90 <= v <= 4.06 for v in rs))
    say("E4 on the 80-degree ray, h = 1/100: L~_max ratios %.4f, %.4f; L~_2 ratios %.4f, %.4f: %s"
        % (float(rc[0]), float(rc[1]), float(rs[0]), float(rs[1]), res["E4"]))
    info("the ray's fixed points' largest spread %.1e" % float(max(v[2] for v in Lt.values())))

    # E5
    mpm.mp.dps = DPS_I
    B = load_b1656()
    tau = mpm.mpc(0, 1)
    worst, rworst, nch = mpm.mpf(0), mpm.mpf(0), 0
    q = mpm.exp(1j * mpm.pi * tau)
    t1p = mpm.pi * mpm.jtheta(1, 0, q, 1)
    zs = [mpm.mpf(1) / 4 * mpm.expj(2 * mpm.pi * k / 8 + mpm.mpf(1) / 10) for k in range(8)]
    zr = [mpm.mpf(1) / 1000 * mpm.expj(2 * mpm.pi * k / 16) for k in range(16)]
    for ch in F.CH:
        if ch["zero"]:
            continue
        a_, b_ = ch["pt"]
        ql, qr = F.SECT[ch["sec"]]
        xx = (F._f2m(ql * a_), F._f2m(2 * ql * b_))
        yy = (F._f2m(qr * a_), F._f2m(2 * qr * b_))
        Pf = lambda z: B["pair_mp"](B["bil_mp"](xx, yy, z, tau), ch["s"])  # noqa: E731
        Rn = mpm.fsum(z * Pf(z) for z in zr) / 16
        e = mpm.exp(-2j * mpm.pi * F._f2m(ch["x0"]))
        kap = {"1": -1j * e, "i": mpm.mpf(-1), "j": -e, "k": 1j}[ch["s"]]
        Rf = kap * F._thc_mp(*ch["c"], tau) * F._thc_mp(*ch["d"], tau) / t1p
        rworst = max(rworst, abs(Rn / Rf - 1))
        al, be = ch["c"][0] - F.H, ch["c"][1] - F.H
        K, _ = kernel(tau, al, be, plant="E5" in PLANT)
        for z in zs:
            Kz = K(z)
            worst = max(worst, abs(Pf(z) / Rn - Kz) / abs(Kz))
        nch += 1
    res["E5"] = bool(worst < tol20)
    say("E5 at i, %d non-zero channels: max |P_s / R_s - K_s| / |K_s| %.1e: %s" % (nch, float(worst), res["E5"]))
    info("the residues against this seat's closed form R_s: largest relative difference %.1e" % float(rworst))

    # E6
    gco = Ui0["frob"]
    gco = ([mpm.mpf(0) + v for v in gco[0][:60]], [mpm.mpf(0) + v for v in gco[1][:60]])
    target = {k: mpm.mpf(CARD[k]) for k in ("gap2", "res2", "res1", "gap1")}
    rows = []
    for pt in ((Fr(1, 5), Fr(2, 5)), (Fr(1, 5), Fr(3, 5))):
        for ch in F.CH:
            if ch["pt"] != pt or ch["s"] != "i" or ch["zero"]:
                continue
            al, be = ch["c"][0] - F.H, ch["c"][1] - F.H
            K, a0 = kernel(tau, al, be)
            cs = F._F_u_mp(al, be, 0, 1) - 2 * mpm.pi * (mpm.euler + mpm.log(mpm.pi))
            row = {"pt": pt, "sec": ch["sec"]}
            for tag, L in (("2", L2i), ("1", L2i + mpm.pi)):
                Ne = horoball_N(K, gco, L, 64)
                Nt = 2 * mpm.pi * L + cs
                N9 = Nt - mpm.pi * abs(a0) ** 2 * mpm.exp((-1 if "E6" in PLANT else -2) * L)
                row["gap" + tag], row["res" + tag] = abs(Nt - Ne), abs(N9 - Ne)
                if not rows and tag:
                    row["conv" + tag] = abs(horoball_N(K, gco, L, 96) - Ne)
            rows.append(row)
    rel = lambda v, k: abs(v / target[k] - 1)  # noqa: E731
    hit_a = [r for r in rows if all(rel(r[k], k) <= mpm.mpf("1e-3") for k in ("gap2", "res2", "res1"))]
    hit_b = [r for r in hit_a if rel(r["gap1"], "gap1") <= mpm.mpf("1e-3")]
    res["E6"] = bool(hit_a and hit_b)
    for r in rows:
        print("  (information) %s %s: ell = 2 gap %.5e, residual %.5e; ell = 1 residual %.4e, gap %.5e; "
              "e^(2 pi) gap1 / gap2 %.6f%s" % (r["pt"], r["sec"], float(r["gap2"]), float(r["res2"]), float(r["res1"]),
                               float(r["gap1"]), float(mpm.exp(2 * mpm.pi) * r["gap1"] / r["gap2"]),
                               ("; quadrature 64 -> 96 nodes: %.1e, %.1e" % (float(r["conv2"]), float(r["conv1"]))
                                if "conv2" in r else "")), flush=True)
    say("E6 at i: a unit-i channel at (1/5, 2/5) or (1/5, 3/5) with the card's ell = 2 gap and residual and ell = 1 "
        "residual: %s (%d); with its ell = 1 gap too: %s: %s" % (bool(hit_a), len(hit_a), bool(hit_b), res["E6"]))

    # E7
    x0, y0 = mpm.mpf(23) / 100, mpm.mpf(137) / 100
    mpm.mp.dps = DPS_F
    t0 = mpm.mpc(x0, y0)
    tS = -1 / t0
    lnt = mpm.log(abs(t0)) * (0 if "E7" in PLANT else 1)
    L0 = mpm.mpf(5) / 2
    worst7, finite, base = mpm.mpf(0), True, {}
    cases = [("ell", e, L0 + 2 * mpm.pi * (mpm.mpf(e.denominator) / e.numerator - mpm.mpf(1) / 2), mpm.mpf(1) / 2)
             for e in (Fr(1, 2), Fr(1), Fr(2), Fr(3))]
    cases += [("gamma", g, L0, mpm.mpf(g.numerator) / g.denominator) for g in (Fr(0), Fr(1))]
    for kind, v, L, g in cases:
        b0 = wm(x0, y0, L, gamma=g)
        bT = wm(x0 + 1, y0, L, gamma=g)
        bS = wm(mpm.re(tS), mpm.im(tS), L + lnt, gamma=g)
        mpm.mp.dps = DPS_F
        finite = finite and all(mpm.isfinite(u) for u in b0 + bT + bS)
        worst7 = max(worst7, diff(bT, b0), diff(bS, b0))
        base[(kind, v)] = b0
    res["E7"] = bool(worst7 < tol20 and finite)
    say("E7 at tau_0, ell in {1/2, 1, 2, 3} and gamma in {0, 1}: under T and S, largest difference %.1e: %s"
        % (float(worst7), res["E7"]))
    e2 = base[("ell", Fr(2))]
    info("separations: ell = 2 against 1 %.6f, 3 %.6f, 1/2 %.5f; gamma = 1/2 against 0 %.6f, 1 %.6f"
         % (float(diff(e2, base[("ell", Fr(1))])), float(diff(e2, base[("ell", Fr(3))])),
            float(diff(e2, base[("ell", Fr(1, 2))])), float(diff(e2, base[("gamma", Fr(0))])),
            float(diff(e2, base[("gamma", Fr(1))]))))
    info("the frame with against without the Theorem 90 term at tau_0, L = 5/2: %.7f"
         % float(diff(e2, wm(x0, y0, L0, t90=False))))

    verdict = all(res[p] for p in PARTS)
    say("VERDICT: the card holds where this seat checks it (E1-E7): %s; %s" % (verdict, res))
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("plants %s caught: %s" % (sorted(PLANT), caught))
        sys.exit(1 if caught else 0)


if __name__ == "__main__":
    main()
