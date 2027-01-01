"""A224: the cold reader's points, made again. Same, changed and even ones are all given."""
import random
from fractions import Fraction as F
from multiprocessing import Pool
src = open(__file__.replace("after_the_reader.py", "remember.py")).read().split('if __name__')[0]; exec(src)
def bit(args):
    """the first step is even; its hand is one bit, never lost; every later step leans 3 to 1 to it"""
    n, seed = args; r = random.Random(seed); w = []; out = []; j = r.randrange(4); b = SG[j]
    for x in ST[j]: put(w, x)
    for k in range(2, n+1):
        j = r.choice((0, 3) if (r.random() < .75) == (b == 1) else (1, 2))
        for x in ST[j]: put(w, x)
        if k in (n//4, n): out.append((0, whole(w)))
    return out
def window(args):
    """memory of the last 20 steps only: one of them is done again with chance 0.95, else one of the other three"""
    n, seed = args; r = random.Random(seed); w = []; out = []; last = []
    for k in range(1, n+1):
        if not last: j = r.randrange(4)
        else:
            j = last[int(r.random()*len(last))]
            if r.random() >= .95: j = (j+1+r.randrange(3)) % 4
        last.append(j); last = last[-20:]
        for x in ST[j]: put(w, x)
        if k in (n//4, n): out.append((0, whole(w)))
    return out
def copy_(args):
    c, n, seed = args; r = random.Random(seed); l = m = 1; out = []
    for k in range(1, n+1):
        u = r.random()*(l+m) < l
        if r.random() >= c: u = not u
        l += u; m += not u
        if k in (n//4, n): out.append((0, l-m))
    return out
def tell(r, i=1):
    s = sum(x[0][i]*x[1][i] > 0 for x in r); c = sum(x[0][i]*x[1][i] < 0 for x in r); e = len(r)-s-c; return f"same {s}, changed {c}, even at one of the two {e}: left out {s/(s+c):.3f}, counted half {(s+e/2)/len(r):.3f}"
def meet(args):
    """two copies with unlike tallies of one letter, 30 and 10 of 40, each on its own: when do the tallies agree?"""
    p, n, seed = args; r = random.Random(seed); x, y = 30, 10; a = (4*p-1)/3; k = 40
    while k < n:
        x += r.random() < (1-p)/3+a*x/k; y += r.random() < (1-p)/3+a*y/k; k += 1
        if x == y: return k
    return 0
if __name__ == "__main__":
    with Pool(2) as po:
        for T, N in ((100, 4000), (400, 4000), (1600, 3000)): print("1. one bit never lost, T", T, tell(po.map(bit, [(4*T, T*10**6+i) for i in range(N)], 20)), flush=True)
        for T, N in ((100, 6000), (400, 6000), (1600, 3000)): print("   the last 20 steps only, 0.95:", "T", T, tell(po.map(window, [(4*T, T*10**6+i) for i in range(N)], 20)), flush=True)
        for T, N in ((100, 20000), (400, 12000), (1600, 6000), (6400, 2500)): print("2. p 0.7, closed word, T", T, tell(po.map(one, [(.7, 4*T, 9*10**9+T*10**5+i) for i in range(N)], 20)), flush=True)
        for c in (.6, .7, .8, .9): print("3. doubled truly with chance", c, " ".join(f"T {T}: {tell(po.map(copy_, [(c, 4*T, int(c*100)*10**8+T*10**4+i) for i in range(N)], 50)).split('counted half ')[1]}" for T, N in ((50, 20000), (400, 10000), (3200, 4000))), "(edge 3/4)", flush=True)
        for p in (.25, .5, .625, .8): r = po.map(meet, [(p, 200000, int(p*1000)*10**6+i) for i in range(300)], 5); print("4. two copies, p", p, ": tallies of one letter have met by 1000, 20 000, 200 000 steps:", [round(sum(0 < x <= n for x in r)/300, 2) for n in (1000, 20000, 200000)], flush=True)
    for m in (5, 10, 20, 40):   # exact mean time, one letter doubled, one struck out
        n = 2*m; h = [F(0)]*(n+1)
        up = [F(l, n)*(1-F(l+1, n+1)) for l in range(n+1)]; A = [None]*(n+1); B = [None]*(n+1); A[0], B[0] = F(0), F(0); A[1], B[1] = F(1), F(0)
        for l in range(1, n): d = F(n-l, n)*F(l, n+1); u = up[l]; A[l+1] = A[l]+d/u*(A[l]-A[l-1]); B[l+1] = B[l]+d/u*(B[l]-B[l-1])-1/u
        x = -B[n]/A[n]; print("5. length", n, ": mean steps from an equal start over the length squared, exactly", round(float((A[m]*x+B[m])/n**2), 4))
