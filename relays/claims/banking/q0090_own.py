#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0090: an own recomputation from the claim card's definitions alone, sharing nothing
with the producer's code. Derivation only: no value is compared with a measured one. 35-digit mpmath where numerical.
  the five invariants I_1..I_5 on the baseline and on e_1..e_5; R_{a,b} = 1[I_b(e_a) != I_b(0)]; rank_F2(R); det_F2(R).
    python3 relays/claims/banking/q0090_own.py               the decisive run
    python3 relays/claims/banking/q0090_own.py --control     the failing control: the F_3 average applied whatever s_5 is
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys
from itertools import product
import mpmath as mp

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


mp.mp.dps = 35
z3 = mp.exp(2j * mp.pi / 3)


def I1(s1):
    r = 1 if s1 == 0 else 2
    G = sum(z3 ** (-2 * r * b * b) for b in range(3))
    rL = mp.diag([z3 ** (2 * r * j * j) for j in range(3)])
    rS = mp.matrix([[z3 ** (r * a * c) / G for c in range(3)] for a in range(3)])
    C3 = rS.H * rL.H
    I = mp.eye(3)
    Pi = lambda q: (I + z3 ** (-q) * C3 + z3 ** (-2 * q) * C3 * C3) / 3
    t = sum((Pi(1) - Pi(2))[i, i] for i in range(3))
    return 1 if mp.re(t) > 0 else -1


tau = 2j * mp.sqrt(3)
nome = mp.exp(1j * mp.pi * tau)
th1 = lambda z: mp.jtheta(1, mp.pi * z, nome)
th1p0 = mp.pi * mp.jtheta(1, 0, nome, 1)
S = lambda z, p: th1p0 * th1(z + p) / (2 * mp.pi * th1(z) * th1(p))
p0 = mp.mpf("0.21") + mp.mpf("0.13") * tau
zk = [mp.mpf("0.09") + mp.mpf(k) / 3 + (k + 1) * tau / 6 for k in range(3)]
psi = lambda j, z: sum(mp.exp(1j * mp.pi * (3 * tau) * (n + mp.mpf(j) / 3) ** 2 + 2j * mp.pi * (3 * n + j) * z)
                       for n in range(-8, 9))
F3 = mp.matrix([[z3 ** (a * b) / mp.sqrt(3) for b in range(3)] for a in range(3)])


def ratio(p, avg):
    Y = mp.matrix([[psi(j, zk[k]) * S(zk[k] + mp.mpf("0.17") * j, p) for k in range(3)] for j in range(3)])
    H = Y * Y.H
    if avg:
        F2 = F3 * F3
        H = (H + F3 * H * F3.H + F2 * H * F2.H) / 3
    ev = sorted([mp.re(e) for e in mp.eighe(H)[0]], reverse=True)
    sv = [mp.sqrt(max(e, 0)) for e in ev]                   # singular values of H^(1/2)
    return sv[2] / sv[0]


def I25(s2, s5):
    pu, pd = (-p0, p0) if s2 == 0 else (p0, -p0)
    avg = bool(s5) or CONTROL
    ru, rd = ratio(pu, avg), ratio(pd, avg)
    return (1 if rd - ru > 0 else -1), (1 if ru + rd < mp.mpf("0.02") else 0), (ru, rd)


def I3(s3):
    want = 1 if s3 == 0 else -1
    P5 = (-1, -1, -1, 1, 1)
    W = []
    for i in range(5):
        for sg in (2, -2):
            w = [0] * 5; w[i] = sg; W.append(tuple(w))
    kept = [w for w in W if P5[[k for k in range(5) if w[k]][0]] == want]
    doublets = [w for w in kept if w[0] == w[1] == w[2] == 0 and abs(w[3]) + abs(w[4]) == 2]
    return 1 if len(doublets) == 4 else 0


def I4(s4):
    p16, p10 = (-1, -1) if s4 == 0 else (1, 1)
    S16 = [s for s in product((1, -1), repeat=5) if sum(x < 0 for x in s) % 2 == 0]
    V10 = set()
    for i in range(5):
        for sg in (2, -2):
            w = [0] * 5; w[i] = sg; V10.add(tuple(w))
    cnt = 0
    if p10 * p16 * p16 == 1:
        cnt = sum(1 for a in S16 for b in S16 if tuple(-(x + y) for x, y in zip(a, b)) in V10)
    return 1 if cnt == 0 else 0, cnt


def inv(s):
    i2, i5, rr = I25(s[1], s[4])
    return [I1(s[0]), i2, I3(s[2]), I4(s[3])[0], i5], rr


base, rr0 = inv((0, 0, 0, 0, 0))
Rm = []
for a in range(5):
    e = [0] * 5; e[a] = 1
    Ia, _ = inv(tuple(e))
    Rm.append([int(Ia[b] != base[b]) for b in range(5)])


def f2_rank(M):
    M = [row[:] for row in M]; rk = 0
    for c in range(5):
        piv = next((r for r in range(rk, 5) if M[r][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(5):
            if r != rk and M[r][c]:
                M[r] = [(x + y) % 2 for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


rk = f2_rank(Rm)
det = 1 if rk == 5 else 0
show("baseline invariants I(0):", base, base == [1, 1, 1, 1, 1])
show("R (rows e_1..e_5); R = I_5:", (Rm, Rm == [[int(a == b) for b in range(5)] for a in range(5)]),
     Rm == [[int(a == b) for b in range(5)] for a in range(5)])
show("rank_F2(R), det_F2(R):", (rk, det), rk == 5 and det == 1)
print("baseline r_u, r_d = %s, %s; 10_M x 16_F x 16_F triples when gated open: %d (not decisive)"
      % (mp.nstr(rr0[0], 6), mp.nstr(rr0[1], 6), I4(1)[1]))
sys.exit(0 if not CONTROL else (1 if not ok else 0))
