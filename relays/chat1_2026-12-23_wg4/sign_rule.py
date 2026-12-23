"""Card W-G4, step 4: the builder's mirror sign rule (M141; B2046), with a reason for it, at levels 4, 8 and 16.  python3 sign_rule.py [B2046's verification folder]
THE RULE IS THE BUILDER'S. This seat met the mirror after opening level 8's census, and before reading the builder's page; the reason below is its own.
 mu: a -> a, b -> b a B is the mirror that keeps the meridian, and mu mu is conjugation by a. On a bundle V kept by mu let U V(g) = V(mu g) U with U U = V(a).
 Turn the meridian by e(x): V_x(a) = e(x) V(a), so U_x = e(x/2) U, and U_(x+1) = -U_x while V_(x+1) = V_x.
 Let I(x) be the trace of the mirror on the zero modes of V_x. It is constant between walls, since the mirror exchanges the eigenvalues l and -l.
 So I(x+1) = -I(x), and I(x) = minus half the sum of the jumps over one full turn. A jump at a wall is c times the trace of U_x on the parts that
 cross there, with c = 1 or -1 the same for every wall (the one analytic step; it is a statement about the cusp alone). Hence
     I = (c/2) sum over the parts with L = -1, of phase t in (0, 1), of trace(U on that part) / e(t/2),
 which is half the builder's sum of signs. If I is not zero, at least |I| zero modes stay on the whole arc between the two walls next to x = 0.
Printed: I for every kept bundle; LIST C, the bundles at level 16 with I not zero; at levels 4 and 8 the comparison with the census."""
import sys, os, json, itertools
from fractions import Fraction as Fr
from collections import Counter, defaultdict
import numpy as np
sys.dont_write_bytecode = True; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import mirror
bad = []
def ck(n, ok): print(("ok    " if ok else "FAILS ")+n, flush=True); (None if ok else bad.append(n))
ck("mu mu is conjugation by a: baB a bAB = a b A over Z[w]", mirror.w0("baBabAB") == mirror.w0("abA")); ck("mu turns the longitude round: L(a, baB) = L^-1", mirror.w0("BabAAbaB", {"a": mirror.a0, "b": mirror.w0("baB"), "A": mirror.i0(mirror.a0), "B": mirror.i0(mirror.w0("baB"))}) == mirror.i0(mirror.w0("BabAAbaB")))
KEY = ("reversed", "a", 0); full = mirror.find; assert full()[KEY] == ("a", "baB"); mirror.find = lambda: {KEY: ("a", "baB")}
ns, _, perms, dual = mirror.build(); IR, TW = ns["IR"], ns["TW"]; p = perms[KEY]; kept = [k for k in range(len(IR)) if p[k] == k]; print("irreducibles E kept by mu, by level:", dict(Counter(IR[k]["level"] for k in kept)), "of", dict(Counter(e["level"] for e in IR)))
mul, inv, word, idx, coord, LIFT, LI, ORB, PROD = (ns[k] for k in ("mul", "inv", "word", "idx", "coord", "LIFT", "LI", "ORB", "PROD"))
def rep(e):
    """the matrices of a and b on E, induced from the stabiliser"""
    psi, pts, first, S = ORB[e["orbit"]]; loc = np.full(320, -1); loc[S] = np.arange(len(S)); LS = LIFT[S]; pr = loc[PROD[np.ix_(S, S)]]; al = 1j**((coord(mul(mul(LS[:, None], LS[None]), LI[S][pr]))@psi) % 4); Q = e["Q"]; d = Q.shape[1]; n = len(pts); out = {}
    for s in "ab":
        R = np.zeros((n*d, n*d), complex)
        for i in range(n):
            Y = mul(mul(LI[first], ns["G"][s]), LIFT[first[i]]); h = loc[idx(Y)]; j = int(np.nonzero(h >= 0)[0][0]); h = h[j]; z = 1j**(int(coord(mul(LI[S[h]], Y[j]))@psi) % 4); X = np.zeros_like(Q); X[pr[h]] = al[h][:, None]*Q; R[j*d:j*d+d, i*d:i*d+d] = z*Q.conj().T@X
        out[s] = R
    return out
H = lambda M: M.conj().T
def wd(w, D):
    r = np.eye(len(D["a"]), dtype=complex)
    for c in w: r = r@(D[c] if c in D else H(D[c.lower()]))
    return r
def intertwiner(D):
    """U with U D(g) = D(mu g) U, unitary, U U = D(a); None if there is none"""
    A, B, B2 = D["a"], D["b"], wd("baB", D); n = len(A); X = np.random.default_rng(3).normal(size=(n, n))+0j
    for _ in range(4000):
        Y = (2*X+A@X@H(A)+B2@X@H(B)+H(A)@X@A+H(B2)@X@B)/6; st = np.abs(Y-X).max(); X = Y
        if st < 1e-15: break
    g = np.sqrt(np.trace(X@H(X)).real/n)
    if g < 1e-6: return None
    U = X/g; assert np.abs(U@H(U)-np.eye(n)).max() < 1e-6 and np.abs(U@B-B2@U).max() < 1e-6
    c = np.trace(H(A)@U@U)/n; assert abs(abs(c)-1) < 1e-6; U = U/np.sqrt(c); assert np.abs(U@U-A).max() < 1e-6; return U
