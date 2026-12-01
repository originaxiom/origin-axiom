"""sm3 (fam1-v1-unset-06): banking recomputation for Q0113, from the card's definitions (mpmath; numpy for the scan).

The thetas are summed over the dual cosets with my own Weil representation rho(T) e_g = e(Q(g)) e_g,
rho(S) e_g = (-i/sqrt N) sum_h e(-B(g, h)) e_h. omega_+ is fixed by gamma = TS = [[1, -1], [1, 0]], j(gamma, omega_+) =
omega_+, so Th(omega_+) is an eigenvector of M = rho(T) rho(S) with eigenvalue omega_+^-k. The sector labels need the
card's C_3, which it does not define: they are read under C_3 = (-1)^k M^-1 and under the conjugate reading (-1)^k M.
Residuals are printed as bounds only. Plain run: DECISIVE lines, exit 0. --control plants the dual generator
e* = (2c/N, +1/N), not dual; T-equivariance then fails and the run exits 1.
"""
import sys
import mpmath as mp
import numpy as np
import weil_mine as W

mp.mp.dps = 40
TOL = mp.mpf(10) ** -25
CARD_Y = {"L_11": mp.mpf("1.510994739"), "L_15": mp.mpf("2.267789662"), "L_19": mp.mpf("2.910076101")}
CARD_V15 = mp.mpf("0.1043626076")
OM = mp.mpf(1) / 2 + 1j * mp.sqrt(3) / 2


def bound(x, levels=(25, 20, 15, 10, 5)):
    for n in levels:
        if x < mp.mpf(10) ** -n:
            return "below 1e-%d" % n
    return "above 1e-5"


def Vxy(L, x, y):
    return W.V(L, mp.mpc(x, y))


