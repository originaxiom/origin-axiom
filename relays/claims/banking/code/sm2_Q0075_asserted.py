#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0075 (the asserted form of Q0052). The native bundles B_j = Ind_<C>^G(psi_j) over omega's orbit mod 27 and 81, built as the
psi_j-eigenspaces of right multiplication by C in the regular representation of G = <L, R, C>; the C-sectors by left multiplication;
the spectra of the six-move sum s compared to four decimals, the doubled sector halved. numpy and the standard library.

    python3 relays/claims/banking/code/sm2_Q0075_asserted.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0075_asserted.py --control  # outside phase 2 pi/9 between W+ = L + X + R^-1 and W- = R + L^-1 + X^-1
"""
import cmath, math, sys
from collections import Counter
import numpy as np
CONTROL = "--control" in sys.argv
W3 = cmath.exp(2j * math.pi / 3)

def level(N):
    mv = {"L": lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), "R": lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
          "C": lambda v: (v[1], v[2], v[0])}
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for f in mv.values():
            u = f(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}; n = len(O)
    gen = {k: tuple(ix[f(v)] for v in O) for k, f in mv.items()}
    comp = lambda a, b: tuple(a[b[i]] for i in range(n))            # (a o b)(i) = a(b(i))
    inv = lambda a: tuple(sorted(range(n), key=lambda i: a[i]))
    e = tuple(range(n)); G = {e: 0}; els = [e]; k = 0
    while k < len(els):
        g = els[k]; k += 1
        for h in gen.values():
            u = comp(h, g)
            if u not in G: G[u] = len(els); els.append(u)
    gi = {k: inv(g) for k, g in gen.items()}
    six = [gen["L"], gen["R"], gi["L"], gi["R"]]
    X = comp(comp(gen["C"], gen["L"]), gi["C"]); six += [X, inv(X)]     # X = C L C^-1, (x, y, z) -> (y, yz - x, z)
    b = ix[(3, 3, 3)]
    stab = [g for g in els if g[b] == b]
    return O, els, G, gen, six, stab, comp

def left(els, G, h, comp):
    return np.array([G[comp(h, g)] for g in els])
def right(els, G, h, comp):
    return np.array([G[comp(g, h)] for g in els])
def perm_matrix(p):
    M = np.zeros((len(p), len(p))); M[p, np.arange(len(p))] = 1; return M      # e_g -> e_{p(g)}

def spectra(N):
    O, els, G, gen, six, stab, comp = level(N)
    n = len(els)
    P = [perm_matrix(left(els, G, h, comp)) for h in six]
    if CONTROL:
        ph = cmath.exp(2j * math.pi / 9)
        Wp, Wm = P[0] + P[4] + P[3], P[1] + P[2] + P[5]        # W+ = L + X + R^-1, W- = R + L^-1 + X^-1
        S = ph * Wp + np.conj(ph) * Wm
    else:
        S = sum(P).astype(complex)
    Cl, Cr = perm_matrix(left(els, G, gen["C"], comp)), perm_matrix(right(els, G, gen["C"], comp))
    out = {}
    for j in range(3):
        for q in range(3):
            Pr = sum(W3 ** (-j * b) * np.linalg.matrix_power(Cr, b) for b in range(3)) / 3
            Pl = sum(W3 ** (-q * a) * np.linalg.matrix_power(Cl, a) for a in range(3)) / 3
            Pj = Pl @ Pr
            w, V = np.linalg.eigh((Pj + Pj.conj().T) / 2)
            Q = V[:, w > 0.5]
            H = Q.conj().T @ S @ Q
            out[(j, q)] = np.linalg.eigvalsh((H + H.conj().T) / 2)
    return len(O), n, len(stab), out

def r4(x): return round(float(x) + 0.0, 4) + 0.0
def analyse(sp, j):
    best = None
    for d in range(3):
        ms = [Counter(r4(x / 2 if q == d else x) for x in sp[(j, q)]) for q in range(3)]
        core = ms[0] & ms[1] & ms[2]
        if best is None or sum(core.values()) > best[1]: best = (d, sum(core.values()), core, ms)
    d, csize, core, ms = best
    exc = {q: sorted((ms[q] - core).elements()) for q in range(3)}
    others = [q for q in range(3) if q != d]
    diff = sum(((ms[others[0]] - ms[others[1]]) + (ms[others[1]] - ms[others[0]])).values())
    return d, csize, exc, diff, [len(sp[(j, q)]) for q in range(3)]

NINTH = [r4(2 * math.cos(2 * math.pi * k / 9)) for k in (1, 2, 4)]
ok = True; res = {}
for N in (27, 81):
    nO, nG, nH, sp = spectra(N)
    if N == 81:
        for j in range(3):
            mult = [[Counter(r4(x) for x in sp[(j, q)])[c] for c in NINTH] for q in (1, 2)]
            print("DECISIVE: N = 81, B_%d: multiplicities of 2 cos(2 pi k/9), k = 1, 2, 4 (%s) in sectors q = 1, 2: %s"
                  % (j, NINTH, mult))
            ok &= mult[0] == mult[1] and all(m > 0 for m in mult[0])
    print("   N = %d: orbit %d, |G| = %d, stabiliser of (3,3,3) of order %d" % (N, nO, nG, nH))
    for j in range(3):
        d, csize, exc, diff, dims = analyse(sp, j)
        res[(N, j)] = (d, exc)
        print("DECISIVE: N = %d, B_%d: sector dims %s, doubled sector q = %d, core %d, the two other sectors differ in %d modes, "
              "exceptional modes by sector %s" % (N, j, dims, d, csize, diff, {q: exc[q] for q in range(3) if exc[q]}))
        ok &= d == 0 and diff <= 4 and [q for q in range(3) if exc[q]] == [j] and exc[j] == [-3.0, 0.0, 3.0] and nH == 3
for j in range(3):
    ok &= res[(27, j)] == res[(81, j)]
print("DECISIVE: the doubled sector and the exceptional modes the same at mod 27 and mod 81 on every bundle: %s"
      % all(res[(27, j)] == res[(81, j)] for j in range(3)))
print("RESULT: %s" % ("each bundle's charged sectors alike but for one triple {0, 3, -3} in the sector of the bundle's charge"
                      if ok else "the chiral blindness does not come out"))
sys.exit(0 if ok and not CONTROL else 1)
