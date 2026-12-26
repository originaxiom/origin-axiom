"""ONE_FAMILY_STANDS_ALONE.md: which motions a history has beside the turn, and what the further one of a run that reads the same backwards does with the waves that weigh nothing.
python3 reads_the_same_backwards.py RUN [RUN ...]      (about 20 to 40 s for one; needs one_alone.py and where_the_sign_is_heard.py beside it)"""
import sys
import numpy as np
import where_the_sign_is_heard as W, one_alone as O
ETA = O.ETA; ONE = np.array([1., 0, 0, 0])
def boost(p):
    B = np.eye(4); B[0] = p; B[:, 0] = p; B[1:, 1:] += np.outer(p[1:], p[1:]) / (1 + p[0]); return B
def alone_in_place(D, H, reach=3.2):
    """points that H, followed by some motion of the history, leaves in their place, and none near them: one for each class, nearest to the middle first"""
    G, _ = W.ball(D, reach, D["t"]); pts, out = [], []
    for M in G @ H:
        v, u = np.linalg.eig(M); i = [k for k in range(4) if abs(v[k] - 1) < 1e-6]
        if len(i) == 1:
            p = u[:, i[0]].real; q = p @ ETA @ p
            if q > 1e-9: pts.append(p / np.sqrt(q) * np.sign(p[0]))
    for p in sorted(pts, key=lambda p: p[0]):
        if p[0] < np.cosh(1.9) and not any(np.einsum("j,gjk,k->g", o @ ETA, G, p).min() < 1 + 1e-6 for o in out): out.append(p)
    return out
def motions(D, p, tol=1e-4):
    """all motions of the whole space that take the middle to p and the history to itself: walls to walls. Each with its hand and with what it does to the three signs"""
    chis = np.array([[0, 1], [1, 0], [1, 1]]); B = boost(p); Bi = ETA @ B.T @ ETA; a = [(L, np.array(e)) for L, e in D["elems"]]; far = max(np.arccosh(q[0][0, 0]) for q in a); Gb, Eb = W.ball(D, far + 2 * np.arccosh(max(p[0], 1)) + .02, D["t"]); Gb = Bi @ Gb @ B; q = (Gb[:, 0, 0] < 1.02 * np.cosh(far)) & (Gb[:, 0, 0] > 1 + 1e-9); Gb, Eb = Gb[q], Eb[q]; n, m = np.array([x[0][1:, 0] for x in a]), Gb[:, 1:, 0]; r, rm = np.linalg.norm(n, axis=1), np.linalg.norm(m, axis=1); k = [0]
    if len(m) < len(n) or np.abs(np.sort(rm)[:6] - np.sort(r)[:6]).max() > 1e-3: return []
    for i in range(1, len(n)):
        if np.linalg.matrix_rank(n[k + [i]], tol=1e-2) == len(k) + 1: k.append(i)
        if len(k) == 3: break
    N = n[k]; G = N @ N.T; c = [np.flatnonzero(np.abs(rm - r[i]) < tol) for i in k]; out = []
    for i in c[0]:
        for j in c[1]:
            if abs(m[i] @ m[j] - G[0, 1]) > tol: continue
            for l in c[2]:
                if abs(m[i] @ m[l] - G[0, 2]) > tol or abs(m[j] @ m[l] - G[1, 2]) > tol: continue
                R = np.eye(4); R[1:, 1:] = np.linalg.solve(N, m[[i, j, l]]).T; ok = True; to = []
                for L, e in a: d = np.abs(R @ L @ R.T - Gb).reshape(len(Gb), -1).max(1); x = int(d.argmin()); ok &= d[x] < 1e-3; to.append(Eb[x])
                if not ok: continue
                s0, s1 = (-1.) ** (np.array([e for _, e in a]) @ chis.T), (-1.) ** (np.array(to) @ chis.T); goes = {"%d%d" % tuple(chis[y]): "%d%d" % tuple(chis[x]) for x in range(3) for y in range(3) if (s1[:, x] == s0[:, y]).all()}; out.append((B @ R, int(round(float(np.linalg.det(R)))), goes))
    return out
def what_it_is(D, S, M):
    """a motion done twice, and what it does at the points that it leaves in their place (up to motions of the history): the angles, and its trace on the four directions of space and time"""
    G, _ = W.ball(D, 5.2, D["t"]); has = lambda x: np.abs(G - x).reshape(len(G), -1).max(1).min() < 1e-5; q = M @ M; twice = "nothing" if has(q) else "the swap" if has(q @ ETA @ S.T @ ETA) else "neither"; at = []
    for p in alone_in_place(D, M):
        for K in G @ M:
            if np.abs(K @ p - p).max() < 1e-6: v = np.linalg.eigvals(K); at.append((sorted(int(round(x)) for x in np.degrees(np.angle(np.delete(v, np.abs(v - 1).argmin())))), abs(round(float(np.trace(K)), 6))))
    return twice, at
