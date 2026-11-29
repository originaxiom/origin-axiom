#!/usr/bin/env python3
"""sm2 (fam1-v1-unset-05): card Q0092. E1: SL(2, Z) facts, the picks, and sqrt 3 X Y on the register Weil(N, r). E2: X and Y on the bundles
O_{3^k} (x) Weil(N, r), k = 2..6, by the tensor-trace formula tr(A (x) B) = tr A tr B (permutation traces are fixed-point counts). E3: the
216-dimensional renamings J_P, U_g, r -> -r on O_27 (x) Weil(3, r). E4: A_243 = ker(G_5 -> G_3), K_27 = [p_C, A_243], the quotient and its
curved traces. numpy, sympy, the standard library.

    python3 relays/claims/banking/code/sm2_Q0092_bundle.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0092_bundle.py --control  # the arrowless tick LR + (LR)^-1 in place of LR: the -18 must fail
"""
import cmath, math, sys
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup
CONTROL = "--control" in sys.argv
ok = {}
om = cmath.exp(2j * math.pi / 3); s3 = math.sqrt(3)
# ---- E1: SL(2, Z)
mm = lambda A, B: tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
inv = lambda A: ((A[1][1], -A[0][1]), (-A[1][0], A[0][0])) if A[0][0] * A[1][1] - A[0][1] * A[1][0] == 1 else ((-A[1][1], A[0][1]), (A[1][0], -A[0][0]))
L, R, P = ((1, 1), (0, 1)), ((1, 0), (1, 1)), ((0, 1), (1, 0))
C = ((0, -1), (1, -1)); I2 = ((1, 0), (0, 1))
sig = mm(L, P)
g = mm(inv(L), mm(R, R))
pw4 = mm(mm(g, g), mm(g, g))
facts = [sig == mm(P, R), mm(sig, sig) == mm(L, R), mm(mm(P, mm(L, R)), P) == mm(R, L), mm(mm(P, C), P) == inv(C), pw4 == I2,
         mm(mm(g, mm(L, R)), inv(g)) == inv(mm(L, R)), mm(mm(g, C), inv(g)) == ((-5, -3), (7, 4)), sig[0][0] + sig[1][1] == 1]
sense = lambda M: (M[1][0] > 0) - (M[1][0] < 0)
def pick(T):
    return [n for n, K in (("C", C), ("C^-1", inv(C))) if mm(T, K)[0][0] + mm(T, K)[1][1] == -1 and sense(mm(T, K)) == sense(K)]
ticks = {"LR": mm(L, R), "(LR)^-1": inv(mm(L, R)), "RL": mm(R, L)}
picks = {t: pick(M) for t, M in ticks.items()}
print("DECISIVE: E1: sigma = LP = PR, sigma^2 = LR, P(LR)P = RL, PCP = C^-1, g^4 = I, g(LR)g^-1 = (LR)^-1, gCg^-1 = [[-5,-3],[7,4]], "
      "tr sigma = 1: %s; picks %s" % (facts, picks))
ok["E1"] = all(facts) and picks == {"LR": ["C"], "(LR)^-1": ["C^-1"], "RL": ["C^-1"]}
def weil(N, r):
    z = cmath.exp(2j * math.pi / N); h = (N + 1) // 2
    G = sum(z ** (-r * h * b * b % N) for b in range(N))
    rL = np.diag([z ** (r * h * j * j % N) for j in range(N)])
    rS = np.array([[z ** (r * a * c % N) for c in range(N)] for a in range(N)]) / G
    rR = rS @ rL.conj().T @ rS.conj().T
    C3 = rS.conj().T @ rL.conj().T
    return {"L": rL, "R": rR, "S": rS, "C": C3, "g": rL.conj().T @ rR @ rR}
def fib_ticks(W):
    LRf = W["L"] @ W["R"]
    T = {"LR": LRf + np.linalg.inv(LRf) if CONTROL else LRf, "(LR)^-1": np.linalg.inv(LRf), "RL": W["R"] @ W["L"]}
    return T, {"C": W["C"], "C^-1": np.linalg.inv(W["C"])}
