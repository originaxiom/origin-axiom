#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0113 (fam3-v1-high-03): a second computation in other code, by other
means. It imports nothing of the producer's and reads no file of theirs.

    python3 relays/chat1_2026-11-29_peer_q0113/q0113_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-29_peer_q0113/q0113_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-29_peer_q0113/q0113_check.py --plant Q3   # one plant alone (Q1-Q4); exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. From card Q0111's definitions: L'_15 is 2x^2 + xy + 2y^2 with dual generator (2c, -b)/15.
It has never computed these theta series or V_odd.

THE DEFINITIONS USED: the card's, as this seat's masked copy shows them. For N in {3, 7, 11, 15, 19}, c = (N + 1)/4,
L_N has Gram [[2, 1], [1, 2c]], Q(u, v) = u^2 + u v + c v^2, dual cosets j e* = (2 c j/N, -j/N) mod Z^2,
alpha = (1 + i sqrt N)/2; Th_j^even(tau) = sum over (u, v) in Z^2 + j e* of e(tau Q(u, v)); Th_j^odd(tau) = the same
sum weighted by u + v alpha; V_odd(tau) = (Im tau)^2 sum_j |Th_j^odd(tau)|^2.
READINGS, the card's text being masked here: j runs over 0..N-1 and the norm is squared (|.|^2); L'_15 has Gram
[[4, 1], [1, 4]], Q' = 2u^2 + uv + 2v^2, dual cosets (4j/15, -j/15), beta = (1 + i sqrt 15)/4 (so that
|u + v beta|^2 = Q'/2, as alpha gives Q for L_N); the lattice whose odd form vanishes is L_3; the boundary lattices are
L_7 and L'_15; omega_+ = 1/2 + i sqrt3/2 (the point of the fundamental domain fixed by tau -> 1 - 1/tau).
B(x, y) = x^T G y with G the Gram matrix; e(t) = exp(2 pi i t). F = {|Re tau| <= 1/2, |tau| >= 1}.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if Q1 to Q4
all hold:
  Q1. For all six lattices, both forms (weight k = 1 even, 2 odd), within 1e-10 at tau = 0.13 + 1.1i, -0.31 + 0.9i,
      0.4 + 1.7i: Th_j(tau + 1) = e(Q(j e*)) Th_j(tau) for every j; and for one sign s = +1 or -1 and one constant
      kappa in {1, -1, i, -i}, Th_j(-1/tau) = kappa tau^k N^(-1/2) sum_l e(s B(j e*, l e*)) Th_l(tau) for every j and
      all three points (the Weil equivariance up to its root-of-unity convention).
  Q2. L_3's odd form vanishes: |Th_j^odd| < 1e-12 for every j at the three points; no other lattice's does.
  Q3. For L_7 and L'_15: V(omega_+) > V(i) > V(6i/5), and the maximum of V over F (a grid of step 0.01 in x and y
      for 0 <= x <= 1/2, |tau| >= 1, y <= 6, V even in x, then a local refinement from the ten best grid points) is at
      most V(omega_+) (1 + 1e-9).
  Q4. For L_11, L_15, L_19: on Re tau = 0 the maximum of V over y >= 1 is at an interior critical point y* with
      V_yy < 0 and V_xx < 0 and |dV/dy| < 1e-10, y* = 1.510994739, 2.267789662, 2.910076101 within 2e-9, and
      V*(L_15) = 0.1043626076 within 2e-10; on Re tau = 1/2 the maximum over y >= sqrt3/2 is at an interior critical
      point with V_yy < 0 and V_xx > 0; and the maximum of V over F (as in Q3) is at most V(i y*) (1 + 1e-9).
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines, outside the verdict: s and kappa found for each form; V(omega_+), V(i), V(6i/5) for every lattice;
the location of each lattice's grid maximum; the critical points on Re tau = 1/2.

PRIOR, by hand, before the run: Q1 holds (the theta transformation law; kappa a power of i); Q2 holds (the units
w, w^2 of Z[w] keep each coset of L_3 and Q, so the sum of u + v alpha over a coset equals w times itself); Q3 and Q4
unknown.

