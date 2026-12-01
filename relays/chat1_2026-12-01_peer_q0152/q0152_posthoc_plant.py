"""Post hoc, after run 1 (whose M3 plant, +2(zeta^r + zeta^-r), was inert): the blockwise nullities mod one prime for
the true quartics, run 1's plant, and two candidate wrong inputs ('const -4': the quartics' constant 4 replaced by -4;
'order 3': zeta_9 sent to a root of order 3). Run from this folder."""
import sys; sys.path.insert(0, '.')
import flint
import q0152_check as Q

d = Q.data()
n, Lp, Rp, pts = d["n"], d["Lp"], d["Rp"], d["pts"]
orbs, a, b, co = Q.dual_orbits()
fib = {}
for i, v in enumerate(pts):
    fib.setdefault(tuple(t % 9 for t in v), []).append(i)
where = {}
for F, mem in fib.items():
    for g in d["K"]:
        where[g.array_form[mem[0]]] = (F, co[tuple(g.array_form)])
Fs = sorted(fib)
p = Q.primes_1mod9(10 ** 9, 1)[0]
w9 = Q.root9(p)
w3 = pow(w9, 3, p)


def nullities(c_of_r, const, w):
    out = {}
    for oi, o in enumerate(orbs):
        cols = []
        for F in Fs:
            for chi in o:
                vec = [0] * n
                for i in range(n):
                    G, (k1, k2) = where[i]
                    if G == F:
                        vec[i] = pow(w9, (chi[0] * k1 + chi[1] * k2) % 9, p)
                cols.append(vec)
        Wv = lambda v: [(v[Lp[i]] + v[Rp[i]]) % p for i in range(n)]
        for r in (1, 2, 4):
            c = c_of_r(r, w) % p
            img = []
            for v in cols:
                v2 = Wv(Wv(v))
                v4 = Wv(Wv(v2))
                img.append([(v4[i] - c * v2[i] + const * v[i]) % p for i in range(n)])
            k = len(cols) - flint.nmod_mat(len(img), n, [x for row in img for x in row], p).rank()
            if k:
                out[(oi, r)] = k
    return out


true = lambda r, w: 1 - 2 * (pow(w, r, p) + pow(w, 9 - r, p))
plus = lambda r, w: 1 + 2 * (pow(w, r, p) + pow(w, 9 - r, p))
print("true", nullities(true, 4, w9))
print("run 1's plant (+2)", nullities(plus, 4, w9))
print("const -4", nullities(true, -4, w9))
print("order 3", nullities(true, 4, w3))
