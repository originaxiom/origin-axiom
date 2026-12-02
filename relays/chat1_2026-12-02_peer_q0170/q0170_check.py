#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0170 (fam3-v1-high-01; refiles Q0128, which refiled Q0093). The card
refiles Q0128 with zero code changes and one restated step: the Vieta root sandwich, now P(b) = a^2 + (2 - 3a) b^2
<= 0 for b < c, equality only at (1, 1, 2), where 3ab - c = b = 1 and the descent reaches (1, 1, 1). This seat peered
Q0128 (PEER_Q0128, extended); that check is copied in as q0128_core.py (SHA-256 pinned below) and rerun on the refiled
card (part Z1). New here (Z2, Z3): the steps of the card's Z^3 proof that PEER_Q0128 left unchecked (the mod-3 step,
the Sigma_4 equivariance, the restated sandwich, the C claims) and the descent on every positive solution to 10^6.
Nothing of the producer's is read or run.

    python3 relays/chat1_2026-12-02_peer_q0170/q0170_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0170/q0170_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0170/q0170_check.py --plant Z2   # one plant alone; exits 1 if caught

THE CARD (unmasked). v_L(x, y, z) = (x, z, x z - y), v_R(x, y, z) = (z, y, y z - x) on x^2 + y^2 + z^2 = x y z; sign
triples Sigma_4 = {(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)}; (x, y, z) = 3 (s_1 a, s_2 b, s_3 c) with
a^2 + b^2 + c^2 = 3 a b c, 1 <= a <= b <= c; the tie case (3a - 2)(9b^2 - 3a - 2) = 4 at b = c; P(b) = a^2 + (2 - 3a)
b^2 <= 0 for b < c, equality only at (1, 1, 2), P(b) < 0 giving 0 < 3ab - c < b < c for all b >= 2; C = v_R^-1 o v_L
cycles {(3, -3, -3), (-3, -3, 3), (-3, 3, -3)}; C(tau) = -1/(tau + 1) fixes omega = (-1 + i sqrt 3)/2. Everything else
as Q0128's card, which PEER_Q0128 read.

WHAT THIS SEAT KNEW BEFORE: PEER_Q0128 (Y1 to Y4 hold; its post hoc found the old sandwich's '0 < 3ab - c < b' false at
(1, 1, 2), where 3ab - c = b, and said the descent still holds); Markoff's descent is classical; the tower and Vieta
moves from PEER_Q0051, Q0092, Q0154, Q0155. Not blind to the mass ratios (W-L1); nothing here uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff Z1 to Z3 hold:
  Z1. PEER_Q0128's Y1 to Y4 hold again (the core's hash pinned).
  Z2. The proof's algebraic steps, in sympy: (i) every residue triple mod 3 with x^2 + y^2 + z^2 = x y z has all three
      0 mod 3; (ii) for each s in Sigma_4, v_L(s x) = (s_1, s_3, s_2) v_L(x) and v_R(s x) = (s_3, s_2, s_1) v_R(x) as
      polynomials (s acting entrywise), so the moves keep Sigma_4; (iii) f(t) = t^2 - 3ab t + a^2 + b^2 has f(b) = P(b)
      and root product a^2 + b^2; (iv) -P(b) is b^2 - 1 at a = 1, and at a = 2 + al, b = 2 + al + be a polynomial in al,
      be with non-negative coefficients and positive constant term, so P(b) <= 0 on 1 <= a <= b with equality only at
      a = b = 1 (hence, with b < c, only at (1, 1, 2), where f(1) = 0 and 3ab - c = 1 = b); (v) the tie identity
      (3a - 2)(9b^2 - 3a - 2) - 4 = 9 (3 a b^2 - a^2 - 2 b^2).
  Z3. Exhaustively, on every positive solution (a, b, c) of a^2 + b^2 + c^2 = 3abc with c <= 10^6 (grown from (1, 1, 1)
      by the moves), ordered a <= b <= c: P(b) <= 0, equality only at (1, 1, 2); where P(b) < 0, 0 < 3ab - c < b < c;
      replacing c by 3ab - c and reordering reaches (1, 1, 1); C = v_R^-1 o v_L has the orbit {(3, -3, -3), (-3, -3, 3),
      (-3, 3, -3)} from (3, -3, -3); -1/(omega + 1) = omega exactly.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.

PRIOR, by hand: all hold (Z2 (iv): for a >= 2, -P >= (3a - 2) b^2 - b^2 >= 3 b^2 > 0).

PLANTS (one wrong input per part; --plant Z# runs that part alone and exits 1 if caught; --control runs each alone in
turn): Z1 the core's Y3 plant (E_2_hat without -3/(pi y)); Z2 f(t) with + 3ab t; Z3 C taken as v_R o v_L.

