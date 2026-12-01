"""sm3's spin double cover of the 3-adic Markoff tower for Q0116, from the card's definitions.
2O as unit quaternions (floats, keyed by rounding; 48 elements, a multiplication table by index); the Markoff moves on
triples mod 3^k; elements of tilde_G_k by their image of the base pair p0 and their quaternion."""
from collections import deque
import math
import numpy as np
import scipy.sparse as sp

OMEGA = np.exp(2j * np.pi / 3)


# ---------- 2O
def qmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2,
            a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)


def qkey(q):
    return tuple(round(x, 9) + 0.0 for x in q)


R2 = 1 / math.sqrt(2)
QS = (0.0, R2, R2, 0.0)
QC = (0.5, 0.5, 0.5, 0.5)
QM = (0.0, R2, -R2, 0.0)
ONE = (1.0, 0.0, 0.0, 0.0)


class TwoO:
    def __init__(self):
        els = {qkey(ONE): ONE}
        todo = [ONE]
        while todo:
            g = todo.pop()
            for s in (QS, QC):
                n = qmul(g, s)
                if qkey(n) not in els:
                    els[qkey(n)] = n
                    todo.append(n)
        self.els = list(els.values())
        self.idx = {qkey(q): i for i, q in enumerate(self.els)}
        n = len(self.els)
        self.mul = [[self.idx[qkey(qmul(self.els[i], self.els[j]))] for j in range(n)] for i in range(n)]
        self.inv = [self.idx[qkey((q[0], -q[1], -q[2], -q[3]))] for q in self.els]
        self.one = self.idx[qkey(ONE)]
        self.mone = self.idx[qkey((-1.0, 0.0, 0.0, 0.0))]
        self.S, self.C, self.M = self.idx[qkey(QS)], self.idx[qkey(QC)], self.idx[qkey(QM)]

    def of(self, q):
        return self.idx[qkey(q)]


# ---------- Markoff moves
def mvC(t, n):
    return (t[1], t[2], t[0])


def mvCi(t, n):
    return (t[2], t[0], t[1])


def mvS(t, n):
    return (t[1], t[0], (t[0] * t[1] - t[2]) % n)


def mvM(t, n):
    return (t[1], t[0], t[2])


def on_pair(f, p, n):
    return (f(p[0], n), f(p[1], n))


class Tower:
    def __init__(self, k, O2):
        self.k, self.n, self.O2 = k, 3 ** k, O2
        n = self.n
        self.w = (3, 3, 3)
        self.p0 = ((3, 3, 3), (3, 3, 6))
        # orbit of omega with a BFS tree: t_v = s t_parent
        self.verts = [self.w]
        self.vidx = {self.w: 0}
        self.parent = [None]
        self.gen = [None]
        self.P = [self.p0]
        self.Q = [O2.one]
        dq = deque([0])
        gens = (("C", mvC, O2.C), ("S", mvS, O2.S))
        while dq:
            u = dq.popleft()
            for name, f, qs in gens:
                v = f(self.verts[u], n)
                if v not in self.vidx:
                    self.vidx[v] = len(self.verts)
                    self.verts.append(v)
                    self.parent.append(u)
                    self.gen.append(name)
                    self.P.append(on_pair(f, self.P[u], n))
                    self.Q.append(O2.mul[qs][self.Q[u]])
                    dq.append(self.vidx[v])
        self.N = len(self.verts)
        self.nsig = [0] * self.N
        for v in range(1, self.N):
            pass
        order = sorted(range(self.N), key=lambda v: self.depth(v))
        for v in order[1:]:
            self.nsig[v] = self.nsig[self.parent[v]] + (1 if self.gen[v] == "S" else 0)

    def depth(self, v):
        d = 0
        while self.parent[v] is not None:
            v = self.parent[v]
            d += 1
        return d

    def apply_tinv(self, v, X):
        """t_v^-1 applied to the pair X: walk from v to the root undoing each move"""
        n = self.n
        while self.parent[v] is not None:
            X = on_pair(mvCi if self.gen[v] == "C" else mvS, X, n)
            v = self.parent[v]
        return X

    def qinv_t(self, v):
        return self.O2.inv[self.Q[v]]

    def cover_states(self):
        """the states (g p0, pi(g)) of tilde_G_k from (p0, 1) under (C, Q_C), (sigma, Q_S)"""
        O2, n = self.O2, self.n
        start = (self.p0, O2.one)
        seen = {start}
        dq = deque([start])
        while dq:
            X, q = dq.popleft()
            for f, qs in ((mvC, O2.C), (mvS, O2.S)):
                st = (on_pair(f, X, n), O2.mul[qs][q])
                if st not in seen:
                    seen.add(st)
                    dq.append(st)
        return seen

    def kp_word(self):
        """K_p = R^27 L^2 R^3 L^2 R^4 applied right to left, R = sigma C, L = sigma C^-1: its moves in order of application"""
        R = [("C", mvC), ("S", mvS)]
        L = [("Ci", mvCi), ("S", mvS)]
        return R * 4 + L * 2 + R * 3 + L * 2 + R * 27

    def kp(self):
        O2, n = self.O2, self.n
        X, q = self.p0, O2.one
        qof = {"C": O2.C, "Ci": O2.inv[O2.C], "S": O2.S}
        for name, f in self.kp_word():
            X = on_pair(f, X, n)
            q = O2.mul[qof[name]][q]
        return X, q

    def stabiliser_table(self, with_kp):
        """tilde_H elements C^a Kp^b -> (pair image, quaternion) -> (a, b)"""
        O2, n = self.O2, self.n
        tab = {}
        kX, kq = self.kp()
        for b in range(3 if with_kp else 1):
            X, q = self.p0, O2.one
            for _ in range(b):
                for name, f in self.kp_word():
                    X = on_pair(f, X, n)
                q = O2.one                       # tilde_K_p = (K_p, +1)
            for a in range(6):
                tab[(X, q)] = (a, b)
                X = on_pair(mvC, X, n)
                q = O2.mul[O2.C][q]
        return tab

    def monomial(self, which, psi, tab):
        """the induced matrix of tilde_C, tilde_sigma or U_M on tilde_B: (rows, phases) per column v"""
        O2, n = self.O2, self.n
        rows = np.empty(self.N, dtype=np.int64)
        ph = np.empty(self.N, dtype=complex)
        for v in range(self.N):
            if which == "M":
                w = self.vidx[mvM(self.verts[v], n)]
                X = on_pair(mvM, self.P[v], n)
                q = O2.mul[O2.mul[O2.M][self.Q[v]]][O2.inv[O2.M]]
            else:
                f, qs = (mvC, O2.C) if which == "C" else (mvS, O2.S)
                w = self.vidx[f(self.verts[v], n)]
                X = on_pair(f, self.P[v], n)
                q = O2.mul[qs][self.Q[v]]
            h = (self.apply_tinv(w, X), O2.mul[self.qinv_t(w)][q])
            a, b = tab[h]
            rows[v] = w
            ph[v] = psi(a, b)
        return sp.csr_matrix((ph, (rows, np.arange(self.N))), shape=(self.N, self.N))


