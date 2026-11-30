#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0134 (fam3-v1-high-03): a second computation in other code. It imports
nothing of the producer's and reads no file of theirs, nor any file of the card it verifies (SM-R635).

    python3 relays/chat1_2026-11-30_peer_q0134/q0134_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-11-30_peer_q0134/q0134_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-11-30_peer_q0134/q0134_check.py --plant V3   # one plant alone (V1-V4); exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. It read the card through the mask. By hand before writing this: Ad_a = diag(1, -1, -1),
Ad_b = diag(-1, 1, -1), so d^0 has rank 3 and H^1(F_2) has dimension 3; rho(phi(a)) = Q_K and rho(phi(b)) = Q_I, so the
conjugators are signed permutations. It has not seen SM-R635, Q0022, or B1836's code. This seat is not blind to the
mass ratios (W-L1); nothing here touches them.

THE DEFINITIONS USED: the card's, as this seat's masked copy shows them (none of its definitions is masked). Q_I =
[[0, -i], [-i, 0]], Q_J = [[0, -1], [1, 0]], Q_K = Q_I Q_J; rho(a) = Q_I, rho(b) = Q_J, c = a b a^-1 b^-1. Ad(M) on
su(2) in the basis (Q_I, Q_J, Q_K), coordinates -(1/2) tr(Q_k M X M^-1). d^0 = [Ad_a - I; Ad_b - I]; the card's
R_bdry = [I - Ad_a Ad_b Ad_a^-1, Ad_a - Ad_c]. This seat also builds the boundary map itself, from the cocycle law
u(xy) = u(x) + Ad(x) u(y) and u(x^-1) = -Ad(x)^-1 u(x), as the linear map (u(a), u(b)) -> u(c). kappa(s) =
tr(A B A^-1 B^-1), A = Q_I exp(s1 Q_I) exp(s3 Q_K), B = Q_J exp(s2 Q_J), exp(t Q) = cos t I + sin t Q. phi(a) = a b,
phi(b) = b a b; F_phi = [[I, Ad_a], [Ad_b, I + Ad_b Ad_a]]; conjugators P in SO(3) with P Ad(rho(phi(x))) P^T =
Ad(rho(x)) for x = a, b; phi_{Z^1} = diag(P, P) F_phi; Phi_{H^1} with R_bdry phi_{Z^1} = Phi_{H^1} R_bdry. A conjugator
"lifts with positive signs" if g rho(phi(x)) g^-1 = +rho(x) for x = a, b, for g in SU(2) with Ad(g) = P (this seat's
reading; the sign does not depend on which of +-g).

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if V1 to V4
all hold (exact, sympy):
  V1. rho(c) = -I_2; dim H^0 = 0, dim H^1(F_2; ad Q_8) = 3, dim H^1(Z^2; ad Q_8) = 0, dim H^1_par = 0; R_bdry has rank
      3, its kernel is B^1 (so it induces an isomorphism H^1(F_2) -> R^3), and it equals this seat's own boundary map from
      the cocycle law; for the trivial u(1) line, R_bdry has rank 0 and dim H^1(F_2; u(1)) = 2.
  V2. kappa(0) = -2, grad kappa(0) = 0, and the Hessian at 0 is diag(8, 8, 8).
  V3. Exactly 4 P in SO(3) solve the conjugator equations (searched over all of O(3)'s signed permutation matrices,
      which hold every solution, as the two images are diagonal with distinct sign patterns), and exactly 1 of them
      lifts with positive signs.
  V4. For each of the 4, phi_{Z^1} maps ker R_bdry into itself, Phi_{H^1} is unique, its characteristic polynomial is
      t^3 - 1, and dim ker(Phi_{H^1} - I) = 1.
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines, outside the verdict: the Ad matrices, the 4 conjugators and their signs, each Phi_{H^1}.

PRIOR, by hand, before the run: V1 holds; V2 to V4 unknown.

RUNS. Run 1 (35725e334) printed V1 to V4 and the verdict; its V2 plant alone did not finish in 900 s. Run 2 (this
version 2e02da486) takes kappa's derivatives without simplifying kappa first, writes the SU(2) inverses as adjugates
(det = cos^2 + sin^2 = 1, the same function) and passes kappa(0) through nsimplify (a no-op on the integer -2); speed
only. Run 3 (this version), after the cold referee read: the u(1) line is computed through the same formulas (runs 1
and 2 took the card's stated matrices); V3 also requires two lifts for each conjugator; V4's plant keeps the four
conjugators and drops the I in d(bab)/db, so that V4's own tests are exercised (run 2's plant, phi(b) = b a, left no
conjugator). The condition is unchanged throughout.

