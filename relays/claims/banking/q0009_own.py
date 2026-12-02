#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0009: an own recomputation from the claim card's definitions, sharing nothing
with the producer's code: every orbit of L, R and their inverses on (Z/N)^3 at N = 5, 7, 11, 13, 25, and whether each
holds a reading (x, x, z) of the plane x = y. Exact integers, standard library only.
    python3 relays/claims/banking/q0009_own.py             the decisive run
    python3 relays/claims/banking/q0009_own.py --control   the failing control: the plane narrowed to the line (x, x, 0)
Exit 0 when the run computed (its findings are in the decisive lines); with --control, 1 when the card's outcome is lost."""
import sys

ARGS = sys.argv[1:]
if ARGS not in ([], ["--control"]):
    print("usage: no argument, or --control"); sys.exit(2)
CONTROL = ARGS == ["--control"]
ok = True


def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got), flush=True)
    if not good:
        ok = False


def on_plane(v):
    return v[0] == v[1] and (v[2] == 0 if CONTROL else True)


allmeet = True
for N in (5, 7, 11, 13, 25):
    mv = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
          lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]))
    seen = set(); count = 0; miss = []
    for x in range(N):
        for y in range(N):
            for z in range(N):
                s = (x, y, z)
                if s in seen:
                    continue
                count += 1; seen.add(s); stack = [s]; meets = on_plane(s); size = 1
                while stack:
                    v = stack.pop()
                    for f in mv:
                        u = f(v)
                        if u not in seen:
                            seen.add(u); stack.append(u); size += 1
                            meets = meets or on_plane(u)
                if not meets:
                    miss.append((s, size))
    allmeet &= not miss
    show("mod %d: orbits; orbits with no reading on the plane (a reading, size)" % N, (count, len(miss), miss[:3]), not miss)
show("every orbit at N = 5, 7, 11, 13, 25 meets the plane x = y", allmeet, allmeet)
sys.exit((1 if not ok else 0) if CONTROL else 0)
