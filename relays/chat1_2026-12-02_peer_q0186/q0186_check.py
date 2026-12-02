#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0186 (fam3-v1-high-01; refiles Q0155, which refiled Statement 1 of Q0051:
the Kempner 3-adic tower law d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14] and |G_11| = 24 * 3^68, now with the whole
group-SLP and the 68 sparse GF(3)-RREF layer vectors written on the card). A second computation in this seat's own
code (numpy): the card's inline certificate, transcribed through the mask into q0186_certificate.txt, replayed twice,
as literal permutations of O_2187 and as Hensel-Kempner chart maps through k = 11. Nothing of the producer's is read
or run; nothing is compared with any measured value.

    python3 relays/chat1_2026-12-02_peer_q0186/q0186_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-02_peer_q0186/q0186_check.py --control    # each plant alone in turn; exits 1 if all
                                                                           # are caught
    python3 relays/chat1_2026-12-02_peer_q0186/q0186_check.py --plant K5   # one plant alone; exits 1 if caught

THE CARD, through the mask (lines 1 to 33 and 39 to 89 unmasked, 34 to 38 partly masked). O_{3^k} = <L, R>.(3, 3, 3)
mod 3^k, L(x, y, z) = (x, z, x z - y), R(x, y, z) = (z, y, y z - x), l = L^-1 = (x, x y - z, y), r = R^-1 = (x y - z,
y, x); a_i = x_i / 3 mod 3^(k - 1); G_k = <L, R> on O_{3^k}, G_2 = S_4 on the 8 points of O_9; K_k = ker(G_k -> G_2),
L_k = ker(G_k -> G_(k-1)) = F_3^(d_k). Modulo V_4 (the sign vectors of product 1), S_k = {a : a_1 = a_2 = 1 mod 3} =
{1, 2} x (Z/3^m)^2, m = k - 2, a = (1 + 3 t_1, 1 + 3 t_2, A_eps(t_1, t_2)), A_eps of degree <= m mod 3^(k - 1) solving
A^2 - 3 a_1 a_2 A + a_1^2 + a_2^2 = 0 with A_eps(0, 0) = eps mod 3. A word w maps (a_1, a_2, A_eps) to a'; signs
(s_1, s_2) with s_i a'_i(0, 0) = 1 mod 3, s_3 = s_1 s_2, the target sheet eps' = s_3 a'_3(0, 0) mod 3, and F_{w, i,
eps} = (s_i a'_i - 1) / 3 mod 3^m; compositions truncate at total degree m. For g in L_k the four shifts F_{g, c, eps}
- t_c, in component order (c, eps) = (1, 1), (2, 1), (1, 2), (2, 2), are expanded in falling factorials t_1^(i) t_2^(j)
(Stirling numbers of the second kind), pairs ordered d = 0..m, i = 0..d, j = d - i, e = m - v_3(i!) - v_3(j!) > 0, the
Kempner residue 3^(e - 1) v mod 3^e giving v in {0, 1, 2}: g's F_3-coordinate vector. The certificate (COSETS, GENS,
RREF, LAYERS) with its grammar, its hash prefix 77f5dc85b6d8199f over 6155 non-space bytes; the claims: the O_729 ranks
[2, 2, 3, 7], the 54 generators of k = 7..11 the identity on O_729, exact coordinate match with LAYERS, 0 unsifted of
96 Reidemeister-Schreier words, 272 conjugates, 68 cubes and 2278 commutators, d_3..d_11, the injective cubing ranks
[2, 2, 3, 7, 7, 7, 12, 14], |G_11| = 24 * 3^68 = 6675081346648644270174858629562264.

READINGS (masked digits on lines 34 to 38): the signs s_i are +-1, s_i a'_i(0, 0) = 1 mod 3, eps' in {1, 2}, F_{w, i,
eps} = (s_i a'_i - 1) / 3 mod 3^m, i = 1, 2; m = k - 2 for L_k; the four shifts in the order (F_{g,1,1} - t_1, F_{g,2,1}
- t_2, F_{g,1,2} - t_1, F_{g,2,2} - t_2). A layer vector's column is its component's block (4 blocks of (m + 1)(m + 2)
/ 2 pairs, component-major) plus the pair's index d (d + 1) / 2 + i. In the a-coordinates L = (a_1, a_3, 3 a_1 a_3 -
a_2), R = (a_3, a_2, 3 a_2 a_3 - a_1), l = (a_1, 3 a_1 a_2 - a_3, a_2), r = (3 a_1 a_2 - a_3, a_2, a_1). A coset word
is composed right to left (RL = R o L), as the card says.

