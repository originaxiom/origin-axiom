"""SM-C24 on sm3's frame C: the rates of the 288 pairs of exact order 30 at x = 13/100, heights 30, 40, 50.
The nine rates: m2/m3 and m1/m3 of up, down and lepton, then |V12|, |V23|, |V13|; rate -(ln x(y2) - ln x(y1)) / (pi (y2 - y1))."""
from fractions import Fraction as Fr
from math import gcd
from collections import Counter
import mpmath as mp
import fc_mine as fc

PLANT = False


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


def classify(v, L):
    vals = {}
    for y in (30, 40, 50):
        mp.mp.dps = 30 + 2 * y
        t = mp.mpc("0.13", y)
        vm = (mp.mpf(v[0].numerator) / v[0].denominator, mp.mpf(v[1].numerator) / v[1].denominator)
        if PLANT:
            vm = (vm[1], vm[0])
        inv = fc.invariants(t, vm, mp.mpf(L))
        V = inv["V"]
        vals[y] = ([inv["up"][1], inv["up"][0], inv["down"][1], inv["down"][0], inv["lep"][1], inv["lep"][0],
                    V[0][1], V[1][2], V[0][2]], min(V[k][k] for k in range(3)))
    r = {}
    for y1, y2 in ((30, 40), (40, 50)):
        r[y1] = [-(mp.log(b) - mp.log(a)) / (mp.pi * (y2 - y1)) for a, b in zip(vals[y1][0], vals[y2][0])]
    g1 = tuple(Fr(int(mp.nint(x * 60)), 60) for x in r[30])
    g2 = tuple(Fr(int(mp.nint(x * 60)), 60) for x in r[40])
    res = max(abs(x - mp.mpf(g.numerator) / g.denominator) for x, g in zip(r[40], g2))
    aligned = vals[50][1] >= mp.mpf("0.9")
    hier = r[40][0] >= mp.mpf("0.1") and r[40][2] >= mp.mpf("0.1") and r[40][1] >= mp.mpf("0.2") and r[40][3] >= mp.mpf("0.2")
    return g1, g2, res, aligned, hier


def report(control=False, L="2.66"):
    global PLANT
    PLANT = control                             # planted: the frame reads the point transposed, (b, a) for (a, b)
    P = pairs30()
    five = [v for v in P if v[0].denominator % 5 == 0]
    line = [v for v in five if (v[1] * 30) % 5 == (2 * v[0] * 30) % 5]
    res = {v: classify(v, L) for v in five}
    conv = sum(1 for v in five if res[v][0] == res[v][1])
    al = sum(1 for v in five if res[v][3])
    hi = sum(1 for v in five if res[v][4])
    cl_line = Counter(res[v][1] for v in line)
    cl_five = Counter(res[v][1] for v in five)
    sizes_line = sorted(cl_line.values(), reverse=True)
    sizes_five = sorted(cl_five.values(), reverse=True)
    inside = set(cl_five) <= set(cl_line)
    five_x = all(cl_five[k] == 5 * cl_line[k] for k in cl_five)
    lines = ["C24 L = %s: pairs %d, with a 5-part %d, on the act's line %d" % (L, len(P), len(five), len(line)),
             "C24 of the %d: converged on the 1/60 grid %d, aligned %d, hierarchical %d; largest distance to the grid on "
             "40-50 below 1e-3: %s" % (len(five), conv, al, hi, max(res[v][2] for v in five) < mp.mpf("1e-3")),
             "C24 classes: the act's line %d, sizes %s; the 240: %d, sizes %s; all among the line's %s; each 5 times %s"
             % (len(cl_line), sizes_line, len(cl_five), sizes_five, inside, five_x)]
    for k in sorted(cl_line, key=lambda k: (-cl_line[k], k)):
        lines.append("C24 class %s: line %d, 240 %d" % ([str(x) for x in k], cl_line[k], cl_five[k]))
    ok = (len(five) == 240 and conv == 240 and al == 240 and hi == 240 and len(cl_line) == 12 and len(cl_five) == 12
          and inside and five_x and sizes_line == [6, 6, 6, 6, 4, 4, 3, 3, 3, 3, 2, 2])
    PLANT = False
    return ok, lines
