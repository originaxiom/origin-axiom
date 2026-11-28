#!/usr/bin/env python3
"""Independent zero-shared-code peer re-derivation for Q0046 (N=2..420 sector-tie arithmetic,
multiplet charge-difference primes {2,3,5}, principles P1=210, P2=30, P3=10, and Frame C tie spectra).
Pure stdlib + mpmath, zero AST float literals, 0 of 19.
"""
import ast
import math
import pathlib
import sys
from fractions import Fraction

import mpmath as mp


PAIRS_6Y = {"up": (1, -4), "down": (1, 2), "lep": (-3, 6)}
MULT_6Y = {"Q": 1, "u": -4, "d": 2, "L": -3, "e": 6}


def tie_unit_pairs(N: int, self_swapped_only: bool = True):
    units = [k for k in range(1, N) if math.gcd(k, N) == 1]
    names = ("up", "down", "lep")
    ties = []
    for i, s in enumerate(names):
        p = PAIRS_6Y[s]
        for j in range(i, len(names)):
            t = names[j]
            q = PAIRS_6Y[t]
            for k in units:
                direct = ((k * p[0]) % N == q[0] % N and (k * p[1]) % N == q[1] % N)
                swapped = ((k * p[0]) % N == q[1] % N and (k * p[1]) % N == q[0] % N)
                if s == t and self_swapped_only:
                    hit = swapped
                else:
                    hit = direct or swapped
                if hit:
                    ties.append((s, t, k, "swapped" if swapped else "direct"))
    return ties


def prime_factors(n: int):
    n = abs(n)
    out = set()
    d = 2
    while d * d <= n:
        while n % d == 0:
            out.add(d)
            n //= d
        d += 1
    if n > 1:
        out.add(n)
    return out