NOT CHECKED HERE: the comparison with SM-R635 (not opened); the card's controls; anything of B1836 beyond the
dimensions above.
"""
import itertools
import sys

import sympy as sp

PLANTS = {"V1", "V2", "V3", "V4"}
if "--control" in sys.argv:
    PLANT = set(PLANTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
    assert PLANT <= PLANTS
else:
    PLANT = set()
I = sp.I
I2, I3 = sp.eye(2), sp.eye(3)
QI = sp.Matrix([[0, -I], [-I, 0]])
QJ = sp.Matrix([[0, -1], [1, 0]])
QK = QI * QJ
BASIS = [QI, QJ, QK]


def say(text):
    print("DECISIVE: " + text, flush=True)


def info(text):
    print("  " + text, flush=True)


def Ad(M):
    Mi = M.inv()
    return sp.Matrix(3, 3, lambda k, j: sp.simplify(-sp.Rational(1, 2) * (BASIS[k] * M * BASIS[j] * Mi).trace()))


def word(w, A, B):
    cur = I2
    for ch in w:
        cur = cur * {"a": A, "A": A.inv(), "b": B, "B": B.inv()}[ch]
    return cur


def v1():
    A, B = QI, QJ
    rc = word("abAB", A, B)
    Aa, Ab, Ac = Ad(A), Ad(B), Ad(rc)
    info("Ad_a = %s, Ad_b = %s, Ad_c = %s" % (Aa.tolist(), Ab.tolist(), Ac.tolist()))
    d0 = (Aa - I3).col_join(Ab - I3)
    second = (Aa + I3) if "V1" in PLANT else (Aa - Ac)    # wrong on purpose (V1): the second block as Ad_a + I
    R = (I3 - Aa * Ab * Aa.inv()).row_join(second)
    # this seat's own boundary map: u(c) for c = a b a^-1 b^-1 from the cocycle law
    Aai, Abi = Aa.inv(), Ab.inv()
    Ua, Ub = sp.eye(3).row_join(sp.zeros(3)), sp.zeros(3).row_join(sp.eye(3))   # u(a), u(b) as maps from R^6
    uA, uB = -Aai * Ua, -Abi * Ub                          # u(a^-1), u(b^-1)
    own = Ua + Aa * Ub + Aa * Ab * uA + Aa * Ab * Aai * uB
    h0 = 3 - d0.rank()
    b1 = d0.rank()
    h1f = 6 - b1
    h1z = (6 - R.rank()) - b1
    kerR = R.nullspace()
    colB = d0.columnspace()
    same_ker = len(kerR) == b1 and sp.Matrix.hstack(*kerR, *colB).rank() == b1
    h1par = h1z                                            # Ad_c = I, as the card notes
    # the trivial u(1) line, through the same formulas with Ad = [1] (computed from run 3 on; runs 1 and 2 took the
    # card's stated matrices)
    one = sp.Matrix([[1]])
    d0u = (one - one).col_join(one - one)
    Ru = (one - one * one * one.inv()).row_join(one - one)
    u1_rank = Ru.rank()
    u1_h1 = 2 - d0u.rank()
    ok = (rc == -I2 and (h0, h1z, h1f, h1par) == (0, 0, 3, 0) and R.rank() == 3 and same_ker and own == R
          and u1_rank == 0 and u1_h1 == 2 and Ac == I3)
    say("V1 rho(c) = -I %s; (H^0, H^1(Z^2), H^1(F_2), H^1_par) = %s; R_bdry rank %d, kernel B^1 %s, = the cocycle "
        "law's map %s; u(1): rank %d, H^1 %d: %s" % (rc == -I2, (h0, h1z, h1f, h1par), R.rank(), same_ker, own == R,
                                              u1_rank, u1_h1, ok))
    return ok, R, Aa, Ab


def v2():
    s1, s2, s3 = sp.symbols("s1 s2 s3", real=True)

    def ex(t, Q):
        return sp.cos(t) * I2 + sp.sin(t) * Q
    A = QI * ex(s1, QI) * ex(s3, QK)
    k2 = 2 if "V2" in PLANT else 1                         # wrong on purpose (V2): exp(2 s2 Q_J)
    B = QJ * ex(k2 * s2, QJ)
    # inverses written out (A, B are in SU(2), so the inverse is the adjugate); no simplification before the
    # derivatives are taken at 0 (revised after run 1 for speed only: the planted run did not finish in 900 s)
    def inv2(M):
        return sp.Matrix([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])
    kap = sp.expand((A * B * inv2(A) * inv2(B)).trace())
    z = {s1: 0, s2: 0, s3: 0}
    k0 = sp.nsimplify(sp.simplify(kap.subs(z)))
    g = [sp.simplify(sp.diff(kap, v).subs(z)) for v in (s1, s2, s3)]
    H = sp.Matrix(3, 3, lambda i, j: sp.simplify(sp.diff(kap, (s1, s2, s3)[i], (s1, s2, s3)[j]).subs(z)))
    ok = k0 == -2 and g == [0, 0, 0] and H == sp.diag(8, 8, 8)
    say("V2 kappa(0) = %s, grad %s, Hessian %s: %s" % (k0, g, H.tolist(), ok))
    return ok


def signed_perms():
    for perm in itertools.permutations(range(3)):
        for sg in itertools.product((1, -1), repeat=3):
            P = sp.zeros(3)
            for i, j in enumerate(perm):
                P[i, j] = sg[i]
            yield P


def su2_lift(P):
    """the g in SU(2), up to sign, with Ad(g) = P: searched over the 48 elements of the binary octahedral group, written
    out exactly (it holds every lift of a signed permutation of determinant 1)"""
    units = [I2, QI, QJ, QK]
    el = []
    for X in units:
        for s in (1, -1):
            el.append(s * X)
    for sg in itertools.product((1, -1), repeat=4):
        el.append(sum((sg[i] * units[i] for i in range(4)), sp.zeros(2)) / 2)
    for i, j in itertools.combinations(range(4), 2):
        for si in (1, -1):
            for sj in (1, -1):
                el.append((si * units[i] + sj * units[j]) / sp.sqrt(2))
    el = [g for g in el if sp.simplify(g.det() - 1) == 0]
    return [g for g in el if Ad(g) == P], len(el)


def conjugators(phi_b):
    A, B = QI, QJ
    ia, ib = Ad(word("ab", A, B)), Ad(word(phi_b, A, B))
    ta, tb = Ad(A), Ad(B)
    only_a = "V3" in PLANT
    out = [P for P in signed_perms() if P.det() == 1 and P * ia * P.T == ta and (only_a or P * ib * P.T == tb)]
    return out


def v3():
    Ps = conjugators("bab")                                # wrong on purpose (V3) inside: the b equation dropped
    pos, lifts_ok = 0, True
    for P in Ps:
        gs, n2o = su2_lift(P)
        lifts_ok = lifts_ok and len(gs) == 2
        g = gs[0] if gs else None
        if g is None:
            continue
        sa = (g * word("ab", QI, QJ) * g.inv()).applyfunc(sp.simplify) == QI
        sb = (g * word("bab", QI, QJ) * g.inv()).applyfunc(sp.simplify) == QJ
        info("conjugator %s: lifts %d (of %d in 2O), positive signs %s" % (P.tolist(), len(gs), n2o, sa and sb))
        pos += int(sa and sb)
    ok = len(Ps) == 4 and pos == 1 and lifts_ok
    say("V3 conjugators in SO(3): %d; lifting with positive signs: %d: %s" % (len(Ps), pos, ok))
    return ok


def v4(R, Aa, Ab):
    phi_b = "bab"
    A, B = QI, QJ
    if "V4" in PLANT:                                      # wrong on purpose (V4): d(bab)/db's I dropped (run 3)
        F = sp.Matrix.vstack(I3.row_join(Aa), Ab.row_join(Ab * Aa))
    else:
        F = sp.Matrix.vstack(I3.row_join(Aa), Ab.row_join(I3 + Ab * Aa))
    Ps = [P for P in signed_perms() if P.det() == 1 and P * Ad(word("ab", A, B)) * P.T == Ad(A)
          and P * Ad(word(phi_b, A, B)) * P.T == Ad(B)]
    kerR = R.nullspace()
    Rp = R.T * (R * R.T).inv()                             # a right inverse of R (rank 3)
    t = sp.Symbol("t")
    ok = len(Ps) == 4
    for P in Ps:
        phiZ = sp.diag(P, P) * F
        pres = all((R * phiZ * v).applyfunc(sp.simplify) == sp.zeros(3, 1) for v in kerR)
        Phi = (R * phiZ * Rp).applyfunc(sp.simplify)
        unique = (Phi * R - R * phiZ).applyfunc(sp.simplify) == sp.zeros(3, 6)
        cp = sp.expand(Phi.charpoly(t).as_expr())
        kd = len((Phi - I3).nullspace())
        info("Phi_H1 for %s: %s, charpoly %s, dim ker(Phi - I) %d" % (P.tolist(), Phi.tolist(), cp, kd))
        ok = ok and pres and unique and sp.simplify(cp - (t ** 3 - 1)) == 0 and kd == 1
    say("V4 for each of the %d conjugators, Phi_H1 descends, charpoly t^3 - 1, dim ker(Phi - I) = 1: %s"
        % (len(Ps), ok))
    return ok


def main():
    o1, R, Aa, Ab = v1()
    if "V1" in PLANT:                                      # V4 uses the card's R_bdry, unplanted
        A, B = QI, QJ
        Aa, Ab = Ad(A), Ad(B)
        R = (I3 - Aa * Ab * Aa.inv()).row_join(Aa - Ad(word("abAB", A, B)))
    res = {"V1": o1, "V2": v2(), "V3": v3(), "V4": v4(R, Aa, Ab)}
    if PLANT:
        caught = all(not res[p] for p in PLANT)
        print("CONTROL: plants %s; each planted check fails: %s (results %s)" % (sorted(PLANT), caught, res))
        return 1 if caught else 0
    say("VERDICT: the card holds where this seat checks it (V1-V4): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
