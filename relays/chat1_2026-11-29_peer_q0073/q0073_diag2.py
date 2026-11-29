# Diagnosis run in scratch after run 1, before q0073_posthoc.py; committed here afterwards; below this line unchanged
# but for its docstring's end, which said "Stab's structure" (it computes only the orbit's size).
"""Diagnosis (post hoc, scratch): K_p under L, R built from C^e and sigma, e = +-1, both orders; the orbit's size."""
import itertools
M = 243
def C(v): return (v[1], v[2], v[0])
def Ci(v): return (v[2], v[0], v[1])
def s(v): return (v[1], v[0], (v[0]*v[1] - v[2]) % M)
def comp(*fs):
    def h(v):
        for f in reversed(fs): v = f(v)
        return v
    return h
w = (3, 3, 3)
for e in (1, -1):
    Ce, Cei = (C, Ci) if e == 1 else (Ci, C)
    L, Li = comp(Ce, s), comp(s, Cei)          # L = C^e sigma (sigma first)
    R, Ri = comp(s, Ce), comp(Cei, s)          # R = sigma C^e
    for order in ("rtl", "ltr"):
        word = [L, Ri, Li, R, Li, R]
        K = comp(*word) if order == "rtl" else comp(*reversed(word))
        print("e", e, order, K(w))
# the orbit and the stabiliser of omega, by brute force over short words: which short words fix omega?
pts = {w}; fr = [w]
while fr:
    nf = []
    for v in fr:
        for f in (C, Ci, s):
            u = f(v)
            if u not in pts: pts.add(u); nf.append(u)
    fr = nf
print("orbit", len(pts))