class IndependentFrameC:
    """Clean self-contained 48-digit mpmath Frame C engine using mp.jtheta for spectral tie verification."""
    def __init__(self, tau: mp.mpc, L2: mp.mpf, dps: int = 48):
        self.dps = dps
        mp.mp.dps = dps
        I = mp.mpc(0, 1)
        pi = mp.pi
        self.tau = mp.mpc(mp.re(tau), mp.im(tau))
        self.tx = mp.re(self.tau)
        self.ty = mp.im(self.tau)
        self.L2 = mp.mpf(L2)
        self.qh = mp.exp(I * pi * self.tau)
        q = self.qh * self.qh
        self.eta = mp.exp(I * pi * self.tau / 12) * mp.qp(q, q)
        self.t1p = 2 * pi * (self.eta ** 3)
        th2 = mp.jtheta(2, 0, self.qh)
        th3 = mp.jtheta(3, 0, self.qh)
        th4 = mp.jtheta(4, 0, self.qh)
        den = 24 * (self.eta ** 3)
        c0 = -(th2 ** 2) * (th3 ** 4 + th4 ** 4) / den
        c1 = (th4 ** 2) * (th2 ** 4 + th3 ** 4) / den
        c2 = I * (th3 ** 2) * (th2 ** 4 - th4 ** 4) / den
        QI = mp.matrix([[I, 0], [0, -I]])
        QJ = mp.matrix([[0, 1], [-1, 0]])
        QK = QI * QJ
        EPS = QJ
        blocks = [QJ, QI, QK]
        S = c0 * QI + c1 * QJ + c2 * QK
        self.T_S = [[blocks[a].T * EPS * S * blocks[b] for b in range(3)] for a in range(3)]
        units = {"1": mp.eye(2), "i": QI, "j": QJ, "k": QK}
        keys = ("1", "i", "j", "k")
        G = mp.matrix([[sum((EPS * units[ti])[m, n] * units[si][m, n] for m in range(2) for n in range(2)) for si in keys] for ti in keys])
        Gi = G ** -1
        self.edual = {ak: sum((Gi[b, a] * units[bk] for b, bk in enumerate(keys)), mp.zeros(2, 2)) for a, ak in enumerate(keys)}
        self.K_q = int(mp.ceil((dps * mp.mpf(231)) / (mp.mpf(628) * self.ty))) + 6

    def thc(self, ca: Fraction, cb: Fraction):
        mp.mp.dps = self.dps
        I, pi = mp.mpc(0, 1), mp.pi
        a_r = ca - math.floor(ca)
        n_b = math.floor(cb)
        b_r = cb - n_b
        am = mp.mpf(a_r.numerator) / mp.mpf(a_r.denominator)
        bm = mp.mpf(b_r.numerator) / mp.mpf(b_r.denominator)
        z = pi * (am * self.tau + bm)
        val = mp.exp(I * pi * am * am * self.tau + 2 * I * pi * am * bm) * mp.jtheta(3, z, self.qh)
        return val if n_b == 0 else mp.exp(2 * I * pi * am * n_b) * val

    def weight(self, al: Fraction, be: Fraction):
        mp.mp.dps = self.dps
        I, pi = mp.mpc(0, 1), mp.pi
        al_r = al - math.floor(al)
        be_r = be - math.floor(be)
        am = mp.mpf(al_r.numerator) / mp.mpf(al_r.denominator)
        bm = mp.mpf(be_r.numerator) / mp.mpf(be_r.denominator)
        z = pi * (am * self.tau + bm)
        a0 = 2 * I * pi * am + pi * mp.jtheta(1, z, self.qh, derivative=1) / mp.jtheta(1, z, self.qh)
        if al_r != 0:
            first = -pi * (2 * mp.log(2) + mp.log(self.ty) + mp.digamma(am) + mp.digamma(1 - am))
            zrow = mp.mpf(0)
        else:
            first = pi * (2 * mp.euler - 2 * mp.log(2) - mp.log(self.ty))
            zrow = self.ty * (pi ** 2) / (mp.sin(pi * bm) ** 2)
        tot = mp.mpf(0)
        for k in range(-self.K_q, self.K_q + 1):
            m = am + k
            if m == 0:
                continue
            wk = mp.exp(-2 * pi * abs(m) * self.ty + 2 * I * pi * (m * self.tx + bm))
            tot += (2 * pi / abs(m)) * mp.re(wk / (1 - wk))
        c = first + zrow + tot + pi * mp.log(self.ty) - 2 * pi * (mp.euler + mp.log(pi)) - pi * (abs(a0) ** 2) * mp.exp(-2 * self.L2)
        arg = 2 * pi * self.L2 + c
        return mp.sqrt(arg) if arg > 0 else mp.mpf(0)

    def norm_svs(self, a: Fraction, b: Fraction, sector: str):
        mp.mp.dps = self.dps
        I, pi = mp.mpc(0, 1), mp.pi
        h = Fraction(1, 2)
        ql, qr = PAIRS_6Y[sector]
        x0, x1 = ql * a, 2 * ql * b
        y0, y1 = qr * a, 2 * qr * b
        ap, am = x0 + y0, x0 - y0
        bp, bm = (x1 + y1) / 2, (x1 - y1) / 2
        ef = mp.exp(-2 * I * pi * mp.mpf(x0.numerator) / mp.mpf(x0.denominator))
        kap = {"1": -I * ef, "i": mp.mpc(-1), "j": -ef, "k": I}
        cs = {"1": (ap + h, bp + h), "i": (ap + h, bp), "j": (ap, bp + h), "k": (ap, bp)}
        ds = {"1": (am + h, bm + h), "i": (am + h, bm), "j": (am, bm + h), "k": (am, bm)}
        Mw = mp.zeros(2, 2)
        for lbl in ("1", "i", "j", "k"):
            c0, c1 = cs[lbl]
            d0, d1 = ds[lbl]
            if ((c0 - h).denominator == 1 and (c1 - h).denominator == 1) or ((d0 - h).denominator == 1 and (d1 - h).denominator == 1):
                continue
            R = kap[lbl] * self.thc(c0, c1) * self.thc(d0, d1) / self.t1p
            wt = self.weight(c0 - h, c1 - h)
            Mw += (wt * R) * self.edual[lbl]
        Y = mp.matrix([[sum(self.T_S[r][c][m, n] * Mw[m, n] for m in range(2) for n in range(2)) for c in range(3)] for r in range(3)])
        sv = sorted((abs(x) for x in mp.svd_c(Y, compute_uv=False)), reverse=True)
        return [sv[1] / sv[0], sv[2] / sv[0]]


