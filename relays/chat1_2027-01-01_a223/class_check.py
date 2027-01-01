"""A223: is the class label constant on classes, and does it ever join two? And the best guess, counted in three ways."""
import random
from collections import defaultdict
src = open(__file__.replace("class_check.py", "after_the_reader.py")).read(); a = src.split('L, R = ST')[0].replace('"after_the_reader.py"', '"class_check.py"'); b = "def cyc"+src.split('def cyc')[1].split('p = {((1')[0]
exec(a); exec(b)
key = lambda m, w: (sg(m[0]+m[3]) or 10*sg(m[2]), cyc(w))
p = {((1, 0, 0, 1), ()): 1}; random.seed(3)
for n in range(1, 13):
    q = defaultdict(int)
    for (m, w), v in p.items():
        for g, l in ST:
            z = list(w)
            for x in l: put(z, x)
            q[(mm(m, g), tuple(z))] += v
    p = q
    if n % 2: continue
    bad = 0; W = {}
    for (m, w) in random.sample(list(p), min(len(p), 1500)):
        for g, l in ST:
            z = []
            for x in l: put(z, x)
            for x in w: put(z, x)
            gi = inv(g); li = [(-x) % 3 if x != "S" else "S" for x in l[::-1]]
            for x in li: put(z, x)
            bad += key(mm(mm(g, m), gi), z) != key(m, w)
    B, T = defaultdict(int), defaultdict(int); none = 0
    for (m, w), v in p.items(): k = key(m, w); B[k] += v*new(m); T[k] += v; none += v*(new(m) == 0)
    S = 4**n; tot = sum(map(abs, B.values())); long_ = [k for k in B if k[0] in (1, -1) and "1" in k[1] and "2" in k[1]]
    print(f"{n} steps: label changed by a conjugation: {bad}; no hand at all: {none/S:.4f}; best guess right, all: {0.5+tot/S/2:.4f}; among those with a hand: {0.5+tot/(S-none)/2:.4f}; among states with a length: {0.5+sum(abs(B[k]) for k in long_)/sum(T[k] for k in long_)/2:.4f}; without length: {0.5+sum(abs(B[k]) for k in B if k not in set(long_))/sum(T[k] for k in B if k not in set(long_))/2:.4f}")
