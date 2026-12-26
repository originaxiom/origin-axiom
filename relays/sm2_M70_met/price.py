#!/usr/bin/env python3
"""M70, question 2: is the step the same for every price? One over what a meeting is worth, K = 0.1 and without end, on the same walks. gcc, numpy. python3 price.py"""
import subprocess, tempfile, os, numpy as np
from concurrent.futures import ThreadPoolExecutor
h = os.path.dirname(os.path.abspath(__file__)); x = os.path.join(tempfile.mkdtemp(), "p"); subprocess.run(["gcc", "-O2", "-o", x, os.path.join(h, "pairs.c"), "-lm"], check=True)
jobs = [(16, 6000000), (64, 3000000), (256, 900000), (1024, 250000)]; run = lambda a: subprocess.run([x, "4", str(a[0]), str(a[1]), str(a[2])], capture_output=True, text=True).stdout
with ThreadPoolExecutor(3) as p: out = list(p.map(run, [(n, s, k) for k in (1, 2, 3) for n, s in jobs[::-1]]))
D = np.array([[float(q) for q in l.split()] for o in out for l in o.split("\n") if l]); old = None
for n, _ in jobs:
    g = D[D[:, 1] == n][:, 2:]; f = lambda q: np.array([q[0] / q[1], q[0] / q[2], q[0] / q[1] - q[0] / q[2]]); v = f(g.mean(0)); J = np.array([f(np.delete(g, i, 0).mean(0)) for i in range(len(g))]); e = np.sqrt((len(g) - 1) * J.var(0))
    print("n = %4d: 1/worth at K = 0.1 %.3f +- %.3f, without end %.3f +- %.3f, the one less the other %.3f +- %.3f (from the price of a single meeting alone %.3f); what the dear one is worth over the cheap one %.2f%s" % (n, v[0], e[0], v[1], e[1], v[2], e[2], 1 / (1 - np.exp(-.1)) - 1, v[0] / v[1], "" if old is None else "; steps %.3f and %.3f" % (v[0] - old[0], v[1] - old[1]))); old = v
