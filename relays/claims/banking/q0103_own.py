#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0103: an own recomputation from the claim card's definitions, sharing nothing with
the producer's code. Derivation only: no value is compared with a measured one.
  S the shears P_1, P_2, P_3 and the lines they fix; the primes 2..23 where R_p = P^1(F_p) minus T_cusp is one C_omega-orbit
    of size 3; where U_1, U_2, U_3 are all parabolic; where each fixes one line and their union is R_p; the Jacobian of
    W_{6,tr} at (3, 3, 3).
  P on Vecs(p), Rays(p), P^1(F_p), p = 2..23: W_{6,omega} commutes with C_{3,omega}; the mirror tau fixes W and inverts
    C_{3,omega} (an exact intertwiner H_1 -> H_2, hence equal charged charpolys); dim ker_Q(W^2 - 3W + I) (exact rank over Z);
    the golden primes and the pure-cover golden primes.
  B O_27 x Leg(5): W_{6,diag} with g_{C_3} = (C_tr, -C_0); the doubled charged spectrum against the neutral one, the
    unpaired part against the roots of (y^2 - 6y + 4)^2 (y^2 + 6y + 4)^2.
  E E_{phi^2} in Leg(5): its T_leg-eigenbasis; on a (theta, alpha) grid W_sys / W_cusp - phi^2, the I_4 and I_6 identities;
    the C_{3,omega}-orbit of e_+ and I_6 on it.
    python3 relays/claims/banking/q0103_own.py               the decisive run
    python3 relays/claims/banking/q0103_own.py --control     the failing control: R replaced by R^T (= L) in W_{6,omega},
                                                             which must lose the golden kernel at p = 5
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
import re as _re
_print = print
def _stable(s):
    """decisive lines free of machine noise: a number at or below 1e-9 in scientific notation prints as ~0, and a decimal
    with nine or more places as nine significant digits"""
    s = _re.sub(r"(?<![<>=] )-?\d+(?:\.\d+)?e([-+])(\d+)",
                lambda m: "~0" if float(m.group(0)) == 0 or (m.group(1) == "-" and int(m.group(2)) >= 9) else m.group(0), s)
    return _re.sub(r"-?\d+\.\d{9,}", lambda m: "%.9g" % float(m.group(0)), s)
def print(*a, **k):
    if a and isinstance(a[0], str) and a[0].startswith("DECISIVE:"):
        a = (_stable(a[0]),) + a[1:]
    _print(*a, **k)
from collections import deque
import numpy as np
import sympy as sp
import flint

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False

PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23]
def mat(a, b, c, d):
    return np.array([[a, b], [c, d]], dtype=np.int64)
L, R = mat(1, 1, 0, 1), mat(1, 0, 1, 1)
Ri = mat(1, 0, -1, 1)
Cw = L @ Ri
C3 = -Cw
TAU = mat(0, 1, 1, 0)
I2 = np.eye(2, dtype=np.int64)
assert (Cw == mat(0, 1, -1, 1)).all() and (np.linalg.matrix_power(Cw, 3) == -I2).all()
RW = L if CONTROL else R            # the control's R^T

# S
def line(v, p):
    x, y = v[0] % p, v[1] % p
    if x == 0:
        return (0, 1)
    return (1, (y * pow(int(x), -1, p)) % p)
def P1(p):
    return [(1, 0), (0, 1)] + [(1, b) for b in range(1, p)]
def act(M, v, p):
    return ((M[0, 0] * v[0] + M[0, 1] * v[1]) % p, (M[1, 0] * v[0] + M[1, 1] * v[1]) % p)
Cwi = np.round(np.linalg.inv(Cw)).astype(np.int64)
P_1, P_2, P_3 = L, Cw @ L @ Cwi, Cw @ Cw @ L @ Cwi @ Cwi
shears_ok = (P_2 == Ri).all() and (P_3 == mat(0, 1, -1, 2)).all()
Tc = {(1, 0), (0, 1), (1, 1)}
fixed_ok = all({l for l in P1(p) if line(act(P, l, p), p) == l} == {t} for p in PRIMES
               for P, t in ((P_1, (1, 0)), (P_2, (0, 1)), (P_3, (1, 1))))
