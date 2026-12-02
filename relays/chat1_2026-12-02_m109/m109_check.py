#!/usr/bin/env python3
"""The web seat's computations for main's M109 (card CH-L1): a cold read of agy-exp's AX-L3 Theorem 1 (C2: the count
|Fix_{S_k/K_psi}(O_k/K_psi)| is 3 for every k >= 3 and every (a) orbit), lemma by lemma, and of its Theorem 2 (the v_3 = 0
dichotomy). The hand read is in the relay; this script recomputes, in this seat's own code (sympy permutation groups),
the steps a hand check cannot settle. Nothing of agy-exp's is run; its findings and expectations were read through the
mask. No frame is involved; nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_m109/m109_check.py              # the checks; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_m109/m109_check.py --control    # each plant alone in turn; exits 1 if all caught
    python3 relays/chat1_2026-12-02_m109/m109_check.py --plant X4   # one plant alone; exits 1 if caught

THE SETTING (AX-L3, AX-L2, B2009, B2025). C(x, y, z) = (y, z, x), sigma(x, y, z) = (y, x, xy - z) on (Z/3^k)^3; G_k =
<C, sigma> on the orbit O_k of p_0 = (x_0, x_0, x_0), m = v_3(x_0); rho: C -> omega, sigma -> -1; S_k = Stab(p_0);
K_psi = S_k cap ker(G_k -> G_{2m+1}); f = x^2 + y^2 + z^2 - xyz. Theorem 1 (for 1 <= m < k/2): C2.1 Fix_C(O_k) = {p_0 +
3^(k-1) c (1,1,1)}; C2.2 at k = 2m+1 and 2m+2, (|O|, |G|, |S|) = (72, 216, 3) and (648, 1944, 3), so K_psi = 1; C2.3 for
k >= 2m+3, K_psi fixes pointwise the points of O_k over Fix_C(O_{k-1}) (the m = 1 case through eta* = (1, 1, 7) in the
81-point fibre of O_81 over p_0 mod 9, characterized by f(p_0 + 9 eta) = f(p_0) mod 243). Theorem 2: for x_0 = 2 mod 3,
(C sigma)^(3^k) is the identity on O_k; for x_0 = 1 mod 3, rho factors already at k = 1 (|G_1| = 18432 on 16 points),
and s* = g_0^-1 (C sigma)^(3^k) g_0, g_0 = sigma C sigma C sigma, fixes p_0 with psi(s*) = -1.

WHAT THIS SEAT KNEW BEFORE: the Markoff tower orbit sizes of (3,3,3) (72, 648, 5832, 52488, 472392; PEER_Q0155), |G_3|,
|G_4|, |G_5| = 216, 1944, 52488 (PEER_Q0051, Q0092, Q0155; there with <L, R> = <C, sigma> on O), C fixing 3 points of
O_27 (PEER_Q0104), and PEER_Q0186's d_k; B2025's dated notes (the 8 (a) orbits at 27 and 81, regime I and the nine |S| = 9
orbits at 81 off the diagonal). Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The steps recomputed hold iff X1 to X5 hold:
  X1. (C2.1's base and form.) For m = 1, 2, 3 and every diagonal seed x_0 with v_3(x_0) = m: at k = 2m+1 and k = 2m+2 the
      C-fixed points of O_k are exactly the three x_0 + 3^(k-1) c (1,1,1); no diagonal point of O_k is = -x_0 mod
      3^(2m); and f is constant mod 3^(k+m) on O_k.
  X2. (C2.2.) For m = 1, 2, 3, every orbit through such a seed has (|O|, |G|, |S|) = (72, 216, 3) at k = 2m+1 and (648,
      1944, 3) at k = 2m+2, and rho is well defined on G (a homomorphism C -> omega, sigma -> -1).
  X3. (C2.3's m = 1 input.) For every orbit through a v_3 = 1 seed at mod 81, the fibre of O_81 over p_0 mod 9 is exactly
      the 81 points p_0 + 9 eta with f(p_0 + 9 eta) = f(p_0) mod 243, and eta* = (1, 1, 7) is among them.
  X4. (C2.3 at its first levels.) On (3,3,3) at k = 5 (m = 1) and (9,9,9) at k = 7 (m = 2): K_psi = S cap ker(G_k ->
      G_{2m+1}) has index 3 in S; it fixes pointwise every point of O_k over Fix_C(O_{k-1}); and |Fix_{S/K}(O_k/K)| = 3.
  X5. (Theorem 2's inputs.) Mod 3, O(1,1,1) has 16 points and |G_1| = 18432, rho well defined on G_1; (2,2,2) mod 3 is
      fixed by C and sigma; for k = 2, 3 and every seed x_0 = 2 mod 3, (C sigma)^(3^k) is the identity on O_k; for k = 1,
      2, 3 and every seed x_0 = 1 mod 3, s* fixes p_0.
  A failure is a fault in AX-L3 as this seat reads it, or in this seat's reading or code; the relay says which.
Reported, not judged: |K_psi|, |O/K_psi| and the number of points over Fix_C(O_{k-1}) in X4; the orbit counts.

PLANTS (--plant X# runs that part alone, exits 1 if caught; --control runs each alone in turn): X1 the expected spacing
3^(k-2) in place of 3^(k-1); X2 sigma's third entry xy + z; X3 eta* = (1, 1, 6); X4 K taken as all of S; X5 (C
sigma)^(3^(k-1)) in place of 3^k.

NOT CHECKED HERE: the hand steps themselves (the valuation argument, the Taylor step, the cube model's m-independence);
levels above k = 5 (m = 1) and k = 7 (m = 2) in X4; AX-L2's sum-of-squares identity (main checked it); B2009's
characters.
"""
import sys

