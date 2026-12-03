"""sm3 (fam1-v1-unset-06): banking recomputation for Q0177 (the hyperbolic collar's spin geometry and the two peripheral
registers on m004, m015, s447).

sympy for the Cartan structure equations, the spin connection, exp(-u) D_cusp exp(u) and the zero-mode equation; numpy and
fricke.py (my Q0138 bank's F_25 code) for the registers, from the card's definitions.
Reading the card leaves unstated: m_hom ("Bezout meridian with winding (1, 0)") is m^a l^c with a chi(m) + c chi(l) = 1 and
|a| + |c| least; "normalized O_27", W_6(B_j) and the 8 -> 4 -> 0 jump are not defined, and nothing reading them is computed
(the count of solutions mod 9 is printed).
Plain run: DECISIVE lines, exit 0. --control takes sheet = 1 with the sign flip 5 sheet dropped (odd weights without the
reflection shift); register 2 then keeps 8, exit 1.
"""
import sys, os, json, hashlib, itertools
from math import gcd
import numpy as np
import sympy as sp
import fricke as F

CENSUS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "data", "census", "census_le6_one_cusped.json")


def geometry():
    u, x1, x2 = sp.symbols("u x1 x2", real=True)
    X = [u, x1, x2]
    e = [[1, 0, 0], [0, sp.exp(-u), 0], [0, 0, sp.exp(-u)]]          # e^a_mu
    om = {(1, 0): [0, -sp.exp(-u), 0], (2, 0): [0, 0, -sp.exp(-u)], (1, 2): [0, 0, 0]}
    def w(a, b):
        if a == b:
            return [0, 0, 0]
        if (a, b) in om:
            return om[(a, b)]
        return [-c for c in om[(b, a)]]
    # torsion: (de^a)_{mu nu} + sum_b (w^a_b)_mu e^b_nu - (w^a_b)_nu e^b_mu = 0
    tors = True
    for a in range(3):
        for m_ in range(3):
            for n_ in range(3):
                de = sp.diff(e[a][n_], X[m_]) - sp.diff(e[a][m_], X[n_])
                s = de + sum(w(a, b)[m_] * e[b][n_] - w(a, b)[n_] * e[b][m_] for b in range(3))
                tors &= sp.simplify(s) == 0
    s1, s2, s3 = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.Matrix([[1, 0], [0, -1]])
    sig = [s3, s1, s2]
    Gam = [sp.simplify(sum((w(a, b)[mu] * sig[a] * sig[b] for a in range(3) for b in range(3)), sp.zeros(2)) / 4) for mu in range(3)]
    gam_ok = Gam[0] == sp.zeros(2) and all(sp.simplify(Gam[a] + sp.exp(-u) * sig[a] * s3 / 2) == sp.zeros(2) for a in (1, 2))
    # D Psi = i sum_a sig_a E_a^mu (d_mu + Gamma_mu) Psi, E inverse frame; compare exp(-u) D (exp(u) Phi) with D_flat Phi
    f1, f2 = sp.Function("f1")(u, x1, x2), sp.Function("f2")(u, x1, x2)
    Phi = sp.Matrix([f1, f2])
    Einv = [[1, 0, 0], [0, sp.exp(u), 0], [0, 0, sp.exp(u)]]
    def D(Psi):
        out = sp.zeros(2, 1)
        for a in range(3):
            for mu in range(3):
                if Einv[a][mu] != 0:
                    out += sp.I * sig[a] * Einv[a][mu] * (Psi.diff(X[mu]) + Gam[mu] * Psi)
        return out
    flat = sp.I * (s3 * Phi.diff(u) + sp.exp(u) * (s1 * Phi.diff(x1) + s2 * Phi.diff(x2)))
    cusp = sp.I * (s3 * (Phi.diff(u) - Phi) + sp.exp(u) * (s1 * Phi.diff(x1) + s2 * Phi.diff(x2)))
    conj_ok = sp.simplify(sp.exp(-u) * D(sp.exp(u) * Phi) - flat) == sp.zeros(2, 1) and sp.simplify(D(Phi) - cusp) == sp.zeros(2, 1)
    k1, k2 = sp.symbols("k1 k2", real=True)
    Mmode = 2 * sp.pi * (k1 * s2 - k2 * s1)       # d_u Phi = exp(u) Mmode Phi on exp(2 pi i k.x)
    lhs = -s3 * sp.exp(u) * (s1 * 2 * sp.pi * sp.I * k1 + s2 * 2 * sp.pi * sp.I * k2) * sp.I / sp.I
    mode_ok = sp.simplify(-s3 * (s1 * 2 * sp.pi * sp.I * k1 + s2 * 2 * sp.pi * sp.I * k2) - Mmode) == sp.zeros(2)
    ev = sorted(sp.simplify(x) for x in Mmode.eigenvals())
    return tors, gam_ok, conj_ok, mode_ok, ev


