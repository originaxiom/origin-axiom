#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0277 (refiles Q0271; the computed half of Q0030): an own recomputation from the claim card's definitions, sharing nothing with the producer's code. Derivation only: no value is compared with a
measured one. A computation, as the card is: 90 digits.
  A  Bronze: the fixed point of F_L^3 F_R^3 with every Im w > 0 (Newton from seeds of this seat's own); its z against fac_8, irreducible over Q; tr J against the quartic; the two mixed second derivatives of V o Phi_lin and V o Phi, exactly through a
     jet a + b xi + c eta + d xi eta, with unit eigenvectors
  B  the three families from the printed seeds: one pass of the letters from z_0, Newton on the whole cycle (condensed to 2 x 2), splicing one ground cycle at floor((k - 1) / 2)|P|; the volumes; the five-term fit on the five values of k before the
     last, its residual at the last; the fit without D_2, in the two ways the card's words can be read
    python3 relays/claims/banking/q0277_own.py             the decisive run
    python3 relays/claims/banking/q0277_own.py --control   the failing control: Phi_{1,1} = 0, and D_2 left out of the five-term fit
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import random
import sys
import mpmath as mp
from flint import fmpz_poly

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
mp.mp.dps = 90
ok = True


def show(label, got, good=True):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    ok &= bool(good)


def step(c, u, v):
    """F_c(u, v), the shape w and the Jacobian"""
    if c == "L": d = v * v + 1; return u / d, u * v / d, v * v / d, (1 / d, -2 * u * v / d ** 2, v / d, u * (1 - v * v) / d ** 2)
    d = u * u + 1; return u * v / d, v / d, 1 / d, (v * (1 - u * u) / d ** 2, u / d, -2 * u * v / d ** 2, 1 / d)


def newton(letters, zs, tol=mp.mpf(10) ** -75, most=40):
    """a closed orbit by Newton on all its points; the linear system is condensed along the cycle"""
    for it in range(most + 1):
        n = len(letters); r, J = [], []
        for j in range(n): a, b, _, m = step(letters[j], *zs[j]); t = zs[(j + 1) % n]; r.append((a - t[0], b - t[1])); J.append(m)
        err = max(max(abs(x), abs(y)) for x, y in r)
        if it == 0: first = err
        if err < tol: return zs, first, err, it
        M, s = (mp.mpf(1), mp.mpf(0), mp.mpf(0), mp.mpf(1)), (mp.mpf(0), mp.mpf(0))
        for (a, b, c, d), (x, y) in zip(J, r):
            M = (a * M[0] + b * M[2], a * M[1] + b * M[3], c * M[0] + d * M[2], c * M[1] + d * M[3]); s = (a * s[0] + b * s[1] + x, c * s[0] + d * s[1] + y)
        a, b, c, d = 1 - M[0], -M[1], -M[2], 1 - M[3]; D = a * d - b * c; e = ((d * s[0] - b * s[1]) / D, (a * s[1] - c * s[0]) / D); new = []
        for j in range(n):
            new.append((zs[j][0] + e[0], zs[j][1] + e[1])); (a, b, c, d), (x, y) = J[j], r[j]; e = (a * e[0] + b * e[1] + x, c * e[0] + d * e[1] + y)
        zs = new
        if max(abs(x) + abs(y) for x, y in zs) > 1e6: return None
    return None


def shapes(letters, zs): return [step(c, *z)[2] for c, z in zip(letters, zs)]
def volume(letters, zs): return mp.fsum(mp.im(mp.polylog(2, w)) + mp.arg(1 - w) * mp.log(abs(w)) for w in shapes(letters, zs))


# ---------------- A
class Jet:
    def __init__(s, a, b=0, c=0, d=0): s.t = (mp.mpc(a), mp.mpc(b), mp.mpc(c), mp.mpc(d))
    def __add__(s, o): return Jet(*(x + y for x, y in zip(s.t, (o if isinstance(o, Jet) else Jet(o)).t)))
    def __mul__(s, o): (a, b, c, d), (e, f, g, h) = s.t, (o if isinstance(o, Jet) else Jet(o)).t; return Jet(a * e, a * f + b * e, a * g + c * e, a * h + d * e + b * g + c * f)
    def inv(s): a, b, c, d = s.t; return Jet(1 / a, -b / a ** 2, -c / a ** 2, 2 * b * c / a ** 3 - d / a ** 2)
def jet_run(word, u, v):
    ws = []
    for c in word:
        if c == "L": i = (v * v + 1).inv(); ws.append(v * v * i); u, v = u * i, u * v * i
        else: i = (u * u + 1).inv(); ws.append(i); u, v = u * v * i, v * i
    return u, v, ws
BR = "RRRLLL"; rnd = random.Random(30); pb = None
while pb is None:                                                                                                         # the geometric fixed point, from random starts in double precision, by Newton on (u, v) alone
    u, v = (complex(rnd.gauss(0, 1), rnd.gauss(0, 1)) for _ in range(2))
    for _ in range(60):
        try:
            a, b, M = u, v, (1, 0, 0, 1)
            for c in BR: na, nb, _, (e, f, g, h) = step(c, a, b); M = (e * M[0] + f * M[2], e * M[1] + f * M[3], g * M[0] + h * M[2], g * M[1] + h * M[3]); a, b = na, nb
            D = (1 - M[0]) * (1 - M[3]) - M[1] * M[2]; x, y = a - u, b - v; du, dv = ((1 - M[3]) * x + M[1] * y) / D, ((1 - M[0]) * y + M[2] * x) / D; u, v = u + du, v + dv
        except (ZeroDivisionError, OverflowError): break
        if not abs(u) + abs(v) < 1e6: break
        if abs(du) + abs(dv) < 1e-13:
            zs = [(u, v)]
            for c in BR[:-1]: zs.append(step(c, *zs[-1])[:2])
            if all(w.imag > 1e-6 for w in shapes(BR, zs)): pb = [(mp.mpc(x), mp.mpc(y)) for x, y in zs]
            break
mp.mp.dps = 90; cyc = {"LLLRRR": newton(BR, pb)[0]}; u, v = cyc["LLLRRR"][0]; z = (u * u + v * v + 1) / (u * v)
FAC8 = [3, -3, 7, 15, 21, -5, 6, -1, 1]; QU = [192359, -58910, 4264, -114, 1]; pol = lambda c, x: mp.fsum(a * x ** k for k, a in enumerate(c)); irr = lambda c: len(fmpz_poly(c).factor()[1]) == 1
a, b, _ = jet_run(BR, Jet(u, 1, 0), Jet(v, 0, 1)); J = (a.t[1], a.t[2], b.t[1], b.t[2]); tr, det = J[0] + J[3], J[0] * J[3] - J[1] * J[2]; sq = mp.sqrt(tr * tr - 4); lam = {"LLLRRR": mp.re((tr + sq) / 2)}
def unit(l): x = (J[1], l - J[0]); n = mp.sqrt(abs(x[0]) ** 2 + abs(x[1]) ** 2); return x[0] / n, x[1] / n
ep, em = unit((tr + sq) / 2), unit((tr - sq) / 2); a, b, _ = jet_run(BR, Jet(u, ep[0], em[0]), Jet(v, ep[1], em[1])); D2 = (a.t[3], b.t[3]); A = (1 - J[0], -J[1], -J[2], 1 - J[3]); dt = A[0] * A[3] - A[1] * A[2]
phi = ((A[3] * D2[0] - A[1] * D2[1]) / dt, (A[0] * D2[1] - A[2] * D2[0]) / dt)
def mixed(p11):
    _, _, ws = jet_run(BR, Jet(u, ep[0], em[0], p11[0]), Jet(v, ep[1], em[1], p11[1])); hol = anti = mp.mpc(0)
    for w in ws:
        w, x, y, xy = w.t; l0, l1 = mp.log(abs(w)), mp.log(abs(1 - w)); hol += mp.mpc(0, .5) * ((l0 / (1 - w) ** 2 - l1 / w ** 2) * x * y + (l1 / w + l0 / (1 - w)) * xy); anti += -mp.im(w) / (2 * abs(w) ** 2 * abs(1 - w) ** 2) * x * mp.conj(y)
    return max(abs(hol), abs(anti))
lin, cur = mixed((0, 0)), mixed((0, 0) if CONTROL else phi); sm = mp.mpf(10) ** -70
bronze = (irr(FAC8), abs(pol(FAC8, z)) < sm, irr(QU), abs(pol(QU, tr)) < sm, bool(54 < mp.re(tr) < 55), abs(det - 1) < sm, mp.nstr(lin, 6), bool(lin > 1), bool(cur < mp.mpf(10) ** -45))
show("A Bronze at its geometric fixed point: (fac_8 irreducible, z is a root of it, the quartic irreducible, tr J is a root of it, between 54 and 55, det J = 1); the larger mixed derivative for the linear map with unit eigenvectors, above 1; for Phi below 1e-45:", bronze, all(x for x in bronze))

# ---------------- B
cyc["LR"] = [((1 - 1j * mp.sqrt(3)) / 2, mp.mpc(1)), (mp.mpc(1), (1 + 1j * mp.sqrt(3)) / 2)]; lam["LR"] = (5 + mp.sqrt(21)) / 2
z2 = mp.sqrt(2) * (1 + 1j); y2 = mp.sqrt(2 + 2j); zz = (-y2 * z2 ** 3 / 8 / z2, y2 / z2); c4 = [zz]
for c in "RRL": c4.append(step(c, *c4[-1])[:2])
cyc["LLRR"] = c4; lam["LLRR"] = 9 + 4 * mp.sqrt(5)
ground = {P: (newton(P[::-1], cyc[P])[1] < sm, all(mp.im(w) > 0 for w in shapes(P[::-1], cyc[P])), volume(P[::-1], cyc[P])) for P in cyc}
SEED = {"golden": ("LLR", "LR", 6, 14, ((490534293383, -939999756981), (952985224324, -174745960605))), "silver": ("LLLR", "LLRR", 2, 11, ((356251674185, -805532277159), (745889731504, -443392924755))),
        "bronze": ("LLLLRR", "LLLRRR", 2, 9, ((349975519057, -695930555716), (614137267646, -504843837449)))}
def fit(terms, ks, dV, l):
    M = mp.matrix(len(ks), len(terms)); b = mp.matrix(len(ks), 1)
    for i, k in enumerate(ks):
        b[i] = dV[k]
        for j, t in enumerate(terms): M[i, j] = t(k, l)
    return mp.lu_solve(M, b)
C0, C1, D1, C2, D2_ = (lambda k, l: mp.mpf(1)), (lambda k, l: l ** -k), (lambda k, l: k * l ** -k), (lambda k, l: l ** (-2 * k)), (lambda k, l: k * l ** (-2 * k)); res, floors, seeds = {}, [], {}
for name, (H, P, k0, k1, s0) in SEED.items():
    zs = [tuple(mp.mpc(x, y) / 10 ** 12 for x, y in s0)]; let = P[::-1] * k0 + H[::-1]
    for c in let[:-1]: zs.append(step(c, *zs[-1])[:2])
    a, b = step(let[-1], *zs[-1])[:2]; gap = max(abs(a - zs[0][0]), abs(b - zs[0][1])); zs, _, err, its = newton(let, zs, mp.mpf(10) ** -38); zs = newton(let, zs)[0]; dV = {}; steps = [its]; geo = True; l = lam[P]
    for k in range(k0, k1 + 1):
        if k > k0:
            at = (k - 2) // 2 * len(P); zs = zs[:at] + cyc[P] + zs[at:]; let = P[::-1] * k + H[::-1]; f = newton(let, zs); assert f, (name, k); zs = f[0]; steps.append(f[3])
        geo &= all(mp.im(w) > 0 for w in shapes(let, zs)); dV[k] = volume(let, zs) - k * ground[P][2]
    five = [C0, C1, D1, C2] if CONTROL else [C0, C1, D1, C2, D2_]; ks = list(range(k1 - len(five), k1)); c = fit(five, ks, dV, l); at_end = lambda c, t: abs(dV[k1] - mp.fsum(x * f(k1, l) for x, f in zip(c, t))); r5 = at_end(c, five)
    c3 = fit([C0, C1, C2], list(range(k1 - 3, k1)), dV, l); r3 = at_end(c3, [C0, C1, C2]); cb = fit([C0, C1, D1, C2], list(range(k1 - 4, k1)), dV, l); rb = at_end(cb, [C0, C1, D1, C2]); d2 = c[4] if len(five) == 5 else mp.mpf(0)
    floors.append(int(mp.floor(d2 * 10 ** 12))); seeds[name] = (bool(gap < 1e-6), its, max(steps[1:]), geo)
    res[name] = (abs(c[2]) < mp.mpf(10) ** -15, abs(d2) > mp.mpf(10) ** -5, r5 < mp.mpf(10) ** -22, bool(r3 > 1000 * r5), bool(rb > 1000 * r5))
show("B the ground cycles LR, LLRR, LLLRRR: (closed to 1e-70, every Im w > 0); V(LLRR) = 4 Catalan:", ({P: g[:2] for P, g in ground.items()}, bool(abs(ground["LLRR"][2] - 4 * mp.catalan) < sm)), all(g[0] and g[1] for g in ground.values()))
show("B from the printed seeds: (one pass closes to 1e-6, Newton steps to 1e-38, most steps after a splice, every Im w > 0 on every orbit):", seeds, all(s[0] and s[1] <= 4 for s in seeds.values()))
show("B the fit on the five k before the last: (|D_1| < 1e-15, |D_2| > 1e-5, residual at the last k < 1e-22, more than 1000 times worse without D_2 with C_0, C_1, C_2 on three k, and with C_0, C_1, D_1, C_2 on four k); floor(10^12 D_2):", (res, floors),
     all(all(r[:4]) for r in res.values()) and floors == [390147065, 3840331693, 557577467])
sys.exit((1 if not ok else 0) if CONTROL else 0)
