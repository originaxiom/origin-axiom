"""Card W-G4, steps 1 and 2: every irreducible E of the knot's image modulo 16 (levels 4 and 8 among them), the walls of every F x E, and LIST A, the
rule of A141 unchanged. numpy only; reads no file of main's.   python3 wg4_walls.py [plant]
Method: Gamma(4)/Gamma(16) = {1 + 4X} is abelian of order 4^6. Its characters fall into orbits under G4; the irreducibles over an orbit are induced from
the stabiliser T of one character psi, from the irreducibles of T on which Gamma(4) acts by psi, that is of the twisted group algebra of T/Gamma(4)."""
import sys, json, os, itertools
from fractions import Fraction as Fr
from collections import Counter, defaultdict
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); PLANT = "plant" in sys.argv; bad = []
def ck(n, ok): print(("ok    " if ok else "FAILS ")+n, flush=True); (None if ok else bad.append(n))
# --- matrices over Z[w]/16, w^2 = -1 - w: arrays (..., 8), rows first, each entry (p, q) for p + q w
def mul(g, h, m=16):
    g, h = np.broadcast_arrays(np.asarray(g), np.asarray(h)); r = np.empty(g.shape, dtype=np.int64)
    for i in (0, 1):
        for j in (0, 1):
            p = q = 0
            for k in (0, 1):
                a, b, c, d = g[..., 4*i+2*k], g[..., 4*i+2*k+1], h[..., 4*k+2*j], h[..., 4*k+2*j+1]; p = p+a*c-b*d; q = q+a*d+b*c-b*d
            r[..., 4*i+2*j] = p % m; r[..., 4*i+2*j+1] = q % m
    return r
def inv(g, m=16): g = np.asarray(g); return np.stack([g[..., 6], g[..., 7], -g[..., 2], -g[..., 3], -g[..., 4], -g[..., 5], g[..., 0], g[..., 1]], -1) % m
M = lambda *x: np.array(x, dtype=np.int64) % 16
a, b, ONE, NEG = M(1, 0, 1, 0, 0, 0, 1, 0), M(1, 0, 0, 0, 0, -1, 1, 0), M(1, 0, 0, 0, 0, 0, 1, 0), M(-1, 0, 0, 0, 0, 0, -1, 0); G = {"a": a, "b": b, "A": inv(a), "B": inv(b)}
def word(w, D=G, f=mul, one=ONE):
    r = one
    for c in w: r = f(r, D[c])
    return r
L = word("BabAAbaB"); ck("the relation a W = W b, W = bABa, and L commutes with a", (mul(a, word("bABa")) == mul(word("bABa"), b)).all() and (mul(L, a) == mul(a, L)).all())
# --- G4 with lifts to level 16
key = lambda g: tuple(int(x) for x in g % 4); IX = {key(ONE): 0}; LIFT = [ONE]; i = 0
while i < len(LIFT):
    for s in (a, b):
        g = mul(LIFT[i], s)
        if key(g) not in IX: IX[key(g)] = len(LIFT); LIFT.append(g)
    i += 1
LIFT = np.array(LIFT); n4 = len(LIFT); ck("|G4| = 320", n4 == 320); pw = 4**np.arange(8); code = np.full(4**8, -1); code[(LIFT % 4)@pw] = np.arange(n4); idx = lambda g: code[(np.asarray(g) % 4)@pw]
LI = inv(LIFT); PROD = idx(mul(LIFT[:, None], LIFT[None])); INV4 = idx(LI)
def coord(g): X = ((np.asarray(g)-ONE) % 16)//4; return X[..., [0, 1, 2, 3, 4, 5]]                     # 1 + 4X -> (x, y, z) in (Z[w]/4)^3
BAS = np.array([(ONE+4*np.array(v)) % 16 for v in ((1, 0, 0, 0, 0, 0, -1, 0), (0, 1, 0, 0, 0, 0, 0, -1), (0, 0, 1, 0, 0, 0, 0, 0), (0, 0, 0, 1, 0, 0, 0, 0), (0, 0, 0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 0, 1, 0, 0))])
CON = coord(mul(mul(LI[:, None], BAS[None]), LIFT[:, None])).transpose(0, 2, 1)                       # CON[h]: X -> h^-1 X h in coordinates
ALLP = np.array(list(itertools.product(range(4), repeat=6))); enc = lambda v: (np.asarray(v) % 4)@(4**np.arange(5, -1, -1)); act = lambda h, v: (v@CON[h]) % 4    # (h psi)(X) = psi(h^-1 X h)
seen = np.zeros(4096, bool); ORB = []
for c in range(4096):
    if seen[c]: continue
    im = enc(np.einsum("j,hjk->hk", ALLP[c], CON)); pts, first = np.unique(im, return_index=True); seen[pts] = True; ORB.append((ALLP[c], pts, first, np.nonzero(im == c)[0]))
