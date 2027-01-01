"""A227: five, each answering to one of its two nearest, w = 2.45, longer: does it fall into 2 + 3? Widest gap in the row of who is nearest, after 1500, 6000 and 24000 steps each."""
import random
from multiprocessing import Pool
src = open(__file__.replace("longer.py", "threes.py")).read().split("if __name__")[0].replace('"threes.py"', '"longer.py"'); exec(src)
def gaps(args):
    w, seed = args; r = random.Random(seed); H = [Node(None, None)]*5; out = []
    for t in range(1, 24000*5+1):
        i = r.randrange(5); j = r.choice(nearest(H, i, 2, r)[0]); H[i] = move(H[i], H[j], w, r)
        if t in (7500, 30000, 120000):
            left = [0]; rest = {1, 2, 3, 4}; big = 0; size = 0
            while rest:
                d, j = min((dist(H[a], H[b]), b) for a in left for b in rest)
                if d > big: big = d; size = len(left)
                left.append(j); rest.discard(j)
            out.append((big, min(size, 5-size)))
    return out
if __name__ == "__main__":
    with Pool(2) as po:
        for w in (2.45, 4):
            x = po.map(gaps, [(w, int(w*100)*1000+i) for i in range(10)], 1)
            for k, n in enumerate((1500, 6000, 24000)): print(f"w {w}, {n} steps each: widest gap and the smaller side:", sorted(y[k] for y in x), flush=True)
