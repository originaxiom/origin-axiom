"""sm3 (fam1-v1-unset-06): banking recomputation for Q0157 (m004, 5_2 = m015 and s447 from the frozen census: Alexander
polynomials, covers, Mahler measures, fibredness, finite-group counts, Ad(2T), Fricke hits and the sign at lambda_0,
shape fields, volumes and chirality gaps).

alex.py: Fox calculus in Z[t] (sympy), resultants, Mahler measure; fib.py: a Nielsen rewrite to chi(x) = 0, chi(y) = 1
and Brown's endpoint test; bpg.py: finite groups and automorphisms; tri.py, field.py, adt.py, ftau.py, fricke.py: as in
my Q0140 bank.
Reading the card leaves unstated: tilde_G_3 and hat_G_3 (named by order only) are not computed; s(lambda_0) is the sign
of rho(lambda_0) = s_m^chi(l) s_l^(-chi(m)) times a unipotent.
Plain run: DECISIVE lines, exit 0. --control drops the shift t^(-chi) in the Fox derivative of an inverse letter; Delta then
differs from the monodromy's characteristic polynomial, exit 1.
"""
import sys, os, json, hashlib
from math import gcd
import numpy as np
import sympy as sp
import mpmath as mp
import alex, fib, bpg, tri, field, adt, ftau

CENSUS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "data", "census", "census_le6_one_cusped.json")
THREE = ["m004", "m015", "s447"]
t = alex.t


def dih(p, oj):
    els = [(k, e) for k in range(p) for e in range(oj)]
    ix = {x: i for i, x in enumerate(els)}
    mul = lambda x, y: ((x[0] + (-1) ** x[1] * y[0]) % p, (x[1] + y[1]) % oj)
    T = np.array([[ix[mul(x, y)] for y in els] for x in els], dtype=np.int64)
    e = ix[(0, 0)]
    inv = np.array([int(np.where(T[i] == e)[0][0]) for i in range(len(els))])
    return bpg.Group(T, inv, e)


def surj(G, m):
    g, rels = m["generators"], m["relators"]
    n = 0
    for x in range(G.n):
        for y in range(G.n):
            ok = True
            for rel in rels:
                v = G.e
                for ch in rel:
                    a = x if ch.lower() == g[0] else y
                    v = G.T[v, a if ch.islower() else G.inv[a]]
                ok &= v == G.e
            if ok and len(G.gen([x, y])) == G.n:
                n += 1
    return n


def monodromy_charpoly(w, lo, hi):
    """abelianised fibre H_1 = Z^(hi - lo) on x_lo .. x_(hi-1); x_k -> x_(k+1), x_hi solved from the relator"""
    c = {}
    h = 0
    for ch in w:
        if ch == "y":
            h += 1
        elif ch == "Y":
            h -= 1
        else:
            c[h] = c.get(h, 0) + (1 if ch == "x" else -1)
    n = hi - lo
    M = sp.zeros(n, n)
    for k in range(n - 1):
        M[k + 1, k] = 1
    for k in range(n):
        M[k, n - 1] = sp.Rational(-c.get(lo + k, 0), c[hi])
    return sp.Poly(sp.expand((t * sp.eye(n) - M).det() * c[hi] * (1 if c[hi] > 0 else -1)), t)