def back_in(D, Y):
    G = np.array([g for g, _ in D["group"]]); Y = Y.copy()
    for _ in range(8):
        h = np.einsum("gj,pj->pg", G[:, 0], Y); i = h.argmin(1); j = h[np.arange(len(Y)), i] < Y[:, 0] - 1e-9
        if not j.any(): break
        Y[j] = np.einsum("pij,pj->pi", G[i[j]], Y[j])
    return Y
def study(run, lmax=13, n=9000):
    r = run[::-1]; same = any(r[i:] + r[:i] == run for i in range(len(run))); T = np.diag([1., -1, -1, -1]); X, sg = O.FOUND[run]; X, _ = O.polish(run, np.array(X), sg); C = O.cell(run, X, sg); H = W.history(run); H["t"] = O.trace(run); H["group"] = [(np.eye(4), np.zeros(2, int))] + list(H["group"]); two = alone_in_place(H, T); swap = [m for m in motions(H, two[1]) if m[1] == 1][0]; four = alone_in_place(H, swap[0] @ T); more = [m for p in four for m in motions(H, p)]
    print("%s reads the same backwards: %s | points of the turn: %d; a motion swaps them, twice done it is nothing: %s; points of swap and turn: %d | motions that take the first kind of points to the second: %d%s" % (run, "yes" if same else "no", len(two), abs(min((g @ swap[0] @ swap[0])[0, 0] for g, _ in H["group"]) - 1) < 1e-6, len(four), len(more), "; the signs go " + ", ".join("%s to %s" % x for x in sorted(more[0][2].items())) if more else ""), flush=True)
    good = same == bool(more)
    for h in (1, -1):
        for M in [m[0] for m in more if m[1] == h][:1]: twice, at = what_it_is(H, swap[0], M); print("   the further motion that %s: twice done it is %s; points that it leaves in their place: %d%s" % ("keeps the hand" if h > 0 else "turns space over", twice, len(at), "".join("; there it turns by %s degrees, trace %g" % x for x in at)), flush=True)
    P = O.inner_points(C, n, 9); E = O.frames(P); unit = lambda F: (lambda w, v: v / np.sqrt(w))(*np.linalg.eigh(np.einsum("pin,pim->nm", F.reshape(len(F), -1, F.shape[-1]), F.reshape(len(F), -1, F.shape[-1])) / len(F))); FB = O.solve(C, (0, 0), 3, lmax)[0]; bend = lambda F, Z, e: np.einsum("pmnj,pma,pnb->pabj", O.field(C, F[:, :2], Z, 3, 2, lmax), e, e); B = bend(FB, P, E); NB = unit(B)
    for chi in ((0, 1), (1, 0), (1, 1)):
        if O.after(run, chi) != chi: continue
        nm = "%d%d" % chi; FC = O.solve(C, chi, 0, lmax)[0]; step = lambda Z, e: np.einsum("pmj,pma->paj", O.field(C, FC[:, :1], Z, 0, 1, lmax), e)[..., 0]; s = step(P, E); s0 = np.sqrt((s * s).sum() / len(P)); s = s / s0; b = B @ NB; p = np.einsum("pa,pb,pabj->j", s, s, b) / len(P)
        if np.linalg.norm(p) < 1e-3: print("   sign %s: the step borders on no bending (a run done three times)" % nm); continue
        u = p / np.linalg.norm(p); Q = np.array([u, [-u[1], u[0]]]).T; A = bend(O.solve(C, chi, 3, lmax)[0], P, E); A = A @ unit(A); c = np.einsum("abc,padi,pdbj,pc->ij", O.lev, A, b @ Q, s) / len(P); S, N, d = (c ** 2).sum(), (c[:, 1] ** 2).sum(), np.linalg.det(c) ** 2; keeps = [m for m in more if m[2].get(nm) == nm]; f = lambda Z: (lambda t, y: np.einsum("pa,pb,pabj->pj", t, t, y))(step(Z, O.frames(Z)), bend(FB, Z, O.frames(Z)) @ NB @ Q); cor = ""
        if keeps: f0 = f(P); g = f(back_in(H, P @ keeps[0][0].T)); q = (f0 * g).sum(0) / np.sqrt((f0 ** 2).sum(0) * (g ** 2).sum(0)); cor = " | the motion gives the bending on which the step borders back %+.3f times, the other %+.3f times" % tuple(q); good &= q[0] > .98 and q[1] < -.98
        cosine = c[:, 0] @ c[:, 1] / np.linalg.norm(c[:, 0]) / np.linalg.norm(c[:, 1]); good &= (abs(cosine) < .06) == bool(keeps); print("   sign %s: a further motion keeps it: %-3s | (s - n) n over d: %.3f, 1 if one family is alone; leaning %+.3f, 0 if so%s | sizes in the table: the one family %.3f, the two others %.3f and, with the step, %.3f" % (nm, "yes" if keeps else "no", (S - N) * N / d, cosine, cor, N ** .5, np.sqrt(S - N), np.linalg.norm(p)), flush=True)
    return good
if __name__ == "__main__": sys.exit(0 if all([study(r) for r in sys.argv[1:] or ["FFFFFL"]]) else 1)
