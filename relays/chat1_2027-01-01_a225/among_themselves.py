"""A225. Several balanced walks from one start; only what each is to the others is used (g^-1 h and so on)."""
import random, math
src = open(__file__.replace("chat1_2027-01-01_a225/among_themselves.py", "chat1_2027-01-01_a223/hand_on_the_drift.py")).read().split('NAMES =')[0]; exec(src)
inv = lambda m: (m[3], -m[1], -m[2], m[0]); sg = lambda x: (x > 0)-(x < 0)
pt = lambda m: (m[0]**2+m[1]**2, m[0]*m[2]+m[1]*m[3], m[2]**2+m[3]**2)            # m m^T, a point of the plane
def sense(u, v):
    """sense of the triangle start, u, v, from u and v alone"""
    a, b, c = (1, 0, 1), pt(u), pt(v); return sg(a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))
size = lambda u: sum(x*x for x in u)
def lg(n): k = max(0, n.bit_length()-60); return math.log(n >> k)+k*math.log(2)
def number(rel):
    """log of the size of the cross-ratio of four, from the six pairs alone"""
    return (lg(size(rel(0, 1)))+lg(size(rel(2, 3)))-lg(size(rel(0, 2)))-lg(size(rel(1, 3))))/2
def closed(g, h):
    w = []
    for j in reversed(g):
        for x in ST[j ^ 2][1]: put(w, x)
    for j in h:
        for x in ST[j][1]: put(w, x)
    c = core(w); return 0 if not c else sg(c.count(1)-c.count(2))
random.seed(41); D1 = lambda m: (m[0], -m[1], -m[2], m[3]); P = lambda m: (m[3], m[2], m[1], m[0])
def run(n):
    m = (1, 0, 0, 1)
    for _ in range(n): m = mm(m, random.choice(ST)[0])
    return m
bad = [0]*4
for _ in range(3000):
    g, h, k, s = (run(random.randrange(3, 40)) for _ in range(4)); a = sense(mm(inv(g), h), mm(inv(g), k))
    bad[0] += a != sense(mm(inv(h), k), mm(inv(h), g)); bad[1] += a != -sense(mm(inv(h), g), mm(inv(h), k)); bad[2] += a != -sense(*(D1(x) for x in (mm(inv(g), h), mm(inv(g), k)))); bad[3] += a != -sense(*(P(x) for x in (mm(inv(g), h), mm(inv(g), k))))
print("control, 3000 triples: same told from the second", bad[0] == 0, "; two exchanged turn it over", bad[1] == 0, "; both mirrors turn it over", bad[2] == 0, bad[3] == 0)
for T, N in ((25, 6000), (100, 4000), (400, 1500)):
    S = [0, 0, 0]; W = [0, 0, 0]; mv = []; pos = 0
    for _ in range(N):
        W4 = [[] for _ in range(4)]; M = [(1, 0, 0, 1)]*4; got = []
        for n in range(1, 4*T+1):
            for i in range(4): j = random.randrange(4); W4[i].append(j); M[i] = mm(M[i], ST[j][0])
            if n in (T, 4*T):
                rel = lambda i, j: mm(inv(M[i]), M[j]); got.append((sense(rel(0, 1), rel(0, 2)), closed(W4[0], W4[1]), number(rel)))
        a, b = got; S[1-a[0]*b[0]] += 1; W[1-a[1]*b[1]] += 1; mv.append(abs(a[2]-b[2])); pos += b[0] > 0
    mv.sort(); print(f"T {T} to {4*T}, {N} times: two: same {W[0]}, changed {W[2]}, even {W[1]} -> {W[0]/(W[0]+W[2]):.3f} | three: same {S[0]}, changed {S[2]}, none {S[1]}; one way round {pos/N:.3f} | four: the number moved by less than 0.01 in {sum(x < .01 for x in mv)/N:.4f}, median move {mv[N//2]:.1e}", flush=True)
