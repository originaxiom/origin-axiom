"""sm3 (fam1-v1-unset-06): banking recomputation for Q0211 (refiling Q0133, SM-R614: E_6's 27, psi, chi, Y, eta, discrete residuals,
matter parity, compact stabilisers, the E5 census).

e6.py: Bourbaki E_6, the roots and the 27, the Cartan vectors by the card's conditions, the multiplets, an integer
Smith form with transforms, the residuals and the matter-parity count (torus elements exp(2 pi i x), x modulo the
coroot lattice Z^6). The parity count is checked by brute force on (1/6)Z^6 modulo Z^6 (numpy).
Plain run: DECISIVE lines, exit 0. --control takes eta = (3 chi + 5 psi)/4; eta then differs on nu^c and N, exit 1.
"""
import sys
import itertools
from collections import Counter
import numpy as np
import sympy as sp
import e6


def main(control):
    W, psi, chi, Y, eta, nu, ec = e6.setup(control)
    R = e6.roots()
    F, q = e6.fields(W, psi, chi, Y, eta)
    N = [w for w in W if F[w] == "N"][0] if "N" in F.values() else None
    cnt = Counter(F.values())
    table = "?" not in cnt and all(cnt[k] == v[1] for k, v in e6.TABLE.items())
    en, eN = e6.pair(nu, eta), (e6.pair(N, eta) if N else None)
    print("DECISIVE: 27 weights %d, 72 roots %d; psi %s, chi %s, Y %s, eta %s; w_N %s, w_nu^c %s, w_e^c %s; the 11 multiplets "
          "by (6Y, psi, chi, eta) exactly as the card's table: %s; eta on nu^c %s, on N %s"
          % (len(W), len(R), [str(t) for t in psi], [str(t) for t in chi], [str(t) for t in Y], [str(t) for t in eta], N, nu,
             ec, table, en, eN))
    same = en == eN == -5
    if control:
        print("DECISIVE: every statement of the card agrees: %s" % same)
        return same
    I6 = [sp.Matrix([1 if k == j else 0 for k in range(6)]) for j in range(6)]
    VSM = [I6[2], I6[4], I6[5], Y]
    B5 = e6.saturated_basis(VSM + [eta])
    res, par = [], []
    for lab, v in (("nu^c", [nu]), ("N", [N]), ("nu^c and N", [nu, N])):
        res.append((lab, e6.residual(B5, v), e6.residual(I6, v)))
        par.append((lab, e6.parity_count(B5, F, W, v), e6.parity_count(I6, F, W, v)))
    d = eta / 5 - (sp.Rational(3, 5) * Y - sp.Rational(1, 2) * I6[2])
    Lc = sorted(tuple(e6.pair(w, v) for v in VSM + [eta]) for w in W if F[w] == "L")
    Hc = sorted(tuple(e6.pair(w, v) for v in VSM + [eta]) for w in W if F[w] == "H_d")
    print("DECISIVE: discrete residual order (V_5, R^6) for %s; eta/5 - ((3/5) Y - e_3/2) = %s, in Z^6 %s; L and H_d pair "
          "identically with V_5: %s; matter parities as torus elements (V_5, R^6) for %s"
          % (res, [str(t) for t in d], all(sp.Rational(t).q == 1 for t in d), Lc == Hc, par))
    A = np.array(e6.A.tolist(), dtype=np.int64)
    g = np.array(list(itertools.product(range(6), repeat=6)), dtype=np.int64)
    ok = np.ones(len(g), dtype=bool)
    for j in (2, 4, 5):
        ok &= (g @ A[j]) % 6 == 0
    for w in W:
        if F[w] in ("H_u", "H_d", "N"):
            ok &= (g @ np.array(w)) % 6 == 0
        elif F[w] in ("Q", "u^c", "d^c", "L", "e^c"):
            ok &= (g @ np.array(w)) % 6 == 3
    sol = [[str(sp.Rational(int(t), 6)) for t in r] for r in g[ok]]
    st = []
    for lab, v in (("N", [N]), ("nu^c", [nu]), ("nu^c and N", [nu, N])):
        r = sp.Matrix([list(w) for w in v]).rank()
        orth = [c for c in R if all(sum(w[i] * c[i] for i in range(6)) == 0 for w in v)]
        st.append((lab, 6 - r + len(orth), 6 - r, len(orth)))
    Rd = {tuple(int(sum(c[j] * e6.A[j, i] for j in range(6))) for i in range(6)) for c in R}
    diff = tuple(N[k] - nu[k] for k in range(6))
    e5 = [h for h in itertools.product((0, 1), repeat=6)
          if sum(nu[k] * h[k] for k in range(6)) % 2 == 0 and sum(N[k] * h[k] for k in range(6)) % 2 == 0]
    cm = [h for h in e5 if all(sum(e6.A[j - 1, k] * h[k] for k in range(6)) % 2 == 0 for j in (3, 5, 6))]
    odd = {"Q", "u^c", "d^c", "L", "e^c"}
    mp_ = [h for h in cm if all((sum(w[k] * h[k] for k in range(6)) % 2 == 1) == (F[w] in odd)
                                for w in W if F[w] in odd | {"H_u", "H_d"})]
    r6 = {lab: c for lab, _, c in par}
    print("DECISIVE: R^6 / Z^6 matter parities for ({N}, {nu^c}, {nu^c, N}): (%d, %d, %d); vev N by brute force on "
          "(1/6)Z^6 mod Z^6: %d, %s" % (r6["N"], r6["nu^c"], r6["nu^c and N"], len(sol), sol))
    print("DECISIVE: compact stabilisers (dim, rank, roots) %s; w_N - w_nu^c = %s a root: %s; E5 census (%d, %d, %d)"
          % (st, diff, diff in Rd, len(e5), len(cm), len(mp_)))
    ok = (same and table and len(W) == 27 and len(R) == 72
          and [str(t) for t in psi] == ["4", "3", "5", "6", "4", "2"] and [str(t) for t in chi] == ["0", "5", "3", "6", "4", "2"]
          and [str(t) for t in Y] == ["0", "0", "-1/2", "-1", "-2/3", "-1/3"]
          and [str(t) for t in eta] == ["-5", "0", "-4", "-3", "-2", "-1"]
          and all(a == b == 1 for _, a, b in res) and all(sp.Rational(t).q == 1 for t in d)
          and all(a == 0 for _, a, _ in par) and (r6["N"], r6["nu^c"], r6["nu^c and N"]) == (1, 0, 0)
          and sol == [["0", "1/2", "1/2", "0", "0", "0"]]
          and st == [("N", 45, 5, 40), ("nu^c", 45, 5, 40), ("nu^c and N", 24, 4, 20)] and diff in Rd
          and (len(e5), len(cm), len(mp_)) == (16, 2, 0))
    print("DECISIVE: every statement of the card agrees: %s" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((1 if not ok else 0) if control else 0)
