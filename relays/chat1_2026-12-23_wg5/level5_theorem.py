"""W-G5, after the first runs: do the two bundles of LIST D meet the hypotheses of the mirror's index theorem (B2050), and by a second road to the signs?
Reads matrices_level5.npz and list_D.json.   python3 level5_theorem.py"""
import json, itertools, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); Z = np.load(os.path.join(HERE, "matrices_level5.npz")); D = json.load(open(os.path.join(HERE, "list_D.json"))); H = lambda M: M.conj().T; om = np.exp(2j*np.pi/3)
def wd(w, M):
    x = np.eye(len(M["a"]), dtype=complex)
    for c in w: x = x@(M[c] if c in M else H(M[c.lower()]))
    return x
print("the mirror on 2T (matrices over F_3, a = (1, 1; 0, 1), b = (1, 0; -1, 1)): b a B = A b a, so there it is conjugation by a^-1:", end=" ")
m3 = lambda g, h: ((g[0]*h[0]+g[1]*h[2]) % 3, (g[0]*h[1]+g[1]*h[3]) % 3, (g[2]*h[0]+g[3]*h[2]) % 3, (g[2]*h[1]+g[3]*h[3]) % 3); i3 = lambda g: (g[3], -g[1] % 3, -g[2] % 3, g[0]); a, b = (1, 1, 0, 1), (1, 0, 2, 1); print(m3(m3(b, a), i3(b)) == m3(m3(i3(a), b), a))
for f, e, dim, I in D["bundles"]:
    k = f.count("'"); R = {"a": Z[e][0]*om**k, "b": Z[e][1]*om**k}; n = len(R["a"]); T = {"a": R["a"], "b": wd("baB", R)}
    ok = np.abs(wd("abABa", R)-wd("bABab", R)).max() < 1e-9 and max(np.abs(R[s]@H(R[s])-np.eye(n)).max() for s in "ab") < 1e-9
    K = np.concatenate([np.kron(np.eye(n), R[s].T)-np.kron(R[s], np.eye(n)) for s in "ab"]); com = int((np.linalg.svd(K, compute_uv=False) < 1e-8).sum())
    X = np.zeros((n, n), complex); g = np.random.default_rng(1).normal(size=(n, n)); w = [""]                                                       # the lift by averaging over 15600 elements of the group, word by word
    seen = {}; key = lambda M: tuple(np.round(M[:2].ravel(), 5)+0.); st = [(np.eye(n, dtype=complex), np.eye(n, dtype=complex))]; P = {"a": Z[e][0], "b": Z[e][1]}; Q = {"a": Z[e][0], "b": wd("baB", P)}; seen[key(st[0][0])] = 1
    for M, N in st:
        X += N@g@H(M)
        for s in "ab":
            M2 = M@P[s]
            if key(M2) not in seen: seen[key(M2)] = 1; st.append((M2, N@Q[s]))
    X = X/np.sqrt(np.trace(X@H(X)).real/n); X = X/np.sqrt(np.trace(H(R["a"])@X@X)/n); Lg = wd("BabAAbaB", R)
    lift = max(np.abs(X@R["b"]-T["b"]@X).max(), np.abs(X@X-R["a"]).max(), np.abs(X@H(X)-np.eye(n)).max())
    w_, V = np.linalg.eigh((lambda M: M+H(M))(Lg)); V = V[:, np.abs(w_+2) < 1e-8]; al = np.angle(np.linalg.eigvals(H(V)@R["a"]@V))/(2*np.pi) % 1; x = np.linalg.eigvals(H(V)@X@V)
    sg = [int(np.sign((z*np.exp(-1j*np.pi*t)).real)) for z in x for t in [min((s for s in al), key=lambda s: min(abs(z-np.exp(1j*np.pi*s)), abs(z+np.exp(1j*np.pi*s))))]]
    print("%s x %s, rank %d: relation and unitarity %s; commutant of dimension %d; group elements met %d; the lift X: error %.0e; the meridian's phases where L = -1: %s, none 0: %s; signs %s, S = %+d, so trace m = %+d; character real: %s" % (
        f, e, n, ok, com, len(st), lift, np.round(np.sort(al)*15).astype(int).tolist(), min(min(t, 1-t) for t in al) > 1e-6, sg, sum(sg), -sum(sg)//2, max(abs(np.trace(wd(w, P)).imag) for w in ("", "a", "b", "ab", "aB", "aab", "abAB", "aabAB", "abAAb")) < 1e-8))
print("phases above are in fifteenths of a turn")