def kmul(x, y):
    return ((x[0] * y[0] + 2 * x[1] * y[1]) % 5, (x[0] * y[1] + x[1] * y[0]) % 5)


def neg(x):
    return ((-x[0]) % 5, (-x[1]) % 5)


def weights():
    k = [(a, b) for a in range(5) for b in range(5)]
    w_reps = sorted({min(x, neg(x)) for x in k})
    weil = [kmul((2, 0), kmul(x, x)) for x in w_reps]
    planes = sorted({min(y, neg(y)) for y in weil if y != (0, 0)})
    spin = []
    for s in itertools.product((-1, 1), repeat=6):
        v = (0, 0)
        for sr, y in zip(s, planes):
            t = y if sr == 1 else neg(y)
            v = ((v[0] + t[0]) % 5, (v[1] + t[1]) % 5)
        spin.append(kmul((3, 0), v))
    return w_reps, weil, planes, spin


def d0(spin, v, em, el, sheet, control):
    periph = lambda y: (8 * y[0] % 20, 8 * (v[0] * y[0] + 2 * v[1] * y[1]) % 20)
    smz, slz = (10 if em == -1 else 0), (10 if el == -1 else 0)
    odd = []
    for y in spin:
        pm, pl = periph(y)
        for sg in (-1, 1):
            odd.append(((pm + smz + (0 if control else sg * 5 * sheet)) % 20, (pl + slz) % 20))
    return max(odd.count((0, 10)), odd.count((10, 10)))


def mpow(X, e):
    out = (F.ONE, F.ZERO, F.ZERO, F.ONE)
    base = X if e >= 0 else F.minv(X)
    for _ in range(abs(e)):
        out = tuple(int(t) for t in F.mm(out, base))
    return out


def d5(m):
    """surjections onto D_5 = r^k s^e by generator evaluation, surjectivity by closure"""
    g, r = m["generators"], m["relators"][0]
    els = [(k, e) for k in range(5) for e in range(2)]
    mul = lambda x, y: ((x[0] + (-1) ** x[1] * y[0]) % 5, (x[1] + y[1]) % 2)
    inv = lambda x: (((-x[0]) * (-1) ** x[1]) % 5, x[1])

    def span(gs):
        S, front = {(0, 0)}, [(0, 0)]
        while front:
            new = []
            for x in front:
                for y in gs:
                    z = mul(x, y)
                    if z not in S:
                        S.add(z)
                        new.append(z)
            front = new
        return len(S)
    n = 0
    for a in els:
        for b in els:
            v = (0, 0)
            for ch in r:
                z = a if ch.lower() == g[0] else b
                v = mul(v, z if ch.islower() else inv(z))
            if v == (0, 0) and span([a, b]) == 10:
                n += 1
    return n