U1 = L @ R
U2, U3 = Cw @ U1 @ Cwi, Cw @ Cw @ U1 @ Cwi @ Cwi
sys_ok = (U1 == mat(2, 1, 1, 1)).all() and (U2 == mat(2, -1, -1, 1)).all() and (U3 == mat(0, 1, -1, 3)).all()
triplet, parab, exact = [], [], []
for p in PRIMES:
    Rp = [l for l in P1(p) if l not in Tc]
    orb = {line(act(np.linalg.matrix_power(Cw, j), Rp[0], p), p) for j in range(6)} if Rp else set()
    if len(Rp) == 3 and orb == set(Rp):
        triplet.append(p)
    def parabolic(U):
        if ((U - I2) % p == 0).all() or ((U + I2) % p == 0).all():
            return False
        return ((np.linalg.matrix_power(U - I2, 2)) % p == 0).all() or ((np.linalg.matrix_power(U + I2, 2)) % p == 0).all()
    if all(parabolic(U) for U in (U1, U2, U3)):
        parab.append(p)
        fx = [{l for l in P1(p) if line(act(U, l, p), p) == l} for U in (U1, U2, U3)]
        if all(len(f) == 1 for f in fx) and set().union(*fx) == set(Rp):
            exact.append(p)
x, y, z = sp.symbols("x y z")
Ltr = lambda v: (v[0], v[2], v[0] * v[2] - v[1])
Rtr = lambda v: (v[2], v[1], v[1] * v[2] - v[0])
Ctr = lambda v: (v[1], v[2], v[0])
Ctri = lambda v: (v[2], v[0], v[1])
def it(f, n, v):
    for _ in range(n):
        v = f(v)
    return v
X = (x, y, z)
Wtr = [0, 0, 0]
for j in range(3):
    u = it(Ctri, j, X)
    s = [a + b for a, b in zip(Ltr(u), Rtr(u))]
    s = it(Ctr, j, s)
    Wtr = [a + b for a, b in zip(Wtr, s)]
Jm = sp.Matrix(Wtr).jacobian(X).subs({x: 3, y: 3, z: 3})
jev = sorted(sum(([k] * m for k, m in Jm.eigenvals().items()), []), reverse=True)
show("S shears P_2 = R^-1, P_3 = [[0, 1], [-1, 2]]; each fixes only its T_cusp line, p = 2..23; systoles as written; "
     "triplet primes; parabolic-systole primes; exact-match primes; W_{6,tr} Jacobian at (3, 3, 3)",
     (bool(shears_ok), fixed_ok, bool(sys_ok), triplet, parab, exact, jev),
     shears_ok and fixed_ok and sys_ok and triplet == [5] and parab == [5] and exact == [5] and jev == [14, 5, 5])

# P
def perm(M, pts, key):
    ix = {q: i for i, q in enumerate(pts)}
    A = np.zeros((len(pts), len(pts)), dtype=np.int64)
    for i, q in enumerate(pts):
        A[ix[key(act(M, q, P_))], i] = 1
    return A
def spaces(p):
    vecs = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0)]
    rays = sorted({min((a, b), ((-a) % p, (-b) % p)) for a, b in vecs})
    return {"Vecs": (vecs, lambda v: v), "Rays": (rays, lambda v: min(v, ((-v[0]) % p, (-v[1]) % p))),
            "P1": (P1(p), lambda v: line(v, p))}
def W6(pts, key, Lm, Rm):
    C = perm(Cw, pts, key); Ci = C.T
    A = perm(Lm, pts, key) + perm(Rm, pts, key)
    out = np.zeros_like(A)
    for j in range(3):
        Cj = np.linalg.matrix_power(C, j); Cij = np.linalg.matrix_power(Ci, j)
        out += Cj @ A @ Cij
    return out
def nullity(A):
    n = A.shape[0]
    return n - flint.fmpz_mat(A.tolist()).rank()
golden = {k: [] for k in ("Vecs", "Rays", "P1")}
comm_ok = mirror_ok = True
dims = {}
for P_ in PRIMES:
    for name, (pts, key) in spaces(P_).items():
        W = W6(pts, key, L, RW)
        G = perm(C3, pts, key); T = perm(TAU, pts, key)
        comm_ok &= (W @ G == G @ W).all()
        mirror_ok &= (T @ W @ T == W).all() and (T @ G @ T == G @ G).all()
        k = nullity(W @ W - 3 * W + np.eye(len(pts), dtype=np.int64))
        if k > 0:
            golden[name].append(P_)
        if P_ == 5:
            dims[name] = k
