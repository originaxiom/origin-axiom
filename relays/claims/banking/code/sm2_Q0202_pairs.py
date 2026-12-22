#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0202, the conjugate pair's temporal source, recomputed exactly. Standard library and sympy.

    python3 relays/claims/banking/code/sm2_Q0202_pairs.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0202_pairs.py --control  # J without the conjugation (the linear map i sigma_2 (x) I): the temporal source no longer cancels, exit 1

An antilinear map is written as (U, K): v -> U conj(v).
  * Spin: J_s = (i sigma_2, K):
    - J_s^2 = i sigma_2 conj(i sigma_2) = -I;
    - J_s sigma_j J_s^-1 = -sigma_j;
    - J_s (i sigma_j) J_s^-1 = i sigma_j.
  * Internal, in a real frame of dimension 6: K_E = (I, K); for 4 seeded integer skew R_a, K_E R_a K_E = R_a and
    K_E T_a K_E = -T_a with T_a = i R_a.
  * J = J_s (x) K_E on C^2 (x) C^6, with J^2 = -I. For 25 seeded Gaussian-integer local amplitudes psi and every a, j:
    - <J psi, (I (x) T_a) J psi> = -<psi, (I (x) T_a) psi>, so equal occupation of psi and J psi cancels j^0;
    - <J psi, (sigma_j (x) T_a) J psi> = +<psi, (sigma_j (x) T_a) psi>, so the spatial parts add;
    - both expectations are real.
  * Densities: rho = P + J P J^-1 with P = B B^H (5 seeded B of rank 2):
    - rho commutes with J, is positive, and tr(rho (I (x) T_a)) = 0 for every a;
    - each eigenvalue has even multiplicity (checked on the characteristic polynomial), as the J-invariant eigenspaces are quaternionic.
  * The witness: with T t = q t (q = 1, 2 for diag(1, 2, ...) in a rotated frame), psi = e_up (x) t has temporal charge q and
    sigma_3 current q; J psi = (i sigma_2 e_up) (x) conj(t) has spin down and charge -q; the totals are 0 and 2q.
