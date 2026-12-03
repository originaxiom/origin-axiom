"""card Q0140: shape fields by integer relations (python-flint LLL) and exact certification in Q[X]/(P) (sm3)"""
import mpmath as mp
import flint


def relation(vals, digits):
    """a short integer vector c with sum c_k vals_k = 0 (vals complex), by LLL at scale 10^digits"""
    K = flint.fmpz(10) ** digits
    n = len(vals)
    rows = []
    for k, v in enumerate(vals):
        r = [0] * n
        r[k] = 1
        rows.append(r + [int(mp.nint(mp.re(v) * mp.mpf(10) ** digits)), int(mp.nint(mp.im(v) * mp.mpf(10) ** digits))])
    B = flint.fmpz_mat(rows).lll()
    best = [int(B[0, j]) for j in range(n)]
    return best


def minpoly(x, maxdeg, digits, check):
    pw = [mp.mpf(1)]
    for _ in range(maxdeg):
        pw.append(pw[-1] * x)
    for d in range(1, maxdeg + 1):
        c = relation(pw[:d + 1], digits)
        if c[d] == 0:
            continue
        res = abs(mp.fsum(c[k] * pw[k] for k in range(d + 1)))
        if res < mp.mpf(10) ** (-check):
            P = flint.fmpz_poly(c)
            fac = P.factor()[1]
            for f, _ in fac:
                cf = [int(t) for t in f.coeffs()]
                if abs(mp.polyval(cf[::-1], x)) < mp.mpf(10) ** (-(mp.mp.dps // 2)):
                    return f
    return None


def express(theta, D, y, digits, check):
    """y = sum q_k theta^k (k < D) with rational q_k, as an fmpq_poly, or None"""
    pw = [mp.mpf(1)]
    for _ in range(D - 1):
        pw.append(pw[-1] * theta)
    c = relation(pw + [y], digits)
    if c[-1] == 0:
        return None
    p = flint.fmpq_poly([flint.fmpq(-c[k], c[-1]) for k in range(D)])
    val = mp.fsum(mp.mpf(int(p[k].p)) / int(p[k].q) * pw[k] for k in range(D))
    if abs(val - y) > mp.mpf(10) ** (-check):
        return None
    return p


def powmod(p, e, P):
    out = flint.fmpq_poly([1])
    base = p % P
    while e:
        if e & 1:
            out = (out * base) % P
        base = (base * base) % P
        e >>= 1
    return out


def inv_mod(p, P):
    """p^-1 mod P via the extended Euclidean algorithm over Q"""
    r0, r1 = flint.fmpq_poly(P), p % P
    s0, s1 = flint.fmpq_poly([0]), flint.fmpq_poly([1])
    while r1.degree() > 0:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    if r1.degree() < 0:
        raise ZeroDivisionError
    return s1 * flint.fmpq_poly([1 / r1[0]])


def certify(polys, rows, P):
    """each row (a, b, sign): prod z^a (1 - z)^b == sign exactly in Q[X]/(P)"""
    Pq = flint.fmpq_poly([flint.fmpq(int(c)) for c in P.coeffs()])
    one = flint.fmpq_poly([1])
    ok = True
    for a, b, s in rows:
        num, den = one, one
        for j, z in enumerate(polys):
            for base, e in ((z, a[j]), (one - z, b[j])):
                if e > 0:
                    num = (num * powmod(base, e, Pq)) % Pq
                elif e < 0:
                    den = (den * powmod(base, -e, Pq)) % Pq
        ok &= ((num - den * flint.fmpq_poly([s])) % Pq).degree() < 0
    return ok
