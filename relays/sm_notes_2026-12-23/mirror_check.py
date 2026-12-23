"""Note 1's checks: the figure-eight's own mirror is what keeps its lone zero-energy waves at zero.
  python3 -B relays/sm_notes_2026-12-23/mirror_check.py            the mirror on the whole finite group, and the bundles it keeps (seconds)
  python3 -B relays/sm_notes_2026-12-23/mirror_check.py --solver   its prediction on B2035's Dirac solver, with two controls (about a minute on four cores)
Inputs: six files of main's B2035, B2038 and B2041, read at one commit and compared with their SHA-256 below.  No data."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ[v] = "1"
import functools, hashlib, json, math, pathlib, subprocess, sys, tempfile
import numpy as np
PIN = "2ce50ec66ec0f37a0d531fa0835e4a4a54258436"
A35 = "frontier/B2035_the_figure_eight_is_the_exact_symmetry_group_of_one_wave_over_the_eisenstein_integers_and_the_borromean_rings_over_the_gaussian/verification/"
A38 = "frontier/B2038_over_the_figure_eights_twenty_eight_small_bundles_zero_energy_waves_sit_in_two_the_neutral_pair_and_one_family_doublet/verification/"
A41 = "frontier/B2041_at_the_next_level_of_the_prime_two_eight_of_140_bundles_carry_waves_ten_in_all/verification/"
FILES = {A35+"dirac.py": "5e3f2ac785b99eb3bd23d0f8886e2af3cd8c1d963a1f0996b0128ca237d37264", A35+"waves.py": "5b29892a65b9d2147ec5aebf72fc573235d1c3297ce2b55f6557f0f854d8f9ae",
         A35+"waves.json": "bbe3e29ea1dbd5fe5941fd273a05f229176fe75874c652cbd72c029f1d630d9c", A38+"table.py": "e8e7388140ae2e1fbde294a1a4567d7df03ed37f7366f8946c371cbbb50cf4d4",
         A41+"level4.py": "b20bfc07b8fa213cf3044ccab0dc13af1927b13ac3b5d463c63f92fd19387ed8", A41+"level4.json": "d1e5048519e78101145a4aa8fbefe6fb627b150733626abc68ea512405fe311e"}
ROOT = pathlib.Path(__file__).resolve().parents[2]


def inputs():
    out = pathlib.Path(os.environ.get("MIRROR_INPUTS") or tempfile.mkdtemp(prefix="mirror_")); os.environ["MIRROR_INPUTS"] = str(out)
    for p, sha in FILES.items():
        q = out / p
        if not q.exists():
            raw = subprocess.run(["git", "-C", str(ROOT), "show", "%s:%s" % (PIN, p)], capture_output=True, check=True).stdout
            if hashlib.sha256(raw).hexdigest() != sha: sys.exit("input %s does not match its SHA-256" % p)
            q.parent.mkdir(parents=True, exist_ok=True); q.write_bytes(raw)
    for a in (A35, A38, A41): sys.path.insert(0, str(out / a))
    return out


OUT = inputs()
import level4, table                                                       # noqa: E402  (the record's bundles and their numbering)
from dirac import smallest                                                 # noqa: E402
IRR = level4.irreps()[1]


def group():
    mul = lambda x, y: ((x[0]*y[0]-x[1]*y[1]) % 4, (x[0]*y[1]+x[1]*y[0]-x[1]*y[1]) % 4)   # O/4, O = Z[w], w^2 = -1 - w
    add = lambda x, y: ((x[0]+y[0]) % 4, (x[1]+y[1]) % 4)
    m4 = lambda g, h: tuple(add(mul(g[i], h[j]), mul(g[i+1], h[j+2])) for i in (0, 2) for j in (0, 1))
    m3 = lambda g, h: tuple((g[i]*h[j]+g[i+1]*h[j+2]) % 3 for i in (0, 2) for j in (0, 1))  # O/sqrt(-3) = F_3, where w = 1
    op = lambda g, h: (m4(g[0], h[0]), m3(g[1], h[1])); one = (((1, 0), (0, 0), (0, 0), (1, 0)), (1, 0, 0, 1))
    a = (((1, 0), (1, 0), (0, 0), (1, 0)), (1, 1, 0, 1)); b = (((1, 0), (0, 0), (0, 3), (1, 0)), (1, 0, 2, 1))

    def inv(g):
        x = g
        while op(x, g) != one: x = op(x, g)
        return x
    v = op(op(b, a), inv(b)); four = [(a, v), (v, a), (inv(a), inv(v)), (inv(v), inv(a))]   # r: a -> a, b -> b a b^-1; r after the swap of a and b; the two that reverse the meridian
    word = {one: ""}; L = [one]
    for g in L:
        for h, c in ((a, "a"), (b, "b")):
            k = op(g, h)
            if k not in word: word[k] = word[g]+c; L.append(k)
    pos = {g: i for i, g in enumerate(L)}; perms, descends, onto = [], True, True
    for ra, rb in four:
        rho = {g: functools.reduce(op, [ra if c == "a" else rb for c in w], one) for g, w in word.items()}
        descends &= all(rho[op(g, h)] == op(rho[g], rh) for g in L for h, rh in ((a, ra), (b, rb))); onto &= len(set(rho.values())) == len(L); perms.append(np.array([pos[rho[g]] for g in L]))
    return L, op, a, b, one, descends, onto, perms


def exact_traces():                                                        # over Z[w] itself: the pair (a, b a b^-1) has the complex conjugate traces of (a, b)
    mul = lambda x, y: (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]-x[1]*y[1]); add = lambda x, y: (x[0]+y[0], x[1]+y[1])
    mm = lambda g, h: tuple(add(mul(g[i], h[j]), mul(g[i+1], h[j+2])) for i in (0, 2) for j in (0, 1)); tr = lambda g: add(g[0], g[3])
    bar = lambda x: (x[0]-x[1], -x[1]); a, b, B = ((1, 0), (1, 0), (0, 0), (1, 0)), ((1, 0), (0, 0), (0, -1), (1, 0)), ((1, 0), (0, 0), (0, 1), (1, 0))
    v = mm(mm(b, a), B); return tr(a) == bar(tr(a)) and tr(v) == bar(tr(b)) and tr(mm(a, v)) == bar(tr(mm(a, b))), tr(mm(a, b)), tr(mm(a, v))


def main():
    ok, t1, t2 = exact_traces()
    print("r: a -> a, b -> b a b^-1.  Traces of (a, b) and of their images are complex conjugate: %s (tr ab = %s, tr r(ab) = %s in the basis 1, w)" % (ok, t1, t2))
    L, op, a, b, one, descends, onto, perms = group()
    print("image of the group in SL(2, O/4) x SL(2, 3): order %d; r and the three other orientation-reversing symmetries pass to it, checked on every element and both generators: %s; onto: %s" % (len(L), descends, onto))

    def character(R):
        M = {one: np.eye(len(R["a"]), dtype=complex)}; out = np.empty(len(L), complex)
        for i, g in enumerate(L):
            out[i] = np.trace(M[g])
            for h, c in ((a, "a"), (b, "b")):
                k = op(g, h)
                if k not in M: M[k] = M[g]@R[c]
        return out
    cf = {f: character(F) for f, F in table.FAM.items()}; ci = [character(E) for E, _ in IRR]
    same = lambda c, p, bar: bool(abs(c[p]-(c.conj() if bar else c)).max() < 1e-6)   # the two that reverse the meridian are read against the conjugate bundle, whose turn is opposite
    by = [{(f, i): same(cf[f]*c, p, n > 1) for f in cf for i, c in enumerate(ci)} for n, p in enumerate(perms)]; kept = by[0]
    waves = [(x["family"], x["irrep"], x["zero modes"]) for x in json.loads((OUT/(A41+"level4.json")).read_text()) if x["zero modes"]]
    print("bundles r keeps (characters equal on the whole group): %d of %d; the other three symmetries keep the same ones: %s" % (sum(kept.values()), len(kept), all(b == kept for b in by)))
    for f, i, z in waves: print("   carries %d wave%s: %-3s x no. %2d   kept by r: %s" % (z, "s" if z > 1 else " ", f, i, kept[(f, i)]))
    n, k, m = len(kept), sum(kept.values()), len(waves)
    print("for scale: eight bundles drawn at random would all be kept with probability %.1e" % (math.comb(k, m)/math.comb(n, m)))
    return ok and descends and onto and all(b == kept for b in by) and all(kept[(f, i)] for f, i, z in waves)


def levels(f, i, x):                                                       # the first two energy levels above 0.6 of the turned bundle, and whether the opposite sign is a level too
    p = np.exp(2j*np.pi*x); R = {k: p*np.kron(table.FAM[f][k], IRR[i][0][k]) for k in ("a", "b")}; s = lambda e: float(smallest(R, e, 13., .74, 9, 30, 1)[0])
    E = np.arange(.6, 4.61, .1); V = [s(e) for e in E]; found = []; g = (5**.5-1)/2
    for k in range(1, len(E)-1):
        if V[k] < V[k-1] and V[k] < V[k+1] and len(found) < 2:
            lo, hi = E[k-1], E[k+1]; c, d = hi-g*(hi-lo), lo+g*(hi-lo); sc, sd = s(c), s(d)
            while hi-lo > 2e-6:
                if sc < sd: hi, d, sd = d, c, sc; c = hi-g*(hi-lo); sc = s(c)
                else: lo, c, sc = c, d, sd; d = lo+g*(hi-lo); sd = s(d)
            e = float((lo+hi)/2)
            if s(e) < 5e-3: found.append((round(e, 5), s(e), s(-e)))
    return found


def solver():                                                              # four plain processes, one bundle each
    B = [("kept", "2", 0, .11), ("kept", "2''", 2, .03), ("not kept", "1", 4, .11), ("not kept", "1", 6, .03)]
    P = [subprocess.Popen([sys.executable, "-B", str(pathlib.Path(__file__).resolve()), "--levels", f, str(i), str(x)], stdout=subprocess.PIPE, text=True) for _, f, i, x in B]; good = True
    print("s is the least singular value of the Dirac operator less E: a level is where it falls to the solver's floor")
    for (n, f, i, x), p in zip(B, P):
        L = json.loads(p.communicate()[0]); good &= len(L) == 2 and all(o < 1e-3 if n == "kept" else o > .1 for _, _, o in L)
        print("   %-8s %-3s x no. %d, turn %.2f: " % (n, f, i, x)+"; ".join("level %+.5f (s = %.0e), at %+.5f s = %.0e" % (e, u, -e, o) for e, u, o in L))
    return good


if __name__ == "__main__":
    if "--levels" in sys.argv: k = sys.argv.index("--levels"); print(json.dumps(levels(sys.argv[k+1], int(sys.argv[k+2]), float(sys.argv[k+3])))); sys.exit(0)
    good = solver() if "--solver" in sys.argv else main()
    print("all as the note says:", good); sys.exit(0 if good else 1)
