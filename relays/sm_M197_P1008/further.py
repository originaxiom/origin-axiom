"""Further than was asked: every evenly curved closed run (five exchanges and more, or three with every row two or more; B2080) with a trace from LOW to TOP, forwards and
backwards, with sixteen digits. A pair needs that the run done twice changes none of the eight numbers; what is printed is by how much it changes them where it changes
them least, and N at the signs, where N alone decides.   python3 further.py part of LOW TOP"""
import json, sys, warnings
import os
for f in ("sm_M191_B2144", "sm_M196_P1007"): sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", f))
import numpy as np
warnings.simplefilter("ignore")
import one_alone as O, shapes65 as H
from shapes import letters
part, of, LOW, TOP = map(int, sys.argv[1:5]); least = lambda r: min(r[i:] + r[:i] for i in range(len(r))); eye = np.eye
def table(r):
    a, b, c, d = 1, 0, 0, 1
    for n in r: a, b, c, d = c, d, a + n * c, b + n * d
    return a, b, c, d
seen, todo = {}, [(n,) for n in range(1, TOP + 1)]
while todo:
    r = todo.pop(); a, b, c, d = table(r)
    if a + d > TOP: continue
    if len(r) % 2 and a + d >= LOW and (len(r) >= 5 or (len(r) == 3 and min(r) >= 2)): seen[least(r)] = a + d
    todo += [r + (n,) for n in range(1, TOP + 1) if table(r + (n,))[3] <= TOP]
rooms, phases, none, near, signs, zero, third, unreal = 0, 0, [], [], [], [0, 0], 0., 0.
for r, t in sorted(seen.items(), key=lambda q: (q[1], q[0]))[part::of]:
    got = H.close(r, 0.)
    if got is None: none.append(r); continue
    X, sg, off, _ = got; run = letters(r); G, A, B, _, _ = O.turn(run, X, sg); T = O.lorentz(G) @ O.CONJ; LA, LB = O.lorentz(A), O.lorentz(B)
    if abs(np.trace(T) + 2) > 1e-6 or off > 1e-9: none.append(r); continue
    va, vb = np.array([1, 0]), np.array([0, 1])
    for m in run: va, vb = (va, va + vb) if m == "L" else (va + vb, va)
    x, y = (q.ravel() for q in np.meshgrid(np.arange(t), np.arange(t), indexing="ij")); keep = ((va[0] * x + va[1] * y - x) % t == 0) & ((vb[0] * x + vb[1] * y - y) % t == 0); P = np.column_stack([x[keep], y[keep]]); assert len(P) == t
    M, N = (np.exp(2j * np.pi * P[:, i] / t)[:, None, None] * L for i, L in ((0, LA), (1, LB))); DA, DB = np.zeros((t, 4, 8), complex), np.zeros((t, 4, 8), complex); DA[:, :, :4] = DB[:, :, 4:] = eye(4)
    for m in run:
        DC, C = DB + N @ DA, N @ M; M, N, DA, DB = (M, C, DA, DC) if m == "L" else (C, M, DC, DA)
    E = np.concatenate([T @ DA, T @ DB], 1); s = np.linalg.svd(E @ E - eye(8), compute_uv=False); n = np.trace(E, axis1=1, axis2=2); big = 1 + np.abs(n.real).max(); z = np.abs(n.real) < 1e-7 * big; i = int(np.argmin(s[:, 0]))
    rooms += 1; phases += t; near.append((float(s[i, 0]), r, tuple(map(int, P[i])), t)); third = max(third, float((s[:, 2] / s[:, 0]).max())); unreal = max(unreal, float(np.abs(n.imag).max() / big)); is_sign = ((2 * P) % t == 0).all(1) & (P != 0).any(1)
    zero[0] += int((z & ~is_sign).sum()); zero[1] += int((z & is_sign).sum()); signs += [(float(n[k].real), r, tuple(map(int, P[k])), t) for k in np.nonzero(is_sign)[0]]
say = lambda v, r, p, t: "%+.4f on %s at %s of %d" % (v, ",".join(map(str, r)), p, t); near.sort(); signs.sort(key=lambda q: abs(q[0]))
print("traces %d to %d, part %d: %d rooms, %d phases (no shape found for %d%s)\n  least change, over all phases: %s\n  N at the signs: %d above nought, %d below, nearest %s | N just nought: at a sign %d, at other phases %d\n  (a third number of the change, which should be none: %.0e of the first; N real to %.0e)" % (LOW, TOP, part, rooms, phases, len(none), "" if not none else ": " + str(none[:4]), "; ".join(say(*q) for q in near[:2]), sum(q[0] > 0 for q in signs), sum(q[0] < 0 for q in signs), "; ".join(say(*q) for q in signs[:3]), zero[1], zero[0], third, unreal))
