"""M188: the label a true direction.  How does the ring move the three light waves of a letter (one step or the size, and two bendings), for the phases that it keeps?   python3 ring_on_directions.py"""
import itertools
import numpy as np
import one_alone as O, where_the_sign_is_heard as W, light_with_a_phase as P
run = "LLFLLFLLF"; D = W.history(run); t = O.trace(run); Ls = [np.array(L) for L, _ in D["elems"]]; V = np.array([L[1:, 0] for L in Ls]); D["group"] = [(np.eye(4), (0, 0))] + [(g, e) for g, e in D["group"]] if "group" in D else None
# the ring at the first special point: a turning by a third that takes the walls to the walls
def on_walls(C):
    M = np.eye(4); M[1:, 1:] = C; out = []
    for L in Ls:
        K = M @ L @ M.T; d = [np.abs(K - X).max() for X in Ls]; j = int(np.argmin(d))
        if d[j] > 1e-5: return None
        out.append(j)
    return out
turns = []; n = np.linalg.norm(V, axis=1); a, b = 0, next(j for j in range(1, len(V)) if np.linalg.norm(np.cross(V[0], V[j])) > .3 * n[0] * n[j])
for i, j in itertools.permutations(range(len(V)), 2):
    if abs(n[i] - n[a]) > 1e-5 or abs(n[j] - n[b]) > 1e-5 or abs(V[i] @ V[j] - V[a] @ V[b]) > 1e-4: continue
    fr = lambda x, y: np.column_stack([x, y, np.cross(x, y)]); C = fr(V[i], V[j]) @ np.linalg.inv(fr(V[a], V[b]))
    if np.abs(C.T @ C - np.eye(3)).max() < 1e-5 and np.abs(np.linalg.matrix_power(C, 3) - np.eye(3)).max() < 1e-5 and np.abs(C - np.eye(3)).max() > .1 and on_walls(C) is not None: turns.append(C)
print("turnings by a third that take every wall to a wall:", len(turns), "(a ring has two, there and back)"); C = turns[0]; w = on_walls(C); M4 = np.eye(4); M4[1:, 1:] = C
pairs, _, _ = P.what_the_turn_does(D, t); S = P.walk(D, t, min(2.9, 1.02 * max(np.arccosh(L[0, 0]) for L in Ls))); Gs, Eg, el, rec, how, meet = S; gi = [int(np.argmin([np.abs(G - L).max() for L in Ls])) for G in Gs]; back = {g: k for k, g in enumerate(gi)}
E = np.array([e for _, e in D["elems"]])
for nm, q in (("no root", (0, 0)), ("root", (12, 12)), ("its opposite", (24, 24))):
    q = np.array(q); ph = lambda e: np.exp(2j * np.pi * (e @ q) / t); keeps = max(abs(ph(E[w[j]]) - ph(E[j])) for j in range(len(Ls)))
    val = []
    for four in (False, True):
        d = 4 if four else 1; act = (lambda X: X) if four else (lambda X: np.eye(1)); m = len(Gs); I = np.eye(d * m).reshape(m, d, d * m); Z = np.zeros((len(el), d, d * m), complex)
        for i in range(1, len(el)): p, j = how[i]; Z[i] = Z[p] + ph(rec[p]) * act(el[p]) @ I[j]
        R = np.concatenate([Z[p] + ph(rec[p]) * act(el[p]) @ I[j] - Z[k] for p, j, k in meet]); u, sv, vh = np.linalg.svd(R, full_matrices=True); null = vh[int((sv > 1e-6 * sv[0]).sum()):].conj().T
        cob = np.concatenate([np.eye(d) - ph(Eg[j]) * act(Gs[j]) for j in range(m)]); cob = cob[:, np.linalg.norm(cob, axis=0) > 1e-9]                      # mere changes of place
        Q = np.linalg.qr(cob)[0] if cob.size else np.zeros((d * m, 0)); X = null - Q @ (Q.conj().T @ null); uu, ss, _ = np.linalg.svd(X, full_matrices=False); B = uu[:, ss > 1e-6]
        A = np.zeros((d * m, d * m), complex); r4 = M4 if four else np.eye(1)
        for j in range(m): A[d * back[w[gi[j]]]:d * back[w[gi[j]]] + d, d * j:d * j + d] = r4                                                            # the ring takes the wave's number at a wall to the next wall
        Y = A @ B; Y = Y - Q @ (Q.conj().T @ Y); T = B.conj().T @ Y; val += list(np.linalg.eigvals(T)) if B.shape[1] else []
    if nm == "no root": val = [1.] + val                                                                                                 # the size, which the ring leaves
    k = sorted(int(round(np.angle(v) / (2 * np.pi / 3))) % 3 for v in val); print("   %-13s the ring keeps the phase to %.0e | light waves %d, moved by the roots %s (sizes 1 to %.0e)" % (nm, keeps, len(val), k, max(abs(abs(v) - 1) for v in val)))
