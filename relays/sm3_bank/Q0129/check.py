"""sm3 (fam1-v1-unset-06): banking recomputation for Q0129 (Fox determinants, Alexander polynomials, 2T counts,
PSL_2(F_p) chirality obstructions and m004's parabolic cusp, on the six presentations and the control m003).

fox.py: the presentations as the card writes them; Fox calculus under the primitive abelianisation (sympy); the
2T counts; the canonical Bezout peripheral words; for p = 5, 7, 11, 13, 17 the pairs with rel = +-I (a_m over
GL_2(F_p)-conjugacy representatives, b_m over SL_2(F_p): the keys are traces), K_p and the slope scan; m004's lex
Groebner basis and its longitude on the non-abelian branch.
Plain run: DECISIVE lines, exit 0. --control skips the division by (t^n - 1)/(t - 1); then Delta(1) is not +-1, exit 1.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
import fox


def main(control):
    polys = {n: fox.alexander(fox.PRES[n][0], divide=not control) for n in fox.SIX}
    P = {n: sp.Poly(c[::-1], fox.t) for n, c in polys.items()}
    one = all(abs(P[n].eval(1)) == 1 for n in fox.SIX)
    deg = [len(polys[n]) - 1 for n in fox.SIX]
    monic = all(polys[n][0] == 1 and polys[n][-1] == 1 for n in fox.SIX)
    palin = all(polys[n] == polys[n][::-1] for n in fox.SIX)
    dets = [abs(P[n].eval(-1)) for n in fox.SIX]
    gold = fox.t ** 2 - 3 * fox.t + 1
    f2 = [n for n, d in zip(fox.SIX, deg) if d == 2 and polys[n][0] == polys[n][-1] == 1]
    gs = [n for n in fox.SIX if sp.degree(sp.gcd(P[n].as_expr(), gold), fox.t) > 0]
    print("DECISIVE: Alexander degrees %s, monic %s, palindromic %s, |Delta(1)| = 1 on all %s; |Delta(-1)| = %s, all divisible "
          "by 5 %s; degree-2 monic %s; sharing a factor with t^2 - 3t + 1 %s; m004's Delta %s"
          % (deg, monic, palin, one, dets, all(d % 5 == 0 for d in dets), f2, gs, polys["m004"]))
    if control:
        return one
    tt = [fox.two_t(fox.PRES[n][0]) for n in fox.SIX]
    r3 = fox.PRES["m003"][0]
    print("DECISIVE: 2T counts (surjections / 24, remainder) %s; m003 torsion %d, 2T count %s"
          % (tt, sp.gcd(fox.ex(r3, "a"), fox.ex(r3, "b")), fox.two_t(r3)))
    obs = []
    for n in fox.SIX:
        hit = None
        for p in (5, 7, 11, 13, 17):
            if fox.chiral_at(n, p)[0]:
                hit = p
                break
        obs.append(hit)
    print("DECISIVE: PSL_2(F_p) chirality obstruction primes %s; amphicheiral survivors %s"
          % (obs, [n for n, o in zip(fox.SIX, obs) if o is None]))
    GB, out, mer = fox.m004_parabolic()
    x3 = sp.Symbol("x3")
    nonab = [(s, L) for s, L in out if s[sp.Symbol("x1")] != 0 or s[sp.Symbol("x2")] != 0]
    ok = all(sp.simplify(s[sp.Symbol("x1")] + 1) == 0 and sp.simplify(s[sp.Symbol("x2")] - 1 + s[x3]) == 0
             and sp.simplify(s[x3] ** 2 - s[x3] + 1) == 0 for s, _ in nonab)
    eps = sorted({int(L[0, 0]) for _, L in nonab})
    unip = all(L[1, 0] == 0 and L[0, 0] == L[1, 1] for _, L in nonab)
    tau2 = sorted({sp.simplify(sp.expand((L[0, 1] / L[0, 0]) ** 2)) for _, L in nonab})
    print("DECISIVE: m004: lex Groebner basis %s; non-abelian branch x1 = -1, x2 = 1 - x3, x3^2 - x3 + 1 = 0 on its %d "
          "points %s; longitude eps [[1, tau], [0, 1]] %s with eps %s and tau^2 %s"
          % ([str(g) for g in GB.exprs], len(nonab), ok, unip, eps, tau2))
    return one


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
