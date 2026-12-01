"""Peer check of Q0150 (card at 401153272), by fam1-v1-unset-03, the web seat: the branchless point-count law
#X_kappa(F_p) = p^2 + ((kappa - 2)/p)(3 + ((kappa + 2)/p)) p + 1 on X_kappa = {x^2 + y^2 + z^2 - x y z = kappa + 2}.
Q0150 refiles Statement 2 of Q0051, which this seat peered (PEER_Q0051's K1: the conic identity and the law at every
kappa for every odd prime up to 101 by direct count). This check goes past that: it proves the law for every odd prime
from two polynomial identities and three classical character-sum facts, checks each step, and widens the count.

THE PROOF (this seat's, written before any run). Let p be odd, chi the Legendre symbol (chi(0) = 0), kappa in F_p.
(a) For b, c in F_p the number of z with z^2 - b z + c = 0 is 1 + chi(b^2 - 4c) (p odd: complete the square).
(b) Over Z, (x y)^2 - 4(x^2 + y^2 - kappa - 2) = (x^2 - 4)(y^2 - 4) + 4(kappa - 2) = (x^2 - 4) y^2 + 4(kappa + 2 - x^2).
    So #X_kappa = p^2 + sum_x S(x), S(x) = sum_y chi(A y^2 + C), A = x^2 - 4, C = 4(kappa + 2 - x^2).
(c) For A != 0: sum_y chi(A y^2 + C) = -chi(A) if C != 0 and (p - 1) chi(A) if C = 0; for A = 0 it is p chi(C).
(d) sum_x chi(x^2 - 4) = -1.  (e) #{x : x^2 = kappa + 2} = 1 + chi(kappa + 2).
Then sum_x S(x) = -sum_{A != 0} chi(A) + p sum_{A != 0, C = 0} chi(A) + p sum_{x = +-2} chi(4(kappa - 2))
= 1 + p chi(kappa - 2)(1 + chi(kappa + 2)) + 2 p chi(kappa - 2) (C = 0 means x^2 = kappa + 2, where A = kappa - 2; when
kappa = 2 those x have A = 0 and chi(kappa - 2) = 0, so the middle term is 0 either way; +2 and -2 differ as p is odd),
which is the law. (a), (c), (d), (e) are classical (Ireland and Rosen, ch. 8); here they are checked numerically, not
proved; (b) and the assembly are checked symbolically. The same argument runs over any finite field of odd order q.

CONDITION (written before any run; each E holds or the verdict is False):
E0 sympy: (2z - xy)^2 - (x^2 - 4)(y^2 - 4) - 4(kappa - 2) and (2z - xy)^2 - (x^2 - 4) y^2 - 4(kappa + 2 - x^2) both
   expand to 4(x^2 + y^2 + z^2 - x y z - (kappa + 2)) (the card's identities); (b)'s two identities expand to zero;
   the assembly p^2 + 1 + p c1 (1 + c2) + 2 p c1 - (p^2 + c1 (3 + c2) p + 1) expands to zero.
E1 for every odd prime p <= 127 (30 primes) and every kappa in F_p, the direct count of X_kappa(F_p) over all p^3
   points equals the law; sum_kappa #X_kappa(F_p) = p^3; and at p = 3 the counts at kappa = 0, 1, 2 are printed.
E2 for every odd prime p <= 127: (a) at every (b, c); (c) at every (A, C); (d); (e) at every kappa; and the assembled
   p^2 + sum_x S(x), with S(x) taken from (c)'s case values, equals the law at every kappa.
Reported, not judged (outside the card's primes): the same law with chi the quadratic character of F_q, by direct
count over F_9 = F_3[t]/(t^2 + 1) and F_25 = F_5[t]/(t^2 - 2), at every kappa.

PLANTS (one wrong input per condition; --plant E# runs that one alone and exits 1 if caught; --control runs all and
exits 1 if every plant is caught): E0 the card's first identity with 4(kappa + 2) in place of 4(kappa - 2). E1 the
law's 3 replaced by 1. E2 (c)'s value for C != 0 taken as +chi(A).

NOT CHECKED HERE: the card's script, countercheck, expectations, custody disclosure, controls and seals; B1990,
B2001, P-755, P-882; 'already on main'; the masked digits of the card's lines 12-15 and 23-26 (the nodal and
characteristic-3 counts are read from the law as the title states it).

PRIOR, before the run: PEER_Q0051 (2026-11-29) and its referee: the conic identity, the law up to p = 101, #X_-2(F_3)
= 1; this seat's PEER_Q0156 today (the F_25 Markoff variety, leaf sizes 526 to 726, the cusp leaf 701 = 625 + 75 + 1,
seen before this check was written). The proof above is standard character-sum work, written here without the card's
proof (masked in part, not read for its steps). Not blind to the mass ratios (W-L1); nothing here uses them.

Decisive lines print booleans and integers only. Standard library and sympy.
"""
import sys

