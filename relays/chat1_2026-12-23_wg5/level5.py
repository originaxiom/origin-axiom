"""Card W-G5, one step further: the image of the knot's group modulo 5, its irreducibles, the mirror's sums of signs, LIST D. numpy.   python3 level5.py [plant]
O/5 is the field of 25 elements. Every irreducible but the trivial one sits exactly once in a representation induced from a non-trivial character of the unipotent group (Gelfand and Graev);
two such characters, one from each square class, give them all. The rule is that of sign_rule.py (W-G4): mu: a -> a, b -> b a B, U V(g) = V(mu g) U, U U = V(a); 2I = the sum over the parts with
L = -1, of phase t + x = n + t', t' in (0, 1), of (-1)^n trace(U)/e(t/2)."""
import sys, os, json, itertools
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); PLANT = "plant" in sys.argv; bad = []; p = 5
def ck(n, ok): print(("ok    " if ok else "FAILS ")+n, flush=True); (None if ok else bad.append(n))
r = lambda x, y: ((x[0]*y[0]-x[1]*y[1]) % p, (x[0]*y[1]+x[1]*y[0]-x[1]*y[1]) % p); ad = lambda x, y: ((x[0]+y[0]) % p, (x[1]+y[1]) % p); ng = lambda x: (-x[0] % p, -x[1] % p)
mul = lambda g, h: tuple(ad(r(g[2*i], h[j]), r(g[2*i+1], h[2+j])) for i in (0, 1) for j in (0, 1)); inv = lambda g: (g[3], ng(g[1]), ng(g[2]), g[0]); O, I = (0, 0), (1, 0); ONE = (I, O, O, I); a, b = (I, I, O, I), (I, O, (0, 4), I); D0 = {"a": a, "b": b, "A": inv(a), "B": inv(b)}
def word(w):
    x = ONE
    for c in w: x = mul(x, D0[c])
    return x
EL = {ONE: 0}; todo = [ONE]
for g in todo:
    for s in (a, b):
        x = mul(g, s)
        if x not in EL: EL[x] = len(EL); todo.append(x)
ck("the image modulo 5 is all of SL(2, F_25), of order 15600", len(EL) == 15600); L = word("BabAAbaB"); print("the longitude modulo 5:", L)
F = list(itertools.product(range(p), repeat=2)); FN = [x for x in F if x != O]; sq = {r(x, x) for x in FN}; e5 = np.exp(2j*np.pi*np.arange(5)/5)
tr = lambda x: (2*x[0]-x[1]) % p                                           # trace from F_25 to F_5: w + w^2 = -1
def induced(c):
    """functions with f(u g) = psi(u) f(g), psi(1, x; 0, 1) = e(tr(c x)/5): basis the 624 bottom rows; g acts on the right"""
    rows = {v: i for i, v in enumerate(v for v in itertools.product(F, F) if v != (O, O))}; rep = {}
    for (u, v) in rows:                                                    # one matrix with this bottom row
        rep[(u, v)] = next((x, y, u, v) for x in F for y in F if ad(r(x, v), ng(r(y, u))) == I) if False else None
    def lift(u, v):
        n = r(ad(r(u, u), ng(r(u, v))), I); iv = lambda x: next(y for y in FN if r(x, y) == I)
        return (iv(v), O, u, v) if v != O else (O, ng(iv(u)), u, v)
    LI = {k: lift(*k) for k in rows}; out = {}
    for nm, g in (("a", a), ("b", b)):
        M = np.zeros((624, 624), complex)
        for k, i in rows.items():
            h = mul(LI[k], g); j = (h[2], h[3]); u = mul(h, inv(LI[j])); assert u[0] == I == u[3] and u[2] == O; M[i, rows[j]] = e5[tr(r(c, u[1]))]
        out[nm] = M
    return out
H = lambda M: M.conj().T
def wd(w, D):
    x = np.eye(len(D["a"]), dtype=complex)
    for c in w: x = x@(D[c] if c in D else H(D[c.lower()]))
    return x
