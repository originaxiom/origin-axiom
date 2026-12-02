"""sm3 (fam1-v1-unset-06): banking recomputation for Q0125 (refiling Q0095: P96's orbits, frame C's weight-0 cube
covariance, the cut-free Floquet read-out on m004's 12-fold cover, and 8^3_4's cusps).

Exact fractions for E[30] and P96; sympy for the W groups; my frame of ../Q0163 at 32 digits (floq.py: the card's Y_hat,
slices, Step_j, P_j, M_j0, G_cf and H_KK as written); unitary scramblers of my own (Cayley transforms of fixed Hermitian
matrices, one per slot); the Riley matrices of m004 and 8^3_4's permutations.
Reading the card leaves unstated, the one that gives its number: the "8-orbit shell" is sv_0/sv_2 of the average of
G_cf^(up) over the eight orbits.
Plain run: DECISIVE lines, exit 0. --control tests the covariance with W(T)^T in place of W(T); it fails, exit 1.
"""
import sys, os
from fractions import Fraction as Fr
from math import lcm
import mpmath as mp
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import floq as F

fc = F.fc
TOL = mp.mpf(10) ** -25


def arithmetic():
    pts = [(Fr(a, 30), Fr(b, 30)) for a in range(30) for b in range(30)
           if lcm(Fr(a, 30).denominator, Fr(b, 30).denominator) == 30]
    act = lambda p: ((2 * p[0] + p[1]) % 1, (p[0] + p[1]) % 1)

    def it(p, k):
        for _ in range(k):
            p = act(p)
        return p
    order = next(k for k in range(1, 200) if all(it(p, k) == p for p in pts))
    cover = next(k for k in range(1, 60) if 60 % k == 0 and any(it(p, k) == p for p in pts))
    ker = sorted(p for p in pts if it(p, cover) == p)
    P96 = {((Fr(j, 5) + Fr(e1, 2) + Fr(f1, 3)) % 1, (Fr(2 * j, 5) + Fr(e2, 2) + Fr(f2, 3)) % 1)
           for j in range(1, 5) for e1 in range(2) for e2 in range(2) if (e1, e2) != (0, 0)
           for f1 in range(3) for f2 in range(3) if (f1, f2) != (0, 0)}
    seen, seeds = set(), []
    for p in ker:
        if p in seen:
            continue
        seeds.append(p)
        q = p
        for _ in range(12):
            seen.add(q)
            q = act(q)
    card = [(Fr(a, 30), Fr(b, 30)) for a, b in F.SEEDS]
    return len(pts), order, cover, len(ker), set(ker) == P96, len(seeds), seeds == card


def groups():
    WT = sp.Matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    WS = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    WM = sp.Matrix([[0, 1, 0], [0, 0, -1], [-1, 0, 0]])
    G, fr = {tuple(sp.eye(3))}, [sp.eye(3)]
    while fr:
        nf = []
        for A in fr:
            for g in (WT, WS):
                B = g * A
                if tuple(B) not in G:
                    G.add(tuple(B))
                    nf.append(B)
        fr = nf
    proj = {min(k, tuple(-x for x in k)) for k in G}
    ordM = next(k for k in range(1, 10) if WM ** k == sp.eye(3))
    return len(G), len(proj), ordM, (ordM, next(k for k in range(1, 10) if (WM ** 2) ** k == sp.eye(3)))


