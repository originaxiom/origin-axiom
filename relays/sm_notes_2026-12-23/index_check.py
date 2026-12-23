"""Note 3's checks: the sign sum of the figure-eight's mirror is twice an index, and what it says at level 16.   [A seat that is to compute level 16 blind should not run this or read its output.]
  python3 -B relays/sm_notes_2026-12-23/index_check.py            every new irreducible at levels 8 and 16 with its sign sums, against main's census at level 8 (about 20 seconds on four cores)
  python3 -B relays/sm_notes_2026-12-23/index_check.py --solve    the Dirac equation itself on the ten new rank-10 bundles of level 16 with a nonzero sum, five turns each, and on twelve controls (about 80 seconds on four cores)
Method: K = ker(G_N -> G_4) is abelian for N = 8 and 16; its characters are psi_X(1 + 4Y) = e(coefficient of w in tr(XY) / (N/4)); every new irreducible is a piece of some Ind_K psi_X, and two pieces are one
representation exactly when the commutant links them.  T: g -> C conj(g) C^-1, C = [[1, 1 + w], [0, 1]], w^2 = -1 - w.  Inputs from main, by commit and SHA-256; no data."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "1"
import json, pathlib, subprocess, sys, tempfile
from collections import Counter
import numpy as np
HERE = pathlib.Path(__file__).resolve(); sys.path.insert(0, str(HERE.parent)); sys.dont_write_bytecode = True
PIN = "993375a9be180433e98d0794b10665769562c588"; A46 = "frontier/B2046_at_level_eight_the_protected_waves_grow_from_six_to_twenty_four_in_new_families_so_by_the_rule_fixed_first_the_waves_as_particles_now_stand_or_fall_at_level_sixteen/verification/builder_m141/"
CENSUS = {A46+"census.json": "9d486f69b45788dbf631584224212517894640eadcc6358bfde25db491e3665d", A46+"predicted_signs.json": "4a6a9146621e26269d538ff113f49f04001d37f1a8b3128d6b52ebe23d31810f"}
mul = lambda x, y, m: ((x[0]*y[0]-x[1]*y[1]) % m, (x[0]*y[1]+x[1]*y[0]-x[1]*y[1]) % m); add = lambda x, y, m: ((x[0]+y[0]) % m, (x[1]+y[1]) % m); neg = lambda x, m: (-x[0] % m, -x[1] % m); bar = lambda x, m: ((x[0]-x[1]) % m, -x[1] % m)
mm = lambda g, h, m: tuple(add(mul(g[i], h[j], m), mul(g[i+1], h[j+2], m), m) for i in (0, 2) for j in (0, 1)); inv = lambda g, m: (g[3], neg(g[1], m), neg(g[2], m), g[0]); red = lambda g, m: tuple((x[0] % m, x[1] % m) for x in g)
o, one, w = (0, 0), (1, 0), (0, 1); I = (one, o, o, one); cube, six = np.exp(2j*np.pi/3), np.exp(2j*np.pi/6)
FAM = {"1": (0, [1]), "1'": (0, [six]), "1''": (0, [six**2]), "2": (1, [cube, cube**2]), "2'": (1, [cube*six, cube**2*six]), "2''": (1, [cube*six**2, cube**2*six**2]), "3": (0, [1, cube, cube**2])}   # 2T's families: T on them, and whether the longitude acts as +1 (0) or -1 (1)
TURN = {"1": 1, "1'": cube, "1''": cube**2}; RANK = {"1": 1, "1'": 1, "1''": 1, "2": 2, "2'": 2, "2''": 2, "3": 3}


def intertwiner(Ea, Eb, rng):                                              # tau with tau Ea = Ea tau, tau Eb = (Eb Ea Eb^-1) tau and tau^2 = Ea; None if the mirror does not keep the bundle
    from scipy.sparse.linalg import LinearOperator, eigsh
    d = len(Ea); X = Eb@Ea@Eb.conj().T; op = lambda v: ((lambda t: Ea@t@Ea.conj().T+Ea.conj().T@t@Ea+X@t@Eb.conj().T+X.conj().T@t@Eb)(v.reshape(d, d))/4).ravel()
    e, V = eigsh(LinearOperator((d*d, d*d), matvec=op, dtype=complex), k=1, which="LA", tol=1e-11, maxiter=20000, v0=rng.normal(size=d*d)+0j)
    if e[0] < 1-1e-7: return None
    t = V[:, 0].reshape(d, d); t = t/np.linalg.norm(t)*d**.5; t = t/np.sqrt(np.trace(t@t@Ea.conj().T)/d); assert abs(t@t-Ea).max() < 1e-6; return t


def level(N, part, parts, keep=None):
    n, rng = N//4, np.random.default_rng(1); a, b, C = (one, one, o, one), (one, o, neg(w, N), one), (one, (1, 1), o, one); G4, lift = {red(I, 4): 0}, [I]
    for g in lift:
        for h in (a, b):
            k = mm(g, h, N)
            if red(k, 4) not in G4: G4[red(k, 4)] = len(lift); lift.append(k)
    M = len(lift); unity = np.exp(2j*np.pi*np.arange(n)/n)

    def psi(X, k): y = [((k[t][0]-(t in (0, 3)))//4 % n, k[t][1]//4 % n) for t in range(4)]; return (mul(X[0], y[0], n)[1]+mul(X[1], y[2], n)[1]+mul(X[2], y[1], n)[1]) % n
    def flat(Y): return (add(Y[0], neg(Y[3], n), n), Y[1], Y[2])
    def act(X, g): return flat(mm(mm(inv(g, n), (*X, o), n), red(g, n), n))
    def mirror(X): c = red(C, n); return flat(tuple(neg(x, n) for x in mm(mm(c, (*(bar(x, n) for x in X), o), n), inv(c, n), n)))

    def monomial(left, right, X):                                          # f -> f(left g right) on Ind_K psi_X, in the basis of the lifts
        P = np.zeros((M, M), complex)
        for i, g in enumerate(lift): h = mm(mm(left, g, N), right, N); j = G4[red(h, 4)]; P[i, j] = unity[psi(X, mm(h, inv(lift[j], N), N))]
        return P
    O = [(i, j) for i in range(n) for j in range(n)]; seen, orbits = set(), []
    for X in ((d, e, f) for d in O for e in O for f in O if any(t % 2 for x in (d, e, f) for t in x)):
        if X in seen: continue
        orb = {}
        for i, g in enumerate(lift): orb.setdefault(act(X, g), []).append(i)
        seen |= set(orb); orbits.append((X, orb))
    out, squares, irr = [], 0, 0
    for num, (X, orb) in enumerate(orbits):
        if num % parts != part: continue
        Ra, Rb = monomial(I, a, X), monomial(I, b, X); com = [monomial(lift[s], I, X) for s in orb[X]]; H, H2 = (sum((rng.normal()+1j*rng.normal())*c for c in com) for _ in range(2)); e, V = np.linalg.eigh(H+H.conj().T)
        cut = [0]+[i for i in range(1, M) if e[i]-e[i-1] > 1e-7]+[M]; got = []
        for p, q in zip(cut, cut[1:]):
            U = V[:, p:q]
            if all(abs(W.conj().T@H2@U).max() < 1e-8 and abs(U.conj().T@H2@W).max() < 1e-8 for W in got): got.append(U)
        sq = sum(U.shape[1]**2 for U in got); assert sq == M*len(orb), "incomplete"; squares += sq; irr += len(got)
        if mirror(X) not in orb: continue
        for U in got:
            Ea, Eb = U.conj().T@Ra@U, U.conj().T@Rb@U; t = intertwiner(Ea, Eb, rng); d = len(Ea)
            if t is None: continue
            A, B = Ea.conj().T, Eb.conj().T; L = B@Ea@Eb@A@A@Eb@Ea@B; half = []
            for s in (1, -1): sv, W = np.linalg.svd(L+s*np.eye(d))[1:]; m = int((sv < 1e-7).sum()); half.append(np.linalg.eigvals(W[d-m:]@t@W[d-m:].conj().T) if m else np.zeros(0))
            for fam, (h, ev) in FAM.items():
                k = np.array([np.angle(x*y)/(2*np.pi)*24*N for x in half[h] for y in ev]); assert not len(k) or abs(k-np.round(k)).max() < 1e-3
                k, H0 = np.round(k).astype(int) % (24*N), 12*N; wall = np.minimum(k % H0, H0-k % H0)/H0; f = int(((k > 0) & (k < H0)).sum()-(k > H0).sum())
                rec = [fam, d*RANK[fam], f, int((wall == 0).sum()), round(float(wall.min()), 4) if len(k) else 1.]; out.append(rec)
                if keep is not None and fam in TURN and d == 10: keep.append((rec, Ea*TURN[fam], Eb*TURN[fam]))
    return dict(order=M*len(O)**3, squares=squares, irreducibles=irr, characters=sum(len(q) for _, q in orbits), kept=out)


def child(*a): return subprocess.Popen([sys.executable, "-B", str(HERE), *map(str, a)], stdout=subprocess.PIPE, text=True)


def main():
    root = HERE.parents[2]; raw = {}
    import hashlib
    for p, sha in CENSUS.items():
        raw[p] = subprocess.run(["git", "-C", str(root), "show", "%s:%s" % (PIN, p)], capture_output=True, check=True).stdout
        if hashlib.sha256(raw[p]).hexdigest() != sha: sys.exit("input %s does not match its SHA-256" % p)
    cen, sg = (json.loads(raw[p]) for p in CENSUS); kept = {(k["family"], k["irrep"]) for k in sg["kept"]}; old = {int(k) for k in sg["old"]}; ok = True
    print("main's census at level 8, the bundles the mirror keeps: (sum of signs, lines at a wall, waves): bundles"); K = [b for b in cen["bundles"] if (b["family"], b["number"]) in kept]
    for k, v in sorted(Counter((abs(int(b["mirror"]["signs"])), b["mirror"]["at a wall"], b["waves"]) for b in K).items()): print("  ", k, ":", v)
    ok &= all(b["waves"] >= abs(b["mirror"]["signs"])/2 and (b["waves"]-abs(b["mirror"]["signs"])/2) % 2 == 0 for b in K if not b["mirror"]["at a wall"]); print("   the index theorem's two statements (at least half the sum, and the same parity) hold on all with no line at a wall:", ok)
    lone = [b for b in cen["bundles"] if b["waves"] == 1]; print("   lone waves:", len(lone), "| in bundles the mirror keeps:", sum((b["family"], b["number"]) in kept for b in lone))
    P = [child("--level", N, p, q) for N, q in ((8, 1), (16, 4)) for p in range(q)]; R = [json.loads(p.communicate()[0]) for p in P]; R8, R16 = R[0], R[1:]
    mine = Counter((k[0], k[1], abs(k[2]), k[3]) for k in R8["kept"]); theirs = Counter((b["family"], b["rank"], abs(int(b["mirror"]["signs"])), b["mirror"]["at a wall"]) for b in K if b["number"] not in old)
    print("level 8, built here: %d new irreducibles, squares %d of %d; new bundles the mirror keeps: %d; family, rank, sum and walls as in the census: %s" % (R8["irreducibles"], R8["squares"], 20480-320, len(R8["kept"]), mine == theirs)); ok &= mine == theirs and R8["squares"] == 20160
    k16 = [k for r in R16 for k in r["kept"]]; sq = sum(r["squares"] for r in R16); ok &= sq == 1310720-20480
    print("level 16: %d new irreducibles, squares %d of %d; new bundles the mirror keeps: %d" % (sum(r["irreducibles"] for r in R16), sq, 1310720-20480, len(k16)))
    print("   (sum of signs, a line at a wall): bundles", dict(sorted(Counter((abs(k[2]), k[3] > 0) for k in k16).items()))); hit = [k for k in k16 if abs(k[2]) == 2 and not k[3]]
    print("   new bundles with a nonzero sum and no line at a wall: %d; their nearest walls: %s" % (len(hit), sorted({k[4] for k in hit})))
    for k, v in sorted(Counter((k[0], k[1], k[4]) for k in hit).items()): print("      family %-3s rank %2d, nearest wall at a turn of %.4f : %d" % (*k, v))
    ok &= len(hit) == 24 and min(k[4] for k in hit) > .04; return ok


def solve():
    d = tempfile.mkdtemp(prefix="index_"); [p.communicate() for p in [child("--save", d, p) for p in range(2)]]; Z = [np.load("%s/%d.npz" % (d, p)) for p in range(2)]; jobs = []
    for p, z in enumerate(Z):
        info = z["info"]; hit = [i for i, r in enumerate(info) if abs(int(r[2])) == 2 and r[3] == "0"]; rest = [i for i, r in enumerate(info) if r[2] == "0" and r[3] == "0"][:6]; jobs += [(p, i, x) for i in hit for x in (-.04, -.02, 0, .02, .04)]+[(p, i, 0) for i in rest]
    import mirror_check                                                     # noqa: F401  (fetches and checks B2035's solver once, for the children)
    P = [child("--one", d, ",".join("%d:%d:%s" % j for j in jobs[q::4])) for q in range(4)]; res = {}
    for p in P: res.update({tuple(k): v for k, v in json.loads(p.communicate()[0])})
    ok = True; print("least three singular values of the Dirac operator at zero, on bundles new at level 16, rank 10; the solver's floor here is about 1e-4")
    for p, i in sorted({(p, i) for p, i, x in res}):
        r = Z[p]["info"][i]; rows = sorted((x, res[(q, j, x)]) for q, j, x in res if (q, j) == (p, i)); waves = {sum(v < 2e-3 for v in s) for _, s in rows}
        if len(rows) > 1: ok &= waves == {1}; print("   sum %+d, family %-3s, nearest wall %s: least at turns -0.04 ... 0.04: %s ; the next is %.2f or more" % (int(r[2]), r[0], r[4], " ".join("%.0e" % s[0] for _, s in rows), min(s[1] for _, s in rows)))
        else: s = rows[0][1]; ok &= all(k % 2 == 0 for k in waves); print("   control, sum 0, family %-3s: %s  -> %d waves" % (r[0], " ".join("%.1e" % v for v in s), waves.pop()))
    return ok


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--level"]: print(json.dumps(level(int(a[1]), int(a[2]), int(a[3])))); sys.exit(0)
    if a[:1] == ["--save"]: k = []; level(16, int(a[2]), 4, k); np.savez("%s/%s.npz" % (a[1], a[2]), info=np.array([[str(v) for v in r] for r, _, _ in k]), **{"m%d" % i: np.array([x, y]) for i, (_, x, y) in enumerate(k)}); sys.exit(0)
    if a[:1] == ["--one"]:
        import mirror_check as M
        Z = [np.load("%s/%d.npz" % (a[1], p)) for p in range(2)]; out = []
        for j in a[2].split(","): p, i, x = j.split(":"); m = Z[int(p)]["m"+i]*np.exp(2j*np.pi*float(x)); out.append(((int(p), int(i), float(x)), [float(v) for v in M.smallest({"a": m[0], "b": m[1]}, 0., 11., .74, 11, 36, 3)]))
        print(json.dumps(out)); sys.exit(0)
    good = solve() if "--solve" in a else main(); print("all as the note says:", good); sys.exit(0 if good else 1)