print("orbits of G4 on the 4096 characters of Gamma(4)/Gamma(16):", len(ORB), "| sizes:", dict(Counter(len(o[1]) for o in ORB)))
# --- the elements at which characters are taken: a^i L^j, -1, and fingerprints
apow = [ONE]; lpow = [ONE]
for _ in range(15): apow.append(mul(apow[-1], a))
for _ in range(7): lpow.append(mul(lpow[-1], L))
PER = np.array([mul(x, y) for x in apow for y in lpow]); rng = np.random.default_rng(16); WORDS = ["", "a", "b", "ab", "aB", "aab", "abb", "aabb", "aabAB", "abAB", "aaab", "aaaabb", "abAAb"]+["".join(rng.choice(list("abAB"), 14)) for _ in range(40)]
CH4 = np.zeros(n4, int); [CH4.__setitem__(idx(mul(LIFT[h], s)), (CH4[h]+1) % 4) for h in range(n4) for s in (a, b)]                        # the exponent sum modulo 4, a character of G4
assert CH4[0] == 0 and all((CH4[idx(mul(LIFT, s))] == (CH4+1) % 4).all() for s in (a, b))
def gam(v): X = np.array([v[0], v[1], v[2], v[3], v[4], v[5], -v[0], -v[1]]); return (ONE+4*X) % 16
RND = [gam(v) for v in rng.integers(0, 4, (200, 6))]+[mul(NEG, gam(v)) for v in rng.integers(0, 4, (200, 6))]+[mul(LIFT[rng.integers(n4)], gam(rng.integers(0, 4, 6))) for _ in range(500)]          # (third version: the first took the words alone; the second left out -1 times Gamma(4), where the characters of dimension 160 differ)
WD = np.concatenate([np.array([word(w) for w in WORDS]), np.array(RND)]); EXPO = CH4[idx(WD)]; TEST = np.concatenate([PER, NEG[None], WD]); nP = len(PER)
IR = []; tot = 0; tau4 = 1j**np.arange(4); planted = False
for oi, (psi, pts, first, S) in enumerate(ORB):
    val = lambda A: tau4[(coord(A)@psi) % 4]                                                         # psi on Gamma(4)/Gamma(16)
    ns = len(S); loc = np.full(n4, -1); loc[S] = np.arange(ns); LS = LIFT[S]; pr = loc[PROD[np.ix_(S, S)]]; assert (pr >= 0).all()
    al = val(mul(mul(LS[:, None], LS[None]), LI[S][pr]))                                               # h k = al(h, k) (hk)
    if PLANT and not planted and ns > 4 and psi.any(): al = al.copy(); al[2, 3] *= 1j; planted = True
    H = np.zeros((ns, ns), complex); rg = np.random.default_rng(1000+oi)
    for h in range(ns): H[pr[:, h], np.arange(ns)] += (rg.normal()+1j*rg.normal())*al[:, h]           # the right action, which commutes with the left one
    w, V = np.linalg.eigh(H+H.conj().T); i = 0; got = []
    gi = LIFT[first]; gI = LI[first]; Y = mul(mul(gI[:, None], TEST[None]), gi[:, None]); hy = loc[idx(Y)]; ins = hy >= 0; av = np.where(ins, val(mul(LI[S][np.where(ins, hy, 0)], Y)), 0)
    while i < ns:
        j = i
        while j < ns and abs(w[j]-w[i]) < 1e-7: j += 1
        Q = V[:, i:j]; R = Q@Q.conj().T; tr = np.array([np.sum(al[h]*R[np.arange(ns), pr[h]]) for h in range(ns)])   # tr of the left action of h on this copy
        d = j-i; i = j
        if any(np.abs(tr-t).max() < 1e-6 for t, *_ in got): continue
        got.append((tr, d, Q)); ch = (av*tr[np.where(ins, hy, 0)]).sum(0)
        IR.append({"orbit": oi, "dim": d*len(pts), "d": d, "psi": psi, "chi": ch, "Q": Q, "level": 4 if not psi.any() else 8 if not (psi % 2).any() else 16})
    s2 = sum(d*d for _, d, _ in got)
    if s2 != ns: print("      orbit %d: the squares over the stabiliser sum to %d, not %d" % (oi, s2, ns))