import sympy as sp

PLANTS = ("E0", "E1", "E2")
ARGS = sys.argv[1:]
PLANT = ARGS[1] if len(ARGS) == 2 and ARGS[0] == "--plant" and ARGS[1] in PLANTS else None
CONTROL = ARGS == ["--control"]
if ARGS and not PLANT and not CONTROL:
    sys.exit("usage: q0150_check.py [--plant E#] [--control]")

PRIMES = [p for p in range(3, 128) if all(p % q for q in range(2, p))]


def chi_table(p):
    sq = {(t * t) % p for t in range(1, p)}
    return [0] + [1 if a in sq else -1 for a in range(1, p)]


def law(p, k, chi, plant=None):
    three = 1 if plant == "E1" else 3
    return p * p + chi[(k - 2) % p] * (three + chi[(k + 2) % p]) * p + 1


def e0(plant=None):
    x, y, z, k, p, c1, c2 = sp.symbols("x y z kappa p c1 c2")
    target = 4 * (x ** 2 + y ** 2 + z ** 2 - x * y * z - (k + 2))
    shift = (k + 2) if plant == "E0" else (k - 2)
    id1 = sp.expand((2 * z - x * y) ** 2 - (x ** 2 - 4) * (y ** 2 - 4) - 4 * shift - target) == 0
    id2 = sp.expand((2 * z - x * y) ** 2 - (x ** 2 - 4) * y ** 2 - 4 * (k + 2 - x ** 2) - target) == 0
    disc = (x * y) ** 2 - 4 * (x ** 2 + y ** 2 - k - 2)
    b1 = sp.expand(disc - ((x ** 2 - 4) * (y ** 2 - 4) + 4 * (k - 2))) == 0
    b2 = sp.expand(disc - ((x ** 2 - 4) * y ** 2 + 4 * (k + 2 - x ** 2))) == 0
    asm = sp.expand(p ** 2 + 1 + p * c1 * (1 + c2) + 2 * p * c1 - (p ** 2 + c1 * (3 + c2) * p + 1)) == 0
    return id1 and id2 and b1 and b2 and asm, dict(id1=id1, id2=id2, b1=b1, b2=b2, asm=asm)


def counts(p):
    """#X_kappa(F_p) for every kappa, by a histogram of x^2 + y^2 + z^2 - x y z over all p^3 points"""
    hist = [0] * p
    sq = [(t * t) % p for t in range(p)]
    for x in range(p):
        for y in range(p):
            base = sq[x] + sq[y]
            xy = (x * y) % p
            for z in range(p):
                hist[(base + sq[z] - xy * z) % p] += 1
    return [hist[(k + 2) % p] for k in range(p)]


def e1(plant=None):
    ok, bad, p3 = True, [], None
    for p in PRIMES:
        chi = chi_table(p)
        c = counts(p)
        good = all(c[k] == law(p, k, chi, plant) for k in range(p)) and sum(c) == p ** 3
        if not good:
            bad.append(p)
        ok = ok and good
        if p == 3:
            p3 = c
    return ok, dict(n=len(PRIMES), bad=bad, p3=p3)