# ---------- the operators on tilde_B_{j,m}
def psi_jm(j, m):
    return lambda a, b: (-OMEGA ** j) ** a * OMEGA ** (m * b)


class Bundle:
    def __init__(self, T, j, m, mirror=True):
        self.T = T
        tab = T.stabiliser_table(T.k == 5)
        psi = psi_jm(j, m)
        self.C = T.monomial("C", psi, tab)
        self.S = T.monomial("S", psi, tab)
        self.UM = T.monomial("M", psi, tab) if mirror else None
        N = T.N
        Ci = self.C.conj().T.tocsr()
        Cp = [sp.identity(N, format="csr"), self.C, self.C @ self.C]
        Cm = [sp.identity(N, format="csr"), Ci, Ci @ Ci]
        self.Cp, self.Cm = Cp, Cm
        self.D = 1j * sum(Cp[a] @ self.S @ Cm[a] for a in range(3))
        Rt = self.S @ self.C
        self.Wp = sum(Cp[a] @ Rt @ Cm[a] for a in range(3))
        self.W6 = self.Wp + self.Wp.conj().T
        self.Wch = -1j * (self.Wp - self.Wp.conj().T)
        Mg = -(self.S @ self.C @ self.S @ Ci)
        self.Tcat = sum(Cp[a] @ (Mg + Mg.conj().T) @ Cm[a] for a in range(3))
        self.Gamma = sp.diags([(-1.0) ** s for s in T.nsig]).tocsr()

    def sector_basis(self, q):
        """orthonormal basis of the eigenspace -omega^q of tilde_C, one vector per tilde_C-orbit of vertices"""
        N = self.T.N
        lam = -OMEGA ** q
        P = (sp.identity(N, format="csr") + (-self.C) * OMEGA ** (-q) + ((-self.C) @ (-self.C)) * OMEGA ** (-2 * q)) / 3
        seen = np.zeros(N, dtype=bool)
        cols = []
        Cperm = self.C.indices[np.argsort(np.arange(N))] if False else None
        # orbit of a vertex under C: rows of C's column
        Ccoo = self.C.tocsc()
        nxt = np.empty(N, dtype=np.int64)
        for v in range(N):
            nxt[v] = Ccoo.indices[Ccoo.indptr[v]]
        for v in range(N):
            if seen[v]:
                continue
            w = v
            while not seen[w]:
                seen[w] = True
                w = nxt[w]
            e = np.zeros(N, dtype=complex)
            e[v] = 1
            x = P @ e
            nx = np.linalg.norm(x)
            if nx > 1e-9:
                cols.append(x / nx)
        B = np.array(cols).T if cols else np.zeros((N, 0), dtype=complex)
        return sp.csr_matrix(B), lam

    def restrict(self, X, B):
        return (B.conj().T @ (X @ B)).toarray()