for e in IR:
    c = e["chi"]; e["s"] = 0 if (c[nP]/c[nP+1]).real > 0 else 1; T = c[:nP].reshape(16, 8); f = np.fft.fft2(T)/nP; m = np.rint(f.real).astype(int); e["err"] = np.abs(f-m).max()
    e["parts"] = {(Fr(t, 16), Fr(l, 8)): int(m[t, l]) for t in range(16) for l in range(8) if m[t, l]}
ck("E1: the squares of the dimensions sum to 1310720", sum(e["dim"]**2 for e in IR) == 1310720); ck("E1: levels 4 and 8 alone: 320 and 20480", sum(e["dim"]**2 for e in IR if e["level"] == 4) == 320 and sum(e["dim"]**2 for e in IR if e["level"] <= 8) == 20480)
ck("every multiplicity at the cusp is whole (largest error %.0e) and they sum to the dimension" % max(e["err"] for e in IR), max(e["err"] for e in IR) < 1e-6 and all(sum(e["parts"].values()) == e["dim"] for e in IR))
print("irreducibles by level and dimension:", {lv: dict(sorted(Counter(e["dim"] for e in IR if e["level"] == lv).items())) for lv in (4, 8, 16)}, "| in all", len(IR))
# --- labels, sorted by level, dimension, sign and a fingerprint; twists by the character with value i on the meridian
fp = lambda c: tuple(np.round(np.concatenate([c[nP+1:].real, c[nP+1:].imag]), 4)+0.); IR.sort(key=lambda e: (e["level"], e["dim"], e["s"], fp(e["chi"])))
for lv in (4, 8, 16):
    for k, e in enumerate([e for e in IR if e["level"] == lv]): e["name"] = "%d.%d" % (lv, k)
FPS = np.array([e["chi"][nP+1:] for e in IR])
def twist(k, v): c = FPS[k]*1j**(v*EXPO); d = np.abs(FPS-c).max(1); j = int(d.argmin()); assert d[j] < 1e-5 and np.partition(d, 1)[1] > 1e-3; return j
TW = [[twist(k, v) for v in range(4)] for k in range(len(IR))]
# --- counted phases and walls
half, third = Fr(1, 2), Fr(1, 3); FAM = {"1": (0, [Fr(0)]), "2": (half, [third, -third]), "3": (0, [Fr(0), third, -third])}
def counted(k, f): l0 = FAM[f][0]; c = Counter(); [c.update({t: m}) for (t, l), m in IR[k]["parts"].items() if (l+l0) % 1 == half]; return c
def walls(k, f): c = Counter(); [c.update({(-t-x) % 1: m}) for t, m in counted(k, f).items() for x in FAM[f][1]]; return c
SETS = [frozenset([Fr(q, 4)]) for q in range(4)]+[frozenset([Fr(1, 8), Fr(5, 8)]), frozenset([Fr(3, 8), Fr(7, 8)]), frozenset(Fr(q, 16) for q in (1, 5, 9, 13)), frozenset(Fr(q, 16) for q in (3, 7, 11, 15))]
ck("E2: the counted phases are unions of the sets of the card, with equal numbers of parts in each", all(all(len({c[t] for t in S}) == 1 for S in SETS) for k in range(len(IR)) for f in ("1", "2") for c in [counted(k, f)]))
def arcs(W):                                                                                           # (start, length, twelfths k with k/12 strictly inside)
    ws = sorted(W); out = []
    for j, w in enumerate(ws): hi = ws[(j+1) % len(ws)]+(1 if j == len(ws)-1 else 0); out.append((w, hi-w, [k for k in range(12) if any(w < Fr(k, 12)+s < hi for s in (0, 1))]))
    return out