WHAT THIS SEAT KNEW BEFORE: PEER_Q0155 (refiled here): |O_{3^k}| for k = 3..7 (472392 at k = 7), |G_2..G_5|, d_3..d_6
= 2, 2, 3, 7 by Schreier-Sims and Schreier generators, the arithmetic 24 * 3^68; PEER_Q0123 (d_6 = 7), PEER_Q0051 (d_3
..d_5). Not known: d_7..d_11, the certificate, the chart, the sifting. Not blind to the mass ratios (W-L1); nothing here
uses them.

THE CONDITION, written before this script's first run. The card holds where this seat checks it iff K1 to K5 hold:
  K1. The transcription: the non-space bytes from "COSETS=" through the closing bracket of k11[...] number 6155 and
      have SHA-256 prefix 77f5dc85b6d8199f; 24 cosets, g0..g67 defined in order, 154 RREF steps, LAYERS k3..k11 with
      [2, 2, 3, 7, 7, 7, 12, 14, 14] entries naming each of g0..g67 once.
  K2. <L, R> on O_9 has 24 elements; the 24 coset words are 24 distinct ones of them (so w(c) is defined for every c
      and w in {L, R, l, r}).
  K3. Literal permutations: |O_2187| = 472392; the SLP (GENS, then RREF) replayed on O_2187; all 68 final g fix O_9
      pointwise and g o g^-1 = id; for k = 3..7 each layer-k g is trivial mod 3^(k - 1), its cube trivial mod 3^k, and
      the GF(3)-ranks of the level-k deltas (g(p) - p) / 3^(k - 1) mod 3 over all points are [2, 2, 3, 7, 7]; the 47 g
      of layers 8..11 are the identity on O_2187 (so the 54 of layers 7..11 are the identity on O_729).
  K4. The chart at k = 11 (m = 9, a mod 3^10): A_1, A_2 of degree <= 9 solve the quadratic mod 3^10 with A(0, 0) = 1,
      2; the maps of L, R, l, r are well defined (s_3 a'_3 = A_eps'(F_1, F_2) mod 3^10) and l o L, L o l, r o R, R o r
      are the identity as functions; every coefficient c_rs of t_1^r t_2^s in those maps and in the 68 final g and
      their inverses has v_3(c_rs) >= r + s - 1; each g o g^-1 is the identity and each g's sheet permutation trivial;
      for k = 3..11 each layer-k g, reduced to m = k - 2, is trivial at level k - 1 and its coordinate vector (the
      reading above) equals its LAYERS entry exactly; each layer's vectors are in RREF (leading entry 1, zero in the
      others' leading columns), so the ranks are [2, 2, 3, 7, 7, 7, 12, 14, 14].
  K5. At k = 11: the 96 words u_{w(c)}^-1 o w o u_c, the 272 conjugates w o g o w^-1 (w in {L, R, l, r}), the 68 cubes
      and the 2278 commutators g_i o g_j o g_i^-1 o g_j^-1 (i < j) all sift to the identity through the layers (at
      each layer, compose with b^-v for the basis b at each leading column with value v, recompute the coordinates;
      the layer's vector must end zero), 0 unsifted; for k = 3..10 the cubes of the layer-k g are trivial at level k
      and their layer-(k + 1) vectors have rank d_k, [2, 2, 3, 7, 7, 7, 12, 14]; the d_k sum to 68 and 24 * 3^68 =
      6675081346648644270174858629562264.
  A failure is a fault in the card as this seat reads it, or in this seat's reading or code; the note says which.
Reported, not judged: this seat's count of compositions in the SLP (the card's slp_ops is 1214, convention unstated);
how many LAYERS entries match under the other column order (pair-major, column 4 x pair + block).

PLANTS (--plant K# runs that part alone, exits 1 if caught; --control runs each alone in turn): K1 the last RREF step
dropped; K2 the coset word RRLL as RRLR; K3 R and r swapped in the permutation replay; K4 (run 2) the component order
(1, 1), (1, 2), (2, 1), (2, 2); K5 g63 dropped from layer 11's basis (the card's own control does the same).

RUN 2 (2026-12-02). Run 1 printed K1 to K5 all True, but its control failed: run 1's K4 plant (the Kempner exponent
e = m, without v_3(i!) + v_3(j!)) was not caught, because every LAYERS vector lies on pairs with i, j <= 2, where the
factorial correction is 0, and the higher pairs' coefficients of these elements happen to meet the stricter test.
Run 2 replaces that plant with the component order above; nothing else changed; the condition is as written.

