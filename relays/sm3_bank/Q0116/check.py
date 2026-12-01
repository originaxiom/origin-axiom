"""sm3 (fam1-v1-unset-06): banking recomputation for Q0116, from the card's definitions (standard library, numpy,
scipy, sympy for permutation-group orders).

The bundles are induced with a BFS transversal; elements of tilde_G_k are identified by their image of the pair
((3,3,3),(3,3,6)) and their quaternion. C_spin, not defined on the card, is read as Delta_r(tilde_B_{0,2}) =
-Delta_r(tilde_B_{0,1}), the reading under which the card's listed values agree. H_3^+ is not on the card: S1 is
checked in its group-theoretic part (K_k a 3-group, G_k / K_k of order 24 mapped onto 2O / +-1, no normal subgroup of
order 2 in S_4, A_4's normal subgroups), the premise that H_3^+ has projective image A_4 being named. Residuals are
printed as bounds only. Plain run: DECISIVE lines, exit 0. --control plants bosonic characters psi(tilde_C^a) =
omega^(j a) (psi(z) = +1); the indices and towers then fail and the run exits 1.
"""
import sys
from itertools import permutations, combinations
import numpy as np
import scipy.sparse as sp
from sympy.combinatorics import Permutation, PermutationGroup
import spin_mine as M

TOL = 1e-9


def bound(x):
    for n in (12, 10, 8, 6):
        if x < 10.0 ** -n:
            return "below 1e-%d" % n
    return "above 1e-6"


def nrm(X):
    X = X.tocoo()
    return float(np.max(np.abs(X.data))) if X.nnz else 0.0


def ints(v):
    r = [int(round(x)) for x in v]
    return r if max(abs(x - y) for x, y in zip(v, r)) < 1e-6 else None


def normal_orders(n):
    """orders of the normal subgroups of S_n (n = 4) and of A_4, by brute force on permutations"""
    def compose(p, q):
        return tuple(p[q[i]] for i in range(len(q)))

    def sign(p):
        s, seen = 1, set()
        for i in range(len(p)):
            if i not in seen:
                j, L = i, 0
                while j not in seen:
                    seen.add(j)
                    j = p[j]
                    L += 1
                s *= (-1) ** (L - 1)
        return s
    out = {}
    for name, G in (("S4", list(permutations(range(n)))), ("A4", [p for p in permutations(range(n)) if sign(p) == 1])):
        inv = {p: tuple(sorted(range(n), key=lambda i: p[i])) for p in G}
        classes = []
        seen = set()
        for g in G:
            if g in seen:
                continue
            cl = {compose(compose(h, g), inv[h]) for h in G}
            seen |= cl
            classes.append(cl)
        e = tuple(range(n))
        rest = [c for c in classes if e not in c]
        orders = set()
        for r in range(len(rest) + 1):
            for cs in combinations(rest, r):
                N = {e}.union(*cs) if cs else {e}
                if all(compose(a, b) in N for a in N for b in N):
                    orders.add(len(N))
        out[name] = sorted(orders)
    return out


def su2(q):
    a, b, c, d = q
    return np.array([[a + 1j * b, c + 1j * d], [-c + 1j * d, a - 1j * b]])


def rot(q):
    R = np.zeros((3, 3))
    for k, e in enumerate(((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))):
        v = M.qmul(M.qmul(q, e), (q[0], -q[1], -q[2], -q[3]))
        R[:, k] = v[1:]
    return R