def member(k, f, tw):                                                                                  # the bundle (F, E) twisted by exp(2 pi i tw/12) on the meridian
    u, v = tw % 3, (-tw) % 4; return (f+"'"*u if f != "3" else "3"), TW[k][v]
def rule(W):                                                                                           # A141's rule: exactly two walls, a strictly shorter arc; its twelfths
    if len(W) != 2: return []
    A = arcs(W); A.sort(key=lambda x: x[1]); return A[0][2] if A[0][1] < A[1][1] else []
TABLE = defaultdict(list); PICK = defaultdict(set); done = set()
for f in "123":
    for k in range(len(IR)):
        if (f, k) in done: continue
        mem = [member(k, f, t) for t in range(12)]; [done.add((f, j)) for j in TW[k]]; W = walls(k, f); W0 = {w: m for w, m in W.items()}; A = arcs(W); lv = IR[k]["level"]
        TABLE[lv, f].append((k, W0, A)); [PICK[lv, f].add(mem[t]) for t in rule(W)]
show = lambda W: "{"+", ".join("%s x%d" % (w, W[w]) for w in sorted(W))+"}"
print("\nWALLS, by level and F: how many Z/12-orbits show each pattern (lengths of the arcs with the twelfths inside, up to rotation)")
for lv in (4, 8, 16):
    for f in "123":
        P = Counter()
        for k, W, A in TABLE[lv, f]: s = [("%s(%d)" % (l, len(t))) for _, l, t in A]; P["no wall" if not s else " ".join(min(s[i:]+s[:i] for i in range(len(s))))] += 1
        print("  level %2d, F = %s: %d orbits" % (lv, f, len(TABLE[lv, f]))); [print("      %4d  %s" % (n, p)) for p, n in P.most_common()]
print("\nLIST A: exactly two walls, strictly inside the strictly shorter arc")
nm = lambda x: "%s x %s" % (x[0], IR[x[1]]["name"])
for lv in (4, 8, 16):
    for f in "123": P = sorted(PICK[lv, f], key=lambda x: (IR[x[1]]["dim"], x[1], x[0])); print("  level %2d, F = %s: %d bundles; dimensions of E: %s" % (lv, f, len(P), dict(sorted(Counter(IR[x[1]]["dim"] for x in P).items()))), "" if len(P) > 40 or not P else "| "+", ".join(map(nm, P)))
ck("level 4 gives six bundles, all doublets", len(PICK[4, "2"]) == 6 and not PICK[4, "1"] and not PICK[4, "3"]); ck("E3: every doublet with exactly two walls has them at twelfths, three inside", all(all((12*w).denominator == 1 for w in W) and sorted(len(t) for *_, t in A) == [3, 7] for lv in (4, 8, 16) for k, W, A in TABLE[lv, "2"] if len(W) == 2))
if not PLANT:
    R = lambda z: [round(float(z.real), 6)+0., round(float(z.imag), 6)+0.]
    json.dump({"words": WORDS, "irreps": [{"name": e["name"], "level": e["level"], "dim": e["dim"], "sign of -1": 1-2*e["s"], "parts": [[str(t), str(l), m] for (t, l), m in sorted(e["parts"].items())], "traces": [R(z) for z in e["chi"][nP+1:nP+14]], "twists": [IR[j]["name"] for j in TW[k]]} for k, e in enumerate(IR)]}, open(os.path.join(HERE, "irreps.json"), "w"))
    json.dump({"rule": "A141 unchanged", "bundles": {"level %d, F = %s" % (lv, f): sorted([x[0], IR[x[1]]["name"]] for x in PICK[lv, f]) for lv in (4, 8, 16) for f in "123"}}, open(os.path.join(HERE, "list_A.json"), "w"), indent=1)
print("\n%d checks fail%s" % (len(bad), ": "+"; ".join(bad) if bad else ""))
if __name__ == "__main__": sys.exit(1 if bad else 0)