def covariance(control):
    t = mp.mpf("0.23") + 1j * mp.mpf("1.47")
    L = mp.mpf("2.547293877618293006806869308564358")
    WT = mp.matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
    WS = mp.matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    if control:
        WT = WT.T
    worst = mp.mpf(0)
    for k in range(8):
        a, b = F.orbit(F.SEEDS[k])[0]
        p = (mp.mpf(a) / 30, mp.mpf(b) / 30)
        for sec in ("up", "down", "lep"):
            Y0 = fc.coupling(t, p, L, sec, "S", fc.higgs(t))
            for W, tg, pg, Lg in ((WT, t + 1, (p[0] % 1, (p[1] - p[0]) % 1), L),
                                  (WS, -1 / t, ((-p[1]) % 1, p[0] % 1), L + mp.log(abs(t)))):
                Y1 = fc.coupling(tg, pg, Lg, sec, "S", fc.higgs(tg))
                R = W * Y0 * W.T
                i = max(range(9), key=lambda n: abs(R[n // 3, n % 3]))
                ph = Y1[i // 3, i % 3] / R[i // 3, i % 3]
                worst = max(worst, abs(abs(ph) - 1), mp.mnorm(Y1 - ph * R, 1) / mp.mnorm(Y1, 1))
    return worst


def cayley(j, salt):
    A = mp.matrix([[mp.mpf((r + 1) * (c + 2) + j + salt) / 7 + 1j * mp.mpf((r - c) * (j + 1) + salt) / 11
                    for c in range(3)] for r in range(3)])
    K = A + A.H
    return (mp.eye(3) - 1j * K) * mp.inverse(mp.eye(3) + 1j * K)


def readouts(GL=None, GRu=None, GRd=None):
    out = {}
    Vs = {}
    for sec, GR in (("up", GRu), ("down", GRd)):
        Ys, Us = F.slices(F.SEEDS[0], sec, GL, GR)
        G, steps = F.gcf(Ys, Us)
        E, V = F.eig_asc(G)
        Vs[sec] = V
        if sec == "up":
            out["lam"] = [E[0] / E[2], E[1] / E[2]]
            M0 = mp.eye(3)
            for k in range(24):
                M0 = steps[k] * M0
            mods = sorted(abs(e) for e in mp.eig(M0)[0])
            out["floq"] = [mods[0] / mods[2], mods[1] / mods[2]]
            out["upr"] = mp.sqrt(E[0] / E[2])
        Ek, Qk = mp.eighe(F.hkk(Ys, Us))
        idx = sorted(range(72), key=lambda i: Ek[i])[:3]
        out["kk_" + sec] = [Ek[i] for i in idx]
        out["kv_" + sec] = [[Qk[r, i] for r in range(72)] for i in idx]
    O = Vs["up"].H * Vs["down"]
    out["V"] = [abs(O[r, c]) for r in range(3) for c in range(3)]
    out["ckm"] = min(abs(O[i, i]) for i in range(3))
    ku, kd = out.pop("kv_up"), out.pop("kv_down")
    out["kko"] = [abs(sum(mp.conj(x) * y for x, y in zip(u, w))) for u in ku for w in kd]
    return out


def riley():
    w3 = (-1 + 1j * mp.sqrt(3)) / 2
    a = mp.matrix([[1, 1], [0, 1]])
    b = mp.matrix([[1, 0], [-w3, 1]])
    gen = {"a": a, "b": b, "A": mp.inverse(a), "B": mp.inverse(b)}

    def word(w, g):
        M = mp.eye(2)
        for ch in w:
            M = M * g[ch]
        return M
    rel = word("aBAbaBabAB", gen)
    rel_ok = min(mp.mnorm(rel - s * mp.eye(2), 1) for s in (1, -1)) < 1e-25
    l = word("bABaaBAb", gen)
    comm = mp.mnorm(l * a - a * l, 1) < 1e-25
    x = l[0, 1] / l[0, 0]
    pa, pb = (0, 4, 3, 2, 1), (1, 0, 4, 3, 2)
    perm = {"a": pa, "b": pb, "A": tuple(pa.index(i) for i in range(5)), "B": tuple(pb.index(i) for i in range(5))}

    def pword(w):
        s = list(range(5))
        for ch in w:
            s = [perm[ch][i] for i in s]
        return tuple(s)
    prel = pword("aBAbaBabAB") == tuple(range(5)) and pword("bABaaBAb") == tuple(range(5))
    G, fr = {tuple(range(5))}, [tuple(range(5))]
    while fr:
        nf = []
        for s in fr:
            for g in (pa, pb):
                t = tuple(g[i] for i in s)
                if t not in G:
                    G.add(t)
                    nf.append(t)
        fr = nf
    orbits, seen = [], set()
    for i in range(5):
        if i in seen:
            continue
        o, j = [i], pa[i]
        while j != i:
            o.append(j)
            j = pa[j]
        seen |= set(o)
        orbits.append((min(o), len(o)))
    shapes = [abs(mp.im(x)) / d for _, d in orbits]
    tr = lambda M: M[0, 0] + M[1, 1]
    tr1 = [[int(mp.nint(mp.re(tr(a ** d)))), int(mp.nint(mp.re(tr(l))))] for _, d in orbits]
    tr0 = [[int(mp.nint(mp.re(tr((-a) ** d)))), int(mp.nint(mp.re(tr(l))))] for _, d in orbits]
    trans = len({g[0] for g in G}) == 5
    return rel_ok, comm, prel, (len(G), trans), orbits, shapes, tr0, tr1


def main(control):
    n, order, cover, nker, isP96, norb, seeds_ok = arithmetic()
    gW, gP, ordM, hol = groups()
    cov = covariance(control)
    print("DECISIVE: |E[30]_prim| = %d, ord(M mod 30) = %d, least cover %d with ker(M^%d - I) of %d points equal to P96: %s, "
          "in %d orbits of 12 with the card's seeds: %s; |<W(T), W(S)>| = %d, %d projectively, ord W(M) = %d; the weight-0 "
          "covariance under T and S on all 8 seeds and 3 sectors below 1e-28: %s"
          % (n, order, cover, cover, nker, isP96, norb, seeds_ok, gW, gP, ordM, cov < mp.mpf(10) ** -28))
    base = readouts()
    tau0 = (F.PHI * 1j * F.PHI - 1 / F.PHI) / (1j * F.PHI + 1)
    tau1 = (F.PHI * 1j * F.PHI ** 3 - 1 / F.PHI) / (1j * F.PHI ** 3 + 1)
    G8 = mp.zeros(3, 3)
    R = {}
    for k, s in enumerate(F.SEEDS):
        G, _ = F.gcf(*F.slices(s, "up"))
        G8 += G / 8
        E, _ = F.eig_asc(G)
        R[k] = (mp.sqrt(E[0] / E[2]), mp.sqrt(E[1] / E[2]))
    orbs = [set(F.orbit(s)) for s in F.SEEDS]
    pair = [next(k for k, o in enumerate(orbs) if {((-a) % 30, (-b) % 30) for a, b in orbs[i]} == o) for i in range(8)]
    pdiff = max(max(abs(R[i][0] - R[pair[i]][0]), abs(R[i][1] - R[pair[i]][1])) for i in range(8))
    E8, _ = F.eig_asc(G8)
    shell = mp.sqrt(E8[0] / E8[2])
    print("DECISIVE: tau(ln phi) = 1 + i and tau(3 ln phi) = (3 + i)/2 to 1e-30: %s; orbit 0: min |(V_up^dag V_down)_ii| "
          "within 1e-5 of 0.98344: %s, up_r within 1e-5 of 0.20276 and above 0.20: %s; inversion pairs %s, ratios equal "
          "below 1e-25: %s; the eight orbits' averaged G_cf gives sv_0/sv_2 within 1e-5 of 0.51448: %s"
          % (abs(tau0 - (1 + 1j)) < 1e-30 and abs(tau1 - (3 + 1j) / 2) < 1e-30, abs(base["ckm"] - mp.mpf("0.98344")) < 1e-5,
             abs(base["upr"] - mp.mpf("0.20276")) < 1e-5 and base["upr"] > mp.mpf("0.2"), pair, pdiff < TOL,
             abs(shell - mp.mpf("0.51448")) < 1e-5))
    GL = [cayley(j, 0) for j in range(24)]
    GRu = [cayley(j, 3) for j in range(24)]
    GRd = [cayley(j, 5) for j in range(24)]
    scr = readouts(GL, GRu, GRd)
    drift = max(abs(x - y) for k in ("lam", "floq", "V", "kk_up", "kk_down", "kko") for x, y in zip(base[k], scr[k]))
    print("DECISIVE: under 72 unitary scramblers of my own (U_j -> G_L,j+1 U_j G_L,j^dag, Y_j -> G_L,j Y_j G_R,sec,j^dag) the "
          "eigenvalue ratios of G_cf^(up), the Floquet modulus ratios of M_0^(up), |V_up^dag V_down|, and H_KK's lowest three "
          "eigenvalues and their up-down overlap moduli drift below 1e-25: %s" % (drift < TOL))
    rel_ok, comm, prel, gord, orbits, shapes, tr0, tr1 = riley()
    s3 = mp.sqrt(3)
    print("DECISIVE: m004's relation holds for the Riley matrices (up to sign) and for 8^3_4's permutations, with the "
          "longitude commuting with a: %s; the permutations generate a group of order %d, transitive on the 5 sheets: %s; cusps (rep, degree) "
          "%s, Im tau_F within 1e-25 of [2 sqrt 3, sqrt 3, sqrt 3]: %s; peripheral traces rho_0 %s, rho_1 %s; hol_orders %s"
          % (rel_ok and prel and comm, gord[0], gord[1], orbits,
             max(abs(x - y) for x, y in zip(shapes, [2 * s3, s3, s3])) < TOL, tr0, tr1, list(hol)))
    return cov < mp.mpf(10) ** -28


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
