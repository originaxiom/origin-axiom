#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0164, the parts its definitions fix. Standard library, mpmath, numpy and scipy; main's
extended-precision frame (B1940's frame_mp and its sources, written in beside this script as sm2_frame_kernel.py).

    python3 relays/claims/banking/code/sm2_Q0164_parts.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0164_parts.py --control  # LR's transpose read as RL's fixed line: T1 must fail, exit 1

Exact:
  (T1) B1943's lock: with L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]], A = LR: Smith(A - I) = (1, 1), Smith(A + I) = (1, 5);
       over N = 2..60, the orders N at which A fixes a point of exact order N up to sign (A v = +-v mod N): for LR and RL
       only N = 5, LR's fixed points k (1, 2) / 5 and RL's k (1, 3) / 5; for LRR the orders {2, 3, 6}.
  (T3) the quaternion identity eps Q_a^* eps^T = +Q_a for a = i, j, k (q_i = diag(i, -i), q_j = eps = [[0, 1], [-1, 0]],
       q_k = q_i q_j), in Gaussian integers.
With main's frame at the card's fixed end L_0 = 5/2 and tau_0 = 23/100 + 137i/100:
  (T0, T4) the 7-vectors of both worlds unchanged under T (tau + 1, L_0), S (-1/tau, L_0 + ln|tau_0|) and the mirror
       (-conj tau, L_0), within 1e-20; and the W-/W+ separation, read as the largest difference of their 7-vectors, at tau_0
       and at 3i/2 against the card's 0.06007 and 0.095633 (the card does not define the separation; this is my reading).
Not recomputed: the levels N = 2..7 (main's frame is the order-5 one), the covariant-section countermodels (D^2 R,
E_4 R + 3 D^2 R), the covariant Kahler metrics, the k_2 = 2 partner, the Q-RREF commutants.
Not defined on the card: a joint, "joints_removed", and what a countermodel's existence proves about irreducibility.
"""
import math, sys
from fractions import Fraction as Fr
import mpmath as mp
import sympy
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
import sm2_frame_kernel as K          # main's frame, written in beside this script

CONTROL = "--control" in sys.argv
ok = {}
# ---------------------------------------------------------------- (T1)
def mul(a, b): return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
L = [[1, 1], [0, 1]]; R = [[1, 0], [1, 1]]
LR, RL, LRR = mul(L, R), mul(R, L), mul(mul(L, R), R)
def smith(M): D = smith_normal_form(sympy.Matrix(M), domain=ZZ); return sorted(abs(D[i, i]) for i in range(2))
s_m = smith([[LR[0][0] - 1, LR[0][1]], [LR[1][0], LR[1][1] - 1]]); s_p = smith([[LR[0][0] + 1, LR[0][1]], [LR[1][0], LR[1][1] + 1]])
def fixed_orders(A):
    out = set(); pts = {}
    for N in range(2, 61):
        for x in range(N):
            for y in range(N):
                if math.gcd(math.gcd(x, y), N) != 1: continue          # exact order N
                u = ((A[0][0] * x + A[0][1] * y) % N, (A[1][0] * x + A[1][1] * y) % N)
                if u == (x, y) or u == ((-x) % N, (-y) % N):
                    out.add(N); pts.setdefault(N, set()).add((x, y))
    return out, pts
o_lr, p_lr = fixed_orders(LR); o_rl, p_rl = fixed_orders(RL if not CONTROL else [[LR[0][0], LR[1][0]], [LR[0][1], LR[1][1]]][::-1]); o_lrr, _ = fixed_orders(LRR)
line = lambda pts, v: pts == {((k * v[0]) % 5, (k * v[1]) % 5) for k in range(1, 5)}
ok["T1"] = (s_m == [1, 1] and s_p == [1, 5] and o_lr == {5} and o_rl == {5} and line(p_lr[5], (1, 2)) and line(p_rl.get(5, set()), (1, 3))
            and o_lrr == {2, 3, 6})
print("T1: Smith(LR - I) %s, Smith(LR + I) %s; fixed orders up to sign over 2..60: LR %s, RL %s, LRR %s" % (s_m, s_p, sorted(o_lr), sorted(o_rl), sorted(o_lrr)))
# ---------------------------------------------------------------- (T3)
I_ = sympy.I
qi = sympy.Matrix([[I_, 0], [0, -I_]]); qj = sympy.Matrix([[0, 1], [-1, 0]]); qk = qi * qj; eps = qj
ok["T3"] = all(sympy.simplify(eps * q.conjugate() * eps.T - q) == sympy.zeros(2, 2) for q in (qi, qj, qk))
# ---------------------------------------------------------------- (T0, T4) main's frame at L_0 = 5/2
L0 = mp.mpf(5) / 2
W = {"W-": ["up|L_2|St", "down|L_2|S", "ckm|L_2|St|S"], "W+": ["up|L_2|S", "down|L_2|St", "ckm|L_2|S|St"]}
def vec(f, w): return [v for k in W[w] for v in f[k]]
mp.mp.dps = 40
t0 = mp.mpc(mp.mpf(23) / 100, mp.mpf(137) / 100)
def F(t, Lend): return K.fbar(mp.re(t), mp.im(t), L2=Lend, dps=40)
f0 = F(t0, L0)
fT = F(t0 + 1, L0)
fS = F(-1 / t0, L0 + mp.log(abs(t0)))
fM = F(-mp.conj(t0), L0)
dev = max(abs(a - b) for g in (fT, fS, fM) for w in W for a, b in zip(vec(f0, w), vec(g, w)))
ok["T0 invariance"] = dev < mp.mpf(10) ** -20
sep0 = max(abs(a - b) for a, b in zip(vec(f0, "W-"), vec(f0, "W+")))
fm = F(mp.mpc(0, mp.mpf(3) / 2), L0)
sepm = max(abs(a - b) for a, b in zip(vec(fm, "W-"), vec(fm, "W+")))
ok["T4 separations"] = abs(sep0 - mp.mpf("0.06007")) < mp.mpf("0.000005") and abs(sepm - mp.mpf("0.095633")) < mp.mpf("0.0000005")
print("T0/T4: both worlds unchanged under T, S (covariant end) and the mirror within 1e-20: %s; separations, read as the largest difference,"
      " at tau_0 within 5e-6 of 0.06007 and at 3i/2 within 5e-7 of 0.095633: %s" % (ok["T0 invariance"], ok["T4 separations"]))
print("DECISIVE: T1, Smith(LR - I) = (1, 1), Smith(LR + I) = (1, 5); over N = 2..60 LR and RL fix points up to sign only at N = 5, on the lines"
      " k(1, 2)/5 and k(1, 3)/5, and LRR at {2, 3, 6}: %s" % ok["T1"])
print("DECISIVE: T3, eps Q_a^* eps^T = Q_a for a = i, j, k exactly: %s" % ok["T3"])
print("DECISIVE: T0, main's frame at L_0 = 5/2 is unchanged under T, S with the covariant end, and the mirror, within 1e-20, in both worlds: %s; T4,"
      " the W-/W+ separations, read as the largest difference of the 7-vectors, are the card's 0.06007 and 0.095633: %s" % (ok["T0 invariance"], ok["T4 separations"]))
print("NOT RECOMPUTED: levels 2..7, the covariant-section countermodels, the covariant Kahler metrics, the k_2 = 2 partner, the commutants")
print("NOT DEFINED ON THE CARD: a joint, joints_removed, and how a countermodel proves irreducibility")
good = ok["T1"] and ok["T3"] and ok["T0 invariance"] and not CONTROL
print("RESULT: %s" % ("RETURN: the exact parts and the frame's invariances reproduce; the theorem rests on undefined joints" if good
                      else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
