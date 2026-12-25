"""Certificates that a a and b b commute in Gamma(run, n) for F (n = 3), LF (n = 2), FFF (n = 1), and that a^6 and b^6
commute in Gamma(LLLLLF, 2) (standard library only; exact).  Writes certificates_out.txt, which decisive.py checks by
free reduction alone.

What a certificate is.  In Gamma(run, n) the relators T x T^-1 = psi(x) give T^k w T^-k = psi^k(w) for every word w in
a, b, and T^(2n) = 1 then gives  w = Psi(w),  Psi = psi^(2n).  So for every word w in a, b the word
        rel(w) = w^-1 Psi(w)
is 1 in Gamma(run, n).  A certificate for a target word W in a, b is a list of triples (g, w, e), g and w words in
a, b and e = +1 or -1, such that the product of the words  g rel(w)^e g^-1  is W after free reduction.  Then W = 1 in
Gamma(run, n).

Words are written with a, b for the letters and A, B for their inverses.

How they were found (by hand, then made by this script with a small algebra of words known to be 1):
  LF, n = 2 (psi: a -> b, b -> a b b).  With x_k = psi^k(a):  Psi(b) = x_3 x_4 x_4 and x_4 = Psi(a), so
     b = x_3 a a,  that is  (a b b)^2 a a = 1.   [L1]
     So a a is the inverse of a square of u = a b b, and commutes with u, hence with b b = a^-1 u.
  F, n = 3 and FFF, n = 1 (the same Psi: a -> psi_F^6(a)).  With x_k = psi_F^k(a): Psi(a) = x_4 x_5, Psi(b) = x_5 Psi(a).
     So x_5 a = b [E1] and then x_4 b a^-1 = a, which reads b b a b b = a [E2]; E1 with E2 gives b a a b^-1 = a^-2 [E4];
     so b b commutes with a a.
  LLLLLF, n = 2 (psi: a -> b, b -> a b^6): as for LF with 6 in the place of 2:  (a b^6)^6 a^6 = 1.
"""
import pathlib
import sys

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import runs                                                                                   # noqa: E402

A, B = runs.A, runs.B
LETTER = {A: "a", -A: "A", B: "b", -B: "B"}
CODE = {v: k for k, v in LETTER.items()}


def text(word):
    return "".join(LETTER[g] for g in word) if word else "1"


def parse(s):
    return () if s == "1" else tuple(CODE[c] for c in s)


def power(run, k):
    f = runs.psi(run)
    out = ((A,), (B,))
    for _ in range(k):
        out = runs.compose(f, out)
    return out


class Trivial:
    """A word in a, b that is 1 in Gamma(run, n), with the certificate that says why."""

    def __init__(self, word, cert):
        self.word, self.cert = runs.reduce(word), list(cert)

    def __mul__(self, other):
        return Trivial(self.word + other.word, self.cert + other.cert)

    def inverse(self):
        return Trivial(runs.inverse(self.word), [(g, w, -e) for g, w, e in reversed(self.cert)])

    def conj(self, g):
        g = runs.reduce(g)
        return Trivial(g + self.word + runs.inverse(g), [(runs.reduce(g + h), w, e) for h, w, e in self.cert])


def base(Psi, w):
    return Trivial(runs.inverse(w) + runs.substitute(w, *Psi), [((), tuple(w), 1)])


def evaluate(Psi, cert):
    out = ()
    for g, w, e in cert:
        rel = runs.reduce(runs.inverse(w) + runs.substitute(w, *Psi))
        if e < 0:
            rel = runs.inverse(rel)
        out = runs.reduce(out + tuple(g) + rel + runs.inverse(tuple(g)))
    return out


def chain(run, n, m):
    """Runs L^(m-1) F with n = 2: psi(a) = b, psi(b) = a b^m.  Returns the target [a^m, b^m] and its certificate."""
    Psi = power(run, 2 * n)
    assert runs.psi(run) == ((B,), (A,) + (B,) * m) and n == 2
    x4 = Psi[0]
    ba, bb = base(Psi, (A,)), base(Psi, (B,))
    # Psi(b) = x_3 x_4^m; replace each x_4 by a.  t_j = x_4^-j a^j is 1, and  t_(j+1) = x_4^-1 t_j x_4 * (x_4^-1 a)
    t = Trivial((), [])
    for _ in range(m):
        t = t.conj(runs.inverse(x4)) * ba.inverse()
    assert t.word == runs.reduce(runs.inverse(x4) * m + (A,) * m)
    L1 = bb * t                                          # b^-1 x_3 a^m, that is (a b^m)^m a^m
    u = (A,) + (B,) * m
    assert L1.word == runs.reduce(u * m + (A,) * m), text(L1.word)
    # a^m commutes with u (it is u^-m), so with b^m = a^-1 u:  [a^m, b^m] = (a^(m-1) u) L1^-1 (a^(m-1) u)^-1 * a^(m-1) L1 a^-(m-1)
    pre = (A,) * (m - 1)
    target = L1.inverse().conj(pre + u) * L1.conj(pre)
    want = runs.reduce((A,) * m + (B,) * m + (-A,) * m + (-B,) * m)
    assert target.word == want, (text(target.word), text(want))
    return Psi, want, target.cert


def fibonacci(run, n):
    """F with n = 3 and FFF with n = 1: Psi = psi_F^6.  Returns the target [b b, a a] and its certificate."""
    Psi = power(run, 2 * n)
    assert Psi == power("F", 6)
    x = [(A,), (B,)]
    for k in range(2, 8):
        x.append(runs.reduce(x[k - 2] + x[k - 1]))
    assert Psi == (x[6], x[7])
    ba, bb = base(Psi, (A,)), base(Psi, (B,))
    E1 = bb * ba.inverse()                               # b^-1 x_5 a
    assert E1.word == runs.reduce((-B,) + x[5] + (A,))
    E2 = ba * E1.inverse().conj((A,))                    # a^-1 x_4 b a^-1 = b b a b b a^-1
    assert E2.word == (B, B, A, B, B, -A)
    E4p = E2.conj((A, B, A)).inverse() * E1              # a b a a b^-1 a
    assert E4p.word == (A, B, A, A, -B, A)
    E4 = E4p.conj((-A,))                                 # b a a b^-1 a a
    assert E4.word == (B, A, A, -B, A, A)
    target = E4.conj((B,)) * E4.inverse().conj((A, A))   # b b a a b^-1 b^-1 a^-1 a^-1
    want = (B, B, A, A, -B, -B, -A, -A)
    assert target.word == want
    return Psi, want, target.cert


if __name__ == "__main__":
    lines = []
    for run, n, make in (("F", 3, fibonacci), ("LF", 2, lambda r, k: chain(r, k, 2)), ("FFF", 1, fibonacci),
                         ("LLLLLF", 2, lambda r, k: chain(r, k, 6))):
        Psi, want, cert = make(run, n)
        assert evaluate(Psi, cert) == want
        lines.append("%s %d %s %s" % (run, n, text(want), " ".join("%s:%s:%s" % (text(g), text(w), "+" if e > 0 else "-") for g, w, e in cert)))
        print("%-7s n=%d  target %s  certificate of %d terms, checked" % (run, n, text(want), len(cert)))
    (HERE / "certificates_out.txt").write_text("\n".join(lines) + "\n")
