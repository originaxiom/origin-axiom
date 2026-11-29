"""sm3 (fam1-v1-unset-06): banking recomputation for Q0033, from the card's definitions only.

The golden substitution sigma: a -> ab, b -> a on F2 = F(a, b), and sigma^2.
  1. the compact surfaces with pi1 = F2 (chi = -1, boundary nonempty), and that no closed surface has pi1 = F2;
  2. the peripheral classes in H1 = Z^2 of each, from explicit presentations written here;
  3. the card's criterion: some power of the abelianisation fixes every nonzero peripheral class up to sign;
  4. on the once-punctured torus, sigma([a,b]) is conjugate to [a,b] or its inverse.
Run plainly it prints its DECISIVE lines and exits 0 whatever they say.
With --control it plants a finite-order automorphism (a -> b, b -> a) in place of sigma; the criterion then passes on a
second surface, the check registers it, and the run exits 1.
"""
import sys
import sympy as sp

# ---------- words in F2: letters 'a','b','A','B' (capitals are inverses)
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}


def reduce_word(w):
    out = []
    for ch in w:
        if out and out[-1] == INV[ch]:
            out.pop()
        else:
            out.append(ch)
    return "".join(out)


def inverse(w):
    return "".join(INV[c] for c in reversed(w))


def apply(phi, w):
    return reduce_word("".join(phi[c] if c in "ab" else inverse(phi[INV[c]]) for c in w))


def cyclic_reduce(w):
    w = reduce_word(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def conjugate(u, v):
    """u, v conjugate in F2: their cyclic reductions are cyclic rotations of each other"""
    cu, cv = cyclic_reduce(u), cyclic_reduce(v)
    if len(cu) != len(cv):
        return False
    return len(cu) == 0 or cv in cu + cu


def abelianise(phi):
    """columns: images of a, b in Z^2"""
    def vec(w):
        return [w.count("a") - w.count("A"), w.count("b") - w.count("B")]
    va, vb = vec(phi["a"]), vec(phi["b"])
    return sp.Matrix([[va[0], vb[0]], [va[1], vb[1]]])


def compose(phi, psi):
    """phi after psi"""
    return {x: apply(phi, psi[x]) for x in "ab"}


# ---------- surfaces
def compact_surfaces_free_rank2():
    """(orientable?, genus or crosscaps, boundary components) with chi = -1 and b >= 1"""
    out = []
    for g in range(0, 4):
        for b in range(1, 6):
            if 2 - 2 * g - b == -1:
                out.append(("S", g, b))
    for k in range(1, 6):
        for b in range(1, 6):
            if 2 - k - b == -1:
                out.append(("N", k, b))
    return out


def closed_surface_h1(kind, n):
    """(free rank, torsion list) of H1 of the closed surface"""
    if kind == "S":
        return (2 * n, [])
    return (n - 1, [2])          # N_n, n >= 1 crosscaps


# Explicit presentations as free groups F(a, b) with their boundary words (standard models):
#  S(1,1): torus minus a disc, boundary [a,b] = a b A B.
#  S(0,3): sphere minus three discs, pi1 free on two boundary loops a, b; the third boundary is (ab)^-1.
#  N(1,2): Moebius band (core a, boundary a^2) minus a disc (loop b): boundaries b and a a b (the band's edge
#          around the hole), so classes (0,1) and (2,1).
#  N(2,1): Klein bottle (crosscaps a, b) minus a disc: boundary a a b b.
BOUNDARIES = {
    "S(1,1)": ["abAB"],
    "S(0,3)": ["a", "b", "BA"],
    "N(1,2)": ["b", "aab"],
    "N(2,1)": ["aabb"],
}


def peripheral_classes(name):
    cls = []
    for w in BOUNDARIES[name]:
        v = (w.count("a") - w.count("A"), w.count("b") - w.count("B"))
        cls.append(v)
    return cls


def criterion(A, classes, kmax=60):
    """some power A^k (1 <= k <= kmax) fixes every nonzero class up to sign"""
    nz = [sp.Matrix(v) for v in classes if v != (0, 0)]
    P = sp.eye(2)
    for k in range(1, kmax + 1):
        P = P * A
        if all((P * v == v) or (P * v == -v) for v in nz):
            return k
    return None


def main(control):
    t = sp.symbols("t")
    sigma = {"a": "ab", "b": "a"}
    if control:
        sigma = {"a": "b", "b": "a"}                 # planted: a finite-order automorphism
    sigma2 = compose(sigma, sigma)
    out = {}
    surf = compact_surfaces_free_rank2()
    names = sorted("%s(%d,%d)" % s for s in surf)
    out["surfaces"] = names
    closed = []
    for kind in ("S", "N"):
        for n in range(0 if kind == "S" else 1, 8):
            r, tors = closed_surface_h1(kind, n)
            if r == 2 and not tors:
                closed.append("%s%d" % (kind, n))     # only the torus; its group Z^2 is abelian, not F2
    out["closed_h1_Z2_free"] = closed
    rows = []
    for name, phi in (("sigma", sigma), ("sigma^2", sigma2)):
        A = abelianise(phi)
        cp = sp.factor(A.charpoly(t).as_expr())
        roots = sp.Poly(A.charpoly(t).as_expr(), t).all_roots()
        rou = any(sp.simplify(abs(sp.N(r, 50)) - 1) == 0 and any(sp.simplify(r ** n - 1) == 0 for n in range(1, 13))
                  for r in roots)
        passing = [s for s in names if criterion(A, peripheral_classes(s)) is not None]
        rows.append((name, str(cp), rou, passing))
        out[name] = (A.tolist(), str(cp), rou, passing)
    comm = "abAB"
    conj = []
    for name, phi in (("sigma", sigma), ("sigma^2", sigma2)):
        img = apply(phi, comm)
        conj.append((name, img, conjugate(img, comm) or conjugate(img, inverse(comm))))

    print("DECISIVE: compact surfaces with pi1 = F2 (chi = -1, boundary): %s" % ", ".join(names))
    print("DECISIVE: closed surfaces with H1 = Z^2 torsion-free: %s (abelian group, not F2)" % ",".join(closed))
    for s in names:
        print("DECISIVE: peripheral classes on %s: %s" % (s, peripheral_classes(s)))
    for name, cp, rou, passing in rows:
        print("DECISIVE: %s abelianisation charpoly %s, root of unity eigenvalue %s, criterion passes on %s"
              % (name, cp, rou, ", ".join(passing) or "none"))
    for name, img, ok in conj:
        print("DECISIVE: %s([a,b]) = %s conjugate to [a,b]^(+-1): %s" % (name, img, ok))
    holds = (names == ["N(1,2)", "N(2,1)", "S(0,3)", "S(1,1)"] and closed == ["S1"]
             and all(not r[2] and r[3] == ["S(1,1)"] for r in rows) and all(c[2] for c in conj))
    print("DECISIVE: the card's claim holds on this recomputation: %s" % holds)
    return holds


if __name__ == "__main__":
    control = "--control" in sys.argv
    holds = main(control)
    if control:
        # the planted automorphism must make the check register a failure
        sys.exit(1 if not holds else 0)
    sys.exit(0)
