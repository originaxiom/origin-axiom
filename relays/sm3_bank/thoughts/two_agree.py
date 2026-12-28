"""What do two observers with unlike memories agree on (EXPECT_TWO_AGREE)?
python3 two_agree.py [--control]       the control draws the letters with a coin

The history holds A w k w B (once round) or A w k w k w B (twice), and the observer with memory m finds the closing of the rows k, w if
min(A, k) + min(B, k) + |w| >= m and k + |w| <= m.  The chances are exact: for the share the even measure of both sides together,
dx dy / (log 2 (1 + x y)^2), y the rows before, x the rows after."""
import sys
from math import gcd, log
import numpy as np

COIN = "--control" in sys.argv[1:]
MEM = (64, 256, 1024, 4096)


def rows_of(p, q, parity):
    """the rows of p/q with an even (0) or odd (1) number of them"""
    r, a, b = [], q, p
    while b:
        r.append(a//b)
        a, b = b, a % b
    if len(r) % 2 != parity:
        if not r:
            return None
        r = r[:-1]+[r[-1]-1, 1] if r[-1] > 1 else r[:-2]+[r[-2]+1] if len(r) > 1 else None
    return r


def words(top, parity):
    out = []
    for q in range(1, top+1):
        for p in ([0, 1] if q == 1 else range(1, q)):
            if gcd(p, q) == 1:
                r = rows_of(p, q, parity) if p else ([] if parity == 0 else None)
                if q == 1 and p == 1:
                    r = [1] if parity == 1 else None
                if r is not None:
                    out.append((p, q, r))
    return out


def found(w, m, rounds=1):
    """how often per exchange"""
    n = sum(w)
    s = m-n
    if s < 2:
        return 0.0
    k = np.arange((s+1)//2, s+1, dtype=float)
    tot = 0.0
    if COIN:
        for x in k:
            a = np.arange(max(1, s-x), x)
            both = (.5**a*.5**(s-a-1)).sum()+.5**(x-1)*.5**(max(1, s-x)-1)
            tot += .5**(n*(rounds+1))*.5**(x*rounds)*both
        return tot
    P0, P, Q0, Q = np.ones_like(k), np.zeros_like(k), np.zeros_like(k), np.ones_like(k)
    seq = list(w)
    for _ in range(rounds):
        seq += [k]+list(w)
    for d in seq:
        P0, P, Q0, Q = P, P0+d*P, Q, Q0+d*Q
    x0 = P/Q

    def chance(a, b, i):                          # the row before at least a, the row after at least b
        d = 1/(Q[i]*(b*Q[i]+Q0[i]))
        return abs(np.log1p(np.where(len(seq) % 2, -1, 1)*d/a/(1+x0[i]/a)))/log(2)
    for i, x in enumerate(k):
        a = np.arange(max(1, s-x), x)
        if len(a):
            tot += (chance(a, s-a, i)-chance(a+1, s-a, i)).sum()
        tot += float(chance(x, max(1., s-x), i))
    return tot


def signs(top):
    """for long memories: of the odd closings those that keep no sign, one, all three; k even and odd alike often"""
    n = {0: 0.0, 1: 0.0, 3: 0.0}
    curved = {0: 0.0, 1: 0.0, 3: 0.0}
    for q in range(1, top+1):
        for p in ([0] if q == 1 else range(1, q)):
            if q > 1 and gcd(p, q) != 1:
                continue
            q0 = 0 if q == 1 else (-pow(p, -1, q)) % q
            p0 = 1 if q == 1 else (1+p*q0)//q
            for k in (0, 1):
                a, b, c, d = q0 % 2, q % 2, (p0+k*q0) % 2, (p+k*q) % 2       # (0 1; 1 k)(p0 p; q0 q)
                kept = sum((u*a+v*c) % 2 == u and (u*b+v*d) % 2 == v for u, v in ((0, 1), (1, 0), (1, 1)))
                n[kept] += .5/q**4
                if q > 4 and p % q not in (1, q-1):
                    curved[kept] += .5/q**4
    t = sum(n.values())
    return {i: n[i]/t for i in n}, {i: curved[i]/t for i in n}, t


def main():
    TOP = 10
    odd, even = words(TOP, 0), words(TOP, 1)
    print("drawn by", "a coin" if COIN else "the share")
    E = {}
    for m in MEM[:2] if COIN else MEM:
        E[m] = ({(p, q): found(w, m) for p, q, w in odd}, {(p, q): found(w, m) for p, q, w in even})
        plain = E[m][0][(0, 1)]
        by_q = [sum(v for (p, q), v in E[m][0].items() if q == j)/plain for j in range(2, 7)]
        so, se = sum(E[m][0].values()), sum(E[m][1].values())
        tw = {(p, q): found(w, m, 2) for p, q, w in odd if q < 6}
        print(f"memory {m:5d}: odd closings {1e6*so:.3e} in a million; the word q = 2 .. 6 beside the plainest:", *(f"{x:.4f}" for x in by_q),
              f"; plainest of all {plain/so:.4f}; even beside odd {se/so:.4f}; twice round, one half beside the plainest {tw[(1, 2)]/tw[(0, 1)]:.5f}")
    if COIN:
        a, b = (E[m][0][(1, 2)]/E[m][0][(0, 1)] for m in MEM[:2])
        print("with a coin one half beside the plainest:", a, b)
        return 1
    phi = lambda q: sum(gcd(p, q) == 1 for p in range(1, q+1))
    print("for memories without end, q = 2 .. 6:", *(f"{phi(q)/q**4:.4f}" for q in range(2, 7)), "; plainest 0.9004; even beside odd 1; twice, one half 0.01563")
    # a word takes |w| letters of the memory, and the chance hangs on what is left of it, s = m - |w|, alone: compare at one s.  Times
    # s^3 the step from one s to the next has lost what does not grow with the logarithm
    S = (256, 1024, 4096, 12288)
    grow = lambda w: np.diff([found(w, s+sum(w))*s**3 for s in S])/np.log(np.array(S[1:])/S[:-1])
    plain = grow([])
    print("times s^3, the steps over their logarithm, s = 256, 1024, 4096, 12288: the plainest", np.round(plain, 4), " expected 2/log 2 =", round(2/log(2), 4))
    good = abs(plain[-1]*log(2)/2-1) < .005
    for name, w, q in (("odd  1/2", [1, 1], 2), ("odd  2/3", [1, 2], 3), ("odd  2/5", [2, 2], 5), ("even 1/1", [1], 1), ("even 1/2", [2], 2)):
        r = grow(w)/plain*q**4
        print("  ", name, "beside the plainest, times q^4:", np.round(r, 4))
        good &= bool(abs(r[0]-1) > abs(r[1]-1) > abs(r[2]-1) and abs(r[2]-1) < .02)
    n, c, t = signs(600)
    print("sum over fractions %.6f (zeta(3)/zeta(4) = 1.110627)" % t)
    print("of the odd closings keep no sign %.6f, one %.6f, all three %.6f (7/15, 1/2, 1/30); in the mean %.4f signs" % (n[0], n[1], n[3], n[1]+3*n[3]))
    print("with p not +1 or -1 to the measure q: %.5f of all; of these no sign %.3f, one %.3f, all three %.3f" % (sum(c.values()), *(c[i]/sum(c.values()) for i in (0, 1, 3))))
    good &= abs(n[3]-1/30) < 1e-6 and abs(n[1]-.5) < 1e-6 and abs(n[0]-7/15) < 1e-6
    print("the words count as 1/q^4, odd and even alike, and the signs as 7/15, 1/2, 1/30:", good)
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
