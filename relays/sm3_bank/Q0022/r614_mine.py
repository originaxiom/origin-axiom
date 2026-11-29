"""sm3 (fam1-v1-unset-06): banking recomputation for Q0037, from the card's definitions (standard library, sympy).

E6 in Bourbaki's numbering (chain 1-3-4-5-6, node 2 on node 4); the 27 = V(omega_1) as the Weyl orbit of omega_1
(minuscule); Cartan elements x in simple-coroot coordinates, pairing with a weight of Dynkin labels l by l.x, and
exp(2 pi i x) = 1 on E6 iff x in Z^6.
Plain run: DECISIVE lines, exit 0 whatever they say. --control plants eta = (3 chi + 5 psi)/4 (a wrong sign), which
separates nu^c and N; the check registers it and exits 1.
"""
import sys
from fractions import Fraction as Fr
from math import gcd
from itertools import combinations
import sympy as sp

EDGES = [(1, 3), (3, 4), (4, 5), (5, 6), (2, 4)]
A = sp.zeros(6, 6)
for i in range(6):
    A[i, i] = 2
for i, j in EDGES:
    A[i - 1, j - 1] = A[j - 1, i - 1] = -1


def weights_27():
    top = (1, 0, 0, 0, 0, 0)
    seen, todo = {top}, [top]
    while todo:
        w = todo.pop()
        for i in range(6):
            if w[i] > 0:
                n = tuple(w[k] - A[i, k] for k in range(6))
                if n not in seen:
                    seen.add(n)
                    todo.append(n)
    return sorted(seen, reverse=True)


def roots():
    """all 72 roots in Dynkin labels, from the simple roots (rows of A) by reflection"""
    simple = [tuple(A[i, k] for k in range(6)) for i in range(6)]
    seen, todo = set(simple), list(simple)
    while todo:
        r = todo.pop()
        for i in range(6):
            n = tuple(r[k] - r[i] * A[i, k] for k in range(6))
            if n not in seen:
                seen.add(n)
                todo.append(n)
    return seen


def pair(w, x):
    return sum(sp.Rational(w[k]) * x[k] for k in range(6))


def direction(span_nodes, kill_nodes):
    """x in span of the coroots of span_nodes with alpha_j(x) = 0 for j in kill_nodes"""
    c = sp.symbols("c0:%d" % len(span_nodes))
    x = [0] * 6
    for ci, n in zip(c, span_nodes):
        x[n - 1] += ci
    x = sp.Matrix(x)
    eqs = [(A[j - 1, :] * x)[0] for j in kill_nodes]
    sol = sp.solve(eqs, c, dict=True)[0]
    x = x.subs(sol)
    free = [ci for ci in c if ci not in sol]
    assert len(free) == 1
    return x.subs(free[0], 1)