from sympy.combinatorics import Permutation, PermutationGroup

PARTS = ["X1", "X2", "X3", "X4", "X5"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv


def say(text):
    print("DECISIVE: " + text, flush=True)


def v3(n):
    if n == 0:
        return 99
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def maps(M, plant=None):
    def C(p):
        return (p[1], p[2], p[0])

    def s(p):
        return (p[1], p[0], (p[0] * p[1] + (p[2] if plant == "X2" else -p[2])) % M)
    return C, s


def orbit(p0, M, plant=None):
    C, s = maps(M, plant)
    seen, todo = {p0}, [p0]
    while todo:
        p = todo.pop()
        for g in (C, s):
            q = g(p)
            if q not in seen:
                seen.add(q)
                todo.append(q)
    pts = sorted(seen)
    ix = {p: i for i, p in enumerate(pts)}
    return pts, ix, [ix[C(p)] for p in pts], [ix[s(p)] for p in pts]


def f(p, mod):
    x, y, z = p
    return (x * x + y * y + z * z - x * y * z) % mod


def rho_ok(Cp, sp_, n):
    """is C -> omega (2 in Z/6), sigma -> -1 (3 in Z/6) a well-defined character of <C, sigma>?"""
    ident = tuple(range(n))
    label = {ident: 0}
    todo = [ident]
    gens = ((tuple(Cp), 2), (tuple(sp_), 3))
    ok = True
    while todo:
        a = todo.pop()
        for g, val in gens:
            b = tuple(g[i] for i in a)
            v = (label[a] + val) % 6
            if b in label:
                ok = ok and label[b] == v
            else:
                label[b] = v
                todo.append(b)
    return ok, len(label)


def seeds(m, k):
    M = 3 ** k
    return [x for x in range(M) if v3(x) == m]


def classes(m, k, plant=None):
    """orbits through the diagonal seeds of valuation m at level k: list of (seed, pts, ix, Cp, sp)"""
    M = 3 ** k
    done, out = set(), []
    for x in seeds(m, k):
        p0 = (x, x, x)
        if p0 in done:
            continue
        pts, ix, Cp, sp_ = orbit(p0, M, plant)
        done.update(pts)
        out.append((x, pts, ix, Cp, sp_))
    return out


def x1(plant=None, rep=None):
    ok, n_orbits = True, 0
    for m in (1, 2, 3):
        for k in (2 * m + 1, 2 * m + 2):
            M = 3 ** k
            for x0, pts, ix, Cp, sp_ in classes(m, k):
                n_orbits += 1
                fixC = sorted(p for p in pts if p[0] == p[1] == p[2])
                step = 3 ** (k - 2) if plant == "X1" else 3 ** (k - 1)
                want = sorted(((x0 + step * c) % M,) * 3 for c in range(3))
                ok = ok and fixC == want
                ok = ok and not any((p[0] + x0) % 3 ** (2 * m) == 0 for p in pts if p[0] == p[1] == p[2])
                # f constant mod 3^(k+m), computed on the lifts 0 <= x < 3^k
                ok = ok and len({f(p, 3 ** (k + m)) for p in pts}) == 1
    if rep is not None:
        rep["X1"] = {"orbits checked": n_orbits}
    return ok


def group_of(Cp, sp_):
    return PermutationGroup([Permutation(Cp), Permutation(sp_)])


def x2(plant=None, rep=None):
    ok, table = True, {}
    for m in (1, 2, 3):
        for k, want in ((2 * m + 1, (72, 216, 3)), (2 * m + 2, (648, 1944, 3))):
            rows = set()
            for x0, pts, ix, Cp, sp_ in classes(m, k, plant):
                G = group_of(Cp, sp_)
                n, g = len(pts), G.order()
                S = G.stabilizer(ix[(x0, x0, x0)]).order()
                rok, _ = rho_ok(Cp, sp_, n)
                rows.add((n, g, S, rok))
                ok = ok and (n, g, S) == want and rok
            table["m=%d k=%d" % (m, k)] = sorted(rows)
    if rep is not None:
        rep["X2"] = table
    return ok


def x3(plant=None, rep=None):
    ok, n = True, 0
    eta_star = (1, 1, 6) if plant == "X3" else (1, 1, 7)
    for x0, pts, ix, Cp, sp_ in classes(1, 4):
        n += 1
        p0 = (x0, x0, x0)
        fib = {p for p in pts if all((p[i] - x0) % 9 == 0 for i in range(3))}
        sols = set()
        for a in range(9):
            for b in range(9):
                for c in range(9):
                    q = ((x0 + 9 * a) % 81, (x0 + 9 * b) % 81, (x0 + 9 * c) % 81)
                    lift = (x0 + 9 * a, x0 + 9 * b, x0 + 9 * c)
                    if f(lift, 243) == f(p0, 243):
                        sols.add(q)
        star = tuple((x0 + 9 * e) % 81 for e in eta_star)
        ok = ok and len(fib) == 81 and fib == sols and star in fib
    if rep is not None:
        rep["X3"] = {"orbits": n}
    return ok


def x4(plant=None, rep=None):
    out, ok = {}, True
    for x0, m, k in ((3, 1, 5), (9, 2, 7)):
        M, Mb, Mp = 3 ** k, 3 ** (2 * m + 1), 3 ** (k - 1)
        pts, ix, Cp, sp_ = orbit((x0, x0, x0), M)
        bpts, bix, bC, bs = orbit((x0, x0, x0), Mb)
        n, nb = len(pts), len(bpts)
        # the joint action on O_k and O_base (G_k acts faithfully; the base part gives G_k -> G_base)
        proj = [bix[(p[0] % Mb, p[1] % Mb, p[2] % Mb)] for p in pts]
        Cj = Cp + [n + i for i in bC]
        sj = sp_ + [n + i for i in bs]
        G = PermutationGroup([Permutation(Cj), Permutation(sj)])
        S = G.stabilizer(ix[(x0, x0, x0)])
        K = S if plant == "X4" else S.pointwise_stabilizer(list(range(n, n + nb)))
        index = S.order() // K.order()
        # the points of O_k over Fix_C(O_{k-1})
        fixprev = {((x0 + 3 ** (k - 2) * c) % Mp,) * 3 for c in range(3)}
        over = [i for i, p in enumerate(pts) if (p[0] % Mp, p[1] % Mp, p[2] % Mp) in fixprev]
        pointwise = all(all(g.array_form[i] == i for i in over) for g in K.generators)
        # C-invariant K-orbits on O_k
        orbs = [o for o in K.orbits() if min(o) < n]
        Cperm = Cj
        inv = 0
        for o in orbs:
            if {Cperm[i] for i in o} == set(o):
                inv += 1
        out["(%d,%d,%d) k=%d" % (x0, x0, x0, k)] = {"|O|": n, "|S|": S.order(), "|K|": K.order(), "[S:K]": index,
                                                       "points over Fix_C(O_{k-1})": len(over),
                                                       "K fixes them": pointwise, "|O/K|": len(orbs),
                                                       "C-invariant K-orbits": inv}
        ok = ok and index == 3 and pointwise and inv == 3
    if rep is not None:
        rep["X4"] = out
    return ok


def x5(plant=None, rep=None):
    ok = True
    pts, ix, Cp, sp_ = orbit((1, 1, 1), 3)
    G1 = group_of(Cp, sp_)
    rok, nG = rho_ok(Cp, sp_, len(pts))
    C2, s2 = maps(3)
    fixed2 = C2((2, 2, 2)) == (2, 2, 2) and s2((2, 2, 2)) == (2, 2, 2)
    ok = ok and len(pts) == 16 and G1.order() == 18432 and nG == 18432 and rok and fixed2
    triv, sfix = True, True
    for k in (1, 2, 3):
        M = 3 ** k
        C, s = maps(M)

        def Cs(p):
            return C(s(p))
        e = 3 ** (k - 1) if plant == "X5" else 3 ** k
        for x in range(M):
            p0 = (x, x, x)
            if x % 3 == 2 and k >= 2:
                for p in orbit(p0, M)[0]:
                    q = p
                    for _ in range(e):
                        q = Cs(q)
                    triv = triv and q == p
            if x % 3 == 1:
                q = s(C(s(C(s(p0)))))                  # g_0 = sigma C sigma C sigma, applied right to left
                for _ in range(e):
                    q = Cs(q)
                # g_0^-1 = sigma C^-1 sigma C^-1 sigma
                Ci = (lambda p: (p[2], p[0], p[1]))
                q = s(Ci(s(Ci(s(q)))))
                sfix = sfix and q == p0
    ok = ok and triv and sfix
    if rep is not None:
        rep["X5"] = {"|O_1(1,1,1)|": len(pts), "|G_1|": G1.order(), "rho on G_1": rok, "(2,2,2) fixed": fixed2,
                     "(C sigma)^(3^k) trivial (x_0 = 2)": triv, "s* fixes p_0 (x_0 = 1)": sfix}
    return ok


FN = {"X1": x1, "X2": x2, "X3": x3, "X4": x4, "X5": x5}


def run(only, plant=None, rep=None):
    return {p: FN[p](plant, rep) for p in only}


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    res = run(PARTS, None, rep)
    for p in PARTS:
        say("%s %s: %s" % (p, rep[p], res[p]))
    say("VERDICT: the steps recomputed hold (X1-X5): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
