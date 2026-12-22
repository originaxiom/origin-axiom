"""sm3 (fam1-v1-unset-06): banking computation for Q0192 (refiling Q0189), frame C's joint covariance, frame C pinned
to main's B1945 parts() at 223abc58d. My frame (fc_mine.py, mpmath) is checked against main's pinned frame at 27 cases
(main_parts.json, main's own computed values), then the covariance is computed on it. Plain run: DECISIVE lines, exit 0.
--control plants the point unmoved as the law; the covariance then fails and the run exits 1."""
import sys

import mpmath as mp

import c192

if __name__ == "__main__":
    control = "--control" in sys.argv
    n, worst = c192.frame_check()
    frame_ok = worst < mp.mpf(10) ** -15
    print("DECISIVE: my frame C against main's pinned parts()[2]['S'] (sqrt(Im tau) removed): %d cases, worst relative "
          "difference below 1e-15 %s" % (n, frame_ok))
    n_act, n_pts, cases, worst = c192.run("point" if control else None)
    holds = all(w < mp.mpf(10) ** -40 for w in worst.values())
    print("DECISIVE: act orbit %d points, %d points in all, %d cases at main's canonical ends; invariants at the image "
          "equal those at the source to 1e-40 for T %s, S %s, M %s"
          % (n_act, n_pts, cases, worst["T"] < mp.mpf(10) ** -40, worst["S"] < mp.mpf(10) ** -40,
             worst["M"] < mp.mpf(10) ** -40))
    plants_fail = True
    if not control:
        for plant in ("point", "end"):
            _, _, _, w = c192.run(plant)
            fails = w["S"] > mp.mpf("1e-3") and w["M"] > mp.mpf("1e-3")
            plants_fail = plants_fail and fails
            print("DECISIVE: plant %s unmoved: the invariants differ by more than 1e-3 under S %s and M %s"
                  % (plant, w["S"] > mp.mpf("1e-3"), w["M"] > mp.mpf("1e-3")))
    ok = frame_ok and holds and plants_fail
    print("DECISIVE: every statement of the card agrees: %s" % ok)
    sys.exit((1 if not ok else 0) if control else 0)
