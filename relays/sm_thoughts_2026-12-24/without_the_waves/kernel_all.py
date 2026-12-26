"""the question of without_the_waves.py for single histories, with the motions to 60 digits: singular numbers of what the relations ask, for E, E with the sign, and W.   python3 kernel_sharp.py RUN [RUN ...]"""
import sys, warnings, itertools; warnings.filterwarnings("ignore")
runs_ = sys.argv[1:]; sys.argv = ["x", "0", "0", "1"]; import signal
import mpmath as mp, numpy as np, snappy, sympy as sp
import without_the_waves as W
from pairs import told
mp.mp.dps = 50
def big(z): return mp.mpf(str(z).replace(" ", "").replace("E", "e"))
def sharp(run, tries=24):
    """the shortest description that quick arithmetic finds, and its motions to 60 digits, once"""
    M0 = snappy.Manifold("b++" + W.twice(run)); M0.dehn_fill((0, 1)); best = None
    good = 0
    for _ in range(tries):
        if good == 3: break
        if M0.solution_type() in ("all tetrahedra positively oriented", "contains negatively oriented tetrahedra") and M0.volume() > .9:
            good += 1; G = M0.fundamental_group(); n = sum(map(len, G.relators())) + 500 * (G.num_generators() - 2)
            if best is None or n < best[0]: best = (n, M0.copy())
        M0.randomize()
    M = best[1].high_precision(); G = M.fundamental_group(); m = {}
    g = {x: mp.matrix([[big(G.O31(x)[i, j]) for j in range(4)] for i in range(4)]) for x in G.generators()}; g_ = {x: np.array([[float(A[i, j]) for j in range(4)] for i in range(4)]) for x, A in g.items()}
    # seen from the place that the loops move least: otherwise the numbers are huge and eat the digits
    pt = lambda u: np.concatenate([[np.sqrt(1 + u @ u)], u]); far = lambda u: np.log(sum(-(pt(u) @ W.ETA @ A @ pt(u)) for A in g_.values())); u = np.zeros(3)
    for _ in range(3): u = W.minimize(far, u, method="BFGS").x
    q = [mp.sqrt(1 + sum(mp.mpf(float(v)) ** 2 for v in u))] + [mp.mpf(float(v)) for v in u]; B = mp.eye(4)
    for i in range(1, 4):
        B[0, i] = B[i, 0] = q[i]
        for j in range(1, 4): B[i, j] = (1 if i == j else 0) + q[i] * q[j] / (1 + q[0])
    B[0, 0] = q[0]; E = mp.diag([-1, 1, 1, 1]); Bi = E * B.T * E
    for x, A in g.items(): C = Bi * A * B; m[x] = C; m[x.upper()] = E * C.T * E
    return G, m, M
BITS = 220; ONE = 1 << BITS; whole = lambda M: np.array([[int(mp.nint(M[i, j] * ONE)) for j in range(M.cols)] for i in range(M.rows)], dtype=object); times = lambda A, B: A.dot(B) >> BITS                     # numbers as whole multiples of 2^-220, which is quick
def wordm(m, w):
    n = next(iter(m.values())).rows; k = {g: whole(M) for g, M in m.items()}; A = whole(mp.eye(n))
    for c in w: A = times(A, k[c])
    return mp.matrix([[mp.mpf(int(x)) / ONE for x in r] for r in A])
def fox(gens, rels, m):
    """what the relations ask of z(x_1), ..., z(x_g), if z(gh) = z(g) + g z(h)"""
    n = next(iter(m.values())).rows; k = {g: whole(M) for g, M in m.items()}; out = np.zeros((n * len(rels), n * len(gens)), dtype=object)
    for r_, r in enumerate(rels):
        A = whole(mp.eye(n))
        for c in r:
            j = gens.index(c.lower()); at = (slice(n * r_, n * r_ + n), slice(n * j, n * j + n))
            if c.islower(): out[at] = out[at] + A; A = times(A, k[c])
            else: A = times(A, k[c]); out[at] = out[at] - A
    return mp.matrix([[mp.mpf(int(x)) / ONE for x in r] for r in out])
def sing(gens, rels, m):
    """how many of the things that the relations ask are really asked: elimination, each time by the greatest number that is left; the steps' sizes, the least first"""
    F = fox(gens, rels, m); A = [[F[i, j] for j in range(F.cols)] for i in range(F.rows)]; out = []; R, C = list(range(F.rows)), list(range(F.cols))
    while C:
        g, i, j = max((abs(A[i][j]), i, j) for i in R for j in C) if R else (mp.mpf(0), None, None)
        if not R or g == 0: out += [mp.mpf(0)] * len(C); break
        out.append(g); R.remove(i); C.remove(j)
        for q in R:
            f = A[q][j] / A[i][j]
            if f:
                for w in C: A[q][w] -= f * A[i][w]
    return sorted(x / out[0] for x in out)
