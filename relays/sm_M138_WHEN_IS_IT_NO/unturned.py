"""M138: the odd runs that keep all three signs, by the two signs with which i and j come back after the run done once; curved evenly: five ticks and more, or three ticks with none beside another (B2080).   python3 unturned.py NMAX"""
import sys, itertools
sys.path[:0] = ["../sm_thoughts_2026-12-24/without_the_waves"]
from pairs import told
from same_class_signs import signs
curved = lambda r: (lambda m: len(m) >= 5 or (len(m) == 3 and min(m) > 1))([len(x) + 1 for x in (r[r.index("F") + 1:] + r[:r.index("F") + 1]).split("F")[:-1]])
neck = lambda r: min(r[i:] + r[:i] for i in range(len(r)))
for n in range(3, int(sys.argv[1]) + 1):
    R = [r for r in sorted({neck("".join(t)) for t in itertools.product("FL", repeat=n) if t.count("F") % 2}) if len(told(r)[0]) == 3]; U = [r for r in R if signs(r) == (1, 1)]; print("%2d moves: keep all three %3d, curved %3d | i and j come back as they are: %d, curved %d: %s" % (n, len(R), sum(map(curved, R)), len(U), sum(map(curved, U)), " ".join(r for r in U if curved(r))[:200]))
