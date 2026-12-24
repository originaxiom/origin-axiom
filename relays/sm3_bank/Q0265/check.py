"""sm3 (fam1-v1-unset-06): banking recomputation for Q0265, on my code for Q0256 (standard library, numpy, python-flint; nothing of the
producer's). A: the principal series, parta.py. B: the orbit census, partb.py. C: the mod-243 fibre, partc.py.

A zero kernel mod a prime is a zero kernel in characteristic 0; the survivors are counted over Q on the rays. An orbit is
refused by a trace or a characteristic polynomial mod one prime, and accepted only on exact polynomials over Z. The roots
are counted by Sturm chains over Z. Plain run: exit 0. --control plants L = (x, z, xz + y) and C = LR: the run exits 1.
"""
import sys
import parta
import partb
import partc

LEVELS = (5, 7, 9, 11, 13, 25, 27, 49, 81)


def direct(N):
    """the odd half from the congruence x^2 + y^2 + z^2 = xyz mod 3N on the triples 3 (a, b, c), abc = 2 mod 3; no walk"""
    r = [t for t in range(3, N, 3) if t % 9]
    pts = {(x, y, z) for x in r for y in r for z in r
           if (x * x + y * y + z * z - x * y * z) % (3 * N) == 0 and x // 3 * (y // 3) * (z // 3) % 3 == 2}
    rep = lambda t: min(t, (t[1], t[2], t[0]), (t[2], t[0], t[1]))
    orb = {rep(t) for t in pts}
    fix = [t for t in orb if rep((t[1], t[0], t[2])) == t]
    odd = sum(rep(t) in set(fix) for t in pts)
    return len(pts), len(orb), len(fix), odd, (len(orb) - len(fix)) // 2


def main(planted):
    if planted:
        els = parta.six(True)
        null = [parta.q_nullity(p, els, "rays") - parta.q_nullity(p, els, "lines") for p in (5, 7, 23, 31)]
        print("DECISIVE: A: nullities on the rays beyond the lines at p = 5, 7, 23, 31: %s" % null)
        h = partc.orbit(81, True)
        print("DECISIVE: C: the planted moves keep a 2-colouring of the orbit mod 81: %s" % h[3])
        return null == [4, 0, 0, 8] and h[3]
    np_, nsec, hits, null = parta.run()
    quad = [h[0] for h in hits if h[1] == 2]
    pure = sorted({h[0] for h in hits if h[1] > 1 and ((h[0] - 1) // h[1]) % 2 == 0})
    a = np_ == 53 and quad == [5] and pure == [5, 31] and null == [4, 0, 0, 8] and [h[1] for h in hits if h[0] == 31] == [5]
    print("DECISIVE: A: %d primes, %d sectors; the sectors with a kernel (p, d, sum of the two dimensions, phi(d)): %s"
          % (np_, nsec, [(h[0], h[1], h[2] + h[3], h[4]) for h in hits]))
    print("DECISIVE: A: d = 2 only at p = %s; pure ray covers at p = %s; nullities over Q at p = 5, 7, 23, 31: %s; as filed %s"
          % (quad, pure, null, a))
    res = {}
    for N in LEVELS:
        cnt, leaves, sizes = partb.run(N)
        res[N] = cnt
        print("DECISIVE: B: N = %d: %d orbits, [a, a', b, c] = %s, leaves of a %s, of a' %s"
              % (N, len(sizes), cnt, sorted(leaves["a"]), sorted(leaves["a'"])))
    b = res[49] == [0, 0, 0, 149] and res[81] == [6, 12, 0, 471] and sorted(leaves["a"]) == [0, 54] \
        and sorted(leaves["a'"]) == [9, 27, 36, 63]
    b = b and all(res[N][:3] == [0, 0, 0] for N in (5, 7, 9, 11, 13, 25)) and res[27] == [2, 1, 0, 115]
    print("DECISIVE: B: as filed at all nine levels: %s" % b)
    h81, h243 = partc.halves(81), partc.halves(243)
    P81, P243 = partc.poly(h81), partc.poly(h243)
    new, rem = divmod(P243, P81)
    c, fac = new.factor()
    fs = [(f, e, partc.sturm(f)) for f, e in fac]
    lo, hi, den = 321725642458145, 321725642458146, 10 ** 13
    n = [partc.count_from(fs, lo, den), partc.count_from(fs, hi, den), partc.count_from(fs, 0, 1)]
    good = rem == 0 and c == 1 and new.degree() == 864 and len(fac) == 12 and n == [2, 0, 864] and P81.degree() == 108 \
        and all(h["two"] and h["free"] for h in (h81, h243)) and (h81["half"], h243["half"]) == (324, 2916)
    print("DECISIVE: C: P_81 (degree %d) divides P_243 (degree %d) %s; the quotient has degree %d and %d irreducible factors "
          "(degree, exponent) %s" % (P81.degree(), P243.degree(), rem == 0, new.degree(), len(fac),
                                     sorted((f.degree(), e) for f, e in fac)))
    mult = sum(e for _, e in fac)
    good &= mult == 52
    print("DECISIVE: C: the irreducible factors number %d, and %d with multiplicity" % (len(fac), mult))
    print("DECISIVE: C: its roots in [lo, 36], [hi, 36], [0, 36] with multiplicity: %s; as filed %s" % (n, good))
    for N, h in ((81, h81), (243, h243)):
        print("DECISIVE: C: at N = %d the mirror fixes %d C-orbits of the odd half and swaps %d pairs: M_+ is %d x %d, "
              "M_- %d x %d" % (N, h["fixed"], h["pairs"], *h["even"].shape, *h["odd"].shape))
    sizes = [(h["fixed"], 3 * h["fixed"], h["pairs"], h["even"].shape, h["odd"].shape) for h in (h81, h243)]
    w = sizes == [(18, 54, 45, (63, 63), (45, 45)), (54, 162, 459, (513, 513), (459, 459))]
    count = direct(81)
    print("DECISIVE: C: counted again with no walk, from the congruence mod 243: %s (points, C-orbits, fixed, odd points on "
          "them, pairs)" % (count,))
    w = w and count == (324, 108, 18, 54, 45)
    print("DECISIVE: C: the sizes as filed, 18 [54 points] + 45, 63 and 45; 54 + 459, 513 and 459: %s" % w)
    print("DECISIVE: every result of the card agrees with mine: %s" % (a and b and good and w))
    return a and b and good and w


if __name__ == "__main__":
    sys.exit(0 if main("--control" in sys.argv) else 1)
