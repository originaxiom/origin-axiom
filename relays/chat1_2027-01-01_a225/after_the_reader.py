"""A225: the cold reader's points, made again. Everything is worked out from g^-1 h and g^-1 k alone, as reduced words."""
import random
src = open(__file__.replace("after_the_reader.py", "among_themselves.py")).read().split("def closed(")[0].replace('among_themselves.py", "chat1', 'after_the_reader.py", "chat1'); exec(src)
def rel(a, b):
    """undo a, then do b, for reduced words a, b"""
    w = []
    for x in reversed(a): put(w, x if x == "S" else 3-x)
    for x in b: put(w, x)
    return w
def parting(u, v, deep=5):
    """the place where the three ways part, the sense there, and the first turns of each of the three from there on"""
    i = 0
    while i < min(len(u), len(v)) and u[i] == v[i]: i += 1
    if i == min(len(u), len(v)) or u[i] == "S" or v[i] == "S": return None
    back = [3-x for x in reversed(u[:i]) if x != "S"][:deep]; a = [x for x in u[i+1:] if x != "S"][:deep]; b = [x for x in v[i+1:] if x != "S"][:deep]
    if min(map(len, (back, a, b))) < deep: return None
    return (1 if u[i] == 1 else -1), back, a, b
maj = lambda p: 1 if sum(1 if x[0] == 1 else -1 for x in p[1:]) > 0 else -1
flip = lambda w: [x if x == "S" else 3-x for x in w]
def go(w, n):
    for _ in range(n):
        for x in random.choice(ST)[1]: put(w, x)
random.seed(77)
bad = [0]*4; n0 = 0
for _ in range(3000):
    W = [[], [], []]
    for w in W: go(w, 120)
    s = []; go(s, 30); p = parting(rel(W[0], W[1]), rel(W[0], W[2]))
    if not p: continue
    n0 += 1; V = [list(s) for _ in W]
    for v, w in zip(V, W):
        for x in w: put(v, x)
    q = parting(rel(V[0], V[1]), rel(V[0], V[2])); bad[0] += q != p
    q = parting(rel(W[1], W[2]), rel(W[1], W[0])); bad[1] += (q[0], q[3], q[1], q[2]) != p
    q = parting(rel(W[0], W[2]), rel(W[0], W[1])); bad[2] += q[0] != -p[0] or maj(q) != maj(p)
    q = parting(rel(flip(W[0]), flip(W[1])), rel(flip(W[0]), flip(W[2]))); bad[3] += q[0] != -p[0] or maj(q) != -maj(p)
print("1. controls,", n0, "triples; faults: start moved", bad[0], "; told from the second", bad[1], "; two exchanged (sense turns, majority stays)", bad[2], "; mirror (both turn)", bad[3])
for T, N in ((100, 4000), (400, 1500)):
    c = [0]*5; one = 0
    for _ in range(N):
        W = [[], [], []]; r = []
        for m in (T, 3*T):
            for w in W: go(w, m)
            r.append(parting(rel(W[0], W[1]), rel(W[0], W[2])))
        if None in r: c[4] += 1; continue
        c[0] += 1; c[1] += r[0][0] == r[1][0]; c[2] += r[0] == r[1]; c[3] += maj(r[0]) == maj(r[1]); one += maj(r[1]) > 0
    print(f"2. T {T} to {4*T}: judged {c[0]}, not judged {c[4]}; the sense the same {c[1]}; the sense and the next five turns of each of the three the same {c[2]}; the hand by majority, without labels, the same {c[3]}, one way in {one/c[0]:.3f}", flush=True)
    stay = k = 0                                                         # one stays at home, one goes on
    for _ in range(N):
        w = []; go(w, T); a = [x for x in w if x != "S"][:1]; go(w, 3*T); b = [x for x in w if x != "S"][:1]; k += a == b
    print(f"3. one stays and one goes on: the first turn the same {k} of {N}")
EX = [x[0] for x in ST]+[(0, 1, 1, 0)]
iv = lambda m: inv(m) if m[0]*m[3]-m[1]*m[2] == 1 else (-m[3], m[1], m[2], -m[0])
for T, N in ((100, 3000), (400, 1000)):
    k = [0]*3
    for _ in range(N):
        M = [(1, 0, 0, 1)]*3; r = []
        for m in (T, 3*T):
            for i in range(3):
                for _ in range(m): M[i] = mm(M[i], random.choice(EX))
            r.append((sense(mm(iv(M[0]), M[1]), mm(iv(M[0]), M[2])), sense(mm(iv(M[1]), M[2]), mm(iv(M[1]), M[0]))))
        k[0] += r[0][0] == r[1][0]; k[1] += r[1][0] == r[1][1]
    print(f"4. with the exchange of the records among the steps, T {T} to {4*T}: the sense of three the same later {k[0]/N:.3f}; told from the first and from the second it agrees {k[1]/N:.3f}", flush=True)
for b in (0, 1, 2, 4):
    k = n = 0
    for _ in range(3000):
        W = []
        for j in range(3):
            w = [] if b == 0 or j == 0 else [j]
            if b:
                for _ in range(b): put(w, "S"); put(w, random.choice((1, 2)))
            go(w, 200); W.append(w)
        p = parting(rel(W[0], W[1]), rel(W[0], W[2]), 1)
        if p: n += 1; k += p[0] < 0
    print(f"5. three starts, each {b} letters out from one place: the rarer way round {k/n:.3f} of {n}")
