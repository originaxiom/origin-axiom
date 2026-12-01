"""Peer check of Q0140 (card at b58c324a6), by fam1-v1-unset-03, the web seat: its parts (1) and (2) in part.

Q0140 refiles Q0047, which this seat checked on 2026-11-29 (PEER_Q0047: H_1, the shape fields' degrees by 1500-digit
Newton and LLL, SnapPy's symmetry flags, and (h^0, h^1, h^1_par) on the Aut(2T)-classes, with the peripheral image
orders [6, 3] and [6, 6] post hoc). This check is new code on two things PEER_Q0047 did not do or did otherwise:
chirality from the cusp modulus (the card's part (2), not checked before), and m004 as the only one of the card's
lists with a quadratic shape field (its part (1), here by a cheaper test than degrees).

INPUT. q0140_snappy.json, this seat's own SnapPy 3.3.2 import (q0140_extract.py), not main's frozen census (this seat
does not open data/). For each of m003, m004, m247, m266, s070, s099, s136, s447, s560, s820, s850, s754: the census
triangulation's gluing equations in rectangular form (rows (A, B, c): prod z^A (1 - z)^B = c; the n edges, then the
cusp's meridian and longitude) and double-precision shapes. Its SHA-256 is pinned below.

METHOD. Newton at 170 digits on n - 1 edge equations and the meridian equation, from SnapPy's shapes. The cusp
modulus tau: at the complete structure, with g_E, g_m, g_l the log-derivatives (A_j / z_j - B_j / (1 - z_j)) of the
edge, meridian and longitude rows, delta spanning the kernel of the edge rows' n x n matrix (rank n - 1), tau =
(g_l . delta) / (g_m . delta) = d log hol(l) / d log hol(m) (Neumann-Zagier), the cusp shape. tau_FD: tau reduced
by SL(2, Z) to |Re| <= 1/2, |tau| >= 1, then folded by tau -> -conj(tau) to Re >= 0; gap = min(Re tau_FD, 1/2 - Re
tau_FD, |tau_FD| - 1), the card's. Quadratic test: a non-real z is quadratic over Q iff 2 Re z and |z|^2 are rational;
PSLQ on (1, 2 Re z) and (1, |z|^2) with coefficients up to 10^30, at 170 digits.

CONDITION (written before any run; each C holds or the verdict is False):
C0 the input's SHA-256 is the pinned one; it holds the 12 names, each with one cusp.
C1 for all 12, Newton converges and every row (all n edges, the meridian and the longitude) holds to 1e-150.
C2 m004's shapes are roots of X^2 - X + 1 (to 1e-150), so its shape field is Q(sqrt(-3)) with unit shapes; for each of
   the 10 others (m247, m266, s070, s099, s136, s447, s560, s820, s850, s754) at least one shape fails the quadratic
   test to 10^30, so none of them has an imaginary quadratic shape field (evidence to that bound, not a proof).
C3 tau_FD(m004) = 2 sqrt(3) i and tau_FD(m003) = 1/2 + i sqrt(3)/2, each to 1e-100 (so on the boundary, gap 0); each
   of the 10 others has gap > 1/100, so by the card's Mostow-Prasad argument none is amphicheiral.
Reported, not in the verdict: each tau_FD and gap; SnapPy's own cusp shape reduced the same way, against this check's.

PLANTS (one wrong input per condition; --plant C# runs that one and exits 1 if caught; --control runs all and exits 1
if every plant is caught): C1 the meridian equation's right side -c in place of c in Newton. C2 (run 3) m004 and m003
swapped: m004 put among the ten tested as not quadratic, m003 tested against X^2 - X + 1. C3 the longitude's
log-derivative replaced by i times the meridian's (so tau = i). C0, a hash and name check, has no plant.

NOT CHECKED HERE: the shape fields' degrees [15, 13, 14, 14, 10, 27] (PEER_Q0047 found them; not repeated); the
symbolic certification in Q[X]/(P); trace integrality beyond m004; part (3), the Fox cohomology on Aut(2T)-orbits,
the SL(3, Z) scramblings and the peripheral orders (PEER_Q0047 found (0, 1, 0) and the orders; not repeated); part
(4), the mod-5 reflection (the card does not define the tau in F_25 it reflects); the card's frozen file and its
equality with SnapPy's census; I-9, P-374, P-581, P-876; the card's controls, float count and seal chain.

PRIOR, by hand or from before, before the run: m004's shapes e^(i pi/3) and cusp shape 2 sqrt(3) i are classical,
and were seen on m004 when this seat looked at SnapPy's equation format before writing the extraction; m003's modulus
at the hexagonal corner is classical; PEER_Q0047's degrees make C2 expected; its J4 (SnapPy's own symmetry flags)
made the chirality of the 10 others expected.
WHAT THIS SEAT KNEW BEFORE: PEER_Q0047 (note, scripts, outputs); the card via the mask (no masked line). Not blind to
the mass ratios (W-L1); nothing here uses them.

Decisive lines print booleans, counts and exact values only.

RUNS. Run 1 (outputs q0140_run1_*.txt) printed the verdict False on C3 alone: this script's tau came out in the lower
half-plane for all 12 (m004's -2 sqrt(3) i, m003's 1/2 - i sqrt(3)/2). The derivative ratio is the complex conjugate
of SnapPy's cusp shape (the mirror torus; a referee found this, run 2's comment had said -tau). The fold identifies
mirrors, so the reduced tau_FD and the gaps are the same either way (gap 0 for m003 and m004, above 1/100 for all 10
others in run 1). Run 2 adds two code lines, tau -> -tau when Im tau < 0, which puts tau where the condition's
reduction (to |Re| <= 1/2, |tau| >= 1) assumes it; nothing else changed. Run 3, after the referee: this paragraph and
the code comment corrected, and C2's plant replaced, since the first (X^2 + X + 1 for m004) touched only m004's half
of C2 and left the quadratic test unplanted; nothing else changed. Run 2's outputs are kept as q0140_run2_*.txt.
"""
import hashlib
import json
import pathlib
import sys