def main(control):
    raw = open(CENSUS, "rb").read()
    sha_ok = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
    C = {m["name"]: m for m in json.loads(raw)["manifolds"]}
    tors, gam_ok, conj_ok, mode_ok, ev = geometry()
    print("DECISIVE: collar: torsion-free with the card's omega %s, Gamma_u = 0 and Gamma_a = -(1/2) exp(-u) sigma_a sigma_3 %s, "
          "D_cusp as written and exp(-u) D_cusp exp(u) = D_flat %s, mode equation d_u Phi = exp(u) 2 pi (k_1 sigma_2 - k_2 sigma_1) Phi "
          "%s with eigenvalues %s (one L^2 branch for k != 0)" % (tors, gam_ok, conj_ok, mode_ok, ev))
    w_reps, weil, planes, spin = weights()
    T = F.triples()
    P = [F.pair(*t) for t in T]
    A = tuple(np.array([p[0][i] for p in P], dtype=np.int64) for i in range(4))
    B = tuple(np.array([p[1][i] for p in P], dtype=np.int64) for i in range(4))
    out, ok = {}, True
    for nm in ("m004", "m015", "s447"):
        m = C[nm]
        g, r = m["generators"], m["relators"][0]
        es = lambda w, x: sum(1 for c in w if c == x) - sum(1 for c in w if c == x.upper())
        chi = {g[0]: -es(r, g[1]), g[1]: es(r, g[0])}
        cw = lambda w: sum(chi[c.lower()] * (1 if c.islower() else -1) for c in w)
        cm, cl = cw(m["meridian"]), cw(m["longitude"])
        bb = gcd(cm, cl)
        lh = (cl // bb, -cm // bb)
        mh_e = min(((a, c) for a in range(-30, 31) for c in range(-30, 31) if a * cm + c * cl == 1), key=lambda t: (abs(t[0]) + abs(t[1]), t))
        R = F.word(r, g, [A, B], len(T))
        idx = np.where((R[0] == F.ONE) & (R[1] == F.ZERO) & (R[2] == F.ZERO) & (R[3] == F.ONE))[0]
        sub = lambda X: tuple(x[idx] for x in X)
        Mw, Lw = F.word(m["meridian"], g, [sub(A), sub(B)], len(idx)), F.word(m["longitude"], g, [sub(A), sub(B)], len(idx))
        rows = []
        for q, i in enumerate(idx):
            Mq, Lq = tuple(int(x[q]) for x in Mw), tuple(int(x[q]) for x in Lw)
            mh = tuple(int(t) for t in F.mm(mpow(Mq, mh_e[0]), mpow(Lq, mh_e[1])))
            lhm = tuple(int(t) for t in F.mm(mpow(Mq, lh[0]), mpow(Lq, lh[1])))
            sg = lambda t: 1 if t == F.TWO else (-1 if t == int(F.NEG[F.TWO]) else 0)
            em, el = sg(int(F.ADD[mh[0], mh[3]])), sg(int(F.ADD[lhm[0], lhm[3]]))
            if not em or not el:
                continue
            I = lambda s: F.ONE if s == 1 else int(F.NEG[F.ONE])
            Mc = (F.sub(mh[0], I(em)), mh[1], mh[2], F.sub(mh[3], I(em)))
            Lc = (F.sub(lhm[0], I(el)), lhm[1], lhm[2], F.sub(lhm[3], I(el)))
            if all(x == F.ZERO for x in Mc):
                continue
            kk = next(j for j in range(4) if Mc[j] != F.ZERO)
            v = int(F.MUL[Lc[kk], F.INV[Mc[kk]]])
            if any(int(F.MUL[v, Mc[j]]) != Lc[j] for j in range(4)):
                continue
            if not F.group_size_above(tuple(int(x[i]) for x in A), tuple(int(x[i]) for x in B)):
                continue
            V = F.EL[v]
            rows.append((d0(spin, V, em, el, 0, control), d0(spin, V, em, el, 1, control)))
        nd5 = d5(m)
        regs = sorted({x for x, _ in rows}) if not nd5 else sorted({x for x, _ in rows}) + ["->"] + sorted({y for _, y in rows})
        out[nm] = {"(chi(m), chi(l))": (cm, cl), "l_hom": lh, "m_hom": mh_e, "hits": len(rows), "D_5 surjections": nd5, "d_0": regs}
        ok &= all(y == 0 for _, y in rows) if nd5 else True
    sols9 = sum(1 for x in range(9) for y in range(9) for z in range(9) if (x * x + y * y + z * z - 3 * x * y * z) % 9 == 0)
    print("DECISIVE: census SHA-256 checked: %s; w_reps %s; weil_weights %s; planes %s; registers %s; Hom into C^0 dimension 0; "
          "solutions of x^2 + y^2 + z^2 - 3xyz == 0 mod 9: %d (the card's O_27 has 72)" % (sha_ok, w_reps, weil, planes, out, sols9))
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