def split(R, seed):
    """the irreducible parts, from a random element that commutes with the group"""
    n = 624; X = np.random.default_rng(seed).normal(size=(n, n))+1j*np.random.default_rng(seed+1).normal(size=(n, n)); X = X+H(X)
    pa, pb = (np.argmax(np.abs(R[s]), 1) for s in "ab"); ca, cb = (R[s][np.arange(n), q] for s, q in (("a", pa), ("b", pb))); ia, ib = np.argsort(pa), np.argsort(pb)
    f = lambda X, q, c: (c[:, None]*X[np.ix_(q, q)])*c.conj()[None]        # R X R^*
    g = lambda X, q, i, c: ((c.conj()[:, None]*X)*c[None])[np.ix_(i, i)]
    for k in range(3000):
        Y = (2*X+f(X, pa, ca)+f(X, pb, cb)+g(X, pa, ia, ca)+g(X, pb, ib, cb))/6; st = np.abs(Y-X).max(); X = Y
        if st < 1e-15: break
    w, V = np.linalg.eigh(X); i = 0; out = []
    while i < n:
        j = i
        while j < n and w[j]-w[i] < 1e-8: j += 1
        Q = V[:, i:j]; out.append({s: H(Q)@R[s]@Q for s in "ab"}); i = j
    return out
W = ["", "a", "b", "ab", "aB", "aab", "abb", "aabb", "aabAB", "abAB", "aaab", "abAAb", "BabAAbaB", "abABa"*2]; rg = np.random.default_rng(5); W += ["".join(rg.choice(list("abAB"), 12)) for _ in range(30)]
nonsq = next(x for x in FN if x not in sq); IR = [{"D": {s: np.eye(1, dtype=complex) for s in "ab"}}]
for c, seed in ((I, 1), (nonsq, 11)):
    for D in split(induced(c), seed): IR.append({"D": D})
UN = []
for e in IR:
    e["chi"] = np.array([np.trace(wd(w, e["D"])) for w in W]); e["dim"] = len(e["D"]["a"])
    if not any(np.abs(e["chi"]-f["chi"]).max() < 1e-6 for f in UN): UN.append(e)
IR = sorted(UN, key=lambda e: (e["dim"], tuple(np.round(np.concatenate([e["chi"].real, e["chi"].imag]), 4)+0.)))
for i, e in enumerate(IR): e["name"] = "5.%d" % i
ck("29 irreducibles, the squares of the dimensions sum to 15600: %s" % dict(sorted(Counter(e["dim"] for e in IR).items())), len(IR) == 29 and sum(e["dim"]**2 for e in IR) == 15600)
ck("each satisfies the knot's relation and is unitary to 1e-9", all(np.abs(wd("abABa", e["D"])-wd("bABab", e["D"])).max() < 1e-9 and np.abs(e["D"]["a"]@H(e["D"]["a"])-np.eye(e["dim"])).max() < 1e-9 for e in IR))
def intertwiner(D):
    A, B, B2 = D["a"], D["b"], wd("baB", D); n = len(A); K = np.concatenate([np.kron(np.eye(n), A.T)-np.kron(A, np.eye(n)), np.kron(np.eye(n), B.T)-np.kron(B2, np.eye(n))]); _, s, Vh = np.linalg.svd(K, full_matrices=False)   # U A = A U, U B = B2 U, rows of U in order
    if s[-1] > 1e-8: return None
    assert n == 1 or s[-2] > 1e-6; U = Vh[-1].conj().reshape(n, n); U = U/np.sqrt(np.trace(U@H(U)).real/n); c = np.trace(H(A)@U@U)/n; U = U/np.sqrt(c); assert np.abs(U@B-B2@U).max() < 1e-7 and np.abs(U@U-A).max() < 1e-7; return U
