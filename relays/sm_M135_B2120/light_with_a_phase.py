"""M135, question 1. For every phase on the records that the turn keeps: is it one that main's program has, and how many waves weigh nothing with it?
Steps: changes z of the two records' ways with z(x y) = z(x) + phase(x) z(y), up to a mere change of place. Bendings: the same with values in the four directions of space and time, on which the history acts (B2080). Own code: the history as motions, walked through from its two generators; every time a motion is reached by two roads the two sums must agree.
python3 light_with_a_phase.py RUN [RUN ...]      (needs one_alone.py and where_the_sign_is_heard.py of relays/sm_thoughts_2026-12-24 on the path)"""
import sys, itertools
import numpy as np
import where_the_sign_is_heard as W, one_alone as O
ETA = O.ETA; T = np.diag([1., -1, -1, -1])
def act(run):
    M = np.eye(2, dtype=int)
    for c in run: M = M @ (np.array([[1, 1], [0, 1]]) if c == "L" else np.array([[1, 1], [1, 0]]))
    return M
def what_the_turn_does(D, N):
    """the turn takes the motion g to T g T; what does that do to the records? found from the motions themselves"""
    G = np.array([g for g, _ in D["group"]]); E = np.array([e for _, e in D["group"]]) % N; pairs = []
    for g, e in D["elems"]:
        d = np.abs(G - T @ g @ T).reshape(len(G), -1).max(1); i = int(d.argmin())
        if d[i] < 1e-6: pairs.append((np.array(e) % N, E[i]))
    ok = []
    for m in itertools.product(range(N), repeat=2):                                                                 # rows one after the other: (m . e) = e'_0 and so on
        ok.append([all((np.dot(m, e) - f[k]) % N == 0 for e, f in pairs) for k in (0, 1)])
    ok = np.array(ok); ms = list(itertools.product(range(N), repeat=2)); r0, r1 = [ms[i] for i in np.flatnonzero(ok[:, 0])], [ms[i] for i in np.flatnonzero(ok[:, 1])]; return pairs, r0, r1
def walk(D, N, deep):
    """from the walls' motions: which product is which, as a list of steps, and every place where two roads meet"""
    gens = [(np.array(g), np.array(e) % N) for g, e in D["elems"]]; Gs = np.array([g for g, _ in gens]); el = [np.eye(4)]; rec = [np.zeros(2, int)]; how = [None]; meet = []; first = {}
    key = lambda M: tuple(np.round(M[:, 0] * 50).astype(int)); near = {}
    def find(M):
        k = key(M)
        for d in itertools.product((-1, 0, 1), repeat=4):
            for i in near.get(tuple(np.add(k, d)), ()):
                if np.abs(el[i] - M).max() < 1e-5: return i
        return None
    near.setdefault(key(el[0]), []).append(0); i = 0
    while i < len(el):
        for j, g in enumerate(Gs):
            P = el[i] @ g
            if P[0, 0] > np.cosh(deep): continue
            k = find(P)
            if k is None: k = len(el); el.append(P); rec.append((rec[i] + gens[j][1]) % N); how.append((i, j)); near.setdefault(key(P), []).append(k)
            else: meet.append((i, j, k))
        i += 1
    return Gs, np.array([e for _, e in gens]), np.array(el), np.array(rec), how, meet
def light(Gs, Eg, el, rec, how, meet, q, N, four):
    """how many independent z there are, less the mere changes of place. Unknowns: z on every generator (a wall's motion)"""
    d = 4 if four else 1; m = len(Gs); ph = lambda e: np.exp(2j * np.pi * (e @ q) / N); act_ = (lambda M: M) if four else (lambda M: np.eye(1)); Z = np.zeros((len(el), d, d * m), complex); I = np.eye(d * m).reshape(m, d, d * m)
    for i in range(1, len(el)): p, j = how[i]; Z[i] = Z[p] + ph(rec[p]) * act_(el[p]) @ I[j]
    R = np.concatenate([Z[p] + ph(rec[p]) * act_(el[p]) @ I[j] - Z[k] for p, j, k in meet]); H = R.conj().T @ R; w = np.linalg.eigvalsh(H); n0 = int((w < 1e-9 * w[-1]).sum()); fixed = 0 if (four or q.any()) else 1; return n0 - (d - fixed), w[n0] / w[-1], w[n0 - 1] / w[-1]
if __name__ == "__main__":
    good = True
    for run in sys.argv[1:] or ["FFFFFL"]:
        H = act(run); N = int(np.trace(H)); D = W.history(run); D["group"] = [(np.eye(4), (0, 0))] + [(g, e) for g, e in D["group"]]; pairs, r0, r1 = what_the_turn_does(D, N); kept = sorted(q for q in itertools.product(range(N), repeat=2) if all((np.dot(q, f) - np.dot(q, e)) % N == 0 for e, f in pairs)); rows = sorted(q for q in itertools.product(range(N), repeat=2) if not ((np.array(q) @ (H - np.eye(2, dtype=int))) % N).any()); cols = sorted(q for q in itertools.product(range(N), repeat=2) if not ((np.array(q) @ (H.T - np.eye(2, dtype=int))) % N).any())
        print("%-9s trace %2d; phases that the turn keeps, from the motions: %d; the same as the run's by rows: %s, by columns: %s" % (run, N, len(kept), kept == rows, kept == cols), flush=True); S = walk(D, N, min(2.9, 1.02 * max(np.arccosh(g[0, 0]) for g, _ in D["elems"]))); st, be = {}, {}; gap = []
        for q in kept:
            a, g1, z1 = light(*S, np.array(q), N, False); b, g2, z2 = light(*S, np.array(q), N, True); st.setdefault(a, []).append(q); be.setdefault(b, []).append(q); gap += [g1, g2]
        print("          motions walked through %d, roads that meet %d | steps that weigh nothing: %s | bendings: %s | smallest that is not nothing %.0e of the largest" % (len(S[2]), len(S[5]), "; ".join("%d for %d phases" % (k, len(v)) + (" (no phase)" if v == [(0, 0)] else "") for k, v in sorted(st.items())), "; ".join("%d for %d phases" % (k, len(v)) + ("" if len(v) > 4 else " " + str(v)) for k, v in sorted(be.items())), min(gap)), flush=True); good &= len(kept) == N and set(st) <= {0, 1} and st.get(0) == [(0, 0)]
    sys.exit(0 if good else 1)