qm = lambda t: np.array([[t[0]+1j*t[1], t[2]+1j*t[3]], [-t[2]+1j*t[3], t[0]-1j*t[1]]])/2; T2 = next(D for x, y in itertools.product(itertools.product((-1, 1), repeat=4), repeat=2) if x[0] == y[0] == -1 and x != y for D in [{"a": qm(x), "b": qm(y)}] if np.abs(wd("abABa", D)-wd("bABab", D)).max() < 1e-9)
SI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1+0j, -1])]; T3 = {s: np.array([[np.trace(x@T2[s]@y@H(T2[s]))/2 for y in SI] for x in SI]) for s in "ab"}; FM = {"1": {s: np.eye(1, dtype=complex) for s in "ab"}, "2": T2, "3": T3}; UF = {f: intertwiner(FM[f]) for f in FM}; assert all(u is not None for u in UF.values())
def parts(f, DE, UE):
    """{t: trace of U/e(t/2) on the part with a = e(t), L = -1}, t in [0, 1), and the number of such parts"""
    A, U = np.kron(FM[f]["a"], DE["a"]), np.kron(UF[f], UE); Lm = wd("BabAAbaB", {s: np.kron(FM[f][s], DE[s]) for s in "ab"}); n = len(A); N = 48; W, V = np.linalg.eigh((lambda M: M+H(M))((np.eye(n)-Lm)/2)); V = V[:, W > 1-1e-6+1-1e-6-1] if False else V
    pw = [np.eye(n)]; [pw.append(pw[-1]@Lm) for _ in range(15)]; PL = sum((-1.)**j*pw[j] for j in range(16))/16; out, num = {}, {}
    w, Z = np.linalg.eigh((PL+H(PL))/2); Z = Z[:, w > .5]; a_, u_ = H(Z)@A@Z, H(Z)@U@Z
    if not Z.shape[1]: return {}, {}
    pa = [np.eye(Z.shape[1])]; [pa.append(pa[-1]@a_) for _ in range(N-1)]
    for k in range(N):
        Pk = sum(np.exp(-2j*np.pi*j*k/N)*pa[j] for j in range(N))/N; m = np.trace(Pk).real
        if m > .5: s = np.trace(Pk@u_)*np.exp(-1j*np.pi*k/N); assert abs(s.imag) < 1e-5 and abs(s.real-round(s.real)) < 1e-5; out[Fr(k, N)] = int(round(s.real)); num[Fr(k, N)] = int(round(m))
    return out, num
RES = {}; seen = set(); print("\nthe kept circles: E, its dimension, F, then the walls x with (sum of signs, number of parts), and 2I at the twelve turns (w = on a wall)")
for k in kept:
    if k in seen: continue
    seen |= set(TW[k]); DE = rep(IR[k]); assert np.abs(wd("abABa", DE)-wd("bABab", DE)).max() < 1e-8; UE = intertwiner(DE); assert UE is not None
    for f in "123":
        s, num = parts(f, DE, UE); line = []
        for tw in range(12):
            x = Fr(tw, 12); tot = 0; wall = False
            for t, sg in s.items():
                y = t+x
                if y.denominator == 1: wall = True; continue
                tot += sg*(-1)**(y.numerator//y.denominator)                                         # U_x on the part of phase t + x = n + t', t' in (0, 1), divided by e(t'/2)
            nm = ns["member"](k, f, tw); RES.setdefault((nm[0], nm[1]), set()).add("w" if wall else abs(tot)); line.append("w" if wall else str(tot))
        W = {(-t) % 1: (s[t], num[t]) for t in s}; print("  E %-7s dim %3d F = %s: walls %s | %s" % (IR[k]["name"], IR[k]["dim"], f, ", ".join("%s (%+d of %d)" % (w if w <= Fr(1, 2) else w-1, *W[w]) for w in sorted(W, key=lambda z: z if z <= Fr(1, 2) else z-1)) or "none", " ".join(line)), flush=True)
ck("|2I| is even off the walls, and one bundle has one value", all(len(v) == 1 and (("w" in v) or next(iter(v)) % 2 == 0) for v in RES.values()))
HOLD = {b: next(iter(v))//2 for b, v in RES.items() if "w" not in v and next(iter(v))}; name = lambda b: "%s x %s" % (b[0], IR[b[1]]["name"])
for lv in (4, 8, 16): h = [b for b in HOLD if IR[b[1]]["level"] == lv]; print("\nlevel %d: %d bundles with I not zero; |I|: %s; by F: %s" % (lv, len(h), dict(Counter(HOLD[b] for b in h)), dict(Counter(b[0][0] for b in h)))); print("   ", ", ".join(name(b) for b in sorted(h, key=lambda b: (b[0][0], IR[b[1]]["dim"], b[1], b[0]))))
A_ = json.load(open(os.path.join(HERE, "list_A.json")))["bundles"]; inA = {(x[0], x[1]) for v in A_.values() for x in v}; dbl = [b for b in HOLD if b[0][0] == "2"]; print("\ndoublets with I not zero that are in LIST A: %d of %d; LIST A has %d" % (sum((b[0], IR[b[1]]["name"]) in inA for b in dbl), len(dbl), len(inA)))
json.dump({"rule": "I not zero (the builder's mirror sign rule, half the sum of signs)", "bundles": {"level %d" % lv: sorted([b[0], IR[b[1]]["name"], IR[b[1]]["dim"], HOLD[b]] for b in HOLD if IR[b[1]]["level"] == lv) for lv in (4, 8, 16)}}, open(os.path.join(HERE, "list_C.json"), "w"), indent=1)
np.savez_compressed(os.path.join(HERE, "matrices_level16.npz"), **{IR[k]["name"]: np.stack([rep(IR[k])[s] for s in "ab"]).astype(np.complex64 if IR[k]["dim"] > 60 else complex) for k in sorted({min(TW[b[1]]) for b in HOLD if IR[b[1]]["level"] == 16})})
print("\n%d checks fail" % len(bad)); sys.exit(1 if bad else 0)
