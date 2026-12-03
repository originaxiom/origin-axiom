"""card Q0140: a frozen triangulation's gluing equations, its complete structure and cusp shape (sm3)

Edge types: {0,1}/{2,3} carries z, {0,2}/{1,3} carries z' = 1/(1 - z), {0,3}/{1,2} carries z'' = 1 - 1/z.
Equations in the form prod z^a (1 - z)^b = sign. The cusp holonomy of a peripheral curve: in the triangle at vertex v the
curve's net crossings n_f of side f; the corner at the edge {v, f} sits between the two other sides (r, s), ordered so
that (v, f, r, s) is an even permutation, and the strands turning there are flow(n_r, n_s) = min(n_r, -n_s) when
n_r > 0 > n_s, -min(-n_r, n_s) when n_r < 0 < n_s, else 0; each adds that multiple of log of the corner's parameter.
"""
import itertools
import mpmath as mp

ETYPE = {frozenset(p): t for t, ps in enumerate([((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]) for p in ps}


def parse(text):
    lines = [l for l in text.split("\n")]
    i = next(k for k, l in enumerate(lines) if l.strip().startswith("torus")) + 1
    while not lines[i].strip():
        i += 1
    n = int(lines[i].strip())
    toks = " ".join(lines[i + 1:]).split()
    tets, p = [], 0
    for _ in range(n):
        nb = [int(x) for x in toks[p:p + 4]]; p += 4
        gl = [tuple(int(c) for c in s) for s in toks[p:p + 4]]; p += 4
        p += 4
        curves = [[int(x) for x in toks[p + 16 * k:p + 16 * k + 16]] for k in range(4)]; p += 64
        z0 = complex(float(toks[p]), float(toks[p + 1])); p += 2
        tets.append({"nb": nb, "gl": gl, "M": curves[0], "Ml": curves[1], "L": curves[2], "Ll": curves[3], "z0": z0})
    return tets


def edge_classes(tets):
    parent = {}

    def find(x):
        while parent.setdefault(x, x) != x:
            x = parent[x]
        return x
    for t, T in enumerate(tets):
        for e in itertools.combinations(range(4), 2):
            for f in range(4):
                if f in e:
                    continue
                u, g = T["nb"][f], T["gl"][f]
                a, b = find((t, frozenset(e))), find((u, frozenset((g[e[0]], g[e[1]]))))
                if a != b:
                    parent[a] = b
    cls = {}
    for t in range(len(tets)):
        for e in itertools.combinations(range(4), 2):
            cls.setdefault(find((t, frozenset(e))), []).append((t, ETYPE[frozenset(e)]))
    return list(cls.values())


def edge_rows(tets):
    """per edge class: (a, b, sign) with prod z_j^a_j (1 - z_j)^b_j = sign, from z' = 1/(1-z), z'' = -(1 - z)/z"""
    n = len(tets)
    rows = []
    for c in edge_classes(tets):
        cnt = [[0, 0, 0] for _ in range(n)]
        for t, k in c:
            cnt[t][k] += 1
        a = [cnt[j][0] - cnt[j][2] for j in range(n)]
        b = [cnt[j][2] - cnt[j][1] for j in range(n)]
        rows.append((a, b, (-1) ** sum(cnt[j][2] for j in range(n))))
    return rows


def flow(x, y):
    if x > 0 > y:
        return min(x, -y)
    if x < 0 < y:
        return -min(-x, y)
    return 0


def even(p):
    s = 0
    for i in range(4):
        for j in range(i + 1, 4):
            s += p[i] > p[j]
    return s % 2 == 0


def cusp_row(tets, key):
    """the curve's holonomy as (counts per (tet, edge type)); right-handed sheet"""
    n = len(tets)
    cnt = [[0, 0, 0] for _ in range(n)]
    for t, T in enumerate(tets):
        arr = T[key]
        for v in range(4):
            for f in range(4):
                if f == v:
                    continue
                r, s = [x for x in range(4) if x not in (v, f)]
                if not even((v, f, r, s)):
                    r, s = s, r
                cnt[t][ETYPE[frozenset((v, f))]] += flow(arr[4 * v + r], arr[4 * v + s])
    return cnt


def as_ab(cnt):
    n = len(cnt)
    a = [cnt[j][0] - cnt[j][2] for j in range(n)]
    b = [cnt[j][2] - cnt[j][1] for j in range(n)]
    return a, b, 1 - 2 * (sum(cnt[j][2] for j in range(n)) % 2)


def logs(z):
    return [mp.log(x) for x in z], [mp.log(1 - x) for x in z]


def lin(row, lz, l1z):
    a, b = row[0], row[1]
    return mp.fsum(a[j] * lz[j] for j in range(len(a))) + mp.fsum(b[j] * l1z[j] for j in range(len(a)))


def solve(tets, dps=60):
    """Newton on n - 1 edge equations and the meridian's log holonomy, in log form with the targets from the start"""
    n = len(tets)
    E = edge_rows(tets)
    Mr = as_ab(cusp_row(tets, "M"))
    Lr = as_ab(cusp_row(tets, "L"))
    mp.mp.dps = 30
    z = [mp.mpc(T["z0"].real, T["z0"].imag) for T in tets]
    rows = E[:n - 1] + [Mr]
    lz, l1 = logs(z)
    targets = [mp.mpc(0, mp.pi * round(float(mp.im(lin(r, lz, l1)) / mp.pi))) for r in rows]
    for prec in [30, 60, 120, 240, 480, 960, 1920, 3840, 7680]:
        mp.mp.dps = prec
        z = [mp.mpc(x) for x in z]
        targets = [mp.mpc(0, mp.pi * round(float(mp.im(t) / mp.pi))) for t in targets]
        for _ in range(12):
            lz, l1 = logs(z)
            F = [lin(r, lz, l1) - t for r, t in zip(rows, targets)]
            J = mp.matrix(n, n)
            for i, r in enumerate(rows):
                for j in range(n):
                    J[i, j] = r[0][j] / z[j] - r[1][j] / (1 - z[j])
            dz = mp.lu_solve(J, mp.matrix(F))
            z = [z[j] - dz[j] for j in range(n)]
            if max(abs(x) for x in dz) < mp.mpf(10) ** (-prec + 5):
                break
        if prec >= dps:
            break
    mp.mp.dps = dps
    lz, l1 = logs(z)
    res = max(abs(lin(r, lz, l1) - t) for r, t in zip(rows, targets))
    full = [lin(r, lz, l1) for r in E]
    return z, E, Mr, Lr, res, full


def cusp_shape(z, E, Mr, Lr):
    n = len(z)
    rows = E[:n - 1] + [Mr]
    J = mp.matrix(n, n)
    for i, r in enumerate(rows):
        for j in range(n):
            J[i, j] = r[0][j] / z[j] - r[1][j] / (1 - z[j])
    rhs = mp.matrix([0] * (n - 1) + [1])
    dz = mp.lu_solve(J, rhs)
    return mp.fsum((Lr[0][j] / z[j] - Lr[1][j] / (1 - z[j])) * dz[j] for j in range(n))


def fd(tau):
    """tau into {0 <= Re <= 1/2, |tau| >= 1} under SL(2, Z), tau -> -tau and tau -> -conj(tau)"""
    if mp.im(tau) < 0:
        tau = -tau
    for _ in range(10000):
        tau = tau - mp.nint(mp.re(tau))
        if abs(tau) < 1:
            tau = -1 / tau
        else:
            break
    return mp.mpc(abs(mp.re(tau)), mp.im(tau))


def volume(z):
    return mp.fsum(mp.im(mp.polylog(2, x)) + mp.arg(1 - x) * mp.log(abs(x)) for x in z)
