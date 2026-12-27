"""ANOTHER_ROAD.md, section 2: the one number that was off, with longer and longer ways.     python3 longer.py LLFLLFLF 10 6.4"""
import os, sys, time; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, one_alone as O, where_the_sign_is_heard as W, another_road as R
run, chi, top = sys.argv[1], tuple(int(x) for x in sys.argv[2]), float(sys.argv[3]); t1 = time.time(); D, m, reach, a, b = W.closed_ways(run, top)
for L in (5.0, 5.2, 5.4, 5.6, 5.8, 6.0, 6.2, 6.4):
    if L > top + 1e-9: break
    k = a["l"] <= L; c = {q: v[k] for q, v in a.items()}
    for t in (2.2, 1.6): w = W.slow_waves(D, c, np.array(chi), 2, 2, t); print(run, chi, "ways up to %.1f, window at %.1f: slow bendings" % (L, t), np.round(w[0][:4], 4), "misfit %.4f" % w[1], end=" | ")
    x = [R.ways_side(D, c, chi, t0, L)[1] for t0 in (1.6, 2.)]; print("bendings by the ways %.4f %.4f" % tuple(x), "| %.0f s" % (time.time() - t1), flush=True)
