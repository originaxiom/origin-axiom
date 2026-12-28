"""THE_THIRD.md, a check: the_third.py with the law's own piece y(3/2, 3/2) in the place of the term with two differences, piece by piece against by_time.py, which was written before and is another program.     python3 third_known.py new.pkl T_RUN/time_...  (without _d.pkl)"""
import sys, pickle
import numpy as np
z = pickle.load(open(sys.argv[1], "rb")); worst = 0
for kind in "de":
    q = pickle.load(open(sys.argv[2] + "_%s.pkl" % kind, "rb")); Tq = np.array(q["Ts"]); t0, t1 = z["out"][kind][0], q["out"][kind][0][1:, 1:]; print("%s, at one place: new\n%s\n   old\n%s" % (kind, np.round(t0, 5), np.round(t1, 5)))
    for key, A in z["out"][kind][1].items():
        B = np.array([q["out"][kind][1][key][int(np.argmin(np.abs(Tq - t)))][1:, 1:] for t in z["T"]]); big = np.abs(B).max()
        if big < 1e-12 and np.abs(A).max() < 1e-12: print("   %-14s both nothing" % " ".join(key)); continue
        r = np.abs(A - B).max() / big; rp = np.abs(A + B).max() / big; worst = max(worst, r); print("   %-14s largest %9.3e, new less old %.1e%s" % (" ".join(key), big, r, "   (new plus old %.1e)" % rp if r > 1e-3 and rp < r else ""))
print("largest difference over the piece's own size: %.1e" % worst)
