#!/usr/bin/env python3
"""M82: the blocks of corner.py together. TIMES=.. python3 gather.py part list"""
import sys, glob, numpy as np; from corner import LET, TS, LONG
A = np.concatenate([np.load(f) for f in glob.glob("/tmp/claude-0/s/976328245882/scratchpad/blocks_%s_[0-9]*_%s.npy" % (sys.argv[1] + ("_long" if LONG else ""), sys.argv[2]))]).imag; k = len(A); print("blocks of 1000:", k)
two = (A[:, :, :, 3] - A[:, :, :, 7]); print("the piece made twice, the one less the other, over its error:", np.round((two.mean(0) / two.std(0) * k ** .5)[:, :, 0].T, 1).tolist()); v3, v7 = A[:, :, :, 3].var(0), A[:, :, :, 7].var(0); A[:, :, :, 3] = (A[:, :, :, 3] * v7 + A[:, :, :, 7] * v3) / (v3 + v7); LP = {"d": (1.4, 1.), "e": (.6, 3.)}
for who in "de":
    c = LET[who]; w = np.array([c["a"], c["a"], c["a"], c["C"], c["C"], c["z"], c["y"], (0, 0), LP[who]]); R = np.einsum("btspj,ps->btj", A, w); print(who, "R(T), two bendings"); [print("   T = %.2f: %7.3f %7.3f +- %.3f %.3f" % (TS[t], *R[:, t].mean(0), *(R[:, t].std(0) / k ** .5))) for t in range(len(TS))]
print("pieces at T = 0.3, first bending, without / with the sign:"); print(np.round(A[:, 0 if LONG else 6, :, :, 0].mean(0), 3)); print(np.round(A[:, 0 if LONG else 6, :, :, 0].std(0) / k ** .5, 3))
one = {}
for who in "de":
    c = LET[who]; w = np.array([c["a"], c["a"], c["a"], c["C"], c["C"], c["z"], c["y"], (0, 0), LP[who]]); R = np.einsum("btspj,ps->btj", A, w); l = np.log(TS); q = np.array([np.trapezoid(R[:, :, j], l, axis=1) for j in (0, 1)]).T; one[who] = q; print(who, "over all these T, all blocks:", q.mean(0).round(3), "+-", (q.std(0) / k ** .5).round(3), "length %.3f" % np.hypot(*q.mean(0)))
