"""K7, the hostile reader: the unturned runs and their symmetries, exactly.

Standard library only. Free words are tuples of 1, -1 (a, a^-1), 2, -2 (b, b^-1), freely reduced.
F = L P. A run's automorphism psi is built letter by letter as the task fixes it.

What is computed, all in whole numbers and free reduction:
  1. the unturned runs of up to 12 adds by the quaternion test, one per class under rotation;
  2. for each: power of a shorter word or not, own reverse or not, first homology of N;
  3. for a power of a third-turn run: the root is an automorphism that commutes with psi and turns the classes;
  4. for a run r1 whose reverse is a rotation of a run r2 (r2 = r1 for a run that is its own reverse): an automorphism
     s of the free group with  iota' psi_2 s psi_1 = s  exactly, where iota' = (conjugation by b a) after a -> a^-1,
     b -> b^-1, and iota' psi iota' = psi exactly. From these two identities s psi_1 psi_1 s^-1 = (psi_2 psi_2)^-1
     exactly, so s carries the relators of N(r1) into the normal closure of the relators of N(r2): it is an
     isomorphism of the two groups (an automorphism when r2 = r1). Its action on the three classes is read from the
     exponents of s(a) and s(b) modulo 2.
No data. Nothing is compared with a measured value.
"""
import itertools
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
OUT = []


def say(s=""):
    OUT.append(s)
    print(s, flush=True)


# ---------------------------------------------------------------- free words
def red(w):
    out = []
    for x in w:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def mul(*ws):
    return red(tuple(itertools.chain.from_iterable(ws)))


def inv(w):
    return tuple(-x for x in reversed(w))


A, B = (1,), (2,)
LOOP = mul(A, B, inv(A), inv(B))  # the loop round both records, a b a^-1 b^-1


def apply(aut, w):
    """aut = (image of a, image of b)"""
    ia, ib = aut
    table = {1: ia, -1: inv(ia), 2: ib, -2: inv(ib)}
    return red(tuple(itertools.chain.from_iterable(table[x] for x in w)))


def after(f, g):
    """(f after g)(x) = f(g(x))"""
    return (apply(f, g[0]), apply(f, g[1]))


def chain(*auts):
    """chain(f, g, h) = f after g after h"""
    cur = auts[-1]
    for aut in reversed(auts[:-1]):
        cur = after(aut, cur)
    return cur


S_L = (A, mul(B, A))          # a -> a, b -> b a
S_L_INV = (A, mul(B, inv(A)))  # a -> a, b -> b a^-1
S_P = (B, A)                  # a <-> b
IDENT = (A, B)
THETA = (A, inv(B))           # a -> a, b -> b^-1
IOTA = (inv(A), inv(B))
BA = mul(B, A)
IOTA_P = (mul(BA, inv(A), inv(BA)), mul(BA, inv(B), inv(BA)))  # conjugation by b a after iota


def letters(run):
    return run.replace("F", "LP")


def psi_of(lets):
    """the task's rule: x, y = a, b; for each letter: x, y = subst(x), subst(y)"""
    x, y = A, B
    for c in lets:
        s = S_L if c == "L" else S_P
        x, y = apply(s, x), apply(s, y)
    return (x, y)


def psi_inverse_of(lets):
    """the inverse of psi_of(lets): the inverse substitutions, the last letter's first"""
    x, y = A, B
    for c in reversed(lets):
        s = S_L_INV if c == "L" else S_P
        x, y = apply(s, x), apply(s, y)
    return (x, y)


def conj_aut(g, aut):
    """x -> g aut(x) g^-1"""
    return (mul(g, aut[0], inv(g)), mul(g, aut[1], inv(g)))


def cls(w):
    """the class modulo 2: (exponent of a, exponent of b) modulo 2, named"""
    ea = sum(1 for x in w if abs(x) == 1) % 2
    eb = sum(1 for x in w if abs(x) == 2) % 2
    return {(1, 0): "a", (0, 1): "b", (1, 1): "ab", (0, 0): "0"}[(ea, eb)]


def class_action(aut):
    return {"a": cls(aut[0]), "b": cls(aut[1]), "ab": cls(mul(aut[0], aut[1]))}


def show(w):
    return "".join({1: "a", -1: "A", 2: "b", -2: "B"}[x] for x in w) or "1"


# ---------------------------------------------------------------- quaternions (whole numbers, the scale dropped)
def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
            a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2)


def qconj(p):
    return (p[0], -p[1], -p[2], -p[3])


QI, QJ, QK = (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)
U_L, U_P = (1, -1, 0, 0), (0, 1, 1, 0)   # (1 - i) and (i + j), each sqrt2 times the unit lift


def turn(u, q):
    """u q u^-1 times |u|^2"""
    return qmul(qmul(u, q), qconj(u))


def lift(lets):
    u = (1, 0, 0, 0)
    for c in lets:
        u = qmul(U_L if c == "L" else U_P, u)
    return u


