"""sm3 (fam1-v1-unset-06): banking recomputation for Q0035 (exact; standard library only), from the card's definitions.

Monomial matrices over the 24th roots of unity: a matrix is a tuple of (column, exponent mod 24) per row.
Plain run: DECISIVE lines, exit 0. --control plants chi_eta^20 for chi_eta^21, which puts scalars outside mu_4
into the image; the check registers it and exits 1.
"""
import sys
from fractions import Fraction as F
from itertools import product

N24 = 24


def mul(A, B):
    return tuple((B[c][0], (e + B[c][1]) % N24) for c, e in A)


def scal(A, k):
    return tuple((c, (e + k) % N24) for c, e in A)


FIELDS = ("Q", "u", "d", "L", "e", "nu")
W = {"SU3": (2, 1, 1, 0, 0, 0), "SU2": (3, 0, 0, 1, 0, 0), "grav": (6, 3, 3, 2, 1, 1)}
DIM = (6, 3, 3, 2, 1, 1)
SIXY = (1, -4, 2, -3, 6, 0)
TRI = (1, -1, -1, 0, 0, 0)          # 3 -> omega, 3bar -> omega^-1
DBL = (1, 0, 0, 1, 0, 0)


def group(control):
    rho_u_t = ((0, 6), (2, 0), (1, 0))             # [[i,0,0],[0,0,1],[0,1,0]], i = z^6
    rho_u_s = ((2, 18), (1, 18), (0, 18))          # [[0,0,-i],[0,-i,0],[-i,0,0]]
    chi_t = 1                                      # e^(2 pi i/24)
    chi_s = -3                                     # e^(-i pi/4) = z^-3
    power = 20 if control else 21
    gt = scal(rho_u_t, power * chi_t)
    gs = scal(rho_u_s, power * chi_s)
    ident = ((0, 0), (1, 0), (2, 0))
    seen, todo = {ident}, [ident]
    while todo:
        g = todo.pop()
        for h in (gt, gs):
            n = mul(g, h)
            if n not in seen:
                seen.add(n)
                todo.append(n)
    scalars = sorted({g[0][1] for g in seen if all(g[r][0] == r for r in range(3)) and len({e for _, e in g}) == 1})
    return len(seen), scalars


def sm_uniform_scalars(s, with_nu):
    """the zeta = z^k (k mod 24) realised as zeta^(s_f) on every field by (omega^a, (-1)^b, e^(2 pi i x 6Y))"""
    found = set()
    fields = range(6) if with_nu else range(5)
    Nx = 1440
    for a in range(3):
        for b in range(2):
            for kx in range(Nx):
                x = F(kx, Nx)
                ph = [(F(a * TRI[f], 3) + F(b * DBL[f], 2) + x * SIXY[f]) % 1 for f in fields]
                # need ph[f] = s_f * k/24 mod 1 for one k
                for k in range(24):
                    if all(ph[i] == (F(s[f] * k, 24) % 1) for i, f in enumerate(fields)):
                        found.add(k)
    return sorted(found)


def main(control):
    order, scalars = group(control)
    mu4 = [0, 6, 12, 18]
    in_mu4 = all(k in mu4 for k in scalars)
    rows = []
    for s in product((1, -1), repeat=6):
        n = {G: (9 * sum(w * x for w, x in zip(W[G], s))) % 24 for G in W}
        m = (-9 * (2 * s[0] + s[1] + s[2])) % 24
        Ks = [K for K in range(4) if (6 * K - m) % 24 == 0]
        phase = {G: [(3 * sum(w * x for w, x in zip(W[G], s)) * k) % 24 == 0 for k in scalars] for G in W}
        A = sum(x * d for x, d in zip(s, DIM))
        rows.append((s, n, Ks, phase, A))
    su3free = sum(1 for r in rows if r[1]["SU3"] == 0)
    su2vals = sorted({r[1]["SU2"] for r in rows})
    grav_given = sum(1 for r in rows if r[1]["SU3"] == 0 and r[1]["grav"] == 0)
    zfree = sum(1 for r in rows if all(all(v) for v in r[3].values()))
    cubicfree = sum(1 for r in rows if r[4] == 0)
    i31 = [r for r in rows if r[0] == (1, 1, 1, 1, 1, 1)][0]
    sm_nu = sm_uniform_scalars((1,) * 6, True)
    sm_nonu = sm_uniform_scalars((1,) * 6, False)
    any_nontrivial_nu = [r[0] for r in rows if sm_uniform_scalars(r[0], True) != [0]]
    print("DECISIVE: |G_T| = %d; its scalars are z24^%s; inside mu_4: %s" % (order, scalars, in_mu4))
    print("DECISIVE: over 64 dictionaries: SU(3)^2-free %d, SU(2)^2 exponents %s, gravity-free given SU(3)-free %d, "
          "free on Z in all three %d, F_S cubic-free %d" % (su3free, su2vals, grav_given, zfree, cubicfree))
    print("DECISIVE: I-31: n = %s, m = %d, K_W mod 4 in %s, phase on Z trivial %s, F_S cubic A = %d"
          % (i31[1], (-9 * 4) % 24, i31[2], {G: all(v) for G, v in i31[3].items()}, i31[4]))
    print("DECISIVE: uniform scalars the SM realises for I-31: with nu^c z24^%s, without nu^c z24^%s" % (sm_nu, sm_nonu))
    print("DECISIVE: dictionaries with a nontrivial SM-realised uniform scalar, nu^c present: %d" % len(any_nontrivial_nu))
    holds = (in_mu4 and set(scalars) == set(mu4) and i31[1]["SU3"] == 12 and i31[2] == [2]
             and all(all(v) for v in i31[3].values()) and i31[4] == 16 and sm_nu == [0] and not any_nontrivial_nu)
    print("DECISIVE: the card's claim holds on this recomputation: %s" % holds)
    return holds


if __name__ == "__main__":
    control = "--control" in sys.argv
    holds = main(control)
    sys.exit((0 if holds else 1) if control else 0)
