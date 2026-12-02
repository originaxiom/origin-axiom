"""card Q0130's SM-C24 half on sm3's frame C: the 288 pairs of exact order 30 at x = 13/100, y = 30, 40, 50, L = 22493/10000"""
from fractions import Fraction as Fr
from math import gcd
import mpmath as mp
import fc_mine as fc

L_END = Fr(22493, 10000)


def pairs30():
    seen, out = set(), []
    for i in range(30):
        for j in range(30):
            v = (Fr(i, 30), Fr(j, 30))
            d1, d2 = v[0].denominator, v[1].denominator
            if d1 * d2 // gcd(d1, d2) != 30:
                continue
            key = min(v, ((-v[0]) % 1, (-v[1]) % 1))
            if key not in seen:
                seen.add(key)
                out.append(key)
    return out


def rates(v, control=False):
    vals = {}
    for y in (30, 40, 50):
        mp.mp.dps = 30 + 2 * y
        t = mp.mpc(mp.mpf(13) / 100, y)
        vm = (mp.mpf(v[0].numerator) / v[0].denominator, mp.mpf(v[1].numerator) / v[1].denominator)
        if control:
            vm = (vm[1], vm[0])
        inv = fc.invariants(t, vm, mp.mpf(L_END.numerator) / L_END.denominator)
        V = inv["V"]
        vals[y] = ([inv["up"][1], inv["up"][0], inv["down"][1], inv["down"][0], inv["lep"][1], inv["lep"][0],
                    V[0][1], V[1][2], V[0][2]], min(V[k][k] for k in range(3)))
    r = {y1: [-(mp.log(b) - mp.log(a)) / (mp.pi * (y2 - y1)) for a, b in zip(vals[y1][0], vals[y2][0])]
         for y1, y2 in ((30, 40), (40, 50))}
    g = {y: tuple(Fr(int(mp.nint(x * 60)), 60) for x in r[y]) for y in r}
    res = {y: max(abs(x - mp.mpf(k.numerator) / k.denominator) for x, k in zip(r[y], g[y])) for y in r}
    jump = max(abs(a - b) for a, b in zip(r[30], r[40]))
    hier = r[40][0] >= mp.mpf(1) / 10 and r[40][2] >= mp.mpf(1) / 10 and r[40][1] >= mp.mpf(1) / 5 and r[40][3] >= mp.mpf(1) / 5
    return {"g30": g[30], "g40": g[40], "res30": res[30], "res40": res[40], "jump": jump, "aligned": vals[50][1] >= mp.mpf(9) / 10,
            "hier": hier, "minV": vals[50][1]}
