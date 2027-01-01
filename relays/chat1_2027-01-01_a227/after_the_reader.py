"""A227: the cold reader's points, made again."""
import random
from collections import Counter
from multiprocessing import Pool
src = open(__file__.replace("after_the_reader.py", "threes.py")).read().split("if __name__")[0].replace('"threes.py"', '"after_the_reader.py"'); exec(src)
def blind(args):
    """everybody answers to one of ALL others, picked blindly: widest distance at the end"""
    w, N, n, seed = args; r = random.Random(seed); H = [Node(None, None)]*N
    for _ in range(n*N): i = r.randrange(N); j = r.choice([x for x in range(N) if x != i]); H[i] = move(H[i], H[j], w, r)
    return max(dist(a, b) for a in H for b in H)
if __name__ == "__main__":
    for name, f in (("2 + 6/d", lambda d: 2+6/d), ("1 up to 5 letters, 3 beyond", lambda d: 1 if d <= 5 else 3), ("2 - 1/d", lambda d: 2-1/d), ("2 - 3/d, from 4 on", lambda d: max(1, 2-3/d)), ("4 up to 7, 1 beyond", lambda d: 4 if d <= 7 else 1)):
        p = 1.; c = 0.; mass = 1.; mean = 0.; pi = 1.; part = {}        # out 2/(3+w), back w/(3+w); from nought always out
        for d in range(1, 10**6+1):
            p *= f(d)/2; c += p; pi = pi*((1. if d == 1 else 2/(3+f(d-1))))/(f(d)/(3+f(d))); mass += pi; mean += d*pi
            if d in (10**3, 10**4, 10**5, 10**6): part[d] = (c, mass, mean/mass)
            if p > 1e280 or p < 1e-280: part["stop %d" % d] = (c, mass, mean/mass); break
        print("1.", name, "| meets again for ever if the first grows without end; has a size if the second does not:", {k: tuple(float("%.4g" % x) for x in v) for k, v in part.items()}, flush=True)
    import numpy as np
    for stop in (True,):
        out = []
        for R in range(2, 8):
            def solve(top):
                A = np.zeros((top, top)); b = np.ones(top)
                for d in range(top):
                    w = 4 if d <= R else 1; o, k = (1., 0.) if d == 0 else (2/(3+w), w/(3+w)); A[d, d] = o+k
                    if d+1 < top: A[d, d+1] = -o
                    if d: A[d, d-1] = -k
                return np.linalg.solve(A, b)[0]
            out.append(solve(R+12))
        # free walk gains 1/4 a step net: last step within reach = time to the stop, less the free way; taken from a far stop
        print("2. w 4: steps until reach + 12:", [round(x, 1) for x in out], "; grows by", [round(b/a, 3) for a, b in zip(out, out[1:])], flush=True)
    with Pool(2) as po:
        for w in (4, 1000): print(f"3. six, w {w}:", dict(Counter(po.map(groups, [(w, 1, 6, 700, int(w)*10**6+7*10**5+i) for i in range(300)], 5)).most_common()), flush=True)
        print("   seven, w 4:", dict(Counter(po.map(groups, [(4, 1, 7, 700, 8*10**7+i) for i in range(60)], 5)).most_common()), flush=True)
        print("4. each answering to one of its 2 nearest, five, w 2.45:", dict(Counter(po.map(groups, [(2.45, 2, 5, 1500, 9*10**7+i) for i in range(16)], 2)).most_common()), flush=True)
        for w, N in ((2.3, 4), (2.3, 7), (4, 7)): x = po.map(blind, [(w, N, 1500, int(w*100)*10**5+N*1000+i) for i in range(20)], 2); print(f"5. all answering to all, w {w}, {N}: widest distance after 1500 steps each: mean {sum(x)/20:.1f}, most {max(x)}", flush=True)
