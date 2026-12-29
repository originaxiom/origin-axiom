"""B2131, section 3: three_partings.py with a shortest length put in: all times begin at its square. Eight lengths, one line for each sign; worth with none, two, four.
P-985, line 14 asked again: what is each parting worth at one loop on a whole closed history, a fixed curving: no letter with a minus, two, four.  Above nought is cheap.
Closed ways up to LONGEST from SnapPy, both directions, all rounds; the ring where the hole was closed; not the place's own part (- 1.456 vol, the SM seat's), which is the same for the three.
python3 three_partings.py LONGEST TICKS MOST_L PART OF      or      python3 three_partings.py LONGEST RUN ..."""
import itertools, math, os, re, subprocess, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, snappy
def twice(run):
    w, flip = "", False
    for ch in run * 2:
        w += "R" if flip else "L"; flip ^= ch == "F"
    return w
def kept(run):
    M = np.eye(2, dtype=int)
    for c in run: M = M @ np.array([[1, 1], [0, 1]] if c == "L" else [[1, 1], [1, 0]]) % 2
    return 3 if (M == np.eye(2, dtype=int)).all() else 1 if (M[0, 0] + M[1, 1]) % 2 == 0 else 0
def nullspace(A):
    rows = [int("".join(map(str, r)), 2) for r in A % 2]; n = A.shape[1]; return [z for z in itertools.product((0, 1), repeat=n) if any(z) and all(bin(r & int("".join(map(str, z)), 2)).count("1") % 2 == 0 for r in rows)]
u, q = np.polynomial.legendre.leggauss(400); lo = math.log(1e-5); T = np.exp(lo - (u + 1) / 2 * lo); W = q / 2 * -lo / T**2
CUT = (0.003, .05, .1, .15, .2, .3, .4, .5)
def worth(l, x, root, sg):
    """for minus signs on 0, 2 and 4 letters; sg the sign that the way carries. force (s s - 1), matter 64 or 0; the turn takes every second wave; each way with its reverse"""
    E = np.exp(-l[:, None]**2 / 4 / T) / np.sqrt(4 * np.pi * T) * W; e = np.exp(-T); c, c2 = np.cos(x)[:, None], np.cos(2 * x)[:, None]
    b = 2 * root / (2 * (np.cosh(l) - np.cos(x))) / 2; p = sg > 0; f_ = E * (3 * e + 2 * c); g_ = E * (2 * e + 2 * c + 2 * e**4 + 4 * c * e**3 + 2 * c2); out = []
    for cut in CUT:
        F, G = f_[:, T >= cut**2].sum(1), g_[:, T >= cut**2].sum(1); out.append([(b * (F * np.where(p, 24, f) - G * np.where(p, 64, m))).sum() for f, m in ((24, 64), (0, 0), (8, 0))])
    return np.array(out)
def ways(run, longest, part=0):
    """a good shape first; `part` begins the search elsewhere, since the construction fails on some shapes and never ends on others"""
    import random
    M = snappy.Manifold("b++" + twice(run)); M.dehn_fill((0, 1))
    for i in range(17 * part): M.randomize()
    for i in range(120):
        s = M.solution_type()
        if s == "all tetrahedra positively oriented" or (s == "contains negatively oriented tetrahedra" and M.volume() > .9):
            N = M.high_precision() if part >= 3 else M
            try: return N, N.length_spectrum(longest, include_words=True, grouped=False)
            except Exception: pass
        M.randomize()
    return None, None
def ask(run, longest, part=0):
    N, sp = ways(run, longest, part)
    if N is None: return None
    G = N.fundamental_group(False); gens = G.generators(); letters = lambda w: re.findall(r"[a-zA-Z]", w)
    chars = nullspace(np.array([[sum(c.lower() == g for c in letters(r)) for g in gens] for r in G.relators()], dtype=int)); assert len(chars) == 3, (run, len(chars))
    l0 = np.array([float(z.length.real) for z in sp]); x0 = np.array([float(z.length.imag) for z in sp]); out = []
    S = np.array([[(-1)**sum(ch[gens.index(c.lower())] for c in letters(z.word)) for z in sp] for ch in chars]).reshape(3, len(sp)); ring = float(complex(N.cusp_info("core_length")[0]).real)
    seen = any(abs(a - ring) < 1e-6 and abs(math.sin(b)) < 1e-6 for a, b in zip(l0, x0))
    for s in S:
        r = np.zeros((len(CUT), 3))
        for n in range(1, 200):
            k = (n * l0 <= 6) | (n == 1)
            if k.any(): r += worth(n * l0[k], n * x0[k], l0[k], s[k] if n % 2 else np.ones(k.sum()))
        if not seen:
            n = np.arange(1, 200); n = n[(n * ring <= 6) | (n == 1)]; r += worth(n * ring, 0. * n, np.full(len(n), ring), np.ones(len(n)))
        out.append(r)
    if kept(run) == 1: d = [abs(out[(k + 1) % 3][0, 1] - out[(k + 2) % 3][0, 1]) for k in range(3)]; out = [out[int(np.argmin(d))]]
    return float(N.volume()), float(l0.min()) if len(l0) else 0., ring, out
if __name__ == "__main__":
    longest = float(sys.argv[1])
    if sys.argv[2].isdigit():
        t, big, part, of = map(int, sys.argv[2:6]); runs = [p for p in itertools.product(range(big + 1), repeat=t) if p == min(p[i:] + p[:i] for i in range(t))]; runs = ["".join("L" * k + "F" for k in p) for p in runs]; runs = [r for r in runs if kept(r) and (t != 3 or 'FF' not in r + r[0])][part::of]      # three ticks with two in a row: no curved space (sm3, row 2537)
    else: runs = sys.argv[2:]
    if os.environ.get("PART") is None:
        from concurrent.futures import ThreadPoolExecutor
        def one(r):
            for k in range(6):
                try: o = subprocess.run([sys.executable, "-B", __file__, str(longest), r], capture_output=True, text=True, timeout=30 if k < 4 else 60, env=dict(os.environ, PART=str(k))).stdout
                except subprocess.TimeoutExpired: continue
                if o.strip(): return o.strip()
            return r + " no answer"
        with ThreadPoolExecutor(int(os.environ.get("HANDS", "3"))) as ex:
            for o in ex.map(one, runs): print(o, flush=True)
        sys.exit()
    for r in runs:
        a = ask(r, longest, int(os.environ["PART"]))
        if a is None: continue
        for w in a[3]: print("%-22s %.4f | %s" % (r, a[1], " | ".join("%.0f %.0f %.0f" % tuple(z) for z in w)), flush=True)