That the conjugation is parallel for Q0008's flat registers (real compact holonomy) is Q0008's premise, not recomputed.
"""
import sys, random
import sympy as sp

CONTROL = "--control" in sys.argv
ok = {}
I2 = sp.eye(2); sx = sp.Matrix([[0, 1], [1, 0]]); sy = sp.Matrix([[0, -sp.I], [sp.I, 0]]); sz = sp.Matrix([[1, 0], [0, -1]])
is2 = sp.I * sy
def kron(A, B): return sp.Matrix(sp.BlockMatrix([[A[i, j] * B for j in range(A.cols)] for i in range(A.rows)]).as_explicit())
cj = lambda M: M.applyfunc(sp.conjugate)
# spin
Us = is2
ok["spin"] = (Us * cj(Us) == -I2 and all(sp.expand(Us * cj(s) * Us.inv() + s) == sp.zeros(2, 2) for s in (sx, sy, sz))
              and all(sp.expand(Us * cj(sp.I * s) * Us.inv() - sp.I * s) == sp.zeros(2, 2) for s in (sx, sy, sz)))
# internal
n = 6; rng = random.Random(20261222)
Rs = []
for _ in range(4):
    R = sp.zeros(n, n)
    for i in range(n):
        for j in range(i + 1, n):
            v = rng.randint(-3, 3); R[i, j] = v; R[j, i] = -v
    Rs.append(R)
Ts = [sp.I * R for R in Rs]
ok["internal"] = all(cj(R) == R and cj(T) == -T and T.H == T for R, T in zip(Rs, Ts))
UJ = kron(Us, sp.eye(n))                              # J v = UJ conj(v): (i sigma_2 K) (x) K_E in the real frame
def Jv(v): return UJ * v if CONTROL else UJ * cj(sp.Matrix(v))      # the control: the same matrix without the conjugation
ok["J^2"] = sp.expand(UJ * cj(UJ)) == -sp.eye(2 * n)
V0 = [kron(I2, T) for T in Ts]; Vs = [kron(s, T) for s in (sx, sy, sz) for T in Ts]
ex = lambda v, M: sp.expand((v.H * M * v)[0, 0])
temp = True; spat = True; real = True
for _ in range(25):
    psi = sp.Matrix([rng.randint(-3, 3) + sp.I * rng.randint(-3, 3) for _ in range(2 * n)])
    Jp = Jv(psi)
    for M in V0:
        a_, b_ = ex(Jp, M), ex(psi, M); temp &= sp.expand(a_ + b_) == 0; real &= sp.im(b_) == 0
    for M in Vs:
        a_, b_ = ex(Jp, M), ex(psi, M); spat &= sp.expand(a_ - b_) == 0; real &= sp.im(b_) == 0
ok["temporal cancels"] = temp; ok["spatial adds"] = spat; ok["real"] = real
# densities
dens = True
for _ in range(5):
    B = sp.Matrix(2 * n, 2, lambda i, j: rng.randint(-2, 2) + sp.I * rng.randint(-2, 2))
    P = B * B.H
    JPJ = UJ * P * UJ.inv() if CONTROL else UJ * cj(P) * UJ.inv()          # J P J^-1 for J = (UJ, K)
    rho = sp.expand(P + JPJ)
    comm = sp.expand(rho * UJ - UJ * (rho if CONTROL else cj(rho))) == sp.zeros(2 * n, 2 * n)           # rho J = J rho
    dens &= comm and all(sp.expand((rho * M).trace()) == 0 for M in V0)
    lam = sp.Symbol("lam"); cp = sp.Poly(sp.expand((rho - lam * sp.eye(2 * n)).det()), lam)
    sq = sp.sqf_list(cp)[1]
    dens &= all(m % 2 == 0 for _, m in sq)
ok["densities"] = dens
# the witness
O = sp.Matrix([[1, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0], [0, 1, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0], [0, 0, 0, 0, 0, 1], [0, 0, 0, 0, 1, 0]])
Rw = sp.zeros(n, n); Rw[0, 1], Rw[1, 0] = -1, 1; Rw[2, 3], Rw[3, 2] = -2, 2; Tw = sp.I * O * Rw * O.T     # eigenvalues +-1, +-2, 0, 0
wit = True
for q in (1, 2):
    tq = [v for val, mult, vecs in Tw.eigenvects() if val == q for v in vecs][0]; tq = tq / sp.sqrt(sp.expand((tq.H * tq)[0, 0]))
    psi = kron(sp.Matrix([1, 0]), tq); Jp = Jv(psi)
    t0 = sp.simplify(ex(psi, kron(I2, Tw)) + ex(Jp, kron(I2, Tw))); s3 = sp.simplify(ex(psi, kron(sz, Tw)) + ex(Jp, kron(sz, Tw)))
    spin_down = sp.simplify(ex(Jp, kron(sz, sp.eye(n)))) == -1
    wit &= t0 == 0 and s3 == 2 * q and spin_down
ok["witness"] = wit
print("spin conjugation: J_s^2 = -I, flips sigma_j, commutes with i sigma_j %s; internal: K_E fixes R_a, flips T_a %s; J^2 = -I %s"
      % (ok["spin"], ok["internal"], ok["J^2"]))
print("25 local amplitudes, 4 generators: temporal vertex odd under J %s, spatial vertices even %s, expectations real %s; densities P + J P J^-1: commute, tr(rho T^0) = 0, even multiplicities %s; witness totals (0, 2q) %s"
      % (ok["temporal cancels"], ok["spatial adds"], ok["real"], ok["densities"], ok["witness"]))
print("DECISIVE: J = (i sigma_2 K) (x) K_E squares to -I, flips sigma_j, commutes with c_j = i sigma_j and R_a, and flips T_a: %s"
      % (ok["spin"] and ok["internal"] and ok["J^2"]))
print("DECISIVE: under J the temporal vertex I (x) T_a changes sign and the spatial vertices sigma_j (x) T_a do not, so equal occupation cancels j^0 pointwise and doubles the spatial current: %s"
      % (ok["temporal cancels"] and ok["spatial adds"] and ok["real"]))
print("DECISIVE: J-invariant positive densities have zero temporal source and even multiplicities, and the witness gives temporal 0 and sigma_3 current 2q: %s"
      % (ok["densities"] and ok["witness"]))
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: every claim reproduces" if good else "the checks do not reproduce: %s" % [k_ for k_, v in ok.items() if not v]))
sys.exit(0 if good else 1)