def ask(run):
    for go in range(12):                                                                      # a description can lose all its digits; then another one is taken. What counts is that the motions keep the relations
        G, m, M = sharp(run); gens, rels = G.generators(), G.relators(); off = max(max(abs(x) for x in (wordm(m, r) - mp.eye(4))) for r in rels)
        if off < mp.mpf(10) ** -20: break
    kept, free, own = told(run); cut = mp.mpf(10) ** -14; count = lambda d: sum(1 for x in d if x < cut); e = sing(gens, rels, m); found = []; hi, lo = [d for d in e if d < cut], [d for d in e if d >= cut]
    for c in itertools.product((1, -1), repeat=len(gens)):
        if min(c) == 1: continue
        X = {g: y for g, y in zip(gens, c)}; X.update({g.upper(): X[g] for g in gens})
        if any(np.prod([X[z] for z in r]) < 0 for r in rels): continue
        D = np.zeros((len(rels), len(gens)))
        for k, r in enumerate(rels):
            a = 1
            for z in r:
                j = gens.index(z.lower())
                if z.islower(): D[k, j] += a; a *= X[z]
                else: a *= X[z]; D[k, j] -= a
        steps = len(gens) - np.linalg.matrix_rank(D) - 1; Xm = {g: X[g] * m[g] for g in m}; es = sing(gens, rels, Xm); hi += [d for d in es if d < cut]; lo += [d for d in es if d >= cut]; b = count(es) - 4
        if steps == 0: found.append((0, b, None)); continue
        if steps != 1: found.append((int(steps), b, None)); continue
        cb = sp.Matrix([X[g] - 1 for g in gens]); st = next(v for v in sp.Matrix(D.astype(int).tolist()).nullspace() if sp.Matrix.hstack(v, cb).rank() == 2)              # the closed step, in fractions: what the relations leave, and no change of place
        st = {g: mp.mpf(int(v.p)) / int(v.q) for g, v in zip(gens, st)}; big_ = max(abs(v) for v in st.values()); st = {g: v / big_ for g, v in st.items()}; st.update({g.upper(): -X[g] * st[g] for g in gens}); w = {}
        for g in m:
            B = mp.matrix(8, 8)
            for a in range(4):
                for q in range(4): B[a, q] = m[g][a, q]; B[4 + a, q] = st[g] * m[g][a, q]; B[4 + a, 4 + q] = X[g] * m[g][a, q]
            w[g] = B
        ws = sing(gens, rels, w); hi += [d for d in ws if d < cut]; lo += [d for d in ws if d >= cut]; found.append((1, b, count(ws) - 8 - b))
    kinds = [f[:2] for f in found]; mine = found if len(kept) == 3 else [f for f in found if kinds.count(f[:2]) == 1]; ok = off < mp.mpf(10) ** -12 and min(lo) > mp.mpf(10) ** 8 * max(hi) and len(found) in (1, 3) and len(mine) == len(kept) and count(e) - 4 == 2 and all(f == (1, 2, 0) for f in mine)
    return "%-14s trace %4d volume %8.4f, relations kept to %s | bendings without a sign %d | signs that the turn keeps %d, by no reversal %d | with each: closed steps, bendings, kernel %s | nothing means below %s, the least that is something %s%s" % (run, int(np.trace(W.act(run))), float(M.volume()), mp.nstr(off, 1), count(e) - 4, len(kept), len(free), " ".join(str(f) for f in mine), mp.nstr(max(hi), 2), mp.nstr(min(lo), 2), "" if ok else "  <- NOT AS THE OTHERS")
class Slow(Exception): pass
def bell(*a): raise Slow()
if __name__ == "__main__":
    signal.signal(signal.SIGALRM, bell)
    if runs_[0].isdigit(): n, part, of = map(int, runs_); todo = [r for i, r in enumerate(r for r in W.runs(n) if W.curved(r) and int(np.trace(W.act(r))) % 2 == 0) if i % of == part]
    else: todo = runs_
    for r in todo:
        for go in range(3):
            signal.alarm(90)
            try: line = ask(r); signal.alarm(0); break
            except Slow: line = r + " took too long"
            except Exception as x: signal.alarm(0); line = "%s no answer: %s" % (r, str(x)[:80])
        print(line, flush=True)
