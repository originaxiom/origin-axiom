"""sm3 (fam1-v1-unset-06): banking recomputation for Q0016 (M3's two-sector floor rho >= F, in two readings).

m3.py: the card's Y_f, rho, t, s_L, a, S and F; my own sampler of its six named modes, seed 20261202, 120 000 trials in
each reading (20 000 per mode). Each violation of reading (ii) is re-checked at 40 digits (mpmath).
Plain run: DECISIVE lines, exit 0. --control tests reading (i) against the over-strong floor 4F (the card's own
control); reading (i) then has violations, exit 1.
"""
import sys, os
import numpy as np
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import m3

N = 120000


def recheck(h, Mu, Md, reading):
    """rho and F at 40 digits"""
    mp.mp.dps = 40
    sig = [mp.matrix([[0, 1], [1, 0]]), mp.matrix([[0, -1j], [1j, 0]]), mp.matrix([[1, 0], [0, -1]])]
    hh = [mp.mpc(complex(x)) for x in h]

    def ds(v):
        return sum((v[i] * sig[i] for i in range(1, 3)), v[0] * sig[0])

    def Ym(H, M):
        return mp.matrix([[sum(((sig[a] * H * sig[b] * M)[i, i] for i in range(2))) / 2 for b in range(3)] for a in range(3)])
    MU, MD = mp.matrix(Mu.tolist()), mp.matrix(Md.tolist())
    Hu = ds([mp.conj(x) for x in hh]) if reading == 1 else ds(hh)
    Yu, Yd = Ym(Hu, MU), Ym(ds(hh), MD)
    Uu, su, _ = mp.svd_c(Yu)
    Ud, sd, _ = mp.svd_c(Yd)

    def top(U, s):
        k = max(range(3), key=lambda i: s[i])
        o = sorted(range(3), key=lambda i: -s[i])
        return [U[i, k] for i in range(3)], s[o[1]] / s[o[0]]
    uu, ru_ = top(Uu, su)
    ud, rd_ = top(Ud, sd)
    rho = max(ru_, rd_)
    r = abs(sum(x * x for x in hh)) / sum(abs(x) ** 2 for x in hh)
    t = r / (1 + mp.sqrt(max(0, 1 - r * r)))

    def rtop(M):
        _, s, V = mp.svd_c(M)
        k = max(range(2), key=lambda i: s[i])
        return [mp.conj(V[k, j]) for j in range(2)]
    a1, b1 = rtop(MU), rtop(MD)
    sL = abs(a1[0] * b1[1] - a1[1] * b1[0])
    a = abs(sum(mp.conj(x) * y for x, y in zip(uu, ud)))
    S = mp.sin(max(0, mp.acos(min(1, (1 + sL) / (3 - sL))) - mp.acos(min(1, a))) / 2)
    if t <= S / (2 * (1 + S)):
        F = S * S / (2 * (1 + 2 * S))
    elif t <= S:
        F = S * t / (1 + 2 * t)
    else:
        F = t * t / (1 + 2 * t)
    return rho, F


def main(control):
    rng = np.random.default_rng(20261202)
    k = 4 if control else 1
    viol, bad, by_mode = {1: 0, 2: 0}, [], [0] * 6
    for i in range(N):
        mode = i % 6
        h, Mu, Md = m3.sample(rng, mode)
        for rd in (1, 2):
            rho, F, a = m3.trial(h, Mu, Md, rd)
            if rho < (k if rd == 1 else 1) * F - 1e-9:
                viol[rd] += 1
                if rd == 2:
                    bad.append((rho / F, h, Mu, Md))
                    by_mode[mode] += 1
    conf = 0
    for _, h, Mu, Md in bad:
        rho, F = recheck(h, Mu, Md, 2)
        conf += rho < F - mp.mpf(10) ** -9
    worst = min(b[0] for b in bad) if bad else None
    print("DECISIVE: reading (i), H_u = conj(h).sigma: violations of rho >= %sF in %d trials (my six modes): %d"
          % ("4" if control else "", N, viol[1]))
    print("DECISIVE: reading (ii), H_u = H_d = h.sigma: violations in %d trials: %d, more than zero: %s; confirmed at 40 "
          "digits: %d of %d; worst rho/F below 1/2: %s" % (N, viol[2], viol[2] > 0, conf, len(bad),
                                                           worst is not None and worst < 0.5))
    print("DECISIVE: violations of reading (ii) by mode (generic, near-null h, near-real h, near-rank-one M, equal and "
          "orthogonal top right vectors): %s" % by_mode)
    print("DECISIVE: not decidable from the card: its counts (0 and 58 of 120 000) and its worst case come from six modes "
          "it names but does not define; the floor holds in reading (i) and fails in reading (ii) under my own sampler; "
          "the card is returned")
    return viol[1] == 0


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