def main(control):
    raw = open(CENSUS, "rb").read()
    sha_ok = hashlib.sha256(raw).hexdigest() == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d"
    C = {m["name"]: m for m in json.loads(raw)["manifolds"]}
    top, agree = {}, True
    for nm in THREE:
        m = C[nm]
        g, r = m["generators"], m["relators"][0]
        Dl, chi = alex.alexander(g, r, control)
        cm = sum(chi[c.lower()] * (1 if c.islower() else -1) for c in m["meridian"])
        cl = sum(chi[c.lower()] * (1 if c.islower() else -1) for c in m["longitude"])
        w = fib.rewrite(r, chi[g[0]], chi[g[1]])
        o1, o2, lo, hi = fib.brown(w)
        fibred = o1 == 1 and o2 == 1
        cp = monodromy_charpoly(w, lo, hi) if fibred else None
        match = (cp == Dl) if fibred else None
        agree &= match is not False
        top[nm] = (str(sp.factor(Dl.as_expr())), [sp.degree(f, t) for f, _ in sp.factor_list(Dl.as_expr())[1]], abs(Dl.LC()),
                   str(alex.mahler(Dl)), alex.covers(Dl, range(2, 8)), gcd(cm, cl), (cm, cl), (o1, o2), fibred,
                   (hi - lo + 1 - gcd(cm, cl)) // 2, match, abs(Dl.as_expr().subs(t, -1)))
    print("DECISIVE: census SHA-256 checked: %s; per manifold (Delta, factor degrees, |LC|, Mahler, |H_1(Sigma_2..7)|, b, "
          "(chi(m), chi(l)), endpoint occurrences, fibred, genus, monodromy charpoly = Delta, |Delta(-1)|): %s" % (sha_ok, top))

    G = {}
    for p in (3, 5, 7):
        G["D%d" % p], G["BD%d" % p] = dih(p, 2), dih(p, 4)
    G["2T"], G["2O"], G["2I"] = bpg.Group(*bpg.sl2(3)), bpg.Group(*bpg.two_O()), bpg.Group(*bpg.sl2(5))
    naut = {k: len(G[k].automorphisms()) for k in ("2T", "2O", "2I")}
    cnt = {nm: {k: surj(Gk, C[nm]) for k, Gk in G.items()} for nm in THREE}
    dbd = {nm: ["%d/%d" % (cnt[nm]["D%d" % p], cnt[nm]["BD%d" % p]) for p in (3, 5, 7)] for nm in THREE}
    cls = {k: tuple(cnt[nm][k] // naut[k] for nm in THREE) for k in ("2T", "2O", "2I")}
    ad = {}
    for nm in ("m004", "s447"):
        m = C[nm]
        res = []
        for s in adt.orbits(adt.surjections(m)):
            hc = adt.cohomology(m, [adt.ad(q) for q in s])
            res.append(hc + (len(adt.generated([adt.evalw(m["meridian"], m["generators"], s),
                                                 adt.evalw(m["longitude"], m["generators"], s)])),))
        ad[nm] = sorted(res, key=lambda x: -x[3])
    print("DECISIVE: |Aut| %s; D_p/BD_p (p = 3, 5, 7) %s; classes 2T %s, 2O %s, 2I %s; Ad(2T) (h^0, h^1, h^1_par, J2*) %s"
          % (naut, dbd, cls["2T"], cls["2O"], cls["2I"], ad))

    Tf, A, B = ftau.table()
    geo = {}
    for nm in THREE:
        m = C[nm]
        h = ftau.taus(m, Tf, A, B)
        cm, cl = top[nm][6]
        sl0 = sorted({(sm ** (cl % 2)) * (sl ** (cm % 2)) for sm, sl, _ in h})
        T = tri.parse(m["triangulation"])
        z, E, Mr, Lr, res, full = tri.solve(T, 2000)
        mp.mp.dps = 1900
        P = field.minpoly(z[0], 30, 1200, 1700)
        polys = [field.express(z[0], P.degree(), x, 1200, 1700) for x in z]
        cert = all(p is not None for p in polys) and field.certify(polys, E + [Mr, Lr], P)
        r1 = sp.Poly([int(c) for c in P.coeffs()][::-1], sp.Symbol("X")).count_roots()
        mp.mp.dps = 40
        f = tri.fd(tri.cusp_shape(z, E, Mr, Lr))
        gap = min(mp.re(f), mp.mpf(1) / 2 - mp.re(f), abs(f) - 1)
        geo[nm] = (len(h), sl0, cert, P.degree(), r1, mp.nstr(tri.volume(z), 12),
                   "< 1e-30" if gap < mp.mpf(10) ** -30 else "%.4f" % float(gap))
    print("DECISIVE: per manifold (Fricke hits, s(lambda_0) over the hits, certified, shape-field degree, r_1, volume, chirality "
          "gap): %s" % geo)
    return agree


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
