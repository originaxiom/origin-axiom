#!/usr/bin/env python3
"""Banking seat V1 (fam1-v1-unset-04), Q0073: an own recomputation of the parts of the card its definitions fix, sharing nothing with the
producer's code (the bundle construction this seat used for Q0052).
G = <L, R, C> as permutations of omega's orbit (the orbit of (3, 3, 3) under L, R and their inverses) mod 27 and 81; the
stabiliser of (3, 3, 3); coset representatives t_v found by search; the native bundle B_j = Ind_<C>^G psi_j realised by
e_v -> psi_j(c) e_{g v}, g t_v = t_{g v} c; the six-move sum s and C's induced action on B_j; the charge sectors by C's
projectors; spectra to four decimals as multisets; the doubled sector (the one whose spectrum, its eigenvalues halved as in B2009, best matches
the other two), the core and the exceptional modes, as the card defines them.
    python3 relays/claims/banking/q0073_own.py                 the decisive run
    python3 relays/claims/banking/q0073_own.py --plant-phase   the failing control: an outside phase exp(2 pi i / 9) on
                                                               W+ = L + X + R^-1 and its conjugate on W- = R + L^-1 + X^-1,
                                                               which must change the trace asymmetries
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
        Pq = [(np.eye(N) + W3 ** (-qq) * Cm + W3 ** qq * (Cm @ Cm)) / 3 for qq in range(3)]
        asym, Wr = [], np.eye(N)
        for r in range(7):
            asym.append(int(round(float(np.trace(Pq[1] @ Wr).real - np.trace(Pq[2] @ Wr).real))))
            Wr = Wr @ s
        out[j] = dict(herm=herm, comm=comm, doubled=best[1], exc=best[2], differ=best[3], spec=spec, asym=asym,
                      UL=U["L"], UR=U["R"])
    return N, len(G), len(stab), stab_is_C, out


def gorder(n):
    N, g, st, isC, out = level(n)
    return N, g, out
res = {}
for n in (27, 81):
    N, g, out = gorder(n)
    res[n] = (N, g, out)
show("G orbit points and |G| at mod 27 and 81", [(res[n][0], res[n][1]) for n in res],
     [(res[n][0], res[n][1]) for n in res] == [(72, 216), (648, 1944)])
want = {0: [0] * 7, 1: [3, 0, 18, 0, 162, 0, 1458], 2: [-3, 0, -18, 0, -162, 0, -1458]}
for n in (27, 81):
    got = {j: res[n][2][j]["asym"] for j in range(3)}
    dbl = [res[n][2][j]["doubled"] for j in range(3)]
    show("B mod %d: doubled sector per bundle; Tr_{q=1} W_6^r - Tr_{q=2} W_6^r, r = 0..6, on B_0, B_1, B_2" % n,
         (dbl, got), dbl == [0, 0, 0] and (got == want or got == {0: want[0], 1: want[2], 2: want[1]}))

def weil(N, r):
    z = np.exp(2j * np.pi / N); h = (N + 1) // 2; jj = np.arange(N)
    G = np.sum(z ** ((-r * h * jj * jj) % N))
    rL = np.diag(z ** ((r * h * jj * jj) % N))
    rS = z ** ((r * np.outer(jj, jj)) % N) / G
    rR = rS @ rL.conj().T @ rS.conj().T
    return rL, rS, rR
Pf = np.zeros((3, 3)); Pf[0, 0] = 1; Pf[1, 2] = Pf[2, 1] = 1
Beven = np.array([[1, 0], [0, 1 / np.sqrt(2)], [0, 1 / np.sqrt(2)]], dtype=complex)
Bodd = np.array([[0], [1 / np.sqrt(2)], [-1 / np.sqrt(2)]], dtype=complex)
def hom_dim(rhoL, rhoR, UL, UR):
    d = rhoL.shape[0]; n = UL.shape[0]
    rows = []
    for rh, U in ((rhoL, UL), (rhoR, UR)):
        rows.append(np.kron(rh.T, np.eye(n)) - np.kron(np.eye(d), U))
    A = np.vstack(rows)
    sv = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(sv < 1e-8 * max(1, sv.max())))
out27 = res[27][2]
weil_rows, homs = [], {}
for r, name in ((2, "L_15 (rho_{3,2})"), (1, "L'_15 (rho_{3,1})")):
    rL, rS, rR = weil(3, r)
    S2 = rS @ rS; ST3 = np.linalg.matrix_power(rS @ rL, 3); STi3 = np.linalg.matrix_power(rS @ np.linalg.inv(rL), 3)
    weil_rows.append((name, bool(np.allclose(S2, -Pf)), bool(np.allclose(ST3, -Pf)), bool(np.allclose(STi3, -Pf))))
    for blk, B in (("+", Beven), ("-", Bodd)):
        hL, hR = B.conj().T @ rL @ B, B.conj().T @ rR @ B
        homs[(name, blk)] = [hom_dim(hL, hR, out27[j]["UL"], out27[j]["UR"]) for j in range(3)]
show("W on rho_{3,r}: S^2 = -P_flip; (S T)^3 = -P_flip; (S T^-1)^3 = -P_flip (the other orientation of T)", weil_rows,
     all(w[1] and (w[2] or w[3]) for w in weil_rows))
show("H dim Hom(H_3^+-, B_j) at mod 27, j = 0, 1, 2, for each lattice", {"%s %s" % k: v for k, v in homs.items()},
     homs[("L_15 (rho_{3,2})", "+")] == [0, 0, 0] and homs[("L'_15 (rho_{3,1})", "+")] == [0, 0, 0] and
     sorted([homs[("L_15 (rho_{3,2})", "-")], homs[("L'_15 (rho_{3,1})", "-")]]) == [[0, 0, 1], [0, 1, 0]])
sys.exit(0 if ok else 1)
