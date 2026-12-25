"""K7, the hostile reader: the symmetries the two computations claim, made again by this reader's own free reduction.

Nothing is imported from the two folders. Their formulas are copied here from their pages as text and tested:

  the first:  tau: a -> a^-1, b -> a b a^-1;  "minus one": a -> b a^-1 b^-1, b -> b a b^-1 a^-1 b^-1;
              tau psi_w psi_w tau = (psi_u psi_u)^-1, u the letters of w (in L and P) read backwards;
              sigma = pi tau with pi the substitutions of the first k letters of u, where u rotated by k letters is w;
              sigma psi psi = (psi psi)^-1 sigma; the table of k and of what sigma exchanges and keeps;
              kappa for the two mirror runs, with names a -> a, b -> a b, a b -> b.
  the second: d = tau, h = "minus one"; d d = 1, d L d = L^-1, d P d = P h, h L = L h, P h P h = 1, h keeps the loop;
              theta = t^-1 d with t the substitutions of the run's first j letters; theta psi psi theta^-1 = (psi psi)^-1;
              the table of j; the two formulas written out; the mirror runs with j = 7.

Then, with numbers (40 digits, no intervals), with this reader's pair A, B (own_holonomy.py): the traces of s(a), s(b), s(a) s(b) are
those of a, b, a b (the symmetry keeps the orientation of N) or their conjugates (it reverses it), for each
symmetry; the second computation says which.

Standard library for the exact part; numpy, mpmath, SnapPy (for the start of the pair) for the last part.
No data. Nothing is compared with a measured value.
"""
import pathlib
import sys
import warnings

warnings.filterwarnings("ignore")
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import own_runs as R  # noqa: E402

OUT = []


def say(s=""):
    OUT.append(s)
    print(s, flush=True)


A, B = R.A, R.B
TAU = (R.inv(A), R.mul(A, B, R.inv(A)))
MINUS = (R.mul(B, R.inv(A), R.inv(B)), R.mul(B, A, R.inv(B), R.inv(A), R.inv(B)))


def power(aut, k):
    cur = R.IDENT
    for _ in range(k):
        cur = R.after(aut, cur)
    return cur


def det(aut):
    m = R.count_matrix(aut)
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def acts(aut):
    act = R.class_action(aut)
    kept = [x for x in ("a", "b", "ab") if act[x] == x]
    moved = [x for x in ("a", "b", "ab") if act[x] != x]
    return act, kept, moved


FIRST_TABLE = {   # run: (k, exchanged, kept), from the first page, section (e)
    "FFLFLFFLL": (1, {"b", "ab"}, "a"),
    "FFFFFLFFL": (5, {"a", "b"}, "ab"),
    "FFFFLLLFLLL": (7, {"a", "ab"}, "b"),
    "FFLLFLFLFLL": (11, {"a", "b"}, "ab"),
    "FFFFLFLFLFL": (9, {"a", "ab"}, "b"),
}
SECOND_TABLE = {  # run: (j, exchanged, kept), from the second page, section (e)
    "FFLFLFFLL": (13, {"b", "ab"}, "a"),
    "LFFLFFFFF": (7, {"a", "ab"}, "b"),
    "FFFFLLLFLLL": (9, {"a", "ab"}, "b"),
    "FFFFLFLFLFL": (9, {"a", "ab"}, "b"),
    "FFLLFLFLFLL": (5, {"a", "b"}, "ab"),
}
SECOND_FORMULAS = {  # theta(a), theta(b) as the second page writes them
    "LFFLFFFFF": ("bAAA", "a" + "bAAA" * 3),
    "FFLLFLFLFLL": ("bAA", "a" + "bAA" * 2),
}
ALL13 = R.PREFERRED
SYMS = {}          # run: list of (label, automorphism), for the floating part


def word(s):
    return tuple({"a": 1, "A": -1, "b": 2, "B": -2}[ch] for ch in s)