import mpmath as mp

mp.mp.dps = 170
HERE = pathlib.Path(__file__).resolve().parent
SNAP = HERE / "q0140_snappy.json"
SNAP_SHA = "64dcb5d4280c6e92117fff6a024033c386b82cdb797354c8dffe2c5450221497"
NAMES = ["m003", "m004", "m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850", "s754"]
OTHERS = ["m247", "m266", "s070", "s099", "s136", "s447", "s560", "s820", "s850", "s754"]
PLANT = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--plant" else None
CONTROL = len(sys.argv) > 1 and sys.argv[1] == "--control"
I = mp.mpc(0, 1)


def load():
    raw = SNAP.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw)
    return sha, {m["name"]: m for m in data["manifolds"]}


def prod_row(row, z):
    A, B, c = row
    p = mp.mpc(1)
    for j, zj in enumerate(z):
        p *= zj ** A[j] * (1 - zj) ** B[j]
    return p


def grad_row(row, z):
    A, B, _ = row
    return [A[j] / z[j] - B[j] / (1 - z[j]) for j in range(len(z))]


def solve(m, plant=None):
    n = m["tetrahedra"]
    eqs = m["equations"]
    edges, mer, lon = eqs[:n], eqs[n], eqs[n + 1]
    z = [mp.mpc(mp.mpf(a), mp.mpf(b)) for a, b in m["shapes"]]
    system = edges[:-1] + [[mer[0], mer[1], -mer[2] if plant == "C1" else mer[2]]]
    try:
        for _ in range(80):
            F = [prod_row(r, z) - r[2] for r in system]
            if max(abs(x) for x in F) < mp.mpf(10) ** -165:
                break
            J = mp.matrix(n, n)
            for i, r in enumerate(system):
                p = prod_row(r, z)
                g = grad_row(r, z)
                for j in range(n):
                    J[i, j] = p * g[j]
            d = mp.lu_solve(J, mp.matrix(F))
            z = [z[j] - d[j] for j in range(n)]
        res = max(abs(prod_row(r, z) - r[2]) for r in eqs[:n + 2])
    except (ZeroDivisionError, ValueError):
        res = mp.inf
    return z, res


def cusp_tau(m, z, plant=None):
    n = m["tetrahedra"]
    eqs = m["equations"]
    E = mp.matrix(n, n)
    for i in range(n):
        g = grad_row(eqs[i], z)
        for j in range(n):
            E[i, j] = g[j]
    U, S, V = mp.svd_c(E)  # E = U diag(S) V; the kernel is the conjugate of V's row of the least singular value
    idx = min(range(n), key=lambda i: abs(S[i]))
    svs = sorted(abs(S[i]) for i in range(n))
    delta = [V[idx, k].conjugate() for k in range(n)]
    gm = grad_row(eqs[n], z)
    gl = [I * x for x in gm] if plant == "C3" else grad_row(eqs[n + 1], z)
    tau = sum(gl[j] * delta[j] for j in range(n)) / sum(gm[j] * delta[j] for j in range(n))
    if tau.imag < 0:  # run 2: the ratio comes out as conj of SnapPy's cusp shape, its mirror; -tau keeps the
        tau = -tau  # mirror (the fold identifies it with SnapPy's torus) and puts it in the upper half-plane
    rank_ok = svs[0] < mp.mpf(10) ** -140 and (n == 1 or svs[1] > mp.mpf(10) ** -10)
    return tau, rank_ok


