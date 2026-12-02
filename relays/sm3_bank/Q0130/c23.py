"""card Q0130's SM-C23 half on sm3's frame C: the 180 named cases, three plants, U(3)^4 scrambles"""
from fractions import Fraction as Fr
import random
import mpmath as mp
import fc_mine as fc

G = {"T": (1, 1, 0, 1), "S": (0, -1, 1, 0), "M": (2, 1, 1, 1)}
MODULI = [(Fr(13, 100), Fr(6, 5), Fr(266, 100)), (Fr(31, 100), Fr(3, 2), Fr(252, 100)), (Fr(-1, 5), Fr(2), Fr(242, 100))]


def q(x):
    return mp.mpf(x.numerator) / x.denominator


def orbit(v, g):
    a, b, c, d = g
    out, w = [], v
    while True:
        out.append(w)
        w = ((w[0] * a + w[1] * c) % 1, (w[0] * b + w[1] * d) % 1)
        if w == v:
            return out


def points():
    act = orbit((Fr(4, 15), Fr(1, 30)), G["M"])
    line = [(Fr(k, 5) % 1, Fr(2 * k, 5) % 1) for k in range(1, 5)]
    six = [(Fr(1, 6), Fr(0)), (Fr(0), Fr(1, 6)), (Fr(1, 6), Fr(1, 6)), (Fr(1, 6), Fr(1, 2))]
    return act, line, six


def inv_Y(Ys):
    out, Us = [], {}
    for sec in ("up", "down", "lep"):
        s, U = fc.svd_sorted(Ys[sec])
        out += [s[0] / s[2], s[1] / s[2]]
        Us[sec] = U
    V = Us["up"].H * Us["down"]
    return out + [abs(V[i, j]) for i in range(3) for j in range(3)]


def Ys(t, v, L):
    S = fc.higgs(t)
    return {sec: fc.coupling(t, v, L, sec, "S", S) for sec in ("up", "down", "lep")}


def unitary(rng):
    H = mp.matrix(3, 3)
    for i in range(3):
        for j in range(i, 3):
            z = mp.mpc(rng.gauss(0, 1), rng.gauss(0, 1) if i != j else 0)
            H[i, j] = z
            H[j, i] = mp.conj(z)
    return mp.expm(mp.mpc(0, 1) * H)


def run(plant=None, dps=60):
    mp.mp.dps = dps
    act, line, six = points()
    pts = act + line + six
    worst = {g: mp.mpf(0) for g in G}
    cases = 0
    for (x, y, L0) in MODULI:
        t, L = mp.mpc(q(x), q(y)), q(L0)
        for v in pts:
            vm = (q(v[0]), q(v[1]))
            base = inv_Y(Ys(t, vm, L))
            for name, g in G.items():
                t2, w, L2 = fc.act(g, t, vm, L)
                if plant == "point":
                    w = vm
                if plant == "end":
                    L2 = L
                if plant == "wrong":
                    a, b, c, d = g
                    w = ((vm[0] * a + vm[1] * c) % 1, (vm[0] * b + vm[1] * d) % 1)
                img = inv_Y(Ys(t2, w, L2))
                worst[name] = max(worst[name], max(abs(p - r) for p, r in zip(base, img)))
                cases += 1
    return len(act), len(pts), cases, worst


def haar(trials=5, dps=60):
    """the 15 invariants under Y_up -> A Y_up B_u, Y_down -> A Y_down B_d, Y_lep -> C Y_lep (four U(3) factors)"""
    mp.mp.dps = dps
    rng = random.Random(20261202)
    worst = mp.mpf(0)
    act, line, six = points()
    for k in range(trials):
        x, y, L0 = MODULI[k % 3]
        v = (act + line + six)[(7 * k) % 20]
        Y = Ys(mp.mpc(q(x), q(y)), (q(v[0]), q(v[1])), q(L0))
        A, Bu, Bd, C = (unitary(rng) for _ in range(4))
        Y2 = {"up": A * Y["up"] * Bu, "down": A * Y["down"] * Bd, "lep": C * Y["lep"]}
        worst = max(worst, max(abs(p - r) for p, r in zip(inv_Y(Y), inv_Y(Y2))))
    return worst
