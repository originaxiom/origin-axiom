"""which keys up to N moves have no teeth computed yet"""
import sys, glob, json, itertools, os
import keys_and_teeth as K
have = set()
for f in glob.glob(os.path.join(K.here, "..", "without_the_waves", "numbers", "num_*.json")) + glob.glob(os.path.join(K.here, "numbers", "num_*.json")): d = json.load(open(f)); k = K.key(d["run"], tuple(int(x) for x in d["sign"])); have.add(k[0])
for n in range(6, int(sys.argv[1]) + 1):
    seen = {}
    for t in itertools.product("FL", repeat=n):
        r = "".join(t)
        if r.count("F") % 2 == 0 or r != K.least_turn(r) or not K.curved(r): continue
        for c in ((0, 1), (1, 0), (1, 1)):
            k = K.key(r, c)
            if k: seen.setdefault(k[0], []).append("%s %d%d" % (r, *c) + (" own reverse" if k[1] else ""))
    for k, v in seen.items(): print(n, "have   " if k in have else "MISSING", v)
