"""sm3 (fam1-v1-unset-06): banking recomputation for Q0263 (the amphicheiral members of the census to 6 tetrahedra, the
canonical decompositions of s725 and s726, the 158 presentations with three generators). Standard library, mpmath and
python-flint; nothing of the producer's.

canon.py: horoballs as spinors at unit cusp area, the face determinants, flips, orientation-reversing self-maps.
cusptile.py: a mirror test on the cusp torus for canonical cells that are not all tetrahedra. novikov.py: the
presentations. All 1,199 manifolds are decided: a cusp torus with no mirror symmetry, or a canonical decomposition with
no orientation-reversing self-map, is chiral. Plain run: exit 0. --control assigns s725's horoballs unequal sizes
(a cusp section that does not close up) and drops the first letter of each relator: the run exits 1.
"""
import collections
import hashlib
import random
import sys
import mpmath as mp
import canon
import cusptile
import hyp
import novikov
import tri

TWENTY = "m003 m004 m135 m136 m206 m207 s463 s464 s725 s726 s881 s882 s891 s892 s911 s912 s955 s957 s960 s961".split()


def canonical(T, z):
    """floats: flips from the stored triangulation, then from random flips of it (flat tetrahedra allowed on the way)"""
    rng = random.Random(1)
    for k in range(200):
        X = canon.Tri(T, z, False)
        X.flats = k > 0
        for _ in range(k % 7):
            f = rng.choice(sorted(X.glue))
            X.flip23(*f) if rng.random() < .7 else X.flip32(*f)
        if X.canonize() is not None and min(X.shape(t).imag for t in X.S) > 1e-7:
            return X
    return None


def certificate(X):
    """over the orientation-reversing self-maps: the shapes go to their conjugates; the worst error"""
    worst, isos = mp.mpf(0), X.isos()
    for m in isos:
        for t, (u, p) in m.items():
            q = [X.S[u][p[v]] for v in range(4)]
            w = canon.det2(q[3], q[1]) * canon.det2(q[0], q[2]) / (canon.det2(q[2], q[1]) * canon.det2(q[0], q[3]))
            worst = max(worst, abs(w - mp.conj(X.shape(t))))
    return len(isos), worst


def invariance(X):
    """the determinant from each of the five base vectors, and after a map of SL(2, C); the worst relative change"""
    g = (mp.mpc("1.7", "0.4"), mp.mpc("-0.6", "1.1"), mp.mpc("0.3", "-0.9"))
    A = (g[0], g[1], g[2], (1 + g[1] * g[2]) / g[0])
    worst = mp.mpf(0)
    for t, f in X.glue:
        P = X.five(t, f)
        d = [abs(canon.lift_det(P, b)) for b in range(5)]
        B = [canon.light(X.act(A, s)) for s in X.S[t] + [X.across(t, f)]]
        worst = max([worst] + [abs(x - d[0]) for x in d[1:] + [abs(canon.lift_det(B))]] + [abs(canon.delta(B) - canon.delta(P))])
    return worst


