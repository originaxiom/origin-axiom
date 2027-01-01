"""A223: the cold reader's points, made again. Shares the walk and the word code of hand_on_the_drift.py only."""
import random
from collections import defaultdict
src = open(__file__.replace("after_the_reader.py", "hand_on_the_drift.py")).read().split('NAMES =')[0]; exec(src)
inv = lambda m: (m[3], -m[1], -m[2], m[0]); sg = lambda x: (x > 0)-(x < 0)
def old(m): a, b, c, d = m; return sg(a*a+b*b-c*c-d*d)          # |m(i)| against 1
def new(m): a, b, c, d = m; return old(m)*sg(a*c+b*d)            # times the side of m(i)
L, R = ST[0][0], ST[1][0]; D1 = lambda m: (m[0], -m[1], -m[2], m[3]); P = lambda m: (m[3], m[2], m[1], m[0]); Sm = (0, -1, 1, 0)
assert D1(L) == inv(L) and D1(R) == inv(R) and P(L) == R and mm(mm(Sm, L), inv(Sm)) == inv(R)
def walk(n):
    m = (1, 0, 0, 1); s = []
    for _ in range(n): j = random.randrange(4); s.append(j); m = mm(m, ST[j][0])
    return m, s
random.seed(5); X = [walk(random.randrange(5, 60))[0] for _ in range(20000)]; X = [m for m in X if new(m)]
for nm, h in (("first version", old), ("repaired", new)):
    print("1.", nm, "- flips under: undoing both records", all(h(D1(m)) == -h(m) for m in X), "; exchanging the records", all(h(P(m)) == -h(m) for m in X), "; the half turn about the start", all(h(mm(Sm, m)) == -h(m) for m in X), "(a hand: yes, yes, no)")
random.seed(23)
for T, N in ((100, 20000), (200, 10000), (400, 5000)):
    k = defaultdict(int)
    for _ in range(N):
        m = (1, 0, 0, 1)
        for n in range(1, 4*T+1):
            m = mm(m, random.choice(ST)[0])
            if n == T: u = m
        k["old", old(u)*old(m)] += 1; k["new", new(u)*new(m)] += 1
    print(f"2. T {T} to {4*T}, {N} histories: first version same {k['old',1]}, changed {k['old',-1]}, none {k['old',0]}; repaired same {k['new',1]}, changed {k['new',-1]}, none {k['new',0]}")
random.seed(31); k = defaultdict(int); N = 40000
for _ in range(N):
    m, s = walk(300); k["first"] += old(m) == (1 if s[0] in (0, 2) else -1)
    k["moved"] += new(mm(ST[random.randrange(4)][0], m)) == new(m)
print("3. the last hand (first version) goes with the record of the first step:", k["first"]/N, "(5/8 = 0.625); repaired hand the same seen from a start one step off:", k["moved"]/N)
def cyc(w):
    w = list(w)
    while len(w) > 1 and (w[0] == "S") == (w[-1] == "S"):
        a = w.pop(0)
        if a == "S": w.pop()
        else:
            t = (w.pop()+a) % 3
            if t: w.append(t)
    return min(tuple(map(str, w[i:]+w[:i])) for i in range(max(1, len(w))))
p = {((1, 0, 0, 1), ()): 1}; CNT = {0: 1, 3: 1, 1: -1, 2: -1}; pc = {((1, 0, 0, 1), 0): 1}
for n in range(1, 13):
    q = defaultdict(int)
    for (m, w), v in p.items():
        for g, l in ST:
            z = list(w)
            for x in l: put(z, x)
            q[(mm(m, g), tuple(z))] += v
    p = q
    if n in (4, 8, 12):
        A, B, tot, C = defaultdict(int), defaultdict(int), defaultdict(int), defaultdict(int)
        for (m, w), v in p.items():
            key = (sg(m[0]+m[3]) or 10*sg(m[2]), cyc(w)); A[key] += v*old(m); B[key] += v*new(m); tot[key] += v
        print(f"4. {n} steps, {len(tot)} classes: what the class tells of the first version: {sum(map(abs, A.values()))}; best guess of the repaired hand from the class right {0.5+sum(map(abs, B.values()))/4**n/2:.4f}")
    r = defaultdict(int)
    for (m, c), v in pc.items():
        for j in range(4): r[(mm(m, ST[j][0]), (c+CNT[j]) % 12)] += v
    pc = r
    if n == 7:
        lab = defaultdict(set)
        for (m, c) in pc: lab[m].add(c)
        print("5. the count of steps mod 12 belongs to the state:", all(len(s) == 1 for s in lab.values()), "; odd after an odd number, so never 0 or 6")
M = mm(mm(L, inv(R)), L); I = (1, 0, 0, 1); z = mm(M, M); print("6. (L, R undone, L) twice:", z, "; (L, L undone) three times:", I)
rot2 = lambda c: sym(list(c))
import itertools
print("7. share of symmetric closed words of length 2k, against k/2^k:", [(2*k, round(sum(rot2(c) for c in itertools.product((1, 2), repeat=2*k))/4**k, 4), round(k/2**k, 4)) for k in range(1, 8)])
from fractions import Fraction as F
qm = lambda a, b: (a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3], a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2], a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1], a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0])
h = F(1, 2); A, B = (h, h, h, h), (h, h, h, -h); G = {A, B}
while True:
    H = G | {qm(a, b) for a in G for b in (A, B)}
    if H == G: break
    G = H
A2, B2 = (F(3, 5), F(4, 5), 0, 0), (F(4, 5), F(3, 5), 0, 0)
print("8. A219: traces", 2*A[0], 2*B[0], 2*qm(A, B)[0], "group of", len(G), "; second pair: traces", 2*A2[0], 2*B2[0], 2*qm(A2, B2)[0], "commute", qm(A2, B2) == qm(B2, A2))
