"""With no phase every evenly curved room has just two bendings (B2149). How many of them are folds along closed flat sheets through the line of the rim?   python3 two_folds.py part of reach [runs]"""
import sys
import numpy as np
import sheets as S
part, of, reach = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); seen = {}
for r in S.SHAPES: seen.setdefault(min(q[i:] + q[:i] for q in (r, r[::-1]) for i in range(len(r))), r)
pick = [tuple(int(c) for c in a.split(",")) for a in sys.argv[4:]]
for r in pick or sorted(seen, key=lambda r: (S.O.trace(S.letters(r)), r))[part::of]:
    R = S.Room(r, reach); q = R.sheets(7); Z, fit = [], 0.
    for s in q: z = R.folder(s)(0, 0).real; Z.append(z); fit = max(fit, R.look(z.astype(complex), 0, 0)[2])
    n = 0; second = 0.
    if Z: E = np.vstack([R.a - np.eye(4), R.b - np.eye(4)]); Qm, _ = np.linalg.qr(E); Y = np.array(Z).T; Y = Y - Qm @ (Qm.T @ Y); d = np.linalg.svd(Y, compute_uv=False); n = int((d > 1e-3).sum()); second = d[1] if len(d) > 1 else 0.
    print("%-14s t=%-2d sheets %-2d (%s) | of the two bendings with no phase %d are folds (second size %.3f, fit %.0e)" % (",".join(map(str, r)), R.t, len(q), " ".join("%.0f%s" % (s["area"], "'" if s["sides"] else "") for s in q), n, second, fit), flush=True)