def XY(trK, trTK):
    """trK[a] = tr K^a, trTK[a] = tr T K^a for a = 0, 1, 2"""
    d = [((trK[0] + om ** (-q) * trK[1] + om ** (-2 * q) * trK[2]) / 3).real for q in range(3)]
    X = d[1] - d[2]
    Y = (trTK[0] - (trTK[0] + trTK[1] + trTK[2]) / 3).imag
    return X, Y
pickK = {"LR": "C", "(LR)^-1": "C^-1", "RL": "C^-1"}
reg = {}
for N in (3, 9, 15, 21, 27, 81, 243, 5, 7, 11, 13, 25):
    for r in (1, -1):
        W = weil(N, r); T, K = fib_ticks(W)
        for tn, Tm in T.items():
            kn = pickK[tn]; Km = K[kn]
            X, Y = XY([np.trace(np.linalg.matrix_power(Km, a)) for a in range(3)], [np.trace(Tm @ np.linalg.matrix_power(Km, a)) for a in range(3)])
            reg[(N, r, tn)] = s3 * X * Y
okreg = all(abs(v - (-2 if N % 3 == 0 else 0)) < 1e-9 for (N, r, t), v in reg.items())
print("DECISIVE: E1: sqrt 3 X_reg Y_reg(T) with the picked rotation, 12 levels, r = +-1, three ticks: -2 when 3 | N, 0 otherwise: %s" % okreg)
ok["E1"] &= okreg
# ---- E2: bundles by tensor traces
def orbit(N):
    f = (lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N), lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
         lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]), lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]))
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for h in f:
            u = h(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    pL = np.array([ix[f[0](v)] for v in O]); pR = np.array([ix[f[1](v)] for v in O])
    pP = np.array([ix[(v[1], v[0], v[2])] for v in O])
    return O, pL, pR, pP
cp = lambda a, b: a[b]                      # (a o b)
ip = lambda p: np.argsort(p)
fix = lambda p: int((p == np.arange(len(p))).sum())
E2 = {}; Fk = {}
for k in (2, 3, 4, 5, 6):
    O, pL, pR, pP = orbit(3 ** k)
    pC = cp(pL, ip(pR))
    pT = {"LR": cp(pL, pR), "(LR)^-1": ip(cp(pL, pR)), "RL": cp(pR, pL)}
    pK = {"C": pC, "C^-1": ip(pC)}
    Fk[k] = fix(pC)
    for N in (3, 9, 27, 81, 243, 15, 5, 13):
        for r in (1, -1):
            W = weil(N, r); T, K = fib_ticks(W)
            for tn in T:
                for kn in K:
                    trK = [fix(np.arange(len(O)) if a == 0 else (pK[kn] if a == 1 else cp(pK[kn], pK[kn]))) * np.trace(np.linalg.matrix_power(K[kn], a)) for a in range(3)]
                    base = [pT[tn], cp(pT[tn], pK[kn]), cp(cp(pT[tn], pK[kn]), pK[kn])]
                    if CONTROL and tn == "LR":
                        # the arrowless tick on the bundle: (p_LR (x) T_f) + its inverse
                        Tm_f = W["L"] @ W["R"]; Ti = np.linalg.inv(Tm_f)
                        trTK = [fix(base[a]) * np.trace(Tm_f @ np.linalg.matrix_power(K[kn], a)) +
                                fix(cp(ip(pT[tn]), pK[kn] if a == 1 else (cp(pK[kn], pK[kn]) if a == 2 else np.arange(len(O))))) * np.trace(Ti @ np.linalg.matrix_power(K[kn], a)) for a in range(3)]
                    else:
                        trTK = [fix(base[a]) * np.trace(T[tn] @ np.linalg.matrix_power(K[kn], a)) for a in range(3)]
                    X, Y = XY(trK, trTK)
                    E2[(k, N, r, tn, kn)] = (X, s3 * Y, s3 * X * Y, fix(base[1]))
def want(k, N, tn, kn):
    if N % 3: return 0
    return (-2 if kn == pickK[tn] else 2) * Fk[k] ** 2
bad = [key for key, v in E2.items() if abs(v[2] - want(key[0], key[1], key[3], key[4])) > 1e-6]
fixcounts = sorted({(key[0], key[4] == pickK[key[3]], v[3]) for key, v in E2.items()})
print("DECISIVE: E2: F_k = |Fix p_C| for k = 2..6: %s; (k, picked, |Fix(p_T o p_K)|): %s" % ([Fk[k] for k in sorted(Fk)], fixcounts))
print("DECISIVE: E2: sqrt 3 X Y over %d bundle runs (k = 2..6, N in {3, 9, 27, 81, 243, 15, 5, 13}, r = +-1, three ticks, both rotations) "
      "against -2 F_k^2 picked, +2 F_k^2 unpicked, 0 at N = 5, 13: deviations %d; e.g. k = 2 %.6f, k = 6 %.6f"
      % (len(E2), len(bad), E2[(2, 3, 1, "LR", "C")][2], E2[(6, 243, 1, "LR", "C")][2]))
ok["E2"] = [Fk[k] for k in sorted(Fk)] == [2, 3, 3, 3, 3] and not bad
# ---- E3: the 216-dimensional renamings
O, pL, pR, pP = orbit(27); n = len(O)
pmat = lambda p: np.eye(n)[p].T                                   # e_v -> e_{p(v)}
def bundle(r):
    W = weil(3, r)
    Lb, Rb = np.kron(pmat(pL), W["L"]), np.kron(pmat(pR), W["R"])
    pC = cp(pL, ip(pR)); Cb = np.kron(pmat(pC), W["C"])
    Tb = Lb @ Rb
    return W, Lb, Rb, Cb, Tb
def triple(Tb, Cb):
    trK = [np.trace(np.linalg.matrix_power(Cb, a)) for a in range(3)]
    trTK = [np.trace(Tb @ np.linalg.matrix_power(Cb, a)) for a in range(3)]
    X, Y = XY(trK, trTK); return [round(X, 9), round(s3 * Y, 9), round(s3 * X * Y, 9)]
W, Lb, Rb, Cb, Tb = bundle(1)
base = triple(Tb, Cb)
Mj = np.kron(pmat(pP), W["S"])
anti = lambda A: Mj @ A.conj() @ np.linalg.inv(Mj)              # J A J^-1 for J = M o K
J2 = np.allclose(Mj @ Mj.conj(), np.eye(3 * n)); JL = np.allclose(anti(Lb), Rb); JC = np.allclose(anti(Cb), Cb.conj().T)
pg = cp(ip(pL), cp(pR, pR)); Ug = np.kron(pmat(pg), W["g"])
U4 = np.allclose(np.linalg.matrix_power(Ug, 4), np.eye(3 * n)); UT = np.allclose(Ug @ Tb @ Ug.conj().T, np.linalg.inv(Tb))
tJ = triple(anti(Tb), anti(Cb)); tU = triple(Ug @ Tb @ Ug.conj().T, Ug @ Cb @ Ug.conj().T)
_, _, _, Cm, Tm = bundle(-1); tr_ = triple(Tm, Cm)
rng = np.random.default_rng(216)
v = rng.normal(size=3 * n) + 1j * rng.normal(size=3 * n); v /= np.linalg.norm(v)
H = np.eye(3 * n) - 2 * np.outer(v, v.conj())
tH = triple(H @ Tb @ H.conj().T, H @ Cb @ H.conj().T)
print("DECISIVE: E3: on O_27 (x) Weil(3, 1): J_P^2 = I %s, J_P L J_P^-1 = R %s, J_P C J_P^-1 = C^dag %s, U_g^4 = I %s, U_g T U_g^dag = T^-1 %s; "
      "[X, sqrt 3 Y, sqrt 3 XY] = %s; under J_P %s; at r = -1 %s; under U_g %s; under a Householder unitary %s"
      % (J2, JL, JC, U4, UT, base, tJ, tr_, tU, tH))
ok["E3"] = J2 and JL and JC and U4 and UT and base == [6, -3, -18] and tJ == [-6, 3, -18] and tr_ == [-6, 3, -18] and tU == base and tH == base
# ---- E4: mod 243
O5, qL, qR, _ = orbit(243); O3, rL, rR, _ = orbit(27)
PL, PR = Permutation(qL.tolist()), Permutation(qR.tolist())
G5 = PermutationGroup([PL, PR]); G3 = PermutationGroup([Permutation(rL.tolist()), Permutation(rR.tolist())])
fp = G3.presentation()
gensym = fp.generators
def evalw(wd):
    out = Permutation(list(range(len(O5))))
    for sym, e in wd.array_form:
        base_ = PL if str(sym) == str(gensym[0]) else PR
        out = out * (base_ ** e)
    return out
rels = [evalw(rw) for rw in fp.relators]
# the generators of the presentation are G3's own generators in order; check that, then normal-close the relators in G_5
A = G5.normal_closure(PermutationGroup(rels))
Ael = list(A.generate())
pCp = PR ** -1 * PL                      # sympy: apply R^-1 then L, i.e. p_L o p_R^-1
pLRC = pCp * (PR * PL)                   # p_LR o p_C: apply p_C, then R, then L
comm = lambda x, a: a ** -1 * x ** -1 * a * x          # x o a o x^-1 o a^-1
K = PermutationGroup([comm(pCp, a) for a in Ael])
K2 = PermutationGroup([comm(pLRC, a) for a in Ael])
norm = K.is_normal(G5); same = K.order() == K2.order() and all(K.contains(h) for h in K2.generators)
orbs = K.orbits(); cls = {}
for i, o in enumerate(orbs):
    for v in o: cls[v] = i
qn = len(orbs)
def qperm(p): return np.array([cls[p(next(iter(o)))] for o in orbs])
decks = {tuple(qperm(a)) for a in A.generators}
ident = tuple(range(qn))
zs = [d for d in decks if d != ident]
z = np.array(zs[0]) if zs else None
central = z is not None and all(tuple(x) in ({ident, tuple(z), tuple(z[z])}) for x in decks) and np.array_equal(z[z[z]], np.arange(qn))
def btr(p):
    Q = qperm(p); zz = [np.arange(qn), z, z[z]]
    fx = [int((Q[zz[a]] == np.arange(qn)).sum()) for a in range(3)]
    return [complex(round(((fx[0] + om ** (-q) * fx[1] + om ** (-2 * q) * fx[2]) / 3).real, 9), round(((fx[0] + om ** (-q) * fx[1] + om ** (-2 * q) * fx[2]) / 3).imag, 9)) for q in range(3)]
trC, trLRC = btr(pCp), btr(pLRC)
print("DECISIVE: E4: |G_5| = %d, |G_3| = %d, |A_243| = %d, |K_27| = %d, G_5-normal %s, equal to [p_LR p_C, A_243] %s; quotient %d classes; "
      "A_243 acts through a central Z_3: %s; traces on (B_0, B_1, B_2) of p_C %s and of p_LR p_C %s"
      % (G5.order(), G3.order(), A.order(), K.order(), norm, same, qn, central, trC, trLRC))
ok["E4"] = A.order() == 243 and K.order() == 27 and norm and same and qn == 216 and central and \
           [abs(x) for x in trC] == [3, 0, 0] and [abs(x) for x in trLRC] == [3, 0, 0]
print("RESULT: %s" % ", ".join("%s %s" % (k_, "holds" if v_ else "fails") for k_, v_ in ok.items()))
sys.exit(0 if all(ok.values()) and not CONTROL else 1)