def main():
    ok = True
    L, P = R.S_L, R.S_P
    loop = R.LOOP
    # the second's identities between the letters
    e = [("d d = 1", R.after(TAU, TAU) == R.IDENT),
         ("d L d = L^-1", R.chain(TAU, L, TAU) == R.S_L_INV),
         ("d P d = P h", R.chain(TAU, P, TAU) == R.after(P, MINUS)),
         ("h L = L h", R.after(MINUS, L) == R.after(L, MINUS)),
         ("P h P h = 1", R.chain(P, MINUS, P, MINUS) == R.IDENT),
         ("h keeps the loop", R.apply(MINUS, loop) == loop)]
    for name, val in e:
        say("the second's identity %s: %s" % (name, val))
        ok &= val
    say()

    # on all 13 runs: tau reverses, minus one commutes, both keep the classes
    n_tau = n_minus = 0
    for r in ALL13:
        lets = R.letters(r)
        psi = R.psi_of(lets)
        psi2 = R.after(psi, psi)
        rev_inv = R.psi_inverse_of(lets[::-1])
        n_tau += R.chain(TAU, psi2, TAU) == R.after(rev_inv, rev_inv)
        n_minus += R.after(MINUS, psi2) == R.after(psi2, MINUS)
        ok &= R.chain(TAU, psi, TAU) == R.after(rev_inv, MINUS)        # the second's d psi d = rev^-1 h
    say("tau psi psi tau = (psi_u psi_u)^-1 for the reversed letters u, exactly: on %d of 13 runs" % n_tau)
    say("d psi d = rev^-1 h exactly: on 13 of 13: %s" % ok)
    say("minus one commutes with psi psi exactly: on %d of 13 runs; it keeps each class: %s; tau keeps each class: %s"
        % (n_minus, acts(MINUS)[1] == ["a", "b", "ab"], acts(TAU)[1] == ["a", "b", "ab"]))
    ok &= n_tau == 13 and n_minus == 13
    say()

    say("THE FIRST: sigma = pi tau, pi the substitutions of the first k letters of the reversed word u")
    for r, (k, exch, kept) in FIRST_TABLE.items():
        lets = R.letters(r)
        u = lets[::-1]
        rot_ok = u[k:] + u[:k] == lets
        psi = R.psi_of(lets)
        psi2 = R.after(psi, psi)
        psii = R.psi_inverse_of(lets)
        psi2i = R.after(psii, psii)
        sigma = R.after(R.psi_of(u[:k]), TAU)
        holds = R.after(sigma, psi2) == R.after(psi2i, sigma)
        act, kp, mv = acts(sigma)
        say("%-12s k = %2d: u rotated by k letters is the run: %s; sigma psi psi = (psi psi)^-1 sigma exactly: %s; exchanges %s, keeps %s; as the page says: %s; determinant %+d"
            % (r, k, rot_ok, holds, " ".join(mv), " ".join(kp), set(mv) == exch and kp == [kept], det(sigma)))
        ok &= rot_ok and holds and set(mv) == exch and kp == [kept]
        SYMS.setdefault(r, []).append(("the first's sigma", sigma))
    r1, r2 = "FFFLFLLLFLL", "FFFLLFLLLFL"
    for x, y in ((r1, r2), (r2, r1)):
        lx, ly = R.letters(x), R.letters(y)
        u = lx[::-1]
        ks = [k for k in range(len(u)) if u[k:] + u[:k] == ly]
        psi = R.psi_of(lx)
        psii = R.psi_inverse_of(ly)
        res = []
        for k in ks:
            kappa = R.after(R.psi_of(u[:k]), TAU)
            res.append((k, R.after(kappa, R.after(psi, psi)) == R.after(R.after(psii, psii), kappa), acts(kappa)[0]))
        say("%s -> %s: rotation by %s letters; kappa psi_w psi_w = (psi_w' psi_w')^-1 kappa exactly: %s; names a -> %s, b -> %s, ab -> %s"
            % (x, y, " ".join(str(k) for k, _, _ in res), all(h for _, h, _ in res), res[0][2]["a"], res[0][2]["b"], res[0][2]["ab"]))
        ok &= all(h for _, h, _ in res) and res[0][0] == 9 and res[0][2] == {"a": "a", "b": "ab", "ab": "b"}
    say()

    say("THE SECOND: theta = t^-1 d, t the substitutions of the run's first j letters")
    for r, (j, exch, kept) in SECOND_TABLE.items():
        lets = R.letters(r)
        psi = R.psi_of(lets)
        psi2 = R.after(psi, psi)
        psii = R.psi_inverse_of(lets)
        psi2i = R.after(psii, psii)
        rot_ok = lets[j:] + lets[:j] == lets[::-1]
        theta = R.after(R.psi_inverse_of(lets[:j]), TAU)
        holds = R.after(theta, psi2) == R.after(psi2i, theta)
        act, kp, mv = acts(theta)
        extra = ""
        if r in SECOND_FORMULAS:
            fa, fb = SECOND_FORMULAS[r]
            extra = "; theta(a), theta(b) are the words the page writes: %s" % (theta == (R.red(word(fa)), R.red(word(fb))))
            ok &= theta == (R.red(word(fa)), R.red(word(fb)))
        say("%-12s j = %2d of %d: the run rotated by j letters is its reverse: %s; theta psi psi = (psi psi)^-1 theta exactly: %s; exchanges %s, keeps %s; as the page says: %s; determinant %+d%s"
            % (r, j, len(lets), rot_ok, holds, " ".join(mv), " ".join(kp), set(mv) == exch and kp == [kept], det(theta), extra))
        ok &= rot_ok and holds and set(mv) == exch and kp == [kept]
        SYMS.setdefault(r, []).append(("the second's theta", theta))
    lets1, lets2 = R.letters(r1), R.letters(r2)
    theta = R.after(R.psi_inverse_of(lets2[:7]), TAU)
    p1, p2i = R.psi_of(lets1), R.psi_inverse_of(lets2)
    holds = R.after(theta, R.after(p1, p1)) == R.after(R.after(p2i, p2i), theta)
    act = acts(theta)[0]
    say("%s -> %s, j = 7: theta psi_1 psi_1 = (psi_2 psi_2)^-1 theta exactly: %s; names a -> %s, b -> %s, ab -> %s"
        % (r1, r2, holds, act["a"], act["b"], act["ab"]))
    ok &= holds and act == {"a": "a", "b": "ab", "ab": "b"}
    say()

    # the roots
    for r, rt in (("LLFLLFLLF", "LLF"), ("FFFFFFFFF", "F"), ("FLLFLLFLL", "FLL")):
        rho = R.psi_of(R.letters(rt))
        psi = R.psi_of(R.letters(r))
        act = acts(rho)[0]
        say("%s: the root %s commutes with psi exactly: %s; a -> %s, b -> %s, ab -> %s; determinant %+d"
            % (r, rt, R.after(rho, psi) == R.after(psi, rho), act["a"], act["b"], act["ab"], det(rho)))
        ok &= R.after(rho, psi) == R.after(psi, rho) and act == {"a": "b", "b": "ab", "ab": "a"}
        SYMS.setdefault(r, []).append(("the root", rho))
    say()
    say("ALL EXACT CHECKS HOLD: %s" % ok)
    say()

    # the part with numbers: what each symmetry does to the traces
    import own_holonomy as H

    import mpmath as mp

    def mat(w, a, b):
        table = {1: a, -1: a ** -1, 2: b, -2: b ** -1}
        out = mp.eye(2)
        for x in w:
            out = out * table[x]
        return out

    def tr(m):
        return m[0, 0] + m[1, 1]

    say("With this reader's pair A, B at 40 digits: the traces of s(a), s(b), s(a) s(b) against those of a, b, a b")
    ok2 = True
    for r in ["LLFLLFLLF", "FFFFFFFFF", "FFLFLFFLL", "LFFLFFFFF", "FFFFFLFFL", "FFFFLLLFLLL", "FFLLFLFLFLL", "FFFFLFLFLFL"]:
        got = H.refined(r)
        a, b = got[7], got[8]
        base = [tr(a), tr(b), tr(a * b)]
        for label, s in SYMS.get(r, []):
            sa, sb = mat(s[0], a, b), mat(s[1], a, b)
            new = [tr(sa), tr(sb), tr(sa * sb)]
            # the relators stay relators
            wa, wb = H.psi_eval(H.letters(r) * 2, sa, sb, mul=lambda x, y: x * y)
            rel = max(max(abs(wa[i, j] - sa[i, j]), abs(wb[i, j] - sb[i, j])) for i in range(2) for j in range(2))

            def close(x, y):
                # up to the sign of the lift of each generator
                return any(max(abs(x[0] * e1 - y[0]), abs(x[1] * e2 - y[1]), abs(x[2] * e1 * e2 - y[2])) < mp.mpf(10) ** -25
                           for e1 in (1, -1) for e2 in (1, -1))
            same, mirror = close(new, base), close(new, [mp.conj(t) for t in base])
            verdict = "the same traces (keeps the orientation)" if same and not mirror else \
                      "the conjugate traces (reverses the orientation)" if mirror and not same else "NEITHER"
            expect = "keeps" if det(s) == -1 else "reverses"
            if label == "the root":
                expect = "reverses"
            fits = (expect == "keeps") == (same and not mirror)
            say("%-12s %-20s determinant %+d: %s to 1e-25; the relators stay relators to 1e-25: %s; as the second page's rule by the determinant says: %s"
                % (r, label, det(s), verdict, rel < mp.mpf(10) ** -25, fits))
            ok2 &= verdict != "NEITHER" and rel < mp.mpf(10) ** -25 and fits
    say()
    say("ALL CHECKS WITH NUMBERS HOLD: %s" % ok2)
    (HERE / "own_claims_out.txt").write_text("\n".join(OUT) + "\n")
    return 0 if ok and ok2 else 1


if __name__ == "__main__":
    sys.exit(main())