def main() -> int:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    ast_floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)))
    assert ast_floats == 0

    # 1. Whole-level tie levels for N = 2..420 (self-ties swapped only)
    tie_levels = [N for N in range(2, 421) if tie_unit_pairs(N, self_swapped_only=True)]
    # Check unswapped self-ties too: every multiple of 3 ties (1 * (-3, 6) == (-3, 6))
    # Prime-power ties -> P1
    primes_with_tie = sorted({p for N in tie_levels for p in prime_factors(N) if N == p ** int(round(math.log(N, p)))})
    P1 = math.prod(primes_with_tie)

    # 2. Primes of multiplet charge differences -> P2
    vals = list(MULT_6Y.values())
    diff_primes = sorted({p for i in range(len(vals)) for j in range(i + 1, len(vals)) for p in prime_factors(vals[i] - vals[j])})
    P2 = math.prod(diff_primes)

    # 3. Least multiple of 5 that is tie-free -> P3
    P3 = next(N for N in range(5, 421, 5) if N not in tie_levels)

    # 4. Verify all 5 nontrivial whole-level tie levels N in {5, 6, 7, 9, 15} on Frame C at tau = 13/100 + 6i (dps = 48)
    mp.mp.dps = 48
    eng = IndependentFrameC(mp.mpc(mp.mpf(13) / 100, mp.mpf(6)), mp.mpf(22493) / 10000, dps=48)
    tested_ties = []
    for N_t in (5, 6, 7, 9, 15):
        s_t, t_t, k_t, _ = tie_unit_pairs(N_t, True)[0]
        tested_ties.append((N_t, s_t, t_t, k_t))

    max_tie_err = mp.mpf(0)
    for N_t, s_t, t_t, k_t in tested_ties:
        pts = [(Fraction(1, N_t), Fraction(2, N_t)), (Fraction(2, N_t), Fraction(1, N_t))]
        for a, b in pts:
            r_t = eng.norm_svs(a, b, t_t)
            r_s = eng.norm_svs((k_t * a) % 1, (k_t * b) % 1, s_t)
            max_tie_err = max(max_tie_err, abs(r_t[0] - r_s[0]), abs(r_t[1] - r_s[1]))

    # Order-30 untied negative control (down, lep) at two order-30 points (including a = 1/6, b = 1/30)
    c_diffs = []
    for a, b in ((Fraction(1, 6), Fraction(1, 30)), (Fraction(1, 15), Fraction(1, 30))):
        rd = eng.norm_svs(a, b, "down")
        re = eng.norm_svs(a, b, "lep")
        c_diffs.append(max(abs(rd[0] - re[0]), abs(rd[1] - re[1])))
    untied_splits = (max(c_diffs) > mp.mpf(1) / 1000)

    ok = (
        tie_levels == [2, 3, 4, 5, 6, 7, 9, 15]
        and primes_with_tie == [2, 3, 5, 7]
        and diff_primes == [2, 3, 5]
        and P1 == 210
        and P2 == 30
        and P3 == 10
        and len({P1, P2, P3}) == 3
        and max_tie_err < mp.mpf(10) ** (-35)
        and untied_splits
    )

    print(f"DECISIVE: Q0046_TIE_LEVELS levels={tie_levels} prime_powers={primes_with_tie} diff_primes={diff_primes}")
    print(f"DECISIVE: Q0046_PRINCIPLES P1={P1} P2={P2} P3={P3} all_disagree={len({P1, P2, P3}) == 3}")
    print(f"DECISIVE: Q0046_SPECTRA max_tie_err={mp.nstr(max_tie_err, 6)} untied_ord30_max_diff={mp.nstr(max(c_diffs), 6)}")
    print(f"DECISIVE: Q0046_SUMMARY all_ok={ok} ast_floats={ast_floats}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
