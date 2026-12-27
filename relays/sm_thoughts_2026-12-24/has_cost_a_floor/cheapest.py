"""The worth of the argument's sign (on two of the five letters) at one loop and a fixed curving, for every history of a list: all closed ways up to a length from SnapPy 3.3.2, both directions, all rounds; the ring where the hole was closed put in by itself; a place's own part, which goes with the volume, with it.
python3 cheapest.py TICKS LEAST_PLACE GREATEST_PLACE PART OF LONGEST       (a place is a row of L's and the tick after it, so a place of 6 is L L L L L F)
python3 cheapest.py RUN [RUN ...]"""
import sys, re, time, itertools, warnings; warnings.filterwarnings("ignore")
sys.path[:0] = ["../without_the_waves"]
import numpy as np, snappy
from least import twice
from pairs import told
u, q = np.polynomial.legendre.leggauss(120); lo, hi = np.log(1e-5), 0.; ts = np.exp(lo + (u + 1) / 2 * (hi - lo)); dt = q / 2 * (hi - lo) / ts ** 2
split = lambda w_: re.findall(r"[xX]\d+|[a-zA-Z]", w_)
def kernel(A):
    A = A.copy() % 2; n = A.shape[1]; piv = []; r = 0
    for c in range(n):
        k = next((i for i in range(r, len(A)) if A[i, c]), None)
        if k is None: continue
        A[[r, k]] = A[[k, r]]
        for i in range(len(A)):
            if i != r and A[i, c]: A[i] ^= A[r]
        piv.append(c); r += 1
    out = []
    for f in [c for c in range(n) if c not in piv]:
        v = np.zeros(n, int); v[f] = 1
        for i, c in enumerate(piv): v[c] = A[i, f]
        out.append(v)
    return out
def worth(l, x, s, root):
    """each way with its direction turned back beside it; l its whole length, root its length once round; s its sign on the letters"""
    E = np.exp(-l[:, None] ** 2 / 4 / ts) / np.sqrt(4 * np.pi * ts) * dt; e = np.exp(-ts); c, c2 = np.cos(x)[:, None], np.cos(2 * x)[:, None]; f = 1.5 * e + c; m = 2 * (2 * e + 2 * c) + 2 * (2 * e ** 4 + 4 * c * e ** 3 + 2 * c2); return 2 * root / (2 * (np.cosh(l) - np.cos(x))) * ((E * f).sum(1) * (12 + 12 * s) - (E * m).sum(1) * (8 + 8 * s))
def ask(run, longest, tries=14, wait=5):
    """each try on another triangulation and in a child of its own, which is stopped after some seconds: SnapPy's domain fails on some and never ends on others"""
    import os, select, signal, pickle
    t0 = time.time(); M = snappy.Manifold("b++" + twice(run)); M.dehn_fill((0, 1)); n = 0
    for i in range(80):
        s = M.solution_type()
        if s == "all tetrahedra positively oriented" or (s == "contains negatively oriented tetrahedra" and M.volume() > .9):
            hp = n >= tries - 3; r, w = os.pipe(); pid = os.fork()
            if pid == 0:
                os.close(r)
                try: N = M.high_precision() if hp else M; os.write(w, pickle.dumps(told_by(run, N, longest, complex(M.cusp_info("core_length")[0]).real)))
                except BaseException: pass
                os._exit(0)
            os.close(w); got = b""; end = time.time() + (wait * 4 if hp else wait)
            while time.time() < end:
                if select.select([r], [], [], max(0, end - time.time()))[0]:
                    x = os.read(r, 65536)
                    if not x: break
                    got += x
            os.close(r); os.kill(pid, signal.SIGKILL) if not got else None; os.waitpid(pid, 0); n += 1
            if got:
                a = pickle.loads(got)
                if a: return a + (time.time() - t0,)
            if n >= tries: break
        M.randomize()
    return None
def told_by(run, M, longest, ring):
    S = M.length_spectrum(longest, include_words=True, grouped=False)
    vol = float(M.volume()); G = M.fundamental_group(False); gens, rels = G.generators(), G.relators(); pos = {g: i for i, g in enumerate(gens)}
    A = np.array([[sum(c.lower() == g for c in split(r)) % 2 for g in gens] for r in rels], dtype=int); K = kernel(A); chars = [sum(c * v for c, v in zip(z, K)) % 2 for z in itertools.product((0, 1), repeat=len(K)) if any(z)]
    if len(chars) != 3: return None
    l0, x0 = np.array([float(x.length.real) for x in S]), np.array([float(x.length.imag) for x in S]); sg = np.array([[1 - 2 * (sum(ch[pos[c.lower()]] for c in split(x.word)) % 2) for x in S] for ch in chars]).reshape(3, len(S))
    who = [(i, n) for i in range(len(S)) for n in range(1, 200) if n == 1 or n * l0[i] <= 6.]; i, n = np.array([z[0] for z in who], int), np.array([z[1] for z in who], int); W = np.zeros(3)
    if len(who): W = np.array([worth(n * l0[i], n * x0[i], np.where(n % 2 == 1, sg[k][i], 1), l0[i]).sum() for k in range(3)])
    seen = any(abs(a - ring) < 1e-6 and abs(np.sin(b)) < 1e-6 for a, b in zip(l0, x0)); nr = np.arange(1, 200); nr = nr[(nr == 1) | (nr * ring <= 6.)]; W = W + (0 if seen else worth(nr * ring, 0. * nr, np.ones(len(nr)), np.full(len(nr), ring)).sum()) - 1.456 * vol
    kept = told(run)[0]
    if len(kept) == 1:                                                                    # the sign that the turn keeps is the one that is alone: the two others are changed over, so their ways are the same
        d = [abs(W[(k + 1) % 3] - W[(k + 2) % 3]) for k in range(3)]; W = [W[int(np.argmin(d))]]
    return vol, ring, sorted(W, reverse=True), len(S), float(l0.min()) if len(l0) else 0.
if __name__ == "__main__":
    if sys.argv[1].isdigit():
        t, lo_, hi_, part, of, longest = [int(x) for x in sys.argv[1:6]] + [float(sys.argv[6])]; todo = []
        for p in itertools.product(range(lo_, hi_ + 1), repeat=t):
            if p != min(p[i:] + p[:i] for i in range(t)): continue
            r = "".join("L" * (m - 1) + "F" for m in p)
            if len(told(r)[0]): todo.append(r)
        todo = [r for i, r in enumerate(todo) if i % of == part]
    else: todo, longest = [r for r in sys.argv[1:] if r.isalpha()], next((float(r) for r in sys.argv[1:] if not r.isalpha()), 1.4)
    for r in todo:
        try: a = ask(r, longest)
        except Exception as x: a = None; err = str(x)[:60]
        pl = " ".join(str(len(x) + 1) for x in r.split("F")[:-1])
        if a is None: print("%-28s places %-14s no answer" % (r, pl), flush=True); continue
        vol, ring, W, n, least, sec = a; print("%-28s places %-14s moves %2d volume %7.3f ring %.3f shortest %.3f | worth %s | at a fixed volume %s | %d ways, %.0f s" % (r, pl, len(r), vol, ring, least, " ".join("%.0f" % w for w in W), " ".join("%.0f" % (w * vol ** (4 / 3)) for w in W), n, sec), flush=True)
