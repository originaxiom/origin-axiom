#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0075: an own recomputation, sharing nothing with the producer's code (the construction this
seat used for Q0052, each clause now asserted).
G = <L, R, C> as permutations of omega's orbit (the orbit of (3, 3, 3) under L, R and their inverses) mod 27 and 81; the
stabiliser of (3, 3, 3); coset representatives t_v found by search; the native bundle B_j = Ind_<C>^G psi_j realised by
e_v -> psi_j(c) e_{g v}, g t_v = t_{g v} c; the six-move sum s and C's induced action on B_j; the charge sectors by C's
projectors; spectra to four decimals as multisets; the doubled sector (the one whose spectrum, its eigenvalues halved as in B2009, best matches
the other two), the core and the exceptional modes, as the card defines them.
    python3 relays/claims/banking/q0075_own.py                 the decisive run
    python3 relays/claims/banking/q0075_own.py --plant-phase   the failing control: an outside phase exp(2 pi i / 9) on
                                                               W+ = L + X + R^-1 and its conjugate on W- = R + L^-1 + X^-1
Exit 0 when every value comes out as the card states; 1 otherwise."""
import sys
from collections import deque, Counter
import numpy as np

ARGS = sys.argv[1:]
if ARGS not in ([], ["--plant-phase"]):
    print("usage: no argument, or --plant-phase"); sys.exit(2)
PLANT = ARGS == ["--plant-phase"]
W3 = np.exp(2j * np.pi / 3)
ok = True
def show(label, got, good):
    global ok
    print("DECISIVE: %s %s" % (label, got))
    if not good:
        ok = False


def level(n):
    mv = dict(L=lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % n), R=lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % n),
              Li=lambda v: (v[0], (v[0] * v[1] - v[2]) % n, v[1]), Ri=lambda v: ((v[0] * v[1] - v[2]) % n, v[1], v[0]),
              X=lambda v: (v[1], (v[1] * v[2] - v[0]) % n, v[2]), Xi=lambda v: ((v[0] * v[2] - v[1]) % n, v[0], v[2]),
              C=lambda v: (v[1], v[2], v[0]))
    base = (3, 3, 3)
    seen = {base}; q = deque([base])
    while q:
        v = q.popleft()
        for k in ("L", "R", "Li", "Ri"):
            u = mv[k](v)
            if u not in seen:
                seen.add(u); q.append(u)
    O = sorted(seen); ix = {v: i for i, v in enumerate(O)}; N = len(O)
    perm = {k: tuple(ix[f(v)] for v in O) for k, f in mv.items()}
    comp = lambda a, b: tuple(a[b[i]] for i in range(N))         # a o b
    e = tuple(range(N))
    G = {e}; dq = deque([e])
    while dq:
        a = dq.popleft()
        for k in ("L", "R", "C"):
            b = comp(perm[k], a)
            if b not in G:
                G.add(b); dq.append(b)
    b0 = ix[base]
    stab = [g for g in G if g[b0] == b0]
    Cp = perm["C"]; C2 = comp(Cp, Cp)
    powers = {e: 0, Cp: 1, C2: 2}
    stab_is_C = set(stab) == set(powers)
    t = {b0: e}; dq = deque([b0])                                   # t_v with t_v(base) = v
    while dq:
        v = dq.popleft()
        for k in ("L", "R", "C"):
            g = perm[k]; u = g[v]
            if u not in t:
                t[u] = comp(g, t[v]); dq.append(u)
    def inv(p):
        out = [0] * N
        for i, x in enumerate(p):
            out[x] = i
        return tuple(out)
    tinv = {v: inv(t[v]) for v in t}
    def induced(g, j):
        M = np.zeros((N, N), dtype=complex)
        for v in range(N):
            gv = g[v]
            c = comp(tinv[gv], comp(g, t[v]))
            M[gv, v] = W3 ** (j * powers[c])
        return M
    out = {}
    for j in range(3):
        U = {k: induced(perm[k], j) for k in ("L", "R", "Li", "Ri", "X", "Xi", "C")}
        Wp = U["L"] + U["X"] + U["Ri"]; Wm = U["R"] + U["Li"] + U["Xi"]
        if PLANT:
            ph = np.exp(2j * np.pi / 9)
            s = ph * Wp + np.conj(ph) * Wm
        else:
            s = Wp + Wm
        herm = np.abs(s - s.conj().T).max() < 1e-12
        comm = np.abs(U["C"] @ s - s @ U["C"]).max() < 1e-12
        Cm = U["C"]
        spec, raw = [], []
        for qq in range(3):
            P = (np.eye(N) + W3 ** (-qq) * Cm + W3 ** qq * (Cm @ Cm)) / 3
            w_, V_ = np.linalg.eigh((P + P.conj().T) / 2)
            B = V_[:, w_ > 0.5]
            ev = np.linalg.eigvals(B.conj().T @ s @ B)
            spec.append(Counter(round(float(x.real), 4) + 0.0 for x in ev))
            raw.append([float(x.real) for x in ev])
        best = None
        for d in range(3):                                          # halve the doubled sector's eigenvalues (B2009)
            others = [spec[k] for k in range(3) if k != d]
            half = Counter()
            for x in raw[d]:                                        # halve before rounding
                half[round(x / 2, 4) + 0.0] += 1
            core = half & others[0] & others[1]
            exc = []
            for k in range(3):
                left = (half if k == d else spec[k]) - core
                exc.append(sorted(left.elements()))
            score = sum(len(x) for x in exc)
            diff = sum(((others[0] - others[1]) + (others[1] - others[0])).values())
            if best is None or score < best[0]:
                best = (score, d, exc, diff)
        out[j] = dict(herm=herm, comm=comm, doubled=best[1], exc=best[2], differ=best[3], spec=spec)
    return N, len(G), len(stab), stab_is_C, out

results = {}
for n in (27, 81):
    N, g, st, isC, out = level(n)
    results[n] = out
    for j in range(3):
        o = out[j]
        holding = [k for k in range(3) if o["exc"][k]]
        want_exc = [[-3.0, 0.0, 3.0] if k == j else [] for k in range(3)]
        show("mod %d (%d points, |G| = %d, stabiliser <C> %s), bundle j = %d: s Hermitian and commuting with C %s; doubled "
             "sector; sectors holding exceptional modes; exceptional modes by sector"
             % (n, N, g, isC, j, o["herm"] and o["comm"]), (o["doubled"], holding, o["exc"]),
             isC and o["herm"] and o["comm"] and o["doubled"] == 0 and holding == [j] and o["exc"] == want_exc)
        if n == 81:
            cos9 = [float(round(2 * np.cos(2 * np.pi * k / 9), 4)) + 0.0 for k in (1, 2, 4)]
            mult = [(o["spec"][1][c], o["spec"][2][c]) for c in cos9]
            good = all(a == b and a > 0 for a, b in mult)
            show("mod 81, j = %d: the ninth-root cosines %s, with their signs, in the charged sectors q = 1, 2 with "
                 "multiplicities" % (j, cos9), (mult, good), good and mult == [(4, 4)] * 3)
same = all(results[27][j]["exc"] == results[81][j]["exc"] and results[27][j]["doubled"] == results[81][j]["doubled"]
           for j in range(3))
show("the exceptional modes and the doubled sector the same at both levels", same, same)
sys.exit(0 if ok else 1)