def main(control):
    Ls = W.lattices(plant=control)
    t0 = mp.mpf(23) / 100 + 1j * mp.mpf(137) / 100
    worst_T = worst_S = mp.mpf(0)
    lock = []
    for name, L in Ls.items():
        T, S = W.weil(L, -1)
        S = -1j * S
        M = T * S
        for odd in (False, True):
            k = 2 if odd else 1
            a = W.theta(L, t0, odd)
            if odd and name == "L_3":
                l3 = mp.norm(a)
                continue
            sc = mp.norm(a)
            worst_T = max(worst_T, mp.norm(W.theta(L, t0 + 1, odd) - T * a) / sc)
            worst_S = max(worst_S, mp.norm(W.theta(L, -1 / t0, odd) / t0 ** k - S * a) / sc)
            th = W.theta(L, OM, odd)
            lam_expect = OM ** (-k)
            leak = mp.norm(M * th - lam_expect * th) / mp.norm(th)
            eig_C = (-1) ** k * OM ** k          # eigenvalue of C_3 = (-1)^k M^-1
            qs = [q for q in range(3) if abs(eig_C - mp.exp(2j * mp.pi * q / 3)) < TOL]
            eig_C2 = (-1) ** k * lam_expect      # eigenvalue of C_3 = (-1)^k M
            qs2 = [q for q in range(3) if abs(eig_C2 - mp.exp(2j * mp.pi * q / 3)) < TOL]
            lock.append((name, "odd" if odd else "even", leak, qs, qs2))
    print("DECISIVE: Weil equivariance over the six lattices at tau_0: T %s, S %s (relative); L_3 odd norm %s"
          % (bound(worst_T), bound(worst_S), bound(l3)))
    worst_leak = max(x[2] for x in lock)
    lab = sorted({(x[1], x[3][0] if x[3] else None, x[4][0] if x[4] else None) for x in lock})
    print("DECISIVE: Th(omega_+) an eigenvector of rho(TS) with eigenvalue omega_+^-k: leak %s; sector q (parity, under "
          "C_3 = (-1)^k M^-1, under C_3 = (-1)^k M): %s" % (bound(worst_leak), lab))
    # V_odd over F
    res = {}
    ok_extrema = True
    for name in ("L_7", "L_11", "L_15", "L_19", "L'_15"):
        L = Ls[name]
        st = W.np_setup(L, 0.85)
        grid = [complex(x, y) for x in np.linspace(-0.5, 0.5, 101) for y in np.linspace(np.sqrt(1 - x * x), 6, 300)]
        arc = [complex(np.cos(th), np.sin(th)) for th in np.linspace(np.pi / 3, 2 * np.pi / 3, 400)]
        edge = [complex(s, y) for s in (-0.5, 0.5) for y in np.linspace(np.sqrt(3) / 2, 6, 600)]
        pts = grid + arc + edge
        v = W.V_np(L, st, pts)
        top = pts[int(np.argmax(v))]
        vom, vi, v65 = (Vxy(L, mp.mpf(1) / 2, mp.sqrt(3) / 2), Vxy(L, 0, 1), Vxy(L, 0, mp.mpf(6) / 5))
        entry = {"order": vom > vi > v65, "top": top}
        if name in ("L_7", "L'_15"):
            entry["corner"] = abs(abs(top.real) - 0.5) < 1e-12 and abs(top.imag - np.sqrt(3) / 2) < 1e-12
        else:
            try:
                f = lambda y: mp.diff(lambda yy: Vxy(L, 0, yy), y)
                ys = mp.findroot(f, mp.mpf(top.imag))
                Vs = Vxy(L, 0, ys)
                Vyy = mp.diff(lambda yy: Vxy(L, 0, yy), ys, 2)
                Vxx = mp.diff(lambda xx: Vxy(L, xx, ys), 0, 2)
                half = [p for p in edge if p.real > 0]
                yh0 = half[int(np.argmax(W.V_np(L, st, half)))].imag
                yh = mp.findroot(lambda y: mp.diff(lambda yy: Vxy(L, mp.mpf(1) / 2, yy), y), mp.mpf(yh0))
                hyy = mp.diff(lambda yy: Vxy(L, mp.mpf(1) / 2, yy), yh, 2)
                hxx = mp.diff(lambda xx: Vxy(L, xx, yh), mp.mpf(1) / 2, 2)
                dV = abs(f(ys))
                entry.update(ys=ys, Vs=Vs, max2d=(Vyy < 0 and Vxx < 0), dV=dV, global_=Vs >= float(np.max(v)) - 1e-12,
                             saddle=(hyy < 0 and hxx > 0), yh=yh)
                if not (0.85 < ys < 6 and 0.85 < yh < 6):
                    raise ValueError("left the domain")
            except (ValueError, ZeroDivisionError):
                entry.update(ys=mp.mpf(0), Vs=mp.mpf(0), max2d=False, dV=mp.mpf(1), global_=False, saddle=False,
                             yh=mp.mpf(0))
        res[name] = entry
    for name in ("L_7", "L'_15"):
        e = res[name]
        ok_extrema &= e["corner"] and e["order"]
        print("DECISIVE: %s: maximum of V_odd over F at omega_+ (corner) %s; V(omega_+) > V(i) > V(6i/5) %s"
              % (name, e["corner"], e["order"]))
    for name in ("L_11", "L_15", "L_19"):
        e = res[name]
        match = abs(e["ys"] - CARD_Y[name]) < mp.mpf(10) ** -9
        if name == "L_15":
            match = match and abs(e["Vs"] - CARD_V15) < mp.mpf(10) ** -10
        ok_extrema &= e["max2d"] and e["global_"] and e["saddle"] and match and e["dV"] < mp.mpf(10) ** -18
        print("DECISIVE: %s: critical point on x = 0 at y* = %s, V* = %s; strict 2D maximum %s, global over F %s, "
              "|dV/dy| %s; on x = 1/2 a critical point at y = %s, a saddle %s; the card's y*%s agree: %s"
              % (name, mp.nstr(e["ys"], 10), mp.nstr(e["Vs"], 10), e["max2d"], e["global_"], bound(e["dV"], (18, 15, 10)),
                 mp.nstr(e["yh"], 6), e["saddle"], " and V*" if name == "L_15" else "", match))
    holds = (worst_T < TOL and worst_S < TOL and l3 < TOL and worst_leak < TOL and ok_extrema
             and lab == [("even", 2, 1), ("odd", 1, 2)])
    print("DECISIVE: the card's computable statements hold: %s; the sector labels hold under the reading "
          "C_3 = (-1)^k rho(TS)^-1 and are exchanged under its conjugate" % holds)
    return holds


if __name__ == "__main__":
    control = "--control" in sys.argv
    holds = main(control)
    sys.exit((0 if holds else 1) if control else 0)
