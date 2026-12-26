"""After the cold reading. (1) Its two rings with ways that are not single. (2) Its two twelve-letter rings.
(3) The curved space among the ways of h h, told by the volume of its shapes: here only the reader's finding is quoted;
what is run is that every way sent to its mirror image up to signs is counted."""
import json
from ways import study
from by_numbers import solve, run
import numpy as np
for w in ("lllrlrrllp", "lllrrllrlp", "llrllrlrlrlr", "llrlrlrrlrlr", "llllllrr"):
    r = study(w); print({k: r.get(k) for k in ("ring", "t", "f", "weight", "others", "simple", "real")}, flush=True)
v = np.array([1, 0, 1j]); print("(1,0,i) kept by lllrlrrllp:", np.allclose(run("lllrlrrllp", v), v), " on the surface:", abs(v@v - v.prod()) < 1e-12)
sw = str.maketrans('lr', 'rl'); S = [(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)]
for w in ("lp", "llp", "lllp", "lrlp", "llllp", "llrlp"):
    hh = w[:-1] + w[:-1].translate(sw)
    ways = [run(hh[:len(hh)//2], u) for u in solve(hh, 3000)]
    print(w, "ways of h h", len(ways), "to the mirror image", sum(abs(run(w, u)-u.conj()).max() < 1e-5 for u in ways),
          "up to signs", sum(any(abs(run(w, u)-np.array(s)*u.conj()).max() < 1e-5 for s in S) for u in ways), flush=True)
