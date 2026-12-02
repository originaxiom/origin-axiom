#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0172, the parts its definitions fix. Standard library and mpmath; main's
extended-precision frame (B1940's frame_mp and its sources, written in beside this script as sm2_frame_kernel.py).

    python3 relays/claims/banking/code/sm2_Q0172_parts.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0172_parts.py --control  # the Gieseking matrix read as [[1, 1], [1, 0]] transposed wrongly: T2 must fail, exit 1

Exact, with L = [[1, 1], [0, 1]], R = [[1, 0], [1, 1]]:
  (T3) |det(A - I)| = |2 - tr A| for RL, -RL, RL^2, R^3 L: the card's (1, 5, 2, 3).
  (T2) A_G = [[0, 1], [1, 1]] has det -1 and A_G^2 = RL; A_G and RL fix the same single line mod 5, span(1, 3), A_G with double
       eigenvalue 3 mod 5, RL with -1 mod 5; -RL fixes that line pointwise (eigenvalue +1 mod 5).
Main's frame at the card's L_0 = 2, tau_0 = 1/5 + 13i/10 and tau_1 = -17/100 + 161i/100: both worlds' 7-vectors unchanged under T,
S (end L_0 + ln|tau|) and the mirror within 1e-20 (the card's T1 and T2 invariance, for the flat triplet DR).
Not recomputed: DR* (it changes main's triplet), the N = 3 and 7 frames (main's frame is the order-5 one), J_cp (its weights
w_p are not defined on the card), and the 228-dimensional orbit counts.
Not defined on the card: a joint, joints_removed, and what the switch floor proves about the roadmap.
"""
import sys
import mpmath as mp
import sm2_frame_kernel as K          # main's frame, written in beside this script

CONTROL = "--control" in sys.argv
ok = {}
def mul(a, b): return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def neg(a): return [[-x for x in r] for r in a]
L = [[1, 1], [0, 1]]; R = [[1, 0], [1, 1]]
RL = mul(R, L); RL2 = mul(RL, L); R3L = mul(mul(mul(R, R), R), L)
tor = [abs(2 - (A[0][0] + A[1][1])) for A in (RL, neg(RL), RL2, R3L)]
ok["T3"] = tor == [1, 5, 2, 3]
AG = [[0, 1], [1, 1]] if not CONTROL else [[1, 1], [1, 0]]
det = AG[0][0] * AG[1][1] - AG[0][1] * AG[1][0]
def lines(A, p=5):
    out = {}
    for lam in range(p):
        vs = sorted({min(((k * x) % p, (k * y) % p) for k in range(1, p)) for x in range(p) for y in range(p) if (x, y) != (0, 0)
                     and ((A[0][0] - lam) * x + A[0][1] * y) % p == 0 and (A[1][0] * x + (A[1][1] - lam) * y) % p == 0})
        if vs: out[lam] = vs
    return out
lAG, lRL, lmRL = lines(AG), lines(RL), lines(neg(RL))
span13 = [(1, 3)]
ok["T2"] = (det == -1 and mul(AG, AG) == RL and lAG == {3: span13} and lRL == {4: span13} and lmRL == {1: span13})
print("T3: torsions %s; T2: det A_G %d, A_G^2 = RL %s; fixed lines mod 5 (eigenvalue: lines) A_G %s, RL %s, -RL %s"
      % (tor, det, mul(AG, AG) == RL, lAG, lRL, lmRL))
mp.mp.dps = 40
L0 = mp.mpf(2)
W = {"W-": ["up|L_2|St", "down|L_2|S", "ckm|L_2|St|S"], "W+": ["up|L_2|S", "down|L_2|St", "ckm|L_2|S|St"]}
def vec(f, w): return [v for k in W[w] for v in f[k]]
def F(t, Lend): return K.fbar(mp.re(t), mp.im(t), L2=Lend, dps=40)
dev = mp.mpf(0)
for t0 in (mp.mpc(mp.mpf(1) / 5, mp.mpf(13) / 10), mp.mpc(-mp.mpf(17) / 100, mp.mpf(161) / 100)):
    f0 = F(t0, L0)
    for g in (F(t0 + 1, L0), F(-1 / t0, L0 + mp.log(abs(t0))), F(-mp.conj(t0), L0)):
        dev = max(dev, max(abs(a - b) for w in W for a, b in zip(vec(f0, w), vec(g, w))))
ok["frame invariance"] = dev < mp.mpf(10) ** -20
print("DECISIVE: T3, |det(A - I)| for RL, -RL, RL^2, R^3 L is (1, 5, 2, 3): %s" % ok["T3"])
print("DECISIVE: T2, A_G = [[0, 1], [1, 1]] has det -1 and A_G^2 = RL; A_G (eigenvalue 3), RL (eigenvalue -1) and -RL (eigenvalue +1) fix the"
      " single line span(1, 3) mod 5: %s" % ok["T2"])
print("DECISIVE: main's frame at L_0 = 2, at tau_0 and tau_1, unchanged under T, S (covariant end) and the mirror within 1e-20 in both worlds: %s"
      % ok["frame invariance"])
print("NOT RECOMPUTED: DR*, the N = 3 and 7 frames, the 228-dimensional orbit floor; NOT DEFINED: J_cp's weights w_p, a joint, joints_removed")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: the exact parts and the frame's invariances reproduce; the theorem rests on undefined joints" if good
                      else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
