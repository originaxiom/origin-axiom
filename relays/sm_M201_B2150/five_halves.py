"""M201: matter with an own spin of 5/2 along the history and nothing beside (the kind (2, 3) of B2076). How many light things of the one hand and of the other, for every phase that a run keeps?
They are counted like the bendings of B2149, with symmetric tensors without trace of the four directions (nine numbers) in the place of the four directions.
python3 five_halves.py run [part of]   |   all part of        --bendings: the four directions instead (two and none, B2149)      --any: some phases that the run does not keep"""
import json, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "sm_M196_P1007"))
import numpy as np
import sixty_digits as D
SHAPES = {tuple(o["run"]): o["X"] for o in json.load(open(os.path.join(HERE, "..", "sm_M197_P1008", "shapes65.json")))}
PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
def nine(L):
    """what a motion does to the symmetric tensors S (four by four, S00 = S11 + S22 + S33): S -> L S L^T, in the numbers S01 .. S23, S00, S11 - S00, - S33"""
    out = []
    for k in range(9):
        S = np.array([[D.mp.mpf(0)] * 4] * 4, object)
        if k < 6: i, j = PAIRS[k]; S[i, j] = S[j, i] = D.mp.mpf(1)
        else:
            for i, v in (((0, 1), (1, 1)), ((1, 1), (2, -1)), ((2, 1), (3, -1)))[k - 6]: S[i, i] = D.mp.mpf(v)
        R = L.dot(S).dot(L.T); out.append([R[i, j] for i, j in PAIRS] + [R[0, 0], R[1, 1] - R[0, 0], -R[3, 3]])
    return np.array(out, object).T
def still(M):
    """what M takes to nought, by elimination with sixty digits: the space, the greatest number that counts as nought and the least step that does not"""
    M = M.copy(); n = len(M[0]); cols = list(range(n)); k, last = 0, None
    while k < min(M.shape):
        a = np.array([[float(abs(v)) for v in row] for row in M[k:, k:]]); i, j = np.unravel_index(int(a.argmax()), a.shape)
        if a[i, j] < 1e-25: break
        last = a[i, j]; i, j = i + k, j + k; M[[k, i]] = M[[i, k]]; M[:, [k, j]] = M[:, [j, k]]; cols[k], cols[j] = cols[j], cols[k]; M[k] = M[k] / M[k, k]
        for q in range(len(M)):
            if q != k: M[q] = M[q] - M[k] * M[q, k]
        k += 1
    K = np.array([[D.mp.mpf(0)] * (n - k)] * n, object)
    for s in range(n - k):
        K[cols[k + s], s] = D.mp.mpf(1)
        for q in range(k): K[cols[q], s] = -M[q, k + s]
    return K, (float(a.max()) if k < min(M.shape) else 0.), last
def count(R, x, y, act, T):
    """light things: what a and b may do, given back by the run done twice, less the empty ones; and the trace of the turn on them"""
    n = len(T); Z = D.obj([[0] * n] * n); th = lambda k: D.mp.expjpi(D.mp.mpf(2 * k) / R.t); A, B = act[0] * th(x), act[1] * th(y); first = (A, B); DA, DB = np.hstack([D.eye(n), Z]), np.hstack([Z, D.eye(n)]); I = np.vstack([DA, DB])
    for k, m in enumerate(R.run * 2):
        if k == len(R.run): half = np.vstack([T.dot(DA), T.dot(DB)])
        DC, C = DB + B.dot(DA), B.dot(A); A, B, DA, DB = (A, C, DA, DC) if m == "L" else (C, A, DC, DA)
    assert max(D.far(A - first[0]), D.far(B - first[1])) < 1e-20
    K, small, large = still(np.vstack([DA, DB]) - I); E = np.vstack([D.eye(n) - first[0], D.eye(n) - first[1]]); tr = lambda V: np.trace(np.linalg.lstsq(D.dbl(V), D.dbl(half.dot(V)), rcond=None)[0])
    if "--any" in sys.argv: return K.shape[1] - n, 0j, small, large
    assert D.far(half.dot(half).dot(K) - K) < 1e-15 * max(1, D.far(K)); return K.shape[1] - n, complex(tr(K) - tr(E)), small, large
ANY, want = "--any" in sys.argv, 2 if "--bendings" in sys.argv else 3
def room(r, part=0, of=1):
    t0 = time.time(); R = D.Room(r, [complex(*v) for v in SHAPES[r]]); t = R.t; act, T = (R.act, R.T) if want == 2 else (tuple(nine(L) for L in R.act), nine(R.T)); ph = R.phases()
    todo = [(x, y) for x, y in ph if not (2 * x > t or (2 * x in (0, t) and 2 * y > t))]                       # a phase and its opposite have the same count
    if ANY: todo = [(x, y) for x in range(t) for y in range(t) if (x, y) not in ph and R.moved(x, y) != ((-x) % t, (-y) % t)][::max(1, t * t // 12)]
    seen, small, large, total = {}, 0., 9e99, 0
    for x, y in todo[part::of]:
        n, tr, s, l = count(R, x, y, act, T); m = 1 if (2 * x % t, 2 * y % t) == (0, 0) else 2; total += m; small, large = max(small, s), min(large, l)
        assert ANY or abs(tr - round(tr.real)) < 1e-4, tr
        seen.setdefault((n, None if ANY else (int(round((n + abs(tr)) / 2)), int(round((n - abs(tr)) / 2)))), []).append((m, x, y))
    good = ANY or all(k[1] == (want, 0) for k in seen); text = "; ".join("%d light things%s at %d phases%s" % (k[0], "" if k[1] is None else ", %d and %d" % k[1], sum(v[0] for v in w), "" if k[1] in (None, (want, 0)) else " " + str([v[1:] for v in w][:8])) for k, w in sorted(seen.items(), key=str))
    print("%s t=%d%s: %s | greatest nought %.0e, least other %.0e (%.0f s)" % (",".join(map(str, r)), t, " part %d of %d" % (part, of) if of > 1 else "", text, small, large, time.time() - t0), flush=True); return good, total
num = [int(x) for x in sys.argv[2:] if x.isdigit()]
if sys.argv[1] == "all":
    k, of = num; rooms = sorted(SHAPES, key=lambda r: (sum(r), len(r), r))[k::of]; res = [room(r) for r in rooms]; print("share %d of %d: %d rooms, %d phases, %s" % (k, of, len(res), sum(n for _, n in res), "ALL %d AND NONE" % want if all(g for g, _ in res) else "NOT ALL")); sys.exit(0 if all(g for g, _ in res) else 1)
sys.exit(0 if room(tuple(int(c) for c in sys.argv[1].split(",")), *num)[0] else 1)
