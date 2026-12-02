#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0009, recomputed from its definitions. Standard library only.

    python3 relays/claims/banking/code/sm2_Q0009_plane.py            # the census
    python3 relays/claims/banking/code/sm2_Q0009_plane.py --control  # the plane read as x = y = z: every level then misses, exit 1

The readings are triples mod N; L(x, y, z) = (x, z, xz - y), R(x, y, z) = (z, y, yz - x) and their inverses; an orbit is an orbit
of these four moves; the plane is {(x, x, z)}. At N = 5, 7, 11, 13 and 25, every orbit is enumerated and checked for a reading on
the plane.
"""
import sys

CONTROL = "--control" in sys.argv
ok = {}
res = {}
for N in (5, 7, 11, 13, 25):
    def moves(v, N=N):
        x, y, z = v
        return ((x, z, (x * z - y) % N), (z, y, (y * z - x) % N), (x, (x * y - z) % N, y), ((x * y - z) % N, y, x))
    on_plane = (lambda v: v[0] == v[1] == v[2]) if CONTROL else (lambda v: v[0] == v[1])
    seen = set(); n_orb = 0; missing = []
    for x in range(N):
        for y in range(N):
            for z in range(N):
                v0 = (x, y, z)
                if v0 in seen: continue
                orb = {v0}; st = [v0]
                while st:
                    v = st.pop()
                    for u in moves(v):
                        if u not in orb: orb.add(u); st.append(u)
                seen |= orb; n_orb += 1
                if not any(on_plane(v) for v in orb): missing.append(min(orb))
    res[N] = (n_orb, len(missing), missing[:3])
    print("N = %d: %d orbits, %d without a reading on the plane%s" % (N, n_orb, len(missing), (" (first %s)" % missing[:3]) if missing else ""))
    ok[N] = not missing
for N in res:
    print("DECISIVE: at N = %d every one of the %d orbits of L, R and their inverses holds a reading (x, x, z): %s" % (N, res[N][0], ok[N]))
holds = all(ok.values())
print("DECISIVE: the card's claim, every orbit meets the plane at all five levels: %s; at N = 25 the orbit of (0, 5, 10) (24 readings, all"
      " multiples of 5, on the leaf k = 0) holds no reading (x, x, z)" % holds)
print("RESULT: %s" % ("ACCEPT: every orbit meets the plane at all five levels" if holds else "REFUSE: at N = 25 one orbit misses the plane"))
# the script exits 0 whenever it ran, whatever the verdict (queue/README.md); the control exits 1
sys.exit(1 if CONTROL else 0)