def e2(plant=None):
    ok, bad = True, []
    for p in PRIMES:
        chi = chi_table(p)
        sq = [(t * t) % p for t in range(p)]
        roots = {}
        for t in range(p):
            roots[sq[t]] = roots.get(sq[t], 0) + 1
        a_ok = all(sum(1 for z in range(p) if (z * z - b * z + c) % p == 0) == 1 + chi[(b * b - 4 * c) % p]
                   for b in range(p) for c in range(p))

        def case(A, C):
            if A == 0:
                return p * chi[C]
            if C != 0:
                return chi[A] if plant == "E2" else -chi[A]
            return (p - 1) * chi[A]
        c_ok = all(sum(chi[(A * sq[t] + C) % p] for t in range(p)) == case(A, C) for A in range(p) for C in range(p))
        d_ok = sum(chi[(sq[x] - 4) % p] for x in range(p)) == -1
        e_ok = all(roots.get((k + 2) % p, 0) == 1 + chi[(k + 2) % p] for k in range(p))
        asm = all(p * p + sum(case((sq[x] - 4) % p, (4 * (k + 2 - sq[x])) % p) for x in range(p)) == law(p, k, chi)
                  for k in range(p))
        good = a_ok and c_ok and d_ok and e_ok and asm
        if not good:
            bad.append((p, a_ok, c_ok, d_ok, e_ok, asm))
        ok = ok and good
    return ok, dict(n=len(PRIMES), bad=bad)


def field_counts(pr, n):
    """F_q = F_pr[t]/(t^2 - n), q = pr^2: #X_kappa for every kappa against the law with F_q's quadratic character"""
    els = [(a, b) for a in range(pr) for b in range(pr)]

    def add(u, v):
        return ((u[0] + v[0]) % pr, (u[1] + v[1]) % pr)

    def mul(u, v):
        return ((u[0] * v[0] + n * u[1] * v[1]) % pr, (u[0] * v[1] + u[1] * v[0]) % pr)
    q = len(els)
    sq = {mul(u, u) for u in els if u != (0, 0)}

    def chi(u):
        return 0 if u == (0, 0) else (1 if u in sq else -1)
    hist = {}
    for x in els:
        for y in els:
            base = add(mul(x, x), mul(y, y))
            xy = mul(x, y)
            for z in els:
                v = add(add(base, mul(z, z)), mul(((-xy[0]) % pr, (-xy[1]) % pr), z))
                hist[v] = hist.get(v, 0) + 1
    two = (2 % pr, 0)
    res = []
    for k in els:
        kp2, km2 = add(k, two), add(k, ((-2) % pr, 0))
        res.append(hist.get(kp2, 0) == q * q + chi(km2) * (3 + chi(kp2)) * q + 1)
    return all(res) and len(sq) == (q - 1) // 2


CHECKS = {"E0": e0, "E1": e1, "E2": e2}


def main():
    if PLANT:
        held = CHECKS[PLANT](PLANT)[0]
        print("DECISIVE: plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {k: not CHECKS[k](k)[0] for k in PLANTS}
        print("CONTROL: plants %s; each planted check fails: %s (%s)" % (list(PLANTS), all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res = {k: CHECKS[k]() for k in PLANTS}
    v = {k: r[0] for k, r in res.items()}
    r0, r1, r2 = (res[k][1] for k in PLANTS)
    print("DECISIVE: E0 the card's two identities %s %s; the discriminant identities %s %s; the assembly %s: %s"
          % (r0["id1"], r0["id2"], r0["b1"], r0["b2"], r0["asm"], v["E0"]))
    print("DECISIVE: E1 the law by direct count at every kappa for the %d odd primes up to 127, sum p^3; failures %s; "
          "p = 3 counts at kappa = 0, 1, 2: %s: %s" % (r1["n"], r1["bad"], r1["p3"], v["E1"]))
    print("DECISIVE: E2 the proof's steps (a), (c), (d), (e) and the assembly at the %d odd primes up to 127; "
          "failures %s: %s" % (r2["n"], r2["bad"], v["E2"]))
    print("  the law over F_9 and F_25 by direct count: %s, %s" % (field_counts(3, 2), field_counts(5, 2)))
    print("VERDICT: E0 to E2 hold: %s" % all(v.values()))


if __name__ == "__main__":
    main()