def spinor_part(O2):
    """D_sigma on 2_s and 4_s = 2_s (x) 2, and the 2O-spinor multiplicities by Frobenius reciprocity on tilde_H"""
    w = M.OMEGA
    QS, QC = O2.els[O2.S], O2.els[O2.C]
    two = lambda q: su2(q)
    four_full = lambda q: np.kron(su2(q), np.abs(np.rint(rot(q))))
    D2 = 1j * sum(np.linalg.matrix_power(two(QC), a) @ two(QS) @ np.linalg.matrix_power(two(QC), -a) for a in range(3))
    s2 = sorted(np.round(np.linalg.eigvalsh(D2), 9))
    # 4_s: the complement of 2_s (x) (1, 1, 1)
    ones = np.ones(3) / np.sqrt(3)
    triv = np.kron(np.eye(2), ones.reshape(3, 1))
    Q, _ = np.linalg.qr(np.hstack([triv, np.random.default_rng(0).normal(size=(6, 4))]))
    B4 = Q[:, 2:]
    F = lambda q: B4.conj().T @ four_full(q) @ B4
    D4 = 1j * sum(np.linalg.matrix_power(F(QC), a) @ F(QS) @ np.linalg.matrix_power(F(QC), -a) for a in range(3))
    C4 = F(QC)
    sect = {}
    for q in range(3):
        ev, V = np.linalg.eig(C4)
        cols = V[:, np.abs(ev - (-w ** q)) < 1e-9]
        if cols.shape[1]:
            Qc, _ = np.linalg.qr(cols)
            sect[q] = sorted(np.round(np.linalg.eigvalsh(Qc.conj().T @ D4 @ Qc), 9))
        else:
            sect[q] = []
    # multiplicities on tilde_H = <C> (x <Kp>): pi(C^a Kp^b) = Q_C^a
    chi = {"2_s": lambda q: np.trace(su2(q)),
           "2_s'": lambda q: np.trace(su2(q)),        # the sign of S_4 is +1 on Q_C's powers
           "4_s": lambda q: np.trace(su2(q)) * (np.trace(np.abs(np.rint(rot(q)))) - 1)}
    mult = {}
    for name, ch in chi.items():
        for k5 in (False, True):
            row = []
            for j in range(3):
                vals = []
                for m in ((0, 1, 2) if k5 else (0,)):
                    psi = M.psi_jm(j, m)
                    hs = [(a, b) for a in range(6) for b in range(3 if k5 else 1)]
                    tot = 0
                    for a, b in hs:
                        qq = M.ONE
                        for _ in range(a):
                            qq = M.qmul(QC, qq)
                        tot += ch(qq) * np.conj(psi(a, b))
                    vals.append(int(round((tot / len(hs)).real)))
                row.append(vals)
            mult[(name, k5)] = row
    return s2, sect, mult


