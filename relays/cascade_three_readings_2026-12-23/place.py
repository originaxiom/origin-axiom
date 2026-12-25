#!/usr/bin/env python3
"""PLAN_6.md: phases that depend on place, on the N places of a torus with N steps of flux. numpy. python3 place.py"""
import numpy as np
from pair import H, pair
from strength import HP
c15 = np.cos(np.pi / 12); inv = np.linalg.inv; OWN = (5, 13, 17, 25, 29)
def moves(N):                                               # P v = conj(F v); R = P L P = F^* conj(L) F
    j = np.arange(N); L = np.diag(np.exp(1j * np.pi * (j * j * (1 if N % 2 == 0 else N + 1) % (2 * N)) / N)); F = np.exp(2j * np.pi * np.outer(j, j) / N) / np.sqrt(N); return L, F.conj().T @ L.conj() @ F
def span(Q, gs):                                            # the smallest space that holds Q and is kept by gs (unitary)
    while True:
        q, s, _ = np.linalg.svd(np.hstack([Q] + [g @ Q for g in gs]), full_matrices=False); q = q[:, s > 1e-7]
        if q.shape[1] == Q.shape[1]: return q
        Q = q
def commutant(gs): n = len(gs[0]); I = np.eye(n); A = sum((lambda K: K.conj().T @ K)(np.kron(I, g) - np.kron(g.T, I)) for g in gs); return int((np.linalg.eigvalsh(A) < 1e-9).sum())
def look(N, rule, g):
    l, r = moves(N); h = H(l, r, 1, g) if rule == "C1" else HP(l, r, g); w, v = np.linalg.eigh(h); k = int(np.argmax(np.abs(w))); top = np.flatnonzero(np.abs(np.abs(w) - abs(w[k])) < 1e-8); L, P, T = pair(l, r, 1); gs = [L, T, L.conj().T, T.conj().T]; out = []
    A = v[:, top]; Q = span(A, gs); res = [x.conj().T for x in ()]; B = [Q.conj().T @ x @ Q for x in gs]; R2 = P @ L @ P; M = [Q.conj().T @ x @ Q for x in (L, R2, L.conj().T, R2.conj().T)]
    d = Q.shape[1]; c = commutant(B) if d <= 34 else -1; cm = commutant(M) if d <= 34 else -1
    ch = tuple(np.round(np.trace(x), 5) + 0 for x in (B[0], B[1], B[0] @ B[0], B[0] @ B[1], B[0] @ B[0] @ B[1]))
    a = v[:, k]; sh = np.abs(a[:N]) ** 2 + np.abs(a[N:]) ** 2; ev = np.abs(sh - sh[(-np.arange(N)) % N]).max() < 1e-8
    rest = np.abs(w)[np.abs(np.abs(w) - abs(w[k])) > 1e-8]; pari = np.real(np.vdot(a, np.concatenate([a[:N][(-np.arange(N)) % N], a[N:][(-np.arange(N)) % N]])))
    return dict(value=w[k], mult=len(top), signs=sorted(set(np.sign(w[top]).astype(int).tolist())), dim=d, parts=c, member_parts=cm, ch=ch, share=sh, fills=1 / (sh ** 2).sum(), parity=pari, second=rest.max() if len(rest) else 0)
if __name__ == "__main__":
    bad = 0; four = {}
    for N in range(1, 31):
        l, r = moves(N); q = l @ inv(r) @ l; bad = max(bad, np.abs(q - inv(r) @ l @ inv(r)).max()); x = np.linalg.matrix_power(q, 4); four[N] = +1 if np.abs(x - np.eye(N)).max() < 1e-9 else -1 if np.abs(x + np.eye(N)).max() < 1e-9 else 0
    print("braid relation at every N to 30: %s; (L R^-1 L)^4 = +1 at N = %s, -1 at N = %s" % (bad < 1e-9, [N for N in four if four[N] == 1], [N for N in four if four[N] == -1]))
    print("check, N = 12: C1 value %.9f against 2 cos 15 + 2 = %.9f; C2 %.9f against 2 cos 15 + 1 = %.9f" % (look(12, "C1", 1)["value"], 2 * c15 + 2, look(12, "C2", 1)["value"], 2 * c15 + 1))
    print("  N   | C1: value, second, copies, dim under L T, irreducible parts, parts under L R only, parity, places filled | C2: the same | same part")
    for N in range(1, 31):
        a, b = look(N, "C1", 1), look(N, "C2", 1); f = lambda z: "%9.6f %8.5f %d %3d %2d %2d %+.0f %5.2f" % (z["value"], z["second"], z["mult"], z["dim"], z["parts"], z["member_parts"], z["parity"], z["fills"]); same = a["dim"] == b["dim"] and np.allclose(a["ch"], b["ch"], atol=1e-4)
        print("%s %3d | %s | %s | %s" % ("*" if N in OWN else " ", N, f(a), f(b), same))
    for N in (5, 13): z = look(N, "C1", 1); print("shares of the places at N = %d, from j = 0: %s; traces of L, T, LL, LT, LLT on the part: %s" % (N, np.round(z["share"][:N // 2 + 1], 4).tolist(), [complex(t) for t in z["ch"]]))