NOT CHECKED HERE: the 3-adic series bound as a theorem (only on the maps computed), the pure mod-9 translation
structure of L_4, the countercheck's chart S'_11, the card's control, its custody and seals, P-630, P-882, B2006,
B2007, B2009, B2014.
"""
import hashlib
import math
import pathlib
import re
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
PARTS = ["K1", "K2", "K3", "K4", "K5"]
PLANT = sys.argv[sys.argv.index("--plant") + 1] if "--plant" in sys.argv else None
CONTROL = "--control" in sys.argv
DIMS = [2, 2, 3, 7, 7, 7, 12, 14, 14]
INV = {"L": "l", "R": "r", "l": "L", "r": "R"}


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- the certificate
def certificate(plant=None):
    raw = (HERE / "q0186_certificate.txt").read_text(encoding="ascii")
    flat = "".join(raw.split())
    a = flat.index("COSETS=")
    b = flat.index("]", flat.index("k11[")) + 1
    span = flat[a:b]
    cos = flat[a + len("COSETS="):flat.index("|", a)].split(",")
    gens_txt = flat[flat.index("GENS=") + 5:flat.index("|RREF=")]
    rref_txt = flat[flat.index("RREF=") + 5:flat.index("|LAYERS=")]
    lay_txt = flat[flat.index("LAYERS=") + 7:b]
    gens = []
    pat = re.compile(r"g(\d+)=(n?)(u(\d+)([LRlr])|cb(\d+)|cj([LRlr])(\d+)|cm(\d+)_(\d+))(?::(.*))?$")
    for ent in gens_txt.split(";"):
        mo = pat.match(ent)
        if mo is None:
            raise ValueError(ent)
        idx, neg = int(mo.group(1)), mo.group(2) == "n"
        if mo.group(4) is not None:
            seed = ("u", int(mo.group(4)), mo.group(5))
        elif mo.group(6) is not None:
            seed = ("cb", int(mo.group(6)))
        elif mo.group(7) is not None:
            seed = ("cj", mo.group(7), int(mo.group(8)))
        else:
            seed = ("cm", int(mo.group(9)), int(mo.group(10)))
        steps = [(s[0], int(s[1:])) for s in mo.group(11).split(",")] if mo.group(11) else []
        gens.append((idx, neg, seed, steps))
    rref = []
    for s in rref_txt.split(","):
        mo = re.match(r"g(\d+)([pm])(\d+)$", s)
        rref.append((int(mo.group(1)), mo.group(2), int(mo.group(3))))
    if plant == "K1":
        rref = rref[:-1]
    layers = {}
    for blk in re.finditer(r"k(\d+)\[([^\]]*)\]", lay_txt):
        k = int(blk.group(1))
        layers[k] = []
        for ent in blk.group(2).split(","):
            g, rest = ent.split("@")
            vec = {}
            for term in rest.split("+"):
                c, v = term.split("v")
                vec[int(c)] = int(v)
            layers[k].append((int(g[1:]), vec))
    return {"span": span, "cosets": cos, "gens": gens, "rref": rref, "layers": layers}


def k1(cert, plant=None):
    span = cert["span"]
    h = hashlib.sha256(span.encode("ascii")).hexdigest()[:16]
    counts = [len(cert["layers"].get(k, [])) for k in range(3, 12)]
    ids = sorted(g for k in cert["layers"] for g, _ in cert["layers"][k])
    ok = (len(span) == 6155 and h == "77f5dc85b6d8199f" and len(cert["cosets"]) == 24 and
          [g[0] for g in cert["gens"]] == list(range(68)) and len(cert["rref"]) == 154 and counts == DIMS and
          ids == list(range(68)))
    return ok, {"bytes": len(span), "sha": h, "cosets": len(cert["cosets"]), "gens": len(cert["gens"]),
                "rref": len(cert["rref"]), "layers": counts}


# ---------------------------------------------------------------- G_2 on O_9
def o9_maps():
    pts = sorted({(x, y, z) for x in (3, 6) for y in (3, 6) for z in (3, 6)})
    ix = {p: i for i, p in enumerate(pts)}
    f = {"L": lambda x, y, z: (x, z, (x * z - y) % 9), "R": lambda x, y, z: (z, y, (y * z - x) % 9),
         "l": lambda x, y, z: (x, (x * y - z) % 9, y), "r": lambda x, y, z: ((x * y - z) % 9, y, x)}
    return {w: tuple(ix[f[w](*p)] for p in pts) for w in f}


def pcomp(a, b):
    """(a o b) for permutations as tuples: apply b, then a."""
    return tuple(a[b[i]] for i in range(len(b)))


def word_perm(word, maps, ident):
    out = ident
    for ch in word:
        if ch != "e":
            out = pcomp(out, maps[ch])
    return out


def k2(cert, plant=None):
    maps = o9_maps()
    ident = tuple(range(8))
    group = {ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for w in ("L", "R"):
                h = pcomp(maps[w], g)
                if h not in group:
                    group.add(h)
                    nxt.append(h)
        frontier = nxt
    cos = list(cert["cosets"])
    if plant == "K2":
        cos[cos.index("RRLL")] = "RRLR"
    perms = [word_perm(c, maps, ident) for c in cos]
    where = {p: i for i, p in enumerate(perms)}
    table = {}
    ok = len(group) == 24 and len(set(perms)) == 24 and all(p in group for p in perms)
    if ok:
        for c in range(24):
            for w in "LRlr":
                table[(c, w)] = where[pcomp(maps[w], perms[c])]
    return ok, table, {"|<L, R> on O_9|": len(group), "distinct coset words": len(set(perms))}


# ---------------------------------------------------------------- the SLP, for any representation
def replay(cert, table, base, comp, ident):
    """base: maps for L, R, l, r; comp(a, b) = a o b. Returns g, g^-1 (final), the cosets, and a composition count."""
    ops = [0]

    def c(a, b):
        ops[0] += 1
        return comp(a, b)

    def word(wd):
        out = ident
        for ch in wd:
            if ch != "e":
                out = comp(out, base[ch])
        return out

    def word_inv(wd):
        out = ident
        for ch in reversed(wd):
            if ch != "e":
                out = comp(out, base[INV[ch]])
        return out
    u = [word(w) for w in cert["cosets"]]
    ui = [word_inv(w) for w in cert["cosets"]]
    g, gi = [], []
    for idx, neg, seed, steps in cert["gens"]:
        assert idx == len(g)
        if seed[0] == "u":
            cc, w = seed[1], seed[2]
            t = table[(cc, w)]
            cur, inv = c(ui[t], c(base[w], u[cc])), comp(ui[cc], comp(base[INV[w]], u[t]))
        elif seed[0] == "cb":
            i = seed[1]
            cur, inv = c(g[i], c(g[i], g[i])), comp(gi[i], comp(gi[i], gi[i]))
        elif seed[0] == "cj":
            w, i = seed[1], seed[2]
            cur, inv = c(base[w], c(g[i], base[INV[w]])), comp(base[w], comp(gi[i], base[INV[w]]))
        else:
            i, j = seed[1], seed[2]
            cur = c(g[i], c(g[j], c(gi[i], gi[j])))
            inv = comp(g[j], comp(g[i], comp(gi[j], gi[i])))
        for op, r in steps:
            if op == "p":
                cur, inv = c(g[r], cur), comp(inv, gi[r])
            else:
                cur, inv = c(gi[r], cur), comp(inv, g[r])
        if neg:
            cur, inv = inv, cur
        g.append(cur)
        gi.append(inv)
    for a, op, b in cert["rref"]:
        if op == "p":
            g[a], gi[a] = c(g[b], g[a]), comp(gi[a], gi[b])
        else:
            g[a], gi[a] = c(gi[b], g[a]), comp(gi[a], g[b])
    return g, gi, u, ui, ops[0]


def layer_of(cert):
    return {g: k for k in cert["layers"] for g, _ in cert["layers"][k]}


# ---------------------------------------------------------------- K3: literal permutations of O_2187
def gf3_rank(rows):
    M = np.array(rows, dtype=np.int64) % 3
    rank, ncol = 0, M.shape[1]
    for r in range(M.shape[0]):
        nz = np.nonzero(M[r])[0]
        if len(nz) == 0:
            continue
        p = nz[0]
        M[r] = (M[r] * (1 if M[r, p] == 1 else 2)) % 3
        for s in range(M.shape[0]):
            if s != r and M[s, p]:
                M[s] = (M[s] - M[s, p] * M[r]) % 3
        rank += 1
    return rank


class Orbit:
    def __init__(self, k):
        self.k, self.M = k, 3 ** k
        M = self.M
        fx = fy = fz = np.array([3], dtype=np.int64)
        seen = self.enc(fx, fy, fz)
        while len(fx):
            parts = [self.f(w, fx, fy, fz) for w in ("L", "R")]
            codes = np.unique(np.concatenate([self.enc(*p) for p in parts]))
            new = np.setdiff1d(codes, seen, assume_unique=True)
            seen = np.union1d(seen, new)
            fx, fy, fz = self.dec(new)
            assert len(seen) < 2_000_000
        self.codes = seen
        self.X = np.stack(self.dec(seen), axis=1)
        self.n = len(seen)

    def f(self, w, x, y, z):
        M = self.M
        if w == "L":
            return x, z, (x * z - y) % M
        if w == "R":
            return z, y, (y * z - x) % M
        if w == "l":
            return x, (x * y - z) % M, y
        return (x * y - z) % M, y, x

    def enc(self, x, y, z):
        return (x * self.M + y) * self.M + z

    def dec(self, c):
        M = self.M
        return c // (M * M), (c // M) % M, c % M

    def perm(self, w):
        X = self.X
        c = self.enc(*self.f(w, X[:, 0], X[:, 1], X[:, 2]))
        i = np.searchsorted(self.codes, c)
        assert np.all(self.codes[i] == c)
        return i.astype(np.int32)


def k3(cert, table, plant=None):
    orb = Orbit(7)
    X = orb.X
    base = {w: orb.perm(w) for w in "LRlr"}
    if plant == "K3":
        base["R"], base["r"] = base["r"], base["R"]
    ident = np.arange(orb.n, dtype=np.int32)
    g, gi, _, _, _ = replay(cert, table, base, lambda a, b: a[b], ident)
    lay = layer_of(cert)
    fix9 = all(np.array_equal(X[gg] % 9, X % 9) for gg in g)
    inv_ok = all(np.array_equal(gg[hh], ident) for gg, hh in zip(g, gi))
    triv, cube, ranks, deep = True, True, [], True
    for k in range(3, 8):
        rows = []
        for idx in [i for i in range(68) if lay[i] == k]:
            gg = g[idx]
            diff = (X[gg] - X) % 3 ** k
            triv = triv and bool(np.all(diff % 3 ** (k - 1) == 0))
            g3 = gg[gg[gg]]
            cube = cube and bool(np.all((X[g3] - X) % 3 ** k == 0))
            rows.append(((diff // 3 ** (k - 1)) % 3).reshape(-1))
        ranks.append(gf3_rank(rows))
    for idx in [i for i in range(68) if lay[i] >= 8]:
        deep = deep and np.array_equal(g[idx], ident)
    ok = orb.n == 472392 and fix9 and inv_ok and triv and cube and ranks == DIMS[:5] and deep
    return ok, {"|O_2187|": orb.n, "fix O_9": fix9, "g o g^-1": inv_ok, "trivial below": triv, "cubes": cube,
                "ranks k = 3..7": ranks, "layers 8..11 identity": deep}


# ---------------------------------------------------------------- K4, K5: the Hensel-Kempner chart at m = 9
MTOP = 9
MON = [(r, d - r) for d in range(MTOP + 1) for r in range(d + 1)]
NMON = len(MON)
MIX = {m: i for i, m in enumerate(MON)}
_P, _Q, _T = [], [], []
for _i, (_a, _b) in enumerate(MON):
    for _j, (_c, _d) in enumerate(MON):
        if _a + _b + _c + _d <= MTOP:
            _P.append(_i)
            _Q.append(_j)
            _T.append(MIX[(_a + _c, _b + _d)])
_P, _Q, _T = np.array(_P), np.array(_Q), np.array(_T)
MR = np.array([r for r, _ in MON])
MS = np.array([s_ for _, s_ in MON])
MDEG = MR + MS


def pmul(A, B, mod):
    w = (A[_P] * B[_Q]).astype(np.float64)
    out = np.bincount(_T, weights=w, minlength=NMON)
    return np.rint(out).astype(np.int64) % mod


def const(c):
    v = np.zeros(NMON, dtype=np.int64)
    v[0] = c
    return v


def var(i, coef=1, c0=0):
    v = const(c0)
    v[MIX[(1, 0)] if i == 1 else MIX[(0, 1)]] = coef
    return v


def subst(Gs, F1, F2, mod):
    """[G(F1, F2) for G in Gs], truncated at total degree MTOP, mod `mod`."""
    P2 = [const(1)]
    for _ in range(MTOP):
        P2.append(pmul(P2[-1], F2, mod))
    P2 = np.stack(P2)                                   # (10, NMON)
    out = []
    for G in Gs:
        Gm = np.zeros((MTOP + 1, MTOP + 1), dtype=np.int64)
        Gm[MR, MS] = G
        H = (Gm @ P2) % mod                              # row r: sum_s g_rs F2^s
        res = H[MTOP].copy()
        for r in range(MTOP - 1, -1, -1):
            res = (pmul(res, F1, mod) + H[r]) % mod
        out.append(res)
    return out


MOD9, MOD10 = 3 ** 9, 3 ** 10


def hensel(eps):
    a1, a2 = var(1, 3, 1), var(2, 3, 1)
    p12 = pmul(a1, a2, MOD10)
    cst = (pmul(a1, a1, MOD10) + pmul(a2, a2, MOD10)) % MOD10
    u = pow(2 * eps - 3, -1, MOD10)
    A = const(eps)
    for _ in range(40):
        f = (pmul(A, A, MOD10) - 3 * pmul(p12, A, MOD10) + cst) % MOD10
        if not f.any():
            break
        A = (A - u * f) % MOD10
    f = (pmul(A, A, MOD10) - 3 * pmul(p12, A, MOD10) + cst) % MOD10
    return A, (not f.any()) and A[0] == eps


def chart_gen(w, A):
    """the chart map of w: (perm, {eps: (F1, F2)}), and whether it is well defined."""
    polys, perm, ok = {}, {}, True
    for eps in (1, 2):
        a1, a2, a3 = var(1, 3, 1), var(2, 3, 1), A[eps]
        if w == "L":
            b = (a1, a3, (3 * pmul(a1, a3, MOD10) - a2) % MOD10)
        elif w == "R":
            b = (a3, a2, (3 * pmul(a2, a3, MOD10) - a1) % MOD10)
        elif w == "l":
            b = (a1, (3 * pmul(a1, a2, MOD10) - a3) % MOD10, a2)
        else:
            b = ((3 * pmul(a1, a2, MOD10) - a3) % MOD10, a2, a1)
        s1 = 1 if b[0][0] % 3 == 1 else -1
        s2 = 1 if b[1][0] % 3 == 1 else -1
        s3 = s1 * s2
        e2 = int((s3 * int(b[2][0])) % 3)
        F = []
        for s, bi in ((s1, b[0]), (s2, b[1])):
            v = (s * bi - const(1)) % MOD10
            ok = ok and bool(np.all(v % 3 == 0))
            F.append((v // 3) % MOD9)
        third = (s3 * b[2]) % MOD10
        ok = ok and np.array_equal(subst([A[e2]], F[0], F[1], MOD10)[0], third)
        perm[eps] = e2
        polys[eps] = (F[0], F[1])
    return (perm, polys), ok


def ccomp(a, b):
    """a o b on the chart."""
    pa, fa = a
    pb, fb = b
    perm, polys = {}, {}
    for eps in (1, 2):
        mid = pb[eps]
        F1, F2 = fb[eps]
        G1, G2 = fa[mid]
        perm[eps] = pa[mid]
        polys[eps] = tuple(subst([G1, G2], F1, F2, MOD9))
    return perm, polys


CID = ({1: 1, 2: 2}, {e: (var(1), var(2)) for e in (1, 2)})

STIR = [[0] * (MTOP + 1) for _ in range(MTOP + 1)]
STIR[0][0] = 1
for _r in range(1, MTOP + 1):
    for _i in range(1, _r + 1):
        STIR[_r][_i] = STIR[_r - 1][_i - 1] + _i * STIR[_r - 1][_i]
STIR = np.array(STIR, dtype=np.int64)


def v3(n):
    v = 0
    while n % 3 == 0 and n:
        n //= 3
        v += 1
    return v


VF = [v3(math.factorial(i)) for i in range(MTOP + 1)]


def residues(F, c, m, plant=None):
    """the falling-factorial coefficients of F - t_c, reduced to level m: {(i, j): (c_ij mod 3^m, e_ij)}"""
    mod = 3 ** m
    S = np.zeros((MTOP + 1, MTOP + 1), dtype=np.int64)
    keep = MDEG <= m
    S[MR[keep], MS[keep]] = F[keep] % mod
    if c == 1:
        S[1, 0] = (S[1, 0] - 1) % mod
    else:
        S[0, 1] = (S[0, 1] - 1) % mod
    C = (STIR.T @ S @ STIR) % mod                         # C[i, j] = sum_rs S[r, s] St(r, i) St(s, j)
    out = {}
    for d in range(m + 1):
        for i in range(d + 1):
            j = d - i
            e = m - VF[i] - VF[j]
            out[(i, j)] = (int(C[i, j]), e)
    return out


def coords(g, m, plant=None):
    """(trivial at level m + 1, i.e. k - 1; the F_3 vector at layer k = m + 2 as {column: value}; pair-major too)"""
    perm, polys = g
    if perm != {1: 1, 2: 2}:
        return False, None, None
    P = (m + 1) * (m + 2) // 2
    triv, vec, alt = True, {}, {}
    order = ((1, 1), (1, 2), (2, 1), (2, 2)) if plant == "K4" else ((1, 1), (2, 1), (1, 2), (2, 2))
    for blk, (c, eps) in enumerate(order):
        res = residues(polys[eps][c - 1], c, m, plant)
        for (i, j), (cij, e) in res.items():
            if e <= 0:
                continue
            if cij % 3 ** (e - 1):
                triv = False
            v = (cij % 3 ** e) // 3 ** (e - 1)
            if v:
                d = i + j
                pidx = d * (d + 1) // 2 + i
                vec[blk * P + pidx] = v
                alt[4 * pidx + blk] = v
    return triv, vec, alt


def is_identity(g):
    triv, vec, _ = coords(g, MTOP)
    return triv and not vec


def vals_ok(g):
    for eps in (1, 2):
        for F in g[1][eps]:
            for i, (r, s) in enumerate(MON):
                x = int(F[i]) % MOD9
                if x and v3(x) < r + s - 1:
                    return False
    return True


def chart_setup():
    A, hok = {}, True
    for eps in (1, 2):
        A[eps], o = hensel(eps)
        hok = hok and o
    base, wok = {}, True
    for w in "LRlr":
        base[w], o = chart_gen(w, A)
        wok = wok and o
    ids = all(is_identity(ccomp(base[a], base[b])) for a, b in (("l", "L"), ("L", "l"), ("r", "R"), ("R", "r")))
    return base, hok, wok, ids


def k4(cert, table, chart, plant=None):
    base, hok, wok, ids = chart
    g, gi, _, _, ops = replay(cert, table, base, ccomp, CID)
    lay = layer_of(cert)
    vals = all(vals_ok(b) for b in base.values()) and all(vals_ok(x) for x in g + gi)
    inv_ok = all(is_identity(ccomp(a, b)) for a, b in zip(g, gi))
    perm_ok = all(x[0] == {1: 1, 2: 2} for x in g)
    match, alt_match, triv, rref, ranks = True, 0, True, True, []
    for k in range(3, 12):
        m = k - 2
        vecs = []
        for gid, want in cert["layers"][k]:
            t, vec, alt = coords(g[gid], m, plant)
            triv = triv and t
            match = match and vec == want
            alt_match += int(alt == want)
            vecs.append(vec or {})
        leads = [min(v) if v else None for v in vecs]
        rref = rref and None not in leads and len(set(leads)) == len(leads) and all(
            v[l] == 1 and all(w.get(l, 0) == 0 for w in vecs if w is not v) for v, l in zip(vecs, leads))
        ncol = 4 * (m + 1) * (m + 2) // 2
        ranks.append(gf3_rank([[v.get(c, 0) for c in range(ncol)] for v in vecs]) if vecs else 0)
    ok = hok and wok and ids and vals and inv_ok and perm_ok and triv and match and rref and ranks == DIMS
    return ok, (g, gi, ops), {"Hensel": hok, "maps well defined": wok, "l o L etc. identity": ids,
                              "v_3 bound": vals, "g o g^-1": inv_ok, "sheets fixed": perm_ok,
                              "trivial below": triv, "LAYERS match": match, "RREF": rref, "ranks": ranks,
                              "SLP compositions": ops, "matches under pair-major order": alt_match}


def k5(cert, table, chart, replayed, plant=None):
    base = chart[0]
    g, gi, _ = replayed
    lay = layer_of(cert)
    basis = {}
    for k in range(3, 12):
        bl = []
        for gid, vec in cert["layers"][k]:
            if plant == "K5" and gid == 63:
                continue
            bl.append((min(vec), gid))
        basis[k] = bl
    inv2 = {i: ccomp(gi[i], gi[i]) for i in range(68)}

    def sift(h):
        for k in range(3, 12):
            m = k - 2
            for _ in range(3):
                t, vec, _ = coords(h, m)
                if not t or vec is None:
                    return False
                if not vec:
                    break
                for lead, gid in basis[k]:
                    e = vec.get(lead, 0)
                    if e:
                        h = ccomp(gi[gid] if e == 1 else inv2[gid], h)
                        t, vec, _ = coords(h, m)
                        if not t:
                            return False
            t, vec, _ = coords(h, m)
            if not t or vec:
                return False
        return is_identity(h)
    u = [None] * 24
    ui = [None] * 24
    for c, wd in enumerate(cert["cosets"]):
        x, y = CID, CID
        for ch in wd:
            if ch != "e":
                x = ccomp(x, base[ch])
        for ch in reversed(wd):
            if ch != "e":
                y = ccomp(y, base[INV[ch]])
        u[c], ui[c] = x, y
    groups = {"Reidemeister-Schreier": [], "conjugates": [], "cubes": [], "commutators": []}
    for c in range(24):
        for w in "LRlr":
            groups["Reidemeister-Schreier"].append(ccomp(ui[table[(c, w)]], ccomp(base[w], u[c])))
    for w in "LRlr":
        for i in range(68):
            groups["conjugates"].append(ccomp(base[w], ccomp(g[i], base[INV[w]])))
    cubes = [ccomp(g[i], ccomp(g[i], g[i])) for i in range(68)]
    groups["cubes"] = cubes
    for i in range(68):
        for j in range(i + 1, 68):
            groups["commutators"].append(ccomp(g[i], ccomp(g[j], ccomp(gi[i], gi[j]))))
    sizes = {name: len(v) for name, v in groups.items()}
    unsifted = {name: sum(1 for h in v if not sift(h)) for name, v in groups.items()}
    cub_ok, cub_ranks = True, []
    for k in range(3, 11):
        m1 = k - 1
        rows = []
        for gid, _ in cert["layers"][k]:
            t, vec, _ = coords(cubes[gid], m1)
            cub_ok = cub_ok and t
            ncol = 4 * (m1 + 1) * (m1 + 2) // 2
            rows.append([(vec or {}).get(c, 0) for c in range(ncol)])
        cub_ranks.append(gf3_rank(rows))
    total = sum(DIMS)
    order = 24 * 3 ** total
    ok = (sizes == {"Reidemeister-Schreier": 96, "conjugates": 272, "cubes": 68, "commutators": 2278} and
          sum(unsifted.values()) == 0 and cub_ok and cub_ranks == DIMS[:8] and total == 68 and
          order == 6675081346648644270174858629562264)
    return ok, {"sifted": sizes, "unsifted": unsifted, "cubes trivial at level k": cub_ok,
                "cubing ranks": cub_ranks, "sum": total, "|G_11|": order}


# ---------------------------------------------------------------- the run
def run(only, plant=None, rep=None):
    rep = {} if rep is None else rep
    res = {}
    cert = certificate(plant)
    if "K1" in only:
        res["K1"], rep["K1"] = k1(cert, plant)
    need_table = any(p in only for p in ("K2", "K3", "K4", "K5"))
    if need_table:
        ok2, table, r2 = k2(cert, plant)
        if "K2" in only:
            res["K2"], rep["K2"] = ok2, r2
        if not table:
            for p in only:
                res.setdefault(p, False)
            return res
    if "K3" in only:
        res["K3"], rep["K3"] = k3(cert, table, plant)
    if "K4" in only or "K5" in only:
        chart = chart_setup()
        ok4, replayed, r4 = k4(cert, table, chart, plant)
        if "K4" in only:
            res["K4"], rep["K4"] = ok4, r4
        if "K5" in only:
            res["K5"], rep["K5"] = k5(cert, table, chart, replayed, plant)
    return res


def main():
    if PLANT:
        held = run([PLANT], PLANT)[PLANT]
        print("plant %s alone, its check holds: %s" % (PLANT, held))
        sys.exit(1 if not held else 0)
    if CONTROL:
        caught = {p: not run([p], p)[p] for p in PARTS}
        print("CONTROL: each planted check fails: %s (%s)" % (all(caught.values()), caught))
        sys.exit(1 if all(caught.values()) else 0)
    rep = {}
    res = run(PARTS, None, rep)
    for p, name in (("K1", "the transcription"), ("K2", "G_2 on O_9"), ("K3", "literal permutations of O_2187"),
                    ("K4", "the chart at k = 11 and LAYERS"), ("K5", "the sifting and the cubing")):
        say("%s %s %s: %s" % (p, name, rep[p], res[p]))
    say("VERDICT: the card holds where this seat checks it (K1-K5): %s; %s" % (all(res.values()), res))


if __name__ == "__main__":
    main()