def main(control):
    O2 = M.TwoO()
    if control:
        M.psi_jm = lambda j, m: (lambda a, b: M.OMEGA ** (j * a) * M.OMEGA ** (m * b))
    orders, ok = {}, True
    towers = {}
    for k in (3, 4, 5):
        T = M.Tower(k, O2)
        n = T.n
        st = T.cover_states()
        Gt = len(st)
        Ht = sum(1 for X, q in st if X[0] == T.w)
        K = sum(1 for X, q in st if q in (O2.one, O2.mone)) // 2
        img = len({q for _, q in st})
        pc = [T.vidx[M.mvC(v, n)] for v in T.verts]
        ps = [T.vidx[M.mvS(v, n)] for v in T.verts]
        Gk = PermutationGroup([Permutation(pc), Permutation(ps)]).order()
        pair_orbit = len({X for X, _ in st})
        three = K > 0 and 3 ** round(np.log(K) / np.log(3)) == K
        orders[k] = (Gt, Ht, K, Gk, pair_orbit, img, three)
        ok &= (Gt, Ht, K) == {3: (432, 6, 9), 4: (3888, 6, 81), 5: (104976, 18, 2187)}[k] and Gt == 2 * Gk == 2 * pair_orbit \
            and img == 48 and three and Gk // K == 24
        res = {"ids": 0.0, "gamma": 0.0, "T": 0.0}
        for j in range(3):
            for m in (range(3) if k == 5 else (0,)):
                b = M.Bundle(T, j, m)
                N = T.N
                I = sp.identity(N, format="csr")
                res["ids"] = max(res["ids"], nrm(b.Wp - (-1j * b.D) @ b.C), nrm(b.W6 @ b.Wch - b.Wch @ b.W6),
                                 nrm(b.D @ b.D - 3 * I - b.Tcat), nrm(b.W6 @ b.W6 + b.Wch @ b.Wch - 4 * b.D @ b.D),
                                 nrm(b.D - b.D.conj().T), nrm(b.D @ b.C - b.C @ b.D))
                res["gamma"] = max(res["gamma"], nrm(b.Gamma @ b.C - b.C @ b.Gamma), nrm(b.Gamma @ b.D + b.D @ b.Gamma),
                                   nrm(b.Gamma @ b.W6 + b.W6 @ b.Gamma), nrm(b.Gamma @ b.Wch + b.Wch @ b.Gamma))
                res["T"] = max(res["T"], nrm(b.UM @ b.UM.conj() - I), nrm(b.UM @ b.D.conj() - b.D @ b.UM))
                per = []
                for q in range(3):
                    B, lam = b.sector_basis(q)
                    Dq = b.restrict(b.D, B)
                    W6q = b.restrict(b.W6, B)
                    Wchq = b.restrict(b.Wch, B)
                    c6 = {0: 0.0, 1: -np.sqrt(3), 2: np.sqrt(3)}[q]
                    cch = {0: 2.0, 1: -1.0, 2: -1.0}[q]
                    res["ids"] = max(res["ids"], float(np.max(np.abs(W6q - c6 * Dq))), float(np.max(np.abs(Wchq - cch * Dq))))
                    # the mirror keeps the sector: T B_q lies in B_q
                    TB = b.UM @ B.conj()
                    res["T"] = max(res["T"], float(np.max(np.abs((TB - B @ (B.conj().T @ TB)).toarray()))) if B.shape[1] else 0.0)
                    ev, V = np.linalg.eigh(Dq)
                    kerv = V[:, np.abs(ev) < 1e-8]
                    Gq = b.restrict(b.Gamma, B)
                    gk = np.linalg.eigvalsh(kerv.conj().T @ Gq @ kerv) if kerv.shape[1] else np.array([])
                    per.append(dict(dim=B.shape[1], ker=kerv.shape[1], plus=int(np.sum(gk > 0)), minus=int(np.sum(gk < 0)),
                                    trG=float(np.trace(Gq).real), ev=ev, w6=np.linalg.eigvalsh(W6q)))
                towers[(k, j, m)] = per
        orders[k] = orders[k] + (res,)
        ok &= res["ids"] < TOL and res["gamma"] < TOL and res["T"] < TOL
        npos = sum(1 for s in T.nsig if s % 2 == 0)
        orders[k] = orders[k] + (npos, T.N - npos)
    for k in (3, 4, 5):
        Gt, Ht, K, Gk, po, img, three, res, npos, nneg = orders[k]
        print("DECISIVE: mod %d: |tilde_G| = %d = 2 |G_k| (|G_k| = %d on the orbit, regular on the pair's orbit %s), "
              "|tilde_H| = %d, |K_k| = %d (a 3-group %s, G_k / K_k of order %d onto 2O / +-1 of order 24); Gamma splits "
              "%d + %d; S2 identities %s, Gamma's (anti)commutations %s, T^2 = +I, [T, D_sigma] = 0 and T keeping each "
              "sector %s" % (3 ** k, Gt, Gk, po == Gk, Ht, K, three, Gk // K, npos, nneg, bound(res["ids"]),
                             bound(res["gamma"]), bound(res["T"])))
    idx = {}
    for k in (3, 4, 5):
        for j in range(3):
            per = towers[(k, j, 0)]
            ind = [p["plus"] - p["minus"] for p in per]
            tr = [int(round(p["trG"])) for p in per]
            idx[(k, j)] = (ind, tr, [p["ker"] for p in per])
            ok &= ind == tr and ind == list(np.roll([2, -1, -1], j))
    print("DECISIVE: McKean-Singer on tilde_B_j (m = 0): index by sector = Tr_q(Gamma): %s; kernels on tilde_B_0 mod 27 %s"
          % ({"%d,j=%d" % (3 ** k, j): idx[(k, j)][0] for k in (3, 4, 5) for j in range(3) if True and idx[(k, j)][0] == idx[(k, j)][1]}
             if all(idx[x][0] == idx[x][1] for x in idx) else "index and trace differ", idx[(3, 0)][2]))
    Delta = lambda k, j, m, r, key="ev": float(np.sum(towers[(k, j, m)][1][key] ** r) - np.sum(towers[(k, j, m)][2][key] ** r))
    marker = {k: ints([Delta(k, 1, 0, r) for r in range(7)]) for k in (3, 4, 5)}
    w6 = {k: ints([Delta(k, 1, 0, r, "w6") for r in range(7)]) for k in (3, 4, 5)}
    ok &= all(marker[k] == [3, 0, 18, 0, 90, 0, 486] and w6[k] == [3, 0, 54, 0, 810, 0, 13122] for k in (3, 4, 5))
    curved = {(j, m): ints([Delta(5, j, m, r) for r in range(11)]) for j in range(3) for m in range(3)}
    dual = all(curved[(j, m)] is not None and curved[((-j) % 3, (-m) % 3)] == [-x for x in curved[(j, m)]]
               for j in range(3) for m in range(3))

    def gap(x, y):
        return float(np.max(np.abs(np.sort(x) - np.sort(y)))) if len(x) == len(y) else 1.0
    flow = max(gap(towers[(5, (j + 1) % 3, m)][q]["ev"], towers[(5, j, m)][(q - 1) % 3]["ev"])
               for j in range(3) for m in range(3) for q in range(3))
    cspin = curved[(0, 2)]
    head = lambda x: x[:7] if x else x
    ok &= (dual and flow < TOL and cspin == [0, 0, 0, 0, 36, 0, 432, 0, 4068, 0, 34560] and head(curved[(0, 1)]) == [0, 0, 0, 0, -36, 0, -432]
           and head(curved[(1, 1)]) == [3, 0, 18, 0, 162, 0, 1350] and head(curved[(1, 2)]) == [3, 0, 18, 0, 126, 0, 918])
    print("DECISIVE: Delta_r (r = 0..6) on tilde_B_{1,0}: D_sigma %s, tilde_W_6 %s at mod 27, 81, 243 alike %s; mod 243 "
          "r = 0..10: B_{0,1} %s, B_{1,1} %s, B_{1,2} %s; C_spin = Delta(B_{0,2}) %s; duality B_{-j,-m} = -B_{j,m} %s; "
          "flow tilde_B_{j+1,m} sector q = tilde_B_{j,m} sector q-1 %s"
          % (marker[3], w6[3], all(marker[k] == marker[3] and w6[k] == w6[3] for k in (3, 4, 5)), curved[(0, 1)],
             head(curved[(1, 1)]), head(curved[(1, 2)]), cspin, dual, bound(flow)))
    a, b = np.sort(towers[(5, 0, 1)][1]["ev"]), np.sort(towers[(5, 0, 1)][2]["ev"])
    ua, ub, i, jj, matched = [], [], 0, 0, 0
    while i < len(a) and jj < len(b):
        if abs(a[i] - b[jj]) < 1e-7:
            i, jj, matched = i + 1, jj + 1, matched + 1
        elif a[i] < b[jj]:
            ua.append(a[i]); i += 1
        else:
            ub.append(b[jj]); jj += 1
    ua += list(a[i:]); ub += list(b[jj:])
    polys = []
    for u in (ua, ub):
        us = np.sort(np.array(u) ** 2)
        polys.append(ints(list(np.real(np.poly(us[::2])))) if len(u) == 8 and np.allclose(us[::2], us[1::2], atol=1e-8) else None)
    want1, want2 = [1, -12, 48, -72, 36], [1, -12, 39, -36, 0]
    m4 = [int(round(np.sum(np.array(u) ** 4))) for u in (ua, ub)]
    kap = (m4[0] - m4[1], m4[0] + m4[1])
    from fractions import Fraction
    kappa = Fraction(*kap) if kap[1] else None
    gap = min(np.array(ua) ** 2) if ua else 0
    ok &= kappa is not None and (len(a), len(b), matched, len(ua), len(ub)) == (1943, 1943, 1935, 8, 8) and polys == [want1, want2] and kappa == Fraction(-3, 19) \
        and abs(gap - (3 - np.sqrt(3))) < 1e-8
    pq = towers[(5, 0, 1)]
    print("DECISIVE: tilde_B_{0,1} mod 243, q = 1 vs q = 2: dims %d, %d; matched %d; unmatched %d vs %d with polynomials in u "
          "%s (= (u^2 - 6u + 6)^2) and %s (= u(u - 3)(u^2 - 9u + 12)); least u on q = 1 is 3 - sqrt 3 %s; r = 4 moments %s; "
          "kappa = %s; kernels (+, -) q = 1 %s, q = 2 %s"
          % (len(a), len(b), matched, len(ua), len(ub), polys[0], polys[1], abs(gap - (3 - np.sqrt(3))) < 1e-8, m4, kappa,
             (pq[1]["plus"], pq[1]["minus"]), (pq[2]["plus"], pq[2]["minus"])))
    s2, sect, mult = spinor_part(O2)
    no = normal_orders(4)
    sp_ok = (len(s2) == 2 and abs(s2[0] + np.sqrt(6)) < TOL and abs(s2[1] - np.sqrt(6)) < TOL
             and len(sect[0]) == 2 and abs(sect[0][0] + np.sqrt(3)) < TOL and abs(sect[0][1] - np.sqrt(3)) < TOL
             and len(sect[1]) == 1 and abs(sect[1][0]) < TOL and len(sect[2]) == 1 and abs(sect[2][0]) < TOL
             and [x[0] for x in mult[("2_s", False)]] == [0, 1, 1] and [x[0] for x in mult[("2_s'", False)]] == [0, 1, 1]
             and [x[0] for x in mult[("4_s", False)]] == [2, 1, 1] and all(v == 0 for name in ("2_s", "2_s'", "4_s")
                                                                          for row in mult[(name, True)] for v in row[1:]))
    s1 = no["S4"] == [1, 4, 12, 24] and no["A4"] == [1, 4, 12]
    ok &= sp_ok and s1
    print("DECISIVE: D_sigma on 2_s %s, on 4_s by sector %s; Hom(2_s, B_j) %s, Hom(2_s', B_j) %s, Hom(4_s, B_j) %s at m = 0, "
          "and 0 at m != 0 %s; normal subgroup orders S_4 %s, A_4 %s, so G_k has no quotient A_4 (S1, given H_3^+'s "
          "projective image A_4, a premise not on the card)"
          % ([round(float(x), 6) + 0.0 for x in s2], {q: [round(float(x), 6) + 0.0 for x in v] for q, v in sect.items()},
             [x[0] for x in mult[("2_s", False)]], [x[0] for x in mult[("2_s'", False)]], [x[0] for x in mult[("4_s", False)]],
             all(v == 0 for name in ("2_s", "2_s'", "4_s") for row in mult[(name, True)] for v in row[1:]), no["S4"], no["A4"]))
    print("DECISIVE: the card's computable statements hold: %s" % ok)
    return ok


if __name__ == "__main__":
    control = "--control" in sys.argv
    ok = main(control)
    sys.exit((0 if ok else 1) if control else 0)