NOT CHECKED HERE: the masked items (the sector locking at omega_+ and its q values, the leak bounds, tau_#); the
Weil generators (L, S_inv, C_3) as the card writes them (masked); the 45-digit sums; the card's controls.
Arithmetic in float64 with analytic derivatives (the extrema are found as roots of the exact dV/dy).
"""
import cmath
import math
import sys

import numpy as np
from scipy.optimize import brentq, minimize

PLANTS = {"Q1", "Q2", "Q3", "Q4"}
if "--control" in sys.argv:
    PLANT = set(PLANTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
else:
    PLANT = set()
RMAX = 9


def say(text):
    print("DECISIVE: " + text, flush=True)


class Lattice:
    def __init__(self, name, a, b, c, gen, beta, N):
        self.name, self.N = name, N
        self.G = np.array([[2 * a, b], [b, 2 * c]], dtype=float)
        self.gen = np.array(gen, dtype=float)
        self.beta = beta
        rng = np.arange(-RMAX, RMAX + 1)
        U, V = np.meshgrid(rng, rng, indexing="ij")
        U, V = U.ravel().astype(float), V.ravel().astype(float)
        self.Q, self.P, self.Qg = [], [], []
        for j in range(N):
            sh = (j * self.gen) % 1.0
            x, y = U + sh[0], V + sh[1]
            self.Q.append(a * x * x + b * x * y + c * y * y)
            self.P.append(x + y * beta)
            g = j * self.gen
            self.Qg.append(0.5 * g @ self.G @ g)
        self.Q, self.P = np.array(self.Q), np.array(self.P)

    def theta(self, tau, odd):
        E = np.exp(2j * np.pi * tau * self.Q)
        return (E * self.P).sum(axis=1) if odd else E.sum(axis=1)

    def V_and_derivs(self, x, y):
        tau = x + 1j * y
        E = np.exp(2j * np.pi * tau * self.Q) * self.P
        f = E.sum(axis=1)
        fx = (E * (2j * np.pi * self.Q)).sum(axis=1)
        fy = (E * (-2 * np.pi * self.Q)).sum(axis=1)
        fxx = (E * (2j * np.pi * self.Q) ** 2).sum(axis=1)
        fyy = (E * (2 * np.pi * self.Q) ** 2).sum(axis=1)
        S = (abs(f) ** 2).sum()
        Sy = (2 * (f.conj() * fy).real).sum()
        Syy = (2 * (abs(fy) ** 2 + (f.conj() * fyy).real)).sum()
        Sxx = (2 * (abs(fx) ** 2 + (f.conj() * fxx).real)).sum()
        V = y * y * S
        Vy = 2 * y * S + y * y * Sy
        Vyy = 2 * S + 4 * y * Sy + y * y * Syy
        Vxx = y * y * Sxx
        return V, Vy, Vyy, Vxx

    def V(self, x, y):
        return self.V_and_derivs(x, y)[0]


def lattices():
    out = {}
    for N in (3, 7, 11, 15, 19):
        c = (N + 1) // 4
        if "Q4" in PLANT and N == 15:
            c += 1                                       # wrong on purpose (Q4): L_15's c
        if "Q2" in PLANT and N == 3:
            c += 1                                       # wrong on purpose (Q2): L_3's c (run 1's plant, L_3's alpha
            #                                              made (1 + i sqrt3)/3, was inert: every linear weight
            #                                              vanishes on L_3, the rotation fixing no vector)
        alpha = (1 + 1j * math.sqrt(N)) / 2
        out["L_%d" % N] = Lattice("L_%d" % N, 1, 1, c, (2 * c / N, -1 / N), alpha, N)
    out["L'_15"] = Lattice("L'_15", 2, 1, 2, (4 / 15, -1 / 15), (1 + 1j * math.sqrt(15)) / 4, 15)
    return out


PTS = [0.13 + 1.1j, -0.31 + 0.9j, 0.4 + 1.7j]


def q1(Ls):
    ok_all = True
    info = {}
    for name, L in Ls.items():
        N = L.N
        g = [j * L.gen for j in range(N)]
        Bm = np.array([[g[j] @ L.G @ g[l] for l in range(N)] for j in range(N)])
        for odd, k in ((False, 1), (True, 2)):
            if "Q1" in PLANT:
                k += 1                                   # wrong on purpose (Q1): the weight
            tok = True
            for tau in PTS:
                a, b = L.theta(tau + 1, odd), L.theta(tau, odd)
                ph = np.exp(2j * np.pi * np.array(L.Qg))
                tok = tok and np.allclose(a, ph * b, atol=1e-10, rtol=0)
            found = None
            for s in (1, -1):
                ratios = []
                for tau in PTS:
                    lhs = L.theta(-1 / tau, odd)
                    rhs = tau ** k / math.sqrt(N) * (np.exp(2j * np.pi * s * Bm) @ L.theta(tau, odd))
                    big = abs(rhs) > 1e-6
                    if not big.any():
                        ratios.append(None)
                        continue
                    r = lhs[big] / rhs[big]
                    ratios.append(r)
                    if not np.allclose(lhs, r[0] * rhs, atol=1e-10, rtol=0):
                        ratios = None
                        break
                if ratios is None:
                    continue
                vals = [r[0] for r in ratios if r is not None]
                if not vals:
                    found = (s, "zero form")
                    break
                c0 = vals[0]
                if all(abs(v - c0) < 1e-10 for v in vals) and min(abs(c0 - z) for z in (1, -1, 1j, -1j)) < 1e-10:
                    found = (s, complex(round(c0.real), round(c0.imag)))
                    break
            info[(name, "odd" if odd else "even")] = (tok, found)
            ok_all = ok_all and tok and found is not None
    print("  Q1 (T holds, (s, kappa)) per lattice and form: %s" % {"%s %s" % k: v for k, v in info.items()},
          flush=True)
    say("Q1 T- and S-equivariance of Th^even and Th^odd for all six lattices, kappa a power of i: %s" % ok_all)
    return ok_all


def q2(Ls):
    van = {}
    for name, L in Ls.items():
        van[name] = all(max(abs(L.theta(t, True))) < 1e-12 for t in PTS)
    ok = van["L_3"] and not any(v for n, v in van.items() if n != "L_3")
    say("Q2 the odd form vanishes on %s only: %s" % ([n for n, v in van.items() if v], ok))
    return ok


def grid_max(L):
    best = []
    for x in np.arange(0, 0.5 + 1e-12, 0.01):
        y0 = math.sqrt(max(0.0, 1 - x * x))
        for y in np.arange(math.ceil(y0 * 100) / 100, 6 + 1e-12, 0.01):
            best.append((L.V(x, y), x, y))
    best.sort(reverse=True)
    top = best[:10]

    def neg(p):
        x, y = p
        x = min(0.5, max(0.0, x))
        y = max(y, math.sqrt(max(0.0, 1 - x * x)))
        return -L.V(x, y)
    vals = []
    for v, x, y in top:
        r = minimize(neg, [x, y], method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-14, "maxiter": 4000})
        xx = min(0.5, max(0.0, r.x[0]))
        yy = max(r.x[1], math.sqrt(max(0.0, 1 - xx * xx)))
        vals.append((L.V(xx, yy), xx, yy))
    return max(vals + top)


def crit_on_line(L, x, ylo):
    ys = np.arange(ylo + 1e-9, 6, 0.005)
    vs = [L.V(x, y) for y in ys]
    i = int(np.argmax(vs))
    if i == 0 or i == len(ys) - 1:
        return None
    ys_ = brentq(lambda y: L.V_and_derivs(x, y)[1], ys[i - 1], ys[i + 1], xtol=1e-15)
    return ys_, L.V_and_derivs(x, ys_)


def q3q4(Ls):
    w = 0.5 + 1j * math.sqrt(3) / 2
    if "Q3" in PLANT:
        w = 0.5 + 0.9j                                  # wrong on purpose (Q3): the corner point
    info = {}
    for name, L in Ls.items():
        if name == "L_3":
            continue
        info[name] = (L.V(w.real, w.imag), L.V(0, 1), L.V(0, 1.2))
        print("  %s: V(omega_+) = %.12f, V(i) = %.12f, V(6i/5) = %.12f" % ((name,) + info[name]), flush=True)
    ok3 = True
    for name in ("L_7", "L'_15"):
        L = Ls[name]
        vw, vi, v65 = info[name]
        gm = grid_max(L)
        ok = vw > vi > v65 and gm[0] <= vw * (1 + 1e-9)
        print("  %s: grid maximum %.12f at (%.6f, %.6f); V(omega_+) %.12f" % (name, gm[0], gm[1], gm[2], vw),
              flush=True)
        ok3 = ok3 and ok
    say("Q3 L_7 and L'_15 peak at omega_+ on F, V(omega_+) > V(i) > V(6i/5): %s" % ok3)
    ok4 = True
    want = {"L_11": 1.510994739, "L_15": 2.267789662, "L_19": 2.910076101}
    found = {}
    for name in ("L_11", "L_15", "L_19"):
        L = Ls[name]
        c0 = crit_on_line(L, 0.0, 1.0)
        c5 = crit_on_line(L, 0.5, math.sqrt(3) / 2)
        gm = grid_max(L)
        if c0 is None or c5 is None:
            ok4 = False
            print("  %s: no interior maximum on a line (%s, %s)" % (name, c0, c5), flush=True)
            continue
        y0, (V0, Vy0, Vyy0, Vxx0) = c0
        y5, (V5, Vy5, Vyy5, Vxx5) = c5
        ok = Vyy0 < 0 and Vxx0 < 0 and abs(Vy0) < 1e-10 and abs(y0 - want[name]) < 2e-9
        ok = ok and Vyy5 < 0 and Vxx5 > 0 and gm[0] <= V0 * (1 + 1e-9)
        if name == "L_15":
            ok = ok and abs(V0 - 0.1043626076) < 2e-10
        found[name] = (y0, V0)
        print("  %s: x = 0: y* = %.10f, V* = %.11f, V_yy %.4g, V_xx %.4g; x = 1/2: y = %.10f, V = %.11f, V_yy %.4g, "
              "V_xx %.4g; grid maximum %.11f at (%.6f, %.6f)" % (name, y0, V0, Vyy0, Vxx0, y5, V5, Vyy5, Vxx5,
                                                                 gm[0], gm[1], gm[2]), flush=True)
        ok4 = ok4 and ok
    say("Q4 L_11, L_15, L_19: interior maxima on Re tau = 0 at y* = %s (V*(L_15) = %s), saddles on Re tau = 1/2, "
        "global on F: %s" % ({n: round(v[0], 9) for n, v in found.items()},
                             round(found.get("L_15", (0, 0))[1], 10), ok4))
    return ok3, ok4


def main():
    Ls = lattices()
    res = {"Q1": q1(Ls), "Q2": q2(Ls)}
    res["Q3"], res["Q4"] = q3q4(Ls)
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (Q1-Q4): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
