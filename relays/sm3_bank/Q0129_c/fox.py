"""card Q0129: Fox calculus, 2T counts, PSL(2, F_p) chirality keys, m004's parabolic (sm3)"""
from math import gcd
import sympy as sp

PRES = {"m004": ("aaabABBAb", "ab", "aBAbABab"), "m266": ("aaaaabbbaabbbaaaaab", "BAAAAABBB", "aaaBB"),
        "s136": ("aaabbbbbAbbAbbbbb", "AABBBBB", "abbbaBBBBB"), "s447": ("aabbbbaabbbbABBBAbbbb", "Ba", "bbbaaabbbb"),
        "s560": ("aaabbaaaabbaaaabbaaaBAB", "AAAB", "AAAbabab"), "s850": ("aBabbaabAbaabbaBabb", "bbaab", "AbabAB"),
        "m003": ("abAAbabbb", "ABABB", "ABAbab")}
SIX = ["m004", "m266", "s136", "s447", "s560", "s850"]
t = sp.Symbol("t")


def ex(w, x):
    return w.count(x) - w.count(x.upper())


def wmap(rel):
    wa, wb = -ex(rel, "b"), ex(rel, "a")
    first = wa if wa != 0 else wb
    return (wa, wb) if first > 0 else (-wa, -wb)


def wof(word, wa, wb):
    return wa * ex(word, "a") + wb * ex(word, "b")


def alexander(rel, divide=True):
    wa, wb = wmap(rel)
    x = "a" if wb != 0 else "b"
    terms, e = [], 0
    for ch in rel:
        step = wa if ch.lower() == "a" else wb
        if ch == x:
            terms.append((1, e))
        if ch == x.upper():
            terms.append((-1, e - step))
        e += step if ch.islower() else -step
    m = min(k for _, k in terms)
    f = sp.Poly(sum(c * t ** (k - m) for c, k in terms), t)
    n = abs(wb) if x == "a" else abs(wa)
    q, r = sp.div(f, sp.Poly(sum(t ** j for j in range(n)), t)) if divide else (f, sp.Poly(0, t))
    assert r.is_zero
    c = q.all_coeffs()[::-1]
    while c and c[0] == 0:
        c = c[1:]
    if c[-1] < 0:
        c = [-v for v in c]
    return c


def mmul(A, B, p):
    return ((A[0] * B[0] + A[1] * B[2]) % p, (A[0] * B[1] + A[1] * B[3]) % p, (A[2] * B[0] + A[3] * B[2]) % p,
            (A[2] * B[1] + A[3] * B[3]) % p)


def minv(A, p):
    return (A[3], (-A[1]) % p, (-A[2]) % p, A[0])


def ev(word, a, b, p):
    g = {"a": a, "b": b, "A": minv(a, p), "B": minv(b, p)}
    out = (1, 0, 0, 1)
    for ch in word:
        out = mmul(out, g[ch], p)
    return out


def sl2(p):
    return [(a, b, c, d) for a in range(p) for b in range(p) for c in range(p) for d in range(p) if (a * d - b * c) % p == 1]


def gen_size(gens, p):
    seen, front = {(1, 0, 0, 1)}, [(1, 0, 0, 1)]
    while front:
        new = []
        for x in front:
            for g in gens:
                y = mmul(x, g, p)
                if y not in seen:
                    seen.add(y)
                    new.append(y)
        front = new
    return len(seen)


def two_t(rel):
    G = sl2(3)
    n = sum(1 for a in G for b in G if ev(rel, a, b, 3) == (1, 0, 0, 1) and gen_size([a, b], 3) == 24)
    return n // 24, n % 24


def tr(A, p):
    return (A[0] + A[3]) % p


def mpow(A, k, p):
    out, B = (1, 0, 0, 1), A
    while k:
        if k & 1:
            out = mmul(out, B, p)
        B = mmul(B, B, p)
        k >>= 1
    return out


def key(u, v, p):
    return min(((s1 * tr(u, p)) % p, (s2 * tr(v, p)) % p, (s1 * s2 * tr(mmul(u, v, p), p)) % p)
               for s1 in (1, p - 1) for s2 in (1, p - 1))


def bezout(x, y):
    if y == 0:
        return (x, 1, 0) if x > 0 else (-x, -1, 0)
    g, s, r = bezout(y, x % y)
    return g, r, s - (x // y) * r


def wpow(word, k):
    if k >= 0:
        return word * k
    inv = "".join(ch.swapcase() for ch in reversed(word))
    return inv * (-k)


def canon(name):
    rel, mer, lon = PRES[name]
    wa, wb = wmap(rel)
    wm, wl = wof(mer, wa, wb), wof(lon, wa, wb)
    g, p0, q0 = bezout(wm, wl)
    assert g == 1 and p0 * wm + q0 * wl == 1
    return rel, wpow(mer, p0) + wpow(lon, q0), wpow(mer, -wl) + wpow(lon, wm), (wm, wl)


def reps(p):
    return [(0, p - 1, 1, x) for x in range(p)] + [(1, 0, 0, 1), (p - 1, 0, 0, p - 1)]


def chiral_at(name, p):
    rel, u, v = canon(name)[:3]
    G = sl2(p)
    I, mI = (1, 0, 0, 1), (p - 1, 0, 0, p - 1)
    pairs = []
    for a in reps(p):
        for b in G:
            r = ev(rel, a, b, p)
            if r == I or r == mI:
                pairs.append((ev(u, a, b, p), ev(v, a, b, p)))
    K = {key(U, V, p) for U, V in pairs}
    span = sp.ilcm(p, (p - 1) // 2, (p + 1) // 2)
    for k in range(span):
        if all(key(mmul(U, mpow(V, k, p), p), minv(V, p), p) in K for U, V in pairs):
            return False, k, len(pairs)
    return True, None, len(pairs)


def m004_parabolic():
    x1, x2, x3 = sp.symbols("x1 x2 x3")
    a = sp.Matrix([[1, x1], [x2, x3]])
    ai = sp.Matrix([[x3, -x1], [-x2, 1]])
    T = sp.Matrix([[1, 1], [0, 1]])
    b = ai * T
    bi = T.inv() * a
    g = {"a": a, "b": b, "A": ai, "B": bi}
    word = lambda w: _prod(w, g)
    rel = word(PRES["m004"][0]) - sp.eye(2)
    eqs = [sp.expand(e) for e in list(rel)] + [x3 - x1 * x2 - 1]
    GB = sp.groebner(eqs, x1, x2, x3, order="lex")
    sols = sp.solve(list(GB), [x1, x2, x3], dict=True)
    mer = sp.simplify(word(PRES["m004"][1]) - T)
    out = []
    for s in sols:
        L = word(PRES["m004"][2]).subs(s).applyfunc(lambda z: sp.nsimplify(sp.simplify(sp.expand(z))))
        out.append((s, L))
    return GB, out, mer


def _prod(w, g):
    out = sp.eye(2)
    for ch in w:
        out = out * g[ch]
    return out