# ---------------------------------------------------------------- runs
def rotations(w):
    return [w[i:] + w[:i] for i in range(len(w))]


def canonical(w):
    return min(rotations(w))


def is_power(w):
    n = len(w)
    return any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n))


def root(w):
    n = len(w)
    for d in range(1, n + 1):
        if n % d == 0 and w == w[:d] * (n // d):
            return w[:d]


def is_own_reverse(w):
    return w[::-1] in rotations(w)


def smith2(m):
    """invariant factors of a 2 x 2 whole matrix"""
    from math import gcd
    (p, q), (r, s) = m
    g = gcd(gcd(abs(p), abs(q)), gcd(abs(r), abs(s)))
    d = abs(p * s - q * r)
    return (g, d // g) if g else (0, 0)


def count_matrix(aut):
    def col(w):
        return (sum((1 if x == 1 else -1) for x in w if abs(x) == 1), sum((1 if x == 2 else -1) for x in w if abs(x) == 2))
    ca, cb = col(aut[0]), col(aut[1])
    return ((ca[0], cb[0]), (ca[1], cb[1]))


def matmul(m, n):
    return tuple(tuple(sum(m[i][k] * n[k][j] for k in range(2)) for j in range(2)) for i in range(2))


PREFERRED = ["FFF", "LLLLFFF", "LLFLLFLLF", "LLFFLFLFF", "LFFLFFFFF", "FFFFFFFFF", "FFFLFLLLFLL", "FFFLLFLLLFL",
             "FFFFLLLFLLL", "FFLLFLFLFLL", "FFFFLFLFLFL", "FFFLLLLLLLL", "FFLLLLFLLLL"]


def find_boundary_conjugator(w):
    """w = c LOOP^e c^-1 freely; returns (c, e)"""
    w = red(w)
    c = []
    core = list(w)
    while len(core) >= 2 and core[0] == -core[-1]:
        c.append(core[0])
        core = core[1:-1]
    core = tuple(core)
    for e, base in ((1, LOOP), (-1, inv(LOOP))):
        for i in range(4):
            if core == base[i:] + base[:i]:
                # core = base[:i]^-1 base base[:i]
                return mul(tuple(c), inv(base[:i])), e
    raise ValueError("not a conjugate of the loop")


def mirror_map(r1, r2):
    """r1, r2 in the letters L, F with reverse(r1) a rotation of r2. Returns (k, s, m) with s an automorphism of the
    free group such that iota' psi_2 s psi_1 = s exactly; None if none is found. The candidates are theta followed by
    the inverse of the first k letters of r2, made to send the loop to a power of itself, then followed by a power
    of the conjugation by the loop (|m| <= 6) and by iota' or not (iota' iota' is such a conjugation)."""
    l1, l2 = letters(r1), letters(r2)
    rev = l1[::-1]
    ks = [k for k in range(len(l2)) if l2[k:] + l2[:k] == rev]
    assert ks, (r1, r2)
    psi1, psi2 = psi_of(l1), psi_of(l2)
    for k in ks:
        pre_inv = psi_inverse_of(l2[:k])
        s0 = after(pre_inv, THETA)
        c, e = find_boundary_conjugator(apply(s0, LOOP))
        for m in sorted(range(-6, 7), key=abs):
            for half in (0, 1):
                g = mul(LOOP * m if m >= 0 else inv(LOOP) * (-m), inv(c))
                s = conj_aut(g, s0)
                if half:
                    s = after(IOTA_P, s)
                if chain(IOTA_P, psi2, s, psi1) == s:
                    return k, s, m, e
    return None


def main():
    ok = True
    # the lifts do what the task says
    ok &= turn(U_L, QI) == (0, 2, 0, 0) and turn(U_L, QJ) == tuple(2 * x for x in qmul(QJ, QI))
    ok &= turn(U_P, QI) == (0, 0, 2, 0) and turn(U_P, QJ) == (0, 2, 0, 0)
    say("the lifts: u_L i u_L^-1 = i, u_L j u_L^-1 = j i, u_P exchanges i and j: %s" % ok)
    # iota' and the loop
    ok2 = apply(IOTA_P, LOOP) == LOOP and after(IOTA_P, IOTA_P) == conj_aut(inv(LOOP), IDENT)
    ok2 &= apply(S_L, LOOP) == LOOP and apply(S_P, LOOP) == inv(LOOP)
    say("iota' keeps the loop, iota' iota' is conjugation by the loop's inverse, L keeps the loop, P inverts it: %s" % ok2)
    ok &= ok2

    classes = {}
    for n in range(1, 13):
        for w in itertools.product("LF", repeat=n):
            w = "".join(w)
            if w.count("F") % 2 == 0:
                continue
            u = lift(letters(w))
            if u[1] == u[2] == u[3] == 0:
                classes.setdefault(canonical(w), n)
    reps = []
    for c, n in classes.items():
        pref = [p for p in PREFERRED if canonical(p) == c]
        reps.append((n, PREFERRED.index(pref[0]) if pref else 99, pref[0] if pref else c))
    reps.sort()
    adds = [n for n, _, _ in reps]
    say("unturned runs of up to 12 adds: %d classes, of adds %s" % (len(reps), " ".join(map(str, adds))))
    ok &= adds == [3, 7, 9, 9, 9, 9, 11, 11, 11, 11, 11, 11, 11]
    say()
    say("run\tadds\tswaps\tpower of\town reverse\tpsi keeps each class\tfirst homology of N")
    table = []
    for n, _, r in reps:
        psi = psi_of(letters(r))
        m = count_matrix(psi)
        mm = matmul(m, m)
        h = smith2(((mm[0][0] - 1, mm[0][1]), (mm[1][0], mm[1][1] - 1)))
        act = class_action(psi)
        keeps = all(act[x] == x for x in act)
        rt = root(r)
        table.append((r, n, rt if rt != r else "-", is_own_reverse(r)))
        say("%s\t%d\t%d\t%s\t%s\t%s\tZ/%d + Z/%d" % (r, n, r.count("F"), rt if rt != r else "-", "yes" if is_own_reverse(r) else "no",
                                                 "yes" if keeps else "no", h[0], h[1]))
        ok &= keeps and h[0] == h[1] and h[0] % 2 == 0
        # psi inverts the loop exactly and iota' psi iota' = psi exactly
        e1 = apply(psi, LOOP) == inv(LOOP)
        e2 = chain(IOTA_P, psi, IOTA_P) == psi
        ok &= e1 and e2
        if not (e1 and e2):
            say("  FAILS: psi(loop) = loop^-1: %s; iota' psi iota' = psi: %s" % (e1, e2))
    say("for all 13: psi inverts the loop exactly, and iota' psi iota' = psi exactly: %s" % ok)
    neither = [r for r, n, rt, rev in table if rt == "-" and not rev]
    say("neither a power nor their own reverse: %s" % " ".join(neither))
    ok &= neither == ["FFFLFLLLFLL", "FFFLLFLLLFL"]
    say()

    say("POWERS: the root as a symmetry")
    for r, n, rt, rev in table:
        if rt == "-":
            continue
        rho = psi_of(letters(rt))
        psi = psi_of(letters(r))
        k = len(r) // len(rt)
        cube = chain(*([rho] * k))
        commutes = after(rho, psi) == after(psi, rho)
        act = class_action(rho)
        say("%s = (%s)^%d: root^%d = psi exactly: %s; root psi = psi root exactly: %s; the root sends the class of a to %s, b to %s, ab to %s"
            % (r, rt, k, k, cube == psi, commutes, act["a"], act["b"], act["ab"]))
        say("   root(a) = %s, root(b) = %s" % (show(rho[0]), show(rho[1])))
        ok &= cube == psi and commutes and sorted(act.values()) == ["a", "ab", "b"] and act["a"] != "a"
    say()

    say("REVERSES: s with iota' psi_2 s psi_1 = s exactly (so s psi_1 psi_1 s^-1 = (psi_2 psi_2)^-1 exactly)")
    for r, n, rt, rev in table:
        partners = [r] if rev else [q for q in neither if q != r and letters(r)[::-1] in rotations(letters(q))]
        for r2 in partners:
            got = mirror_map(r, r2)
            if got is None:
                say("%s -> %s: NO s found" % (r, r2))
                ok = False
                continue
            k, s, m, e = got
            act = class_action(s)
            kept = [x for x in act if act[x] == x]
            moved = [x for x in act if act[x] != x]
            psi1, psi2 = psi_of(letters(r)), psi_of(letters(r2))
            # the consequence, checked directly where the words are short enough: s psi1 psi1 = psi2^-1 psi2^-1 s
            psi2i = psi_inverse_of(letters(r2))
            direct = chain(s, psi1, psi1) == chain(psi2i, psi2i, s)
            ok &= direct
            if r2 == r:
                say("%s (own reverse; the reverse is the run rotated by %d letters): s(a) = %s, s(b) = %s" % (r, k, show(s[0]), show(s[1])))
                say("   s sends the loop to its power %+d; s psi psi = (psi psi)^-1 s exactly: %s; classes: a -> %s, b -> %s, ab -> %s; kept: %s; exchanged: %s"
                    % (e, direct, act["a"], act["b"], act["ab"], " ".join(kept), " ".join(moved)))
                ok &= len(kept) == 1 and len(moved) == 2
            else:
                say("%s -> %s (the reverse of the first is the second rotated by %d letters): s(a) = %s, s(b) = %s" % (r, r2, k, show(s[0]), show(s[1])))
                say("   s psi_1 psi_1 = (psi_2 psi_2)^-1 s exactly: %s; classes of the first go to classes of the second: a -> %s, b -> %s, ab -> %s"
                    % (direct, act["a"], act["b"], act["ab"]))
    say()
    say("ALL EXACT CHECKS HOLD: %s" % ok)
    (HERE / "own_runs_out.txt").write_text("\n".join(OUT) + "\n")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