pure = [p for p in PRIMES if p not in golden["P1"] and p in golden["Rays"]]
show("P on Vecs, Rays, P^1 for p = 2..23: W_{6,omega} C_3 = C_3 W_{6,omega}; tau W tau = W and tau C_3 tau = C_3^2 "
     "(charged pairing); golden primes on (Vecs, Rays, P^1); pure-cover golden primes; dim ker at p = 5 (Vecs, Rays, P^1)",
     (bool(comm_ok), bool(mirror_ok), golden["Vecs"], golden["Rays"], golden["P1"], pure, dims),
     comm_ok and mirror_ok and pure == [5])

# Leg(5) inside C^(Rays(5))
P_ = 5
rays5, rkey = spaces(5)["Rays"]
rix = {r: i for i, r in enumerate(rays5)}
lines6 = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3), (1, 4)]
B = np.zeros((12, 6))
for i, l in enumerate(lines6):
    B[rix[rkey(l)], i] += 1 / np.sqrt(2)
    B[rix[rkey(((2 * l[0]) % 5, (2 * l[1]) % 5))], i] -= 1 / np.sqrt(2)
def onleg(M_rays):
    Mf = M_rays.astype(float)
    inv = np.abs(Mf @ B - B @ (B.T @ Mf @ B)).max()
    return B.T @ Mf @ B, inv
Wleg, inv_w = onleg(W6(rays5, rkey, L, RW))
Tleg, inv_t = onleg(perm(TAU, rays5, rkey))
Gleg, inv_g = onleg(perm(C3, rays5, rkey))
def leg_signed(M):
    out = np.zeros((6, 6))
    for i, l in enumerate(lines6):
        v = act(M, l, 5); j = lines6.index(line(v, 5)); lj = lines6[j]
        s = next(t for t in range(1, 5) if ((t * lj[0] - v[0]) % 5, (t * lj[1] - v[1]) % 5) == (0, 0))
        out[j, i] = 1 if s in (1, 4) else -1
    return out
signed_ok = all(np.allclose(onleg(perm(M, rays5, rkey))[0], leg_signed(M)) for M in (L, R, Cw, C3, TAU))

# B: O_27 x Leg(5)
def orbit27():
    st = (3, 3, 3); seen = {st}; q = deque([st])
    while q:
        v = q.popleft()
        for f in (Ltr, Rtr):
            u = tuple(t % 27 for t in f(v))
            if u not in seen:
                seen.add(u); q.append(u)
    return sorted(seen)
O27 = orbit27()
oix = {v: i for i, v in enumerate(O27)}
def bperm(f):
    A = np.zeros((72, 72))
    for v in O27:
        A[oix[tuple(t % 27 for t in f(v))], oix[v]] = 1
    return A
Lb, Rb = bperm(Ltr), bperm(Rtr)
def Rtr_inv(v):
    # R_tr(a, b, c) = (c, b, b c - a): inverse (x, y, z) -> (x y - z, y, x)
    return (v[0] * v[1] - v[2], v[1], v[0])
Cb = bperm(lambda v: Rtr_inv(Ltr(v)))
ctr_ok = np.allclose(Cb, bperm(Ctr))
C0 = Ri @ L
Ld, Rd = np.kron(Lb, leg_signed(L)), np.kron(Rb, leg_signed(RW))
Gd = np.kron(Cb, leg_signed(-C0))
S_ = L @ Ri @ L
g_ok = (S_ @ S_ == -I2).all() and (S_ @ S_ @ Ri @ L == -C0).all()
Wd = sum(np.linalg.matrix_power(Gd, j) @ (Ld + Rd) @ np.linalg.matrix_power(Gd.T, j) for j in range(3))
g3 = np.allclose(np.linalg.matrix_power(Gd, 3), np.eye(432))
dcomm = np.abs(Wd @ Gd - Gd @ Wd).max()
w = np.exp(2j * np.pi / 3)
def restrict(Wm, Gm, q):
    Pq = sum(w ** (-q * j) * np.linalg.matrix_power(Gm, j) for j in range(3)) / 3
    U, s, _ = np.linalg.svd(Pq)
    Q = U[:, s > 0.5]
    return Q.conj().T @ Wm @ Q, Q.shape[1]
W0, d0 = restrict(Wd, Gd, 0)
W1, d1 = restrict(Wd, Gd, 1)
neu = list(np.linalg.eigvals(W0)); chg2 = list(2 * np.linalg.eigvals(W1))
unp = []
for r in chg2:
    if neu:
        k = int(np.argmin([abs(r - t) for t in neu]))
        if abs(neu[k] - r) < 1e-6:
            neu.pop(k); continue
    unp.append(r)
