"""After the cold reading. (1) Its two rings with ways that are not single. (2) Its two twelve-letter rings.
(3) The curved space among the ways of h h, told by the volume of its shapes: here only the reader's finding is quoted;
what is run is that every way sent to its mirror image up to signs is counted."""
import json
from ways import *
from by_numbers import solve, run
import numpy as np
# The first run did all five over the fractions and was stopped at the third ring after eight minutes; the first two
# are in after_referee_out_stopped.txt.  The three others are counted here modulo the prime 32003.
import subprocess
def count(w):
    k = len(w)//2; inv = ''.join(c.upper() for c in reversed(w[k:]))
    comp = lambda name, word: f"ideal {name}=x,y,z;\n" + ''.join(f"{name}=subst3({name},ideal({ACT[c]}));\n" for c in word)
    p = ('LIB "elim.lib"; ring R=32003,(x,y,z),dp; proc subst3(ideal G,ideal A){map m=basering,G[1],G[2],G[3];'
         'return(ideal(m(A)[1],m(A)[2],m(A)[3]));}\n' + comp("F", w[:k]) + comp("G", inv) +
         'ideal J=std(ideal(x2+y2+z2-xyz,F[1]-G[1],F[2]-G[2],F[3]-G[3])); "all",vdim(J); "others",vdim(std(sat(J,maxideal(1)))); quit;')
    o = subprocess.run([SING, "-q"], input=p, capture_output=True, text=True, timeout=200).stdout
    M = matrix(w); return w, "t", M[0][0]+M[1][1], "f", signs(w), ' '.join(l for l in o.split('\n') if l[:3] in ('all', 'oth'))
for w in ("llrllrlrlrlr", "llrlrlrrlrlr", "llllllrr"): print(*count(w), flush=True)
v = np.array([1, 0, 1j]); print("(1,0,i) kept by lllrlrrllp:", np.allclose(run("lllrlrrllp", v), v), " on the surface:", abs(v@v - v.prod()) < 1e-12)
sw = str.maketrans('lr', 'rl'); S = [(1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)]
for w in ("lp", "llp", "lllp", "lrlp", "llllp", "llrlp"):
    hh = w[:-1] + w[:-1].translate(sw)
    ways = [run(hh[:len(hh)//2], u) for u in solve(hh, 3000)]
    print(w, "ways of h h", len(ways), "to the mirror image", sum(abs(run(w, u)-u.conj()).max() < 1e-5 for u in ways),
          "up to signs", sum(any(abs(run(w, u)-np.array(s)*u.conj()).max() < 1e-5 for s in S) for u in ways), flush=True)
