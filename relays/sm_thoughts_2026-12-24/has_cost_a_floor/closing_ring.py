"""The ring where the hole of a history was closed: its length and turning for w done m times (SnapPy's core length), and what it is worth at a fixed curving. It goes round both records and back, so no letter can have a phase on it.   python3 closing_ring.py"""
import sys, time, warnings; warnings.filterwarnings("ignore")
sys.path[:0] = ["../without_the_waves"]
import numpy as np, snappy
from least import twice
g = lambda y: np.exp(-y) * (y * y + 3 * y + 3) / 3
def worth(l, x=0., rounds=60): return sum(2 * 12 / (n * l) ** 5 * l / (2 * (np.cosh(n * l) - np.cos(n * x))) * (24 * (3 * g(n * l) + 2 * np.cos(n * x)) - 64 * (2 * g(n * l) + 2 * np.cos(n * x) + 2 * g(2 * n * l) + 4 * g(3 ** .5 * n * l) * np.cos(n * x) + 2 * np.cos(2 * n * x))) for n in range(1, rounds))
if __name__ == "__main__":
    for w in ("F", "LFLFFFF", "FLFLFLLL", "LLLLF", "LLF"):
        for m in (1, 3, 5, 7, 9, 15, 21):
            run = w * m
            if len(run) < 5 or len(run) > 110: continue
            t = time.time(); M = snappy.Manifold("b++" + twice(run)); c = M.cusp_neighborhood() if False else None; vol0 = float(M.volume()); M.dehn_fill((0, 1)); best = None
            for i in range(30):
                s = M.solution_type()
                if s == "all tetrahedra positively oriented": best = M; break
                if s == "contains negatively oriented tetrahedra" and best is None: best = M.copy()
                M.randomize()
                if time.time() - t > 12: break
            if best is None: print("%-9s x %2d  no even shape found" % (w, m), flush=True); continue
            L = complex(best.cusp_info("core_length")[0]); print("%-9s x %2d  %3d moves  volume %8.3f (open %8.3f) | the ring: length %.4f, turning %.1e | times moves %.2f | worth %.4g" % (w, m, len(run), float(best.volume()), vol0, L.real, abs(L.imag), L.real * len(run), worth(L.real)), flush=True)
