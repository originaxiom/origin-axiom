#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0087. The stabilisers at mod 27, 81, 243; the quotient character chi_1 on G_27 (through which it
factors on every G_N); the Mackey-twisted bundles on l^2(O_N) with C_j = w^j P_C and s_j, their exceptional marker and ninth-root cosines;
the Weil_3(+1) blocks u_+ and u_- and the u_- virtual marker; m004's amphicheiral map and the Pin(3) lift. numpy, scipy, sympy, the
standard library.

    python3 relays/claims/banking/code/sm2_Q0087_mackey.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0087_mackey.py --control  # chi_1(R) = w^2 in place of w: chi_1 must fail to be a homomorphism
"""
import cmath, math, sys
from collections import Counter
import numpy as np
import scipy.sparse as sps
from sympy.combinatorics import Permutation, PermutationGroup
CONTROL = "--control" in sys.argv
w = cmath.exp(2j * math.pi / 3)
ok = {}
def setup(N):
    f = {"L": lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), "R": lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
         "Li": lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), "Ri": lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
         "X": lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]), "Xi": lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2]),
         "C": lambda v: (v[1], v[2], v[0])}
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for k in ("L", "R", "Li", "Ri"):
            u = f[k](v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    return O, ix, {k: np.array([ix[g(v)] for v in O]) for k, g in f.items()}
S_ord, G_ord = [], []
data = {}
for N in (27, 81, 243):
    O, ix, P = setup(N); n = len(O)
    G = PermutationGroup([Permutation(P[k].tolist()) for k in ("L", "R", "C")])
    G_ord.append(G.order()); S_ord.append(G.order() // n); data[N] = (O, ix, P)
print("DECISIVE: |O_N| = %s, |G_N| = %s, |S_N| = %s for N = 27, 81, 243" % ([len(data[N][0]) for N in data], G_ord, S_ord))
ok["groups"] = G_ord == [216, 1944, 52488] and S_ord == [3, 3, 9]
# chi_1 on G_27, by breadth-first search over its elements (as permutations); a homomorphism iff consistent on every edge
chi = {"L": w ** 2, "R": w ** 2 if CONTROL else w, "C": w}
O, ix, P = data[27]; n = len(O)
e = tuple(range(n)); val = {e: 1 + 0j}; queue = [e]; consistent = True
while queue:
    g = queue.pop()
    for k in ("L", "R", "C"):
        h = tuple(int(P[k][i]) for i in g)          # k o g
        x = chi[k] * val[g]
        if h in val:
            consistent &= abs(val[h] - x) < 1e-9
        else:
            val[h] = x; queue.append(h)
Xchi = val[tuple(int(P["X"][i]) for i in range(n))]
print("DECISIVE: chi_1 (L -> w^2, R -> w, C -> w) is a homomorphism on G_27 (%d elements): %s; chi_1(X) = w^2: %s"
      % (len(val), consistent, abs(Xchi - w ** 2) < 1e-9))
ok["chi"] = consistent and len(val) == 216 and abs(Xchi - w ** 2) < 1e-9
# the twisted bundles
def r4(x): return round(float(x), 4) + 0.0
NINTH = sorted({r4(s * 2 * math.cos(2 * math.pi * m / 9)) for m in (1, 2, 4) for s in (1, -1)})
good = True; nin = {}
for N in (27, 81, 243):
    O, ix, P = data[N]; n = len(O)
    pm = lambda p: sps.csc_matrix((np.ones(n), (p, np.arange(n))), shape=(n, n))
    for j in range(3):
        s = w ** (2 * j) * (pm(P["L"]) + pm(P["X"]) + pm(P["Ri"])) + w ** j * (pm(P["R"]) + pm(P["Li"]) + pm(P["Xi"]))
        Cj = w ** j * pm(P["C"]); C2 = Cj @ Cj
        spec = {}
        for q in range(3):
            Pq = (sps.identity(n, dtype=complex, format="csc") + w ** (-q) * Cj + w ** (-2 * q) * C2) / 3
            seen = set(); cols = []
            for v in range(n):
                if v in seen: continue
                seen |= {v, int(P["C"][v]), int(P["C"][P["C"][v]])}
                col = Pq[:, v].toarray().ravel()
                if np.linalg.norm(col) > 1e-9: cols.append(col / np.linalg.norm(col))
            Q = sps.csc_matrix(np.array(cols).T)
            H = (Q.conj().T @ s @ Q).toarray()
            spec[q] = np.linalg.eigvalsh((H + H.conj().T) / 2)
        ms = [Counter(r4(x / 2 if q == 0 else x) for x in spec[q]) for q in range(3)]
        core = ms[0] & ms[1] & ms[2]
        exc = [sorted((ms[q] - core).elements()) for q in range(3)]
        hit = exc[j] == [-3.0, 0.0, 3.0] and all(not exc[q] for q in range(3) if q != j)
        good &= hit
        if N > 27:
            raw = [Counter(r4(x) for x in spec[q]) for q in (1, 2)]
            nin[(N, j)] = [[raw[i][c] for c in NINTH] for i in range(2)]
        print("DECISIVE: N = %d, j = %d: sector dims %s, exceptional modes by sector (q = 0 halved) %s, the marker {-3, 0, 3} alone in q = j: %s"
              % (N, j, [len(spec[q]) for q in range(3)], exc, hit))
ninok = all(v[0] == v[1] and all(m > 0 for m in v[0]) for v in nin.values())
print("DECISIVE: at N = 81, 243 the six +-2 cos(2 pi m/9), m = 1, 2, 4 (%s) in q = 1 and q = 2 with equal positive multiplicity: %s (%s)"
      % (NINTH, ninok, {k: v[0] for k, v in nin.items()}))
ok["bundles"] = good and ninok
# Weil_3(+1)
lw = np.diag([1, w ** 2, w ** 2]); sinv = np.array([[w ** (a * c) for c in range(3)] for a in range(3)]) / (1 + 2 * w ** 2)
rw = sinv @ lw.conj().T @ sinv.conj().T; negi = sinv @ sinv; c3 = negi @ rw.conj().T @ lw
up = np.array([0, 1, -1]) / math.sqrt(2)
chars = [complex(up.conj() @ M @ up) for M in (lw, rw, c3)]
plus = np.allclose(negi @ up, up) and all(np.allclose(M @ up, c * up) for M, c in zip((lw, rw, c3), chars)) and \
       np.allclose(chars, [w ** 2, w, w])
Um = np.array([[1, 0, 0], [0, 1 / math.sqrt(2), 1 / math.sqrt(2)]]).T
minus = np.allclose(negi @ Um, -Um)
rho = {"L": lw, "R": rw, "C": c3}
rho["Li"], rho["Ri"] = np.linalg.inv(lw), np.linalg.inv(rw)
rho["X"] = c3 @ lw @ np.linalg.inv(c3); rho["Xi"] = np.linalg.inv(rho["X"])
virt = {}
for N in (27, 81):
    O, ix, P = data[N]; n = len(O)
    pm = lambda p: sps.csc_matrix((np.ones(n), (p, np.arange(n))), shape=(n, n))
    restr = {k: Um.conj().T @ rho[k] @ Um for k in rho}
    Wt = sum(sps.kron(pm(P[k]), sps.csc_matrix(restr[k])) for k in ("L", "R", "Li", "Ri", "X", "Xi"))
    Cjt = sps.kron(pm(P["C"]), sps.csc_matrix(restr["C"]))
    herm = abs(Wt - Wt.conj().T).max()
    Wd, Cd = Wt.toarray(), Cjt.toarray()
    ce, cv = np.linalg.eig(Cd)
    sp = {}
    for q in (1, 2):
        idx = [i for i in range(len(ce)) if abs(ce[i] - w ** q) < 1e-6]
        Qq, _ = np.linalg.qr(cv[:, idx])
        H = Qq.conj().T @ Wd @ Qq
        sp[q] = Counter(r4(x) for x in np.linalg.eigvalsh((H + H.conj().T) / 2))
    virt[N] = (sorted((sp[1] - sp[2]).elements()), sorted((sp[2] - sp[1]).elements()), herm)
want = ([r4(-3 * math.sqrt(2)), -3.0, 3.0, r4(3 * math.sqrt(2))], [0.0])
print("DECISIVE: Weil_3(+1): u_+ has neg_i = +1 and character (L, R, C) = %s = chi_1: %s; u_- block has neg_i = -1: %s; on O_N (x) u_- "
      "spec(q=1) minus spec(q=2): %s" % ([complex(round(c.real, 9), round(c.imag, 9)) for c in chars], plus, minus,
      {N: (v[0], v[1]) for N, v in virt.items()}))
ok["weil"] = plus and minus and all((v[0], v[1]) == want for v in virt.values())
# m004
mm = lambda A, B: [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
inv2 = lambda A: [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]
LR = [[2, 1], [1, 1]]; g = [[-1, -1], [2, 1]]
rev = mm(mm(g, LR), inv2(g)) == inv2(LR)
detd = (g[0][0] * g[1][1] - g[0][1] * g[1][0]) * -1
a = np.array([[1, 1], [0, 1]], dtype=complex); b = np.array([[1, 0], [-w, 1]], dtype=complex)
comm = a @ b @ np.linalg.inv(a) @ np.linalg.inv(b)
tr1 = np.trace(comm); tr2 = np.trace(a.conj() @ b.conj() @ np.linalg.inv(a.conj()) @ np.linalg.inv(b.conj()))
s1, s2, s3 = np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])
Gam = [np.kron(s1, s) for s in (s1, s2, s3)]; Gch = np.kron(s3, np.eye(2))
u = Gam[2] @ (np.eye(4) - Gam[0] @ Gam[1]) / math.sqrt(2)
flip = np.allclose(u @ Gch @ np.linalg.inv(u), -Gch)
print("DECISIVE: m004: g (LR) g^-1 = (LR)^-1 %s, det d tau_amph = %d; tr rho_1([a,b]) = 1 - w %s, tr conj rho_1([a,b]) = 1 - w^2 %s; Pin(3) "
      "lift flips Gamma_chir %s" % (rev, detd, abs(tr1 - (1 - w)) < 1e-12, abs(tr2 - (1 - w ** 2)) < 1e-12, flip))
ok["m004"] = rev and detd == -1 and abs(tr1 - (1 - w)) < 1e-12 and abs(tr2 - (1 - w ** 2)) < 1e-12 and flip
print("RESULT: %s" % ", ".join("%s %s" % (k, "holds" if v else "fails") for k, v in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
