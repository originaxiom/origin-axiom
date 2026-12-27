"""THE_TURNED_ONES.md: the sum of exp(- t r r) over the tones of the numbers that the turn keeps less those that it turns over, by two roads: the closed ways that turn space over, and the tones themselves (out of the wave equation in the cell).
python3 turned.py FOLDER [longest way]      FOLDER holds T_<run>/clean_0_1_ab.npz and clean_0_-1_ab.npz (round_the_two_tables/tones2.py, clean.py)      --control: one tone left out; the ways' signs those of another sign"""
import os, sys
import numpy as np
from scipy.special import erfc
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import one_alone as O
import where_the_sign_is_heard as W
arg = [x for x in sys.argv[1:] if not x.startswith("--")]; folder = arg[0]; L = float(arg[1]) if len(arg) > 1 else 5.4; CONTROL = "--control" in sys.argv; ts = np.array([.12, .15, .2, .3, .45, .7, 1.2]); worst = {}
runs = arg[2:] or ["FLFLFLLL", "LLFFLFFF", "LLFLLFLF", "FFFFFL", "LFLFFFF", "LLFLFFFF", "LFLFLF", "LFLFLFFF"]
print("times" + " " * 45 + " ".join("%8.2f" % t for t in ts))
for run in runs:
    D, m, reach, a, b = W.closed_ways(run, L); P = W.at_a_place(D, ts); up = np.linspace(0, 30, 60001)
    for chi in [(0, 0)] + [c for c in ((0, 1), (1, 0), (1, 1)) if O.after(run, c) == c]:
        none = not any(chi); use = [c for c in ((0, 1), (1, 0), (1, 1)) if c != chi][0] if CONTROL and not none else chi; S = W.sums(D, a, b, np.array(use), ts); tail = .5 * erfc((L - 2 * ts) / (2 * np.sqrt(ts))) * np.exp(ts) if none else 0.; ways, allw = P[3] + S[3] + tail, P[0] + S[0] + tail
        kept, over = (np.load("%s/T_%s/clean_0_%d_%d%d.npz" % (folder, run, p, *chi))["v"] for p in (1, -1)); top = min(kept.max(), over.max()); f = lambda v: np.array([np.exp(-t * v * v).sum() for t in ts]); size = np.exp(ts) if none else 0.
        if CONTROL and none: kept = kept[1:]
        rest = lambda x: np.array([np.trapezoid(D["vol"] / (2 * np.pi ** 2) * (x + up) ** 2 * np.exp(-t * (x + up) ** 2), up) for t in ts]); tones, alln = f(kept) - f(over) + size, f(kept) + f(over) + size + rest(top + .05)
        off, offa = ways - tones, allw - alln; worst[run, chi] = (np.abs(off[ts >= .15]).max(), np.abs(off[ts >= .2]).max(), np.abs(offa[ts >= .2]).max())
        print("%-9s %-8s %2d kept, %2d turned over, up to %.2f: ways %s\n%s tones %s" % (run, "no sign" if none else "sign %d%d" % chi, len(kept), len(over), top, " ".join("%8.4f" % x for x in ways), " " * 44, " ".join("%8.4f" % x for x in tones)), flush=True)
        print("%s apart %s   (without the turn: %s)" % (" " * 44, " ".join("%8.4f" % x for x in off), " ".join("%.3f" % x for x in offa)))
print("worst from 0.15 on %.4f, from 0.2 on %.4f; without the turn, from 0.2 on %.4f" % tuple(max(x[i] for x in worst.values()) for i in range(3)))