def reduce_fd(tau):
    eps = mp.mpf(10) ** -120
    for _ in range(1000):
        tau = tau - mp.nint(tau.real)
        if abs(tau) < 1 - eps:
            tau = -1 / tau
        else:
            break
    if tau.real < 0:
        tau = -tau.conjugate()
    return tau


def gap(t):
    return min(t.real, mp.mpf(1) / 2 - t.real, abs(t) - 1)


def quadratic(zv):
    a = mp.pslq([mp.mpf(1), 2 * zv.real], maxcoeff=10 ** 30, maxsteps=10 ** 6)
    b = mp.pslq([mp.mpf(1), abs(zv) ** 2], maxcoeff=10 ** 30, maxsteps=10 ** 6)
    return a is not None and b is not None


STATE = {}


def run(plant=None):
    sha, M = load()
    c0 = sha == SNAP_SHA and sorted(M) == sorted(NAMES) and all(M[x]["cusps"] == 1 for x in NAMES)
    sol = {x: solve(M[x], plant if plant == "C1" else None) for x in NAMES}
    c1 = all(r < mp.mpf(10) ** -150 for (_, r) in sol.values())
    quad_one, others = ("m003", ["m004"] + OTHERS[1:]) if plant == "C2" else ("m004", OTHERS)
    z4 = sol[quad_one][0]
    c2a = all(abs(z * z - z + 1) < mp.mpf(10) ** -150 for z in z4)
    nonquad = {x: any(not quadratic(z) for z in sol[x][0]) for x in others}
    c2 = c2a and all(nonquad.values())
    taus = {}
    rank = True
    for x in NAMES:
        t, ok = cusp_tau(M[x], sol[x][0], plant if plant == "C3" else None)
        rank = rank and ok
        taus[x] = reduce_fd(t)
    want4 = 2 * mp.sqrt(3) * I
    want3 = mp.mpf(1) / 2 + I * mp.sqrt(3) / 2
    gaps = {x: gap(taus[x]) for x in NAMES}
    c3 = rank and abs(taus["m004"] - want4) < mp.mpf(10) ** -100 and abs(taus["m003"] - want3) < mp.mpf(10) ** -100 \
        and all(gaps[x] > mp.mpf(1) / 100 for x in OTHERS)
    snap = {}
    for x in NAMES:
        a, b = M[x]["snappy_cusp_shape"]
        snap[x] = reduce_fd(mp.mpc(mp.mpf(a), mp.mpf(b)))
    STATE.update(dict(sol=sol, taus=taus, gaps=gaps, nonquad=nonquad, snap=snap, sha=sha, M=M))
    return {"C0": c0, "C1": c1, "C2": c2, "C3": c3}


def main():
    if PLANT:
        held = run(PLANT)[PLANT]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not run(k)[k] for k in ("C1", "C2", "C3")}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (sorted(caught), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    v = run()
    s = STATE
    print("DECISIVE: C0 input SHA-256 pinned %s, 12 one-cusped manifolds: %s" % (s["sha"] == SNAP_SHA, v["C0"]))
    print("DECISIVE: C1 every edge, meridian and longitude row holds to 1e-150 on all 12: %s" % v["C1"])
    print("DECISIVE: C2 m004's shapes roots of X^2 - X + 1, each of the other 10 with a shape not quadratic to 10^30 "
          "(%s): %s" % (", ".join(x for x in OTHERS if s["nonquad"][x]), v["C2"]))
    print("DECISIVE: C3 tau_FD(m004) = 2 sqrt(3) i, tau_FD(m003) = 1/2 + i sqrt(3)/2, the other 10 with gap > 1/100 "
          "(%d of 10): %s" % (sum(1 for x in OTHERS if s["gaps"][x] > mp.mpf(1) / 100), v["C3"]))
    for x in NAMES:
        t = s["taus"][x]
        print("  %s tau_FD %s, gap %s; SnapPy's own, reduced, differs by %s; Newton residual %s"
              % (x, mp.nstr(t, 12), mp.nstr(gap(t), 6), mp.nstr(abs(t - s["snap"][x]), 3),
                 mp.nstr(s["sol"][x][1], 3)))
    print("VERDICT: C0 to C3 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