def main(control):
    W = weights_27()
    R = roots()
    Ainv = A.inv()
    psi = 3 * Ainv[0, :].T                                   # 3 x fundamental coweight of node 1, coroot coords
    chi = direction([2, 3, 4, 5, 6], [3, 4, 5, 6])
    Y = direction([3, 4, 5, 6], [3, 4, 6])
    P = {w: pair(w, psi) for w in W}
    su5_singlet16 = [w for w in W if P[w] == 1 and all(w[j - 1] == 0 for j in (3, 4, 5, 6))]
    assert len(su5_singlet16) == 1
    chi = chi * (-5 / pair(su5_singlet16[0], chi))
    C = {w: pair(w, chi) for w in W}
    sm_singlet10 = [w for w in W if P[w] == 1 and C[w] == -1 and all(w[j - 1] == 0 for j in (3, 4, 6))]
    assert len(sm_singlet10) == 1
    Y = Y * (6 / pair(sm_singlet10[0], Y))                   # Y here is 6Y
    Y6 = {w: pair(w, Y) for w in W}
    names = {(1, -1, 1): "Q", (1, -1, -4): "u^c", (1, -1, 6): "e^c", (1, 3, 2): "d^c", (1, 3, -3): "L",
             (1, -5, 0): "nu^c", (-2, 2, -2): "D", (-2, 2, 3): "H_u", (-2, -2, 2): "Dbar", (-2, -2, -3): "H_d",
             (4, 0, 0): "N"}
    field = {}
    for w in W:
        field[w] = names.get((int(P[w]), int(C[w]), int(Y6[w])), "?")
    mult = {}
    for w in W:
        mult[field[w]] = mult.get(field[w], 0) + 1
    eta = (3 * chi + 5 * psi) / 4 if control else (3 * chi - 5 * psi) / 4
    E = {w: pair(w, eta) for w in W}
    eta_by_field = {}
    for w in W:
        eta_by_field.setdefault(field[w], set()).add(E[w])
    # spaces
    VSM = [sp.Matrix([1 if k == n - 1 else 0 for k in range(6)]) for n in (3, 4, 6)] + [Y]
    V5 = VSM + [eta]
    nu = [w for w in W if field[w] == "nu^c"][0]
    N = [w for w in W if field[w] == "N"][0]

    def primitive_int(v):
        den = sp.ilcm(*[sp.fraction(sp.nsimplify(t))[1] for t in v])
        iv = [int(t * den) for t in v]
        g = 0
        for t in iv:
            g = gcd(g, abs(t))
        return [t // g for t in iv]

    def annihilator(vs):
        """a saturated integer basis of {y in Z^6 : y.v = 0 for v in vs}"""
        M = sp.Matrix.hstack(*vs).T
        basis = [primitive_int(list(b)) for b in M.nullspace()]
        # saturate: while the gcd of the maximal minors is > 1, divide a combination by a prime
        while True:
            Mb = sp.Matrix(basis)
            k = Mb.rows
            g = 0
            for cols in combinations(range(6), k):
                g = gcd(g, abs(int(Mb[:, list(cols)].det())))
            if g == 1:
                return basis
            p = min(sp.primefactors(g))
            done = False
            for coeffs in sp.utilities.iterables.variations(range(p), k, repetition=True):
                if not any(coeffs):
                    continue
                v = [sum(coeffs[i] * basis[i][j] for i in range(k)) for j in range(6)]
                if all(t % p == 0 for t in v):
                    i0 = max(i for i in range(k) if coeffs[i] % p)
                    basis[i0] = [t // p for t in v]
                    done = True
                    break
            assert done

    def residual_order(Vspan, vevs):
        """|{x in V : w.x in Z} / ((V cap ker w) + (V cap Z^6))| = index of F(V cap Z^6) in its saturation,
        F = (w.x)_w; computed as gcd of maximal minors of [annihilator of V ; vevs] restricted appropriately"""
        if len(Vspan) == 6:
            n = []
        else:
            n = annihilator(Vspan)                          # V = {x : n.x = 0}
        rows = n + [list(w) for w in vevs]
        M = sp.Matrix(rows)
        r = M.rank()
        rn = len(n)
        # rank of the vevs on V
        d = r - rn
        if d == 0:
            return 1, 0
        # lattice L = V cap Z^6; F(L) has index in Z^d equal to (gcd of r x r minors of [n; chosen vevs])
        # over (gcd of rn x rn minors of n) -- with n saturated the latter is 1
        chosen = list(n)
        for w in vevs:
            if sp.Matrix(chosen + [list(w)]).rank() > len(chosen):
                chosen.append(list(w))
        Mc = sp.Matrix(chosen)
        g = 0
        for cols in combinations(range(6), Mc.rows):
            g = gcd(g, abs(int(Mc[:, list(cols)].det())))
        return g, d

    R6 = [sp.Matrix([1 if k == j else 0 for k in range(6)]) for j in range(6)]
    res = {}
    for label, vevs in (("nu^c", [nu]), ("N", [N]), ("nu^c,N", [nu, N])):
        res[("V5", label)] = residual_order(V5, vevs)
        res[("R6", label)] = residual_order(R6, vevs)
    # exp(2 pi i eta / 5) in the SM torus: eta/5 in V_SM + Z^6 iff y.(eta/5) in Z for the annihilator of V_SM
    ann = annihilator(VSM)
    in_sm = all(sp.Rational(sum(sp.Rational(y[k]) * eta[k] for k in range(6)), 5).q == 1 for y in ann)
    # matter parity in V5: impossible if L and H_d pair identically with V5 (weight by weight, matched)
    def charges(w):
        return tuple(pair(w, v) for v in V5)
    Lc = sorted(charges(w) for w in W if field[w] == "L")
    Hdc = sorted(charges(w) for w in W if field[w] == "H_d")
    same_L_Hd = (Lc == Hdc)
    # compact stabilisers: Cartan kernel of the vev weights + roots orthogonal to them
    def stab(vevs):
        ker = 6 - sp.Matrix([list(w) for w in vevs]).rank()
        orth = [r for r in R if all(sum(r[k] * sp.Rational(Ainv[k, l]) * w[l] for k in range(6) for l in range(6)) == 0
                                    for w in vevs)]
        return ker + len(orth), ker, len(orth)
    st = {"nu^c": stab([nu]), "N": stab([N]), "nu^c,N": stab([nu, N])}
    # E5 census (information): h in (Z/2)^6 with w.h even on nu^c and N
    e5 = [h for h in sp.utilities.iterables.variations((0, 1), 6, repetition=True)
          if sum(nu[k] * h[k] for k in range(6)) % 2 == 0 and sum(N[k] * h[k] for k in range(6)) % 2 == 0]
    sm_comm = [h for h in e5 if all(sum(A[j - 1, k] * h[k] for k in range(6)) % 2 == 0 for j in (3, 4, 6))]
    odd = {"Q", "u^c", "d^c", "L", "e^c"}
    mp = [h for h in sm_comm if all((sum(w[k] * h[k] for k in range(6)) % 2 == 1) == (field[w] in odd)
                                    for w in W if field[w] in odd | {"H_u", "H_d"})]

    print("DECISIVE: 27 weights %d, roots %d; fields %s" % (len(W), len(R), sorted(mult.items())))
    print("DECISIVE: eta by field %s" % sorted((f, sorted(v)) for f, v in eta_by_field.items()))
    for k in sorted(res):
        print("DECISIVE: residual discrete order in %s for vevs {%s}: %d (rank of the vevs on V %d)"
              % (k[0], k[1], res[k][0], res[k][1]))
    print("DECISIVE: exp(2 pi i eta/5) in the SM torus: %s" % in_sm)
    print("DECISIVE: L and H_d pair identically with V5 (no matter parity in SM x U1-eta): %s" % same_L_Hd)
    for k in ("nu^c", "N", "nu^c,N"):
        print("DECISIVE: compact stabiliser of {%s}: dimension %d (rank %d, roots %d)" % ((k,) + st[k]))
    print("DECISIVE: E5 census (information): %d with h even on nu^c and N, %d commuting with SU(3) x SU(2), %d matter "
          "parities" % (len(e5), len(sm_comm), len(mp)))
    etaok = {f: sorted(v) for f, v in eta_by_field.items()} == {
        "Q": [-2], "u^c": [-2], "e^c": [-2], "d^c": [1], "L": [1], "H_d": [1], "Dbar": [1], "nu^c": [-5],
        "N": [-5], "H_u": [4], "D": [4]}
    holds = (etaok and all(res[("V5", l)][0] == 1 for l in ("nu^c", "N", "nu^c,N")) and in_sm and same_L_Hd
             and st["nu^c"][:2] == (45, 5) and st["N"][:2] == (45, 5) and st["nu^c,N"][:2] == (24, 4))
    diff = tuple(N[k] - nu[k] for k in range(6))
    print("DECISIVE: w_N - w_nu^c is an E6 root: %s" % (diff in R))
    print("DECISIVE: E5 matches (16, 0): %s" % (len(e5) == 16 and len(mp) == 0))
    holds = holds and len(e5) == 16 and len(mp) == 0
    print("DECISIVE: the card's claim holds on this recomputation: %s" % holds)
    return holds


if __name__ == "__main__":
    control = "--control" in sys.argv
    holds = main(control)
    sys.exit((0 if holds else 1) if control else 0)