want = sorted([3 + 5 ** .5, 3 - 5 ** .5, -3 + 5 ** .5, -3 - 5 ** .5] * 2)
unp_r = sorted(np.real(unp)) if unp else []
unp_ok = len(unp) == 8 and max(abs(np.imag(unp))) < 1e-6 and max(abs(a - b) for a, b in zip(unp_r, want)) < 1e-6
show("B O_27 size; C_tr = R_tr^-1 L_tr; S^2 = -I, S^2 R^-1 L = -C_0; signed-line Leg(5) action; g_{C_3}^3 = 1; "
     "max |[W_{6,diag}, g]|; (d_0, d_1); degree of the unpaired part and its roots (unpaired roots = those of "
     "(y^2 - 6y + 4)^2 (y^2 + 6y + 4)^2 to 1e-6)",
     (len(O27), bool(ctr_ok), bool(g_ok), bool(signed_ok), bool(g3), "%.0e" % dcomm, (d0, d1), len(unp),
      ["%.6f" % t for t in unp_r], bool(unp_ok)),
     len(O27) == 72 and ctr_ok and g_ok and signed_ok and g3 and dcomm < 1e-9 and unp_ok)

# E
phi2 = (3 + 5 ** .5) / 2
ev, V = np.linalg.eig(Wleg)
E = V[:, np.abs(ev - phi2) < 1e-8]
E, _ = np.linalg.qr(np.real_if_close(E))
ok_E = E.shape[1] == 2
if ok_E:
    tw, tv = np.linalg.eigh(E.T @ Tleg @ E)
    ep = E @ tv[:, np.argmax(tw)]; em = E @ tv[:, np.argmin(tw)]
    ep = ep * np.sign(ep[5]); em = em * np.sign(em[3])
    basis_ok = np.allclose(Tleg @ ep, ep) and np.allclose(Tleg @ em, -em) and abs(em[3] - em[4]) < 1e-12 and em[3] > 0
    th, al = np.meshgrid(np.linspace(0, np.pi, 241), np.linspace(-np.pi, np.pi, 241))
    psi = np.cos(th)[..., None] * ep + (np.exp(1j * al) * np.sin(th))[..., None] * em
    pr = np.abs(psi) ** 2
    Wc, Ws = pr[..., :3].sum(-1), pr[..., 3:].sum(-1)
    ratio_dev = np.abs(Ws / Wc - phi2).max()
    I4, I6 = (pr ** 2).sum(-1), (pr ** 3).sum(-1)
    d4 = np.abs(0.3 - I4 - np.sin(al) ** 2 * np.sin(2 * th) ** 2 / 10).max()
    s_, c_, sa = np.sin(th), np.cos(th), np.sin(al)
    d6 = np.abs(11 / 90 - I6 - ((s_ * (4 * c_ ** 2 - 1)) ** 2 / 45 + 2 / 15 * (sa * s_ * c_) ** 2
                                + 4 / 15 * (sa * s_ ** 2 * c_) ** 2)).max()
    orb = [ep, Gleg @ ep, Gleg @ Gleg @ ep]
    def coords(v):
        a, b = ep @ v, em @ v
        return round(float(np.degrees(np.arctan2(b, a))), 6) % 180
    orb_theta = sorted(coords(v) for v in orb)
    orb_I6 = [round(float((np.abs(v) ** 4 * np.abs(v) ** 2).sum()), 12) for v in orb]
    orb_in_E = max(np.linalg.norm(v - E @ (E.T @ v)) for v in orb)
    show("E dim E_{phi^2}; Leg(5) invariant under W, tau, C_3; T_leg basis as written; on a 241 x 241 grid: max |W_sys / W_cusp "
         "- phi^2|, max deviation of the I_4 and I_6 identities; the C_3-orbit of e_+: in E, its theta (degrees), I_6 against 11/90",
         (E.shape[1], "%.0e" % max(inv_w, inv_t, inv_g), bool(basis_ok), "%.1e" % ratio_dev, "%.1e" % d4, "%.1e" % d6,
          "%.0e" % orb_in_E, orb_theta, [abs(t - 11 / 90) < 1e-12 for t in orb_I6]),
         basis_ok and max(inv_w, inv_t, inv_g) < 1e-12 and ratio_dev < 1e-9 and d4 < 1e-12 and d6 < 1e-12 and orb_in_E < 1e-9
         and orb_theta == [0.0, 60.0, 120.0] and all(abs(t - 11 / 90) < 1e-12 for t in orb_I6))
else:
    show("E dim E_{phi^2}", E.shape[1], False)
sys.exit(0 if not CONTROL else (1 if not ok else 0))
