"""SM-C23 on sm3's frame C: the invariants at (tau, v, L) and at (g tau, v g^-1, L + ln|c tau + d|)."""
from fractions import Fraction as Fr
import mpmath as mp
import fc_mine as fc

G = {"T": (1, 1, 0, 1), "S": (0, -1, 1, 0), "M": (2, 1, 1, 1)}
MODULI = [("0.13", "1.2"), ("0.31", "1.5"), ("-0.2", "2.0")]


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
    six = [(Fr(1, 6), Fr(0)), (Fr(0), Fr(1, 6)), (Fr(1, 6), Fr(1, 3)), (Fr(1, 3), Fr(1, 2))]
    return act, line, six


def run(L, plant=None):
    mp.mp.dps = 50
    act, line, six = points()
    pts = act + line + six
    worst = {g: mp.mpf(0) for g in G}
    cases = 0
    for (x, y) in MODULI:
        t = mp.mpc(x, y)
        for v in pts:
            vm = (mp.mpf(v[0].numerator) / v[0].denominator, mp.mpf(v[1].numerator) / v[1].denominator)
            base = fc.flat(fc.invariants(t, vm, L))
            for name, g in G.items():
                t2, w, L2 = fc.act(g, t, vm, L)
                if plant == "point":
                    w = vm
                if plant == "end":
                    L2 = L
                img = fc.flat(fc.invariants(t2, w, L2))
                worst[name] = max(worst[name], max(abs(p - q) for p, q in zip(base, img)))
                cases += 1
    return len(act), len(pts), cases, worst


def report(control=False):
    lines, ok = [], True
    for L in ("2.66", "1.4"):
        n_act, n, cases, worst = run(mp.mpf(L), "point" if control else None)
        good = all(w < mp.mpf(10) ** -40 for w in worst.values())
        ok = ok and good
        lines.append("C23 L = %s: act orbit %d, points %d, cases %d, worst residual below 1e-40 for T %s, S %s, M %s"
                     % (L, n_act, n, cases, worst["T"] < mp.mpf(10) ** -40, worst["S"] < mp.mpf(10) ** -40,
                        worst["M"] < mp.mpf(10) ** -40))
    if not control:
        for plant in ("point", "end"):
            _, _, _, worst = run(mp.mpf("2.66"), plant)
            fails = worst["S"] > mp.mpf("1e-3") and worst["M"] > mp.mpf("1e-3")
            ok = ok and fails
            lines.append("C23 plant %s unmoved: worst residual above 1e-3 for T %s, S %s, M %s; fails for S and M: %s"
                         % (plant, worst["T"] > mp.mpf("1e-3"), worst["S"] > mp.mpf("1e-3"), worst["M"] > mp.mpf("1e-3"), fails))
    return ok, lines