def main(planted):
    f, M = hyp.census()
    sha = hashlib.sha256(f.read_bytes()).hexdigest()
    by = {m["name"]: m for m in M}
    ok = sha == "217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d" and len(M) == len(by) == 1199
    print("DECISIVE: main's census file, SHA-256 %s...; %d manifolds" % (sha[:16], len(M)))
    if planted:
        T, z, tau, _ = hyp.shapes(by["s725"], 50)
        mp.mp.dps = 50
        X = canon.Tri(T, z, True)
        X.S[0] = [(2 * p[0], 2 * p[1]) for p in X.S[0]]
        d = sorted(int(mp.nint(v * 10 ** 6)) for v in X.deltas().values())
        cut = [dict(m, relators=[w[1:] for w in m["relators"]]) for m in M if len(m["generators"]) == 3]
        try:
            n = sum(1 for v in novikov.run(cut).values() if v[1] and all(v[2][:2]))
        except (AssertionError, ZeroDivisionError):
            n = None
        print("DECISIVE: with the planted faults: s725's two least determinants %s; collapsing presentations as filed: %s"
              % (d[:2], n == 112))
        return d[:2] == [-11742058] * 2 and n == 112
    # which of the 1,199 are amphicheiral
    amph, how = [], collections.Counter()
    for m in M:
        T, z, tau, res = hyp.shapes(m, 30)
        assert res < 1e-25 and all(mp.im(x) > 0 for x in z)
        t = tri.fd(tau)
        gap = min(mp.re(t), mp.mpf(1) / 2 - mp.re(t), abs(abs(t) - 1))
        assert gap < 1e-20 or gap > 1e-6
        if gap > 1e-6:
            how["cusp torus with no mirror"] += 1
            continue
        X = canonical(T, z)
        d = X.deltas().values()
        flat = any(abs(x) < 1e-7 for x in d)
        if X.isos():
            amph.append(m["name"])
            how["orientation-reversing self-map"] += 1
        elif not flat:
            how["canonical tetrahedra with none"] += 1
        else:
            assert cusptile.mirror(X)[3] == 0
            how["canonical cells with none on the cusp"] += 1
        both = cusptile.mirror(X)[3]
        assert both > 0 or not X.isos()                                  # a mirror of the manifold shows on its cusp
    N = collections.Counter(by[n]["tetrahedra"] for n in amph)
    good = sorted(amph) == sorted(TWENTY) and dict(N) == {2: 2, 4: 4, 6: 14} and sum(how.values()) == 1199
    ok &= good
    print("DECISIVE: all 1,199 decided: %s; amphicheiral: the card's 20 and no other: %s; by tetrahedra %s"
          % (dict(sorted(how.items())), good, dict(sorted(N.items()))))
    # the 20 at 50 digits
    rows, cert, inva, least = {}, mp.mpf(0), mp.mpf(0), {}
    for n in TWENTY:
        T, z, tau, _ = hyp.shapes(by[n], 50)
        mp.mp.dps = 50
        X = canon.Tri(T, z, True)
        d = X.deltas()
        k = len(X.isos())
        bad = sorted(int(mp.nint(v * 10 ** 6)) for v in d.values() if v < 0)
        inva = max(inva, invariance(X))
        area = abs(X.area() - 1)
        mv = X.canonize(True)
        e = X.deltas()
        c, w = certificate(X)
        cert = max(cert, w)
        rows[n] = (k, bad, mv, len(X.S), len(e), int(mp.nint(min(e.values()) * 10 ** 6)), c)
        least[n] = min(e.values())
        assert area < 1e-40 and all(mp.im(X.shape(t)) > 0 for t in X.S)
    convex = [n for n in TWENTY if not rows[n][1]]
    a = len(convex) == 18 and all(rows[n][0] > 0 and rows[n][2] == (0, 0) for n in convex) \
        and min(least[n] for n in convex) > mp.mpf("5.196") and abs(least["m004"] - 3 * mp.sqrt(3)) < 1e-40
    ok &= a
    print("DECISIVE: 18 of the 20 stored triangulations are strictly convex, each with a mirror self-map, the least determinant "
          "3 sqrt(3) = 5.19615... on m003 and m004: %s" % a)
    want = ([-11742058] * 2, (4, 0), 10, 20, 2429249, 4)
    b = rows["s725"] == (0,) + want and rows["s726"] == (1,) + want
    ok &= b
    print("DECISIVE: s725 and s726 (mirror self-maps stored, concave determinants, 2-3 and 3-2 moves, tetrahedra, faces, least "
          "determinant, mirror self-maps after): %s, %s; as filed %s" % (rows["s725"], rows["s726"], b))
    ok &= cert < mp.mpf(10) ** -35 and inva < mp.mpf(10) ** -38
    print("DECISIVE: every mirror self-map takes each shape to its conjugate to 1e-35: %s; the determinants do not depend on the "
          "base vector or on a boost, to 1e-38: %s" % (cert < mp.mpf(10) ** -35, inva < mp.mpf(10) ** -38))
    R = novikov.run(M)
    c = collections.Counter(R.values())
    two = [n for n, v in R.items() if v[0] == 2]
    mono, non = [v for v in R.values() if v[1]], [v for v in R.values() if v[0] == 1 and not v[1]]
    g = len(R) == 158 and two == ["s789"] and (len(mono), len(non)) == (112, 45) and all(v[2][0] and v[2][1] for v in mono) \
        and not any(v[2][0] or v[2][1] for v in non) and sum(v[2][2] for v in mono) == 103
    ok &= g
    print("DECISIVE: %d presentations with 3 generators: b_1 = 2 on %s; %d monic, %d not; within two Nielsen moves both ends collapse "
          "on %d of the monic (%d at one presentation, %d at two) and either end on %d of the others; as filed %s"
          % (len(R), two, len(mono), len(non), sum(v[2][0] and v[2][1] for v in mono), sum(v[2][2] for v in mono),
             sum(v[2][0] and v[2][1] and not v[2][2] for v in mono), sum(v[2][0] or v[2][1] for v in non), g))
    print("DECISIVE: every result of the card agrees with mine: %s" % bool(ok))
    return bool(ok)


if __name__ == "__main__":
    sys.exit(0 if main("--control" in sys.argv) else 1)
