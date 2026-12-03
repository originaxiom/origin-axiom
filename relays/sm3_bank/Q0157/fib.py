"""card Q0157: Nielsen rewriting to chi(x) = 0, chi(y) = 1 and Brown's endpoint test (sm3)"""


def inv(w):
    return "".join(c.swapcase() for c in reversed(w))


def reduce(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    s = "".join(out)
    while len(s) > 1 and s[0] == s[-1].swapcase():
        s = s[1:-1]
    return s


def subst(w, m):
    return "".join(m[c] if c.islower() else inv(m[c.lower()]) for c in w)


def rewrite(r, chi_a, chi_b):
    """new generators u, v with a, b as words in them; Euclid on (chi(u), chi(v)) = (chi_a, chi_b)"""
    ea, eb = "u", "v"                # a and b as words in u, v
    p, q = chi_a, chi_b
    while p != 0 and q != 0:
        if abs(p) >= abs(q):
            k = p // q if p * q > 0 else -(abs(p) // abs(q))
            k = int(round(p / q)) if abs(p - round(p / q) * q) < abs(q) else k
            k = p // q
            # u' = u v^-k : chi(u') = p - k q; u = u' v^k
            m = {"u": "u" + "v" * k if k >= 0 else "u" + "V" * (-k), "v": "v"}
            ea, eb = reduce_free(subst(ea, m)), reduce_free(subst(eb, m))
            p = p - k * q
        else:
            k = q // p
            m = {"v": "v" + "u" * k if k >= 0 else "v" + "U" * (-k), "u": "u"}
            ea, eb = reduce_free(subst(ea, m)), reduce_free(subst(eb, m))
            q = q - k * p
    # now one of p, q is 0 and the other +-1
    if p == 0:
        xm, ym, s = "u", "v", q
    else:
        xm, ym, s = "v", "u", p
    ren = {xm: "x", ym: "y" if s == 1 else "Y"}
    m = {"u": ren["u"], "v": ren["v"]}
    ea, eb = reduce_free(subst(ea, m)), reduce_free(subst(eb, m))
    w = reduce(subst(r, {"a": ea, "b": eb}))
    return w


def reduce_free(w):
    out = []
    for c in w:
        if out and out[-1] == c.swapcase():
            out.pop()
        else:
            out.append(c)
    return "".join(out)


def brown(w):
    h, hs = 0, []
    for c in w:
        if c == "y":
            h += 1
        elif c == "Y":
            h -= 1
        else:
            hs.append(h)
    assert h == 0
    lo, hi = min(hs), max(hs)
    return hs.count(lo), hs.count(hi), lo, hi
