# Diagnosis run in scratch after run 1, before q0073_posthoc.py; committed here afterwards, unchanged below this line.
"""Diagnosis (post hoc, scratch): which maps named L and R make K_p = L R^-1 L^-1 R L^-1 R fix (3,3,3) mod 243?"""
import itertools
M = 243
def C(v): return (v[1], v[2], v[0])
def Ci(v): return (v[2], v[0], v[1])
def s(v): return (v[1], v[0], (v[0]*v[1] - v[2]) % M)
def comp(*fs):          # comp(f, g)(v) = f(g(v)): the right one acts first
    def h(v):
        for f in reversed(fs): v = f(v)
        return v
    return h
Lstd = lambda v: (v[0], v[2], (v[0]*v[2] - v[1]) % M)
Lstdi = lambda v: (v[0], (v[0]*v[1] - v[2]) % M, v[1])
Rstd = lambda v: (v[2], v[1], (v[1]*v[2] - v[0]) % M)
Rstdi = lambda v: ((v[0]*v[1] - v[2]) % M, v[1], v[0])
cands = {"C.s": (comp(C, s), comp(s, Ci)), "s.C": (comp(s, C), comp(Ci, s)),
         "Lstd": (Lstd, Lstdi), "Lstd^-1": (Lstdi, Lstd), "Rstd": (Rstd, Rstdi), "Rstd^-1": (Rstdi, Rstd)}
w = (3, 3, 3)
for (nl, (L, Li)), (nr, (R, Ri)) in itertools.product(cands.items(), repeat=2):
    if nl == nr: continue
    for order in ("rtl", "ltr"):
        word = [L, Ri, Li, R, Li, R]
        K = comp(*word) if order == "rtl" else comp(*reversed(word))
        y = K(w)
        print(nl, nr, order, "K_p(omega) =", y, "fixes" if y == w else "")