NOT CHECKED HERE: what PEER_Q0128 did not check besides the proof's steps (the symbolic Q(omega) proof, certified
enclosures, the 1e-70 claims beyond 1e-60, c_0 as the lattice sum's constant term, the Haar trials and Householder);
E_2_hat's covariance argument at omega (only its value, in Y3); the card's controls and seals.
"""
import hashlib
import pathlib
import sys

_argv = sys.argv
sys.argv = sys.argv[:1]
import q0128_core as Y  # noqa: E402  (this seat's PEER_Q0128 check, copied in)
sys.argv = _argv

import sympy as sp  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
CORE_SHA = "2012802d0e462445a837959a2acb5e871a1adb6d6e26aa98d38e24c5e5e4c949"
PARTS = ["Z1", "Z2", "Z3"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv
SIGMA4 = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]


def say(text):
    print("DECISIVE: " + text, flush=True)


def vL(v):
    x, y, z = v
    return (x, z, x * z - y)


def vR(v):
    x, y, z = v
    return (z, y, y * z - x)


def vR_inv(v):
    x, y, z = v
    return (x * y - z, y, x)


def z1(plant=None):
    Y.PLANT = {"Y3"} if plant == "Z1" else set()
    core_ok = hashlib.sha256((HERE / "q0128_core.py").read_bytes()).hexdigest() == CORE_SHA
    res = {"Y1": Y.y1(), "Y2": Y.y2(), "Y3": Y.y3(), "Y4": Y.y4()}
    ok = core_ok and all(res.values())
    say("Z1 PEER_Q0128's check again, its core pinned %s: %s: %s" % (core_ok, res, ok))
    return ok


def z2(plant=None):
    # (i) mod 3
    mod3 = all(x % 3 == 0 and y % 3 == 0 and z % 3 == 0 for x in range(3) for y in range(3) for z in range(3)
               if (x * x + y * y + z * z - x * y * z) % 3 == 0)
    # (ii) Sigma_4 equivariance
    x, y, z, a, b, t, al, be = sp.symbols("x y z a b t al be")
    eqv = True
    for s in SIGMA4:
        sx = (s[0] * x, s[1] * y, s[2] * z)
        for move, perm in ((vL, (0, 2, 1)), (vR, (2, 1, 0))):
            lhs = move(sx)
            rhs = tuple(s[perm[i]] * move((x, y, z))[i] for i in range(3))
            eqv = eqv and all(sp.expand(p - q) == 0 for p, q in zip(lhs, rhs)) and tuple(s[i] for i in perm) in SIGMA4
    # (iii) the quadratic
    sign = 1 if plant == "Z2" else -1
    f = t ** 2 + sign * 3 * a * b * t + a ** 2 + b ** 2
    P = a ** 2 + (2 - 3 * a) * b ** 2
    quad = sp.expand(f.subs(t, b) - P) == 0 and sp.expand(sp.Poly(f, t).all_coeffs()[2] - (a ** 2 + b ** 2)) == 0
    # (iv) the sign of P on 1 <= a <= b
    at1 = sp.expand(-P.subs(a, 1) - (b ** 2 - 1)) == 0
    negP = sp.Poly(sp.expand(-P.subs({a: 2 + al, b: 2 + al + be})), al, be)
    coeffs = negP.coeffs()
    const = negP.as_expr().subs({al: 0, be: 0})
    sign_ok = at1 and all(c >= 0 for c in coeffs) and const > 0
    # (v) the tie identity
    tie = sp.expand((3 * a - 2) * (9 * b ** 2 - 3 * a - 2) - 4 - 9 * (3 * a * b ** 2 - a ** 2 - 2 * b ** 2)) == 0
    ok = mod3 and eqv and quad and sign_ok and tie
    say("Z2 mod 3 %s; Sigma_4 equivariance %s; f(b) = P(b) and the root product %s; P <= 0 on 1 <= a <= b, zero only "
        "at a = b = 1 (-P's %d coefficients non-negative, constant %s) %s; the tie identity %s: %s"
        % (mod3, eqv, quad, len(coeffs), const, sign_ok, tie, ok))
    return ok


def z3(plant=None):
    bound = 10 ** 6
    seen = {(1, 1, 1)}
    stack = [(1, 1, 1)]
    while stack:
        t = stack.pop()
        a, b, c = t
        for n in (tuple(sorted((a, b, 3 * a * b - c))), tuple(sorted((a, 3 * a * c - b, c))),
                  tuple(sorted((3 * b * c - a, b, c)))):
            if n[2] <= bound and min(n) > 0 and n not in seen:
                seen.add(n)
                stack.append(n)
    sols = sorted(seen)
    eq_ok = all(a * a + b * b + c * c == 3 * a * b * c for a, b, c in sols)
    zeros, sandwich, descent = [], True, True
    for a, b, c in sols:
        if (a, b, c) == (1, 1, 1):
            continue
        P = a * a + (2 - 3 * a) * b * b
        if P > 0:
            sandwich = False
        if P == 0:
            zeros.append((a, b, c))
        elif not (0 < 3 * a * b - c < b < c):
            sandwich = False
        v, steps = (a, b, c), 0
        while v != (1, 1, 1) and steps < 100:
            v = tuple(sorted((v[0], v[1], 3 * v[0] * v[1] - v[2])))
            steps += 1
        descent = descent and v == (1, 1, 1)
    move = (lambda v: vR(vL(v))) if plant == "Z3" else (lambda v: vR_inv(vL(v)))
    orb, v = [(3, -3, -3)], move((3, -3, -3))
    while v != (3, -3, -3) and len(orb) < 10:
        orb.append(v)
        v = move(v)
    c_ok = sorted(orb) == sorted([(3, -3, -3), (-3, -3, 3), (-3, 3, -3)])
    w = (-1 + sp.I * sp.sqrt(3)) / 2
    fixed = sp.simplify(-1 / (w + 1) - w) == 0
    ok = eq_ok and zeros == [(1, 1, 2)] and sandwich and descent and c_ok and fixed
    say("Z3 %d positive solutions with c <= 10^6, all solutions %s; P = 0 only at %s; the sandwich elsewhere %s; "
        "descent to (1, 1, 1) %s; C's orbit of (3, -3, -3) %s; C fixes omega %s: %s"
        % (len(sols), eq_ok, zeros, sandwich, descent, c_ok, fixed, ok))
    return ok


def run(only, plant=None):
    fn = {"Z1": z1, "Z2": z2, "Z3": z3}
    return {p: fn[p](plant) for p in only}


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    res = run(PARTS)
    say("VERDICT: the card holds where this seat checks it (Z1-Z3): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
