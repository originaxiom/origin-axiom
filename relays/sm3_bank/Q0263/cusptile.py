"""sm3 (fam1-v1-unset-06), Q0263: is the canonical cell decomposition's trace on the cusp torus mirror-symmetric?

The 4N vertex triangles are developed in C; the sides that lie on flat faces (determinant 0) are deleted, which leaves the
tiling cut by the canonical cells. An isometry that reverses orientation would act on the plane as x -> u conj(x) + t,
keeping the lattice and the tiling. If no such map exists the manifold is chiral."""
import canon


def develop(X, eps=1e-7):
    flat = {k for k, d in X.deltas().items() if abs(d) < eps}
    flat |= {(X.glue[k][0], X.glue[k][1][k[1]]) for k in flat}
    pos, per, segs, tiles = {}, [], [], [(min(X.S), 0)]

    def local(t, v):                                                     # the horosphere at v seen from oo, on the spinors
        s = X.S[t]
        return {w: canon.det2(s[w], ref(s[v])) / canon.det2(s[v], s[w]) / norm(s[v]) for w in range(4) if w != v}

    def ref(p):                                                          # q with det(p, q) = |p|^2
        return (-p[1].conjugate(), p[0].conjugate())

    def norm(p):
        return abs(p[0]) ** 2 + abs(p[1]) ** 2
    t, v = tiles[0]
    pos[t, v] = local(t, v)
    for t, v in tiles:
        for f in range(4):
            if f == v:
                continue
            u, g = X.glue[t, f]
            a, b = [w for w in range(4) if w not in (v, f)]
            P, L = pos[t, v], local(u, g[v])
            r = (P[b] - P[a]) / (L[g[b]] - L[g[a]])
            Q = {w: P[a] + r * (L[w] - L[g[a]]) for w in L}
            assert abs(abs(r) - 1) < 1e-6
            if (u, g[v]) not in pos:
                pos[u, g[v]] = Q
                tiles.append((u, g[v]))
            else:
                per.append(Q[g[a]] - pos[u, g[v]][g[a]])
            if (t, f) not in flat:
                segs.append((P[a], P[b]))
    return per, segs


def basis(per):
    vs = [p for p in per if abs(p) > 1e-6]
    a = min(vs, key=abs)
    gens = [a]
    b = None
    for _ in range(200):                                                 # Euclid on the plane
        vs = [v for v in vs if abs(v) > 1e-6]
        a = min(vs, key=abs)
        new = [a]
        for v in vs:
            new.append(v - a * round((v / a).real))
        rest = [v for v in new if abs(v) > 1e-6 and abs((v / a).imag) > 1e-6]
        b = min(rest, key=lambda v: abs((v / a).imag))
        nxt = [a, b]
        for v in rest:
            nxt.append(v - b * round((v / a).imag / (b / a).imag))
        nxt = [v for v in nxt if abs(v) > 1e-6]
        if all(abs((v / a).imag) < 1e-6 and abs(v / a - round((v / a).real)) < 1e-6 or v is b or abs(v - b) < 1e-9 for v in nxt):
            break
        vs = nxt
    b = b - a * round((b / a).real)
    return a, b


def mirror(X):
    """the number of maps x -> u conj(x) + t that keep the lattice and the tiling"""
    per, segs = develop(X)
    a, b = basis(per)
    area = abs((a.conjugate() * b).imag)

    def co(x):
        k = (x / a).imag / (b / a).imag
        return ((x - k * b) / a).real, k

    def red(x):
        m, k = co(x)
        return x - round(m) * a - round(k) * b
    zero = lambda x: abs(red(x)) < 1e-6
    short = [m * a + n * b for m in range(-3, 4) for n in range(-3, 4) if (m, n) != (0, 0)]
    us = []
    for w in short:
        u = w / a.conjugate()
        if abs(abs(u) - 1) < 1e-6 and zero(u * b.conjugate()) and not any(abs(u - x) < 1e-6 for x in us):
            us.append(u)
    # segments up to the lattice, by midpoint and direction up to sign
    S = [((p + q) / 2, q - p) for p, q in segs]
    same = lambda s, r: zero(s[0] - r[0]) and (abs(s[1] - r[1]) < 1e-6 or abs(s[1] + r[1]) < 1e-6)
    uniq = []
    for s in S:
        if not any(same(s, r) for r in uniq):
            uniq.append(s)
    hits = 0
    m0, d0 = uniq[0]
    for u in us:
        for m1, d1 in uniq:
            e = u * d0.conjugate()
            if min(abs(e - d1), abs(e + d1)) > 1e-6:
                continue
            for h in (0, a / 2, b / 2, (a + b) / 2):                     # t up to the lattice; halves are not needed but harmless
                t = m1 - u * m0.conjugate() + (h if h == 0 else 0)
                if h != 0:
                    continue
                hits += all(any(same((u * m.conjugate() + t, u * d.conjugate()), r) for r in uniq) for m, d in uniq)
    return area, len(us), len(uniq), hits