qm = lambda t: np.array([[t[0]+1j*t[1], t[2]+1j*t[3]], [-t[2]+1j*t[3], t[0]-1j*t[1]]])/2
T2 = next(D for x, y in itertools.product(itertools.product((-1, 1), repeat=4), repeat=2) if x[0] == y[0] == -1 and x != y for D in [{"a": qm(x), "b": qm(y)}] if np.abs(wd("abABa", D)-wd("bABab", D)).max() < 1e-12 and np.abs(D["a"]@D["b"]-D["b"]@D["a"]).max() > .1)
SI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1+0j, -1])]; T3 = {s: np.array([[np.trace(x@T2[s]@y@H(T2[s]))/2 for y in SI] for x in SI]) for s in "ab"}; FM = {"1": {s: np.eye(1, dtype=complex) for s in "ab"}, "2": T2, "3": T3}; UF = {f: intertwiner(FM[f]) for f in FM}; assert all(u is not None for u in UF.values())
N = 60
def parts(f, D, U):
    A, U = np.kron(FM[f]["a"], D["a"]), np.kron(UF[f], U); Lm = wd("BabAAbaB", {s: np.kron(FM[f][s], D[s]) for s in "ab"}); n = len(A); x = np.eye(n, dtype=complex); PL = np.zeros((n, n), complex)
    for j in range(30): PL += (-1.)**j*x/30; x = x@Lm
    w, Z = np.linalg.eigh((PL+H(PL))/2); Z = Z[:, w > .5]; out, num = {}, {}
    if not Z.shape[1]: return out, num
    a_, u_ = H(Z)@A@Z, H(Z)@U@Z; pw = [np.eye(Z.shape[1], dtype=complex)]
    for _ in range(N-1): pw.append(pw[-1]@a_)
    for k in range(N):
        P = sum(np.exp(-2j*np.pi*j*k/N)*pw[j] for j in range(N))/N; m = np.trace(P).real
        if m > .5: s = np.trace(P@u_)*np.exp(-1j*np.pi*k/N); assert abs(s.imag) < 1e-6 and abs(s.real-round(s.real)) < 1e-6; out[Fr(k, N)] = int(round(s.real)); num[Fr(k, N)] = int(round(m))
    return out, num
if PLANT: IR[3]["D"]["b"] = IR[3]["D"]["b"]*np.exp(2j*np.pi/7)
LIST = []; kept = 0; print("\nthe bundles kept by the mirror: E, dimension, sign of -1, F: walls x (sum of signs of parts), then 2I at x = 0, 1/3, 2/3")
for e in IR:
    U = intertwiner(e["D"]); kept += U is not None
    if U is None: continue
    sg = np.trace(wd("BabAAbaB"*5, e["D"])).real/e["dim"]                  # L^5 = -1
    for f in "123":
        s, num = parts(f, e["D"], U); line = []
        for k in range(3):
            tot, wall = 0, False
            for t, v in s.items():
                y = t+Fr(k, 3)
                if y.denominator == 1: wall = True; continue
                tot += v*(-1)**(y.numerator//y.denominator)
            nm = f+"'"*k if f != "3" else "3"; line.append("w" if wall else tot)
            if not wall and tot: LIST.append([nm, e["name"], e["dim"], tot//2 if tot % 2 == 0 else tot/2]) if [nm, e["name"]] not in [x[:2] for x in LIST] else None
        print("  %-5s dim %2d, -1 as %+d, F = %s: %s | %s" % (e["name"], e["dim"], round(sg), f, ", ".join("%s (%+d of %d)" % ((-t) % 1, s[t], num[t]) for t in sorted(s)) or "no wall", line))
ck("%d of 29 irreducibles are kept by the mirror" % kept, kept > 0); ck("2I is even off the walls", all(isinstance(x[3], int) for x in LIST))
new = [x for x in LIST if x[1] != "5.0"]; dF = {"1": 1, "2": 2, "3": 3}
print("\nLIST D: %d bundles new at level 5 with I not zero; |I|: %s; ranks: %s" % (len(new), dict(Counter(abs(x[3]) for x in new)), dict(sorted(Counter(dF[x[0][0]]*x[2] for x in new).items())))); print("  ", ", ".join("%s x %s (rank %d, I = %+d)" % (x[0], x[1], dF[x[0][0]]*x[2], x[3]) for x in new)); print("   with E trivial (the bundles of 2T alone):", [x for x in LIST if x[1] == "5.0"])
if not PLANT:
    json.dump({"rule": "the mirror's sum of signs not zero (sign_rule.py of W-G4), image modulo 5", "bundles": new, "words": W[:14], "traces": {e["name"]: [[round(float(z.real), 6)+0., round(float(z.imag), 6)+0.] for z in e["chi"][:14]] for e in IR}}, open(os.path.join(HERE, "list_D.json"), "w"), indent=1)
    np.savez_compressed(os.path.join(HERE, "matrices_level5.npz"), **{e["name"]: np.stack([e["D"][s] for s in "ab"]) for e in IR if e["name"] in {x[1] for x in new}})
print("\n%d checks fail" % len(bad)); sys.exit(1 if bad else 0)
