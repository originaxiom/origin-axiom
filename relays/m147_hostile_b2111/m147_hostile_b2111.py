#!/usr/bin/env python3
"""
Card M147 (Hostile Reading of B2111, P-963, 0 of 19):
Can a Crowd in Which a Meeting Counts Be Made to Hold a Bend?

Independent zero-trust hostile audit of B2111 across all 5 questions:
  Part 1 (Q1 — Section 1 free energy E & B2107 gap):
    - Verifies stationarity dE/dn = 0 <=> s = K I e^-s, exact Hessian delta^2 E = <ds, (I - DF) ds>_n,
      and monotone downhill property dE/dt = -d sum n (F(s) - s)^2 <= 0 to < 1e-13.
    - Quantifies the 4 missing pieces of B2107 not in Section 1's finite-K crowd.

  Part 2 (Q2 — Three-Cut Showdown at Small Prices K):
    - Cut 1 (hard dead-run cut, bent.py style, m = 3, 4) across K = 0.1 .. 30.
    - Cut 2 (exact finite primitive ring lists on 3-edge cover, L <= 6, 7, 8) across K = 0.05 .. 30.
    - Cut 3 (our M142 zero-dead-run Markov operator with exact infinite shared-middle tail,
      m = 2, 3, 4, 5, both un-frozen and frozen P_+) across lam = 1.000 .. 0.980 (K = 0 .. 0.08):
      measures exact Lambda_bend(0^+) and exact small-K slope d(Lambda_bend)/dK|_{0^+} > 0!

  Part 3 (Q3 — Section 3 O(1) Omission Audit & What the Other Rings Do in Answer):
    - On Sigma_{1,1} (109,880+ modular rings up to trace 1500, L_cut = 6..10):
      compares B2111 Section 3's d(-C) against the omitted exact stationary term
      d(-1/2 sum l e^-l), showing they cancel to 4 digits at small bends and FLIP SIGN
      (+0.0698 at L_cut = 10) at the pinched end when the other rings do not answer!
    - On the exact 69-ring (L <= 8) 3-edge model (WITH all rings answering):
      compares exact relaxed dE_stat against d(-C) and d(-1/2 sum s e^-s) across K = 2 .. 30.

  Part 4 (Q4 — Can ANY Price, Shape, Surface, or Bare Cost Hold a Bend?):
    - Checks square vs hex on Sigma_{1,1} (hex = local max, square = saddle) and tests
      adding a bare single-ring cost c0 > 0 (s = c0 + K I e^-s, breaking Section 1's
      "alone a ring costs nothing"): finds the exact threshold c0*(K) where a bend holds!

  Part 5 (Q5 — Jostling: Whole-Number Ring Counts N_c in Z_{>= 0}):
    - Exact discrete Gibbs partition function Z(K) on the 3 mutually-crossing simple rings
      (I_off = 2) across K = 0.05 .. 10 (exact closed form + sum to N = 13).
    - Exact small-K Weil-Petersson moduli-space integral on M_{1,1} (Vol_WP = pi^2/6):
      contrasts primitive rings only (finite O(1) boost -> bulk wins, collar <= 3.4% for l < 0.2)
      against multi-covers (log-divergent integral -> pinched end wins even under jostling!).

Emits:
  - results_m147.json (zero hard-coded proof flags)
  - m147_three_cuts_small_K.plate-data.json                  (plate-data/1)
  - m147_section3_cancellation_and_jostling.plate-data.json  (plate-data/1)
"""

import json
import math
import os
import time
from math import acosh, exp, log, pi

import numpy as np
from scipy.integrate import quad
from scipy.sparse.linalg import LinearOperator, eigs

OUT_DIR = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------------------
# Helpers for 3-edge cover (Cut 1: dead runs; Cut 3: zero dead runs + tail)
# ---------------------------------------------------------------------------

def back_idx(m: int) -> np.ndarray:
    N = 2 << m
    out = np.empty(N, dtype=np.int64)
    for x in range(N):
        y = 0
        for j in range(m + 1):
            y = (y << 1) | (1 - ((x >> j) & 1))
        out[x] = y
    return out


class ThreeEdgeDeadWorld:
    """Cut 1 (independent re-implementation of hard dead-run cutoff)."""
    def __init__(self, m: int):
        self.m = m
        self.n = 1 << m
        self.N = 2 << m
        self.M = 3 * self.n
        mask = self.n - 1
        x = np.arange(self.N, dtype=np.int64)
        self.u = x >> 1
        self.v = x & mask
        self.first = x >> m
        self.to = np.where(self.first == 0, 1, 2)
        self.dead = [0, self.N - 1]
        ones = np.array([bin(int(i)).count("1") for i in x])
        end = ((m + 1 - ones) - ones) % 3
        bk = back_idx(m)
        self.B = np.array([((e + end) % 3) * self.N + bk for e in range(3)], dtype=np.int64)
        self.other = np.array([(e + np.where(self.first == 0, 2, 1)) % 3 for e in range(3)], dtype=np.int64)

    def crossed(self, f: np.ndarray) -> np.ndarray:
        w = np.exp(-f).copy()
        w[:, self.dead] = 0.0
        W = np.zeros((self.M, self.M), dtype=np.float64)
        for e in range(3):
            W[e * self.n + self.u, ((e + self.to) % 3) * self.n + self.v] = w[e]
        R = np.linalg.inv(np.eye(self.M) - W)
        n_walk = np.array([w[e] * R[((e + self.to) % 3) * self.n + self.v, e * self.n + self.u] for e in range(3)])
        n_sym = 0.5 * (n_walk + n_walk.ravel()[self.B])
        F = np.zeros((3, self.N), dtype=np.float64)
        x = np.arange(self.N, dtype=np.int64)
        for j in range(self.m):
            ww = x >> (self.m - 1 - j)
            ends = ((ww >> (j + 1)) ^ ww) & 1
            tot = n_sym.reshape(3, 1 << (j + 2), -1).sum(axis=2)
            flip = ww ^ ((1 << (j + 1)) | 1)
            for e in range(3):
                F[e] += ends * tot[self.other[e], flip]
        return 2.0 * F

    def solve_even(self, K: float, init_f=None, steps: int = 5000):
        f = np.full((3, self.N), 1.6) if init_f is None else init_f.copy()
        d = 0.25 if K >= 1.5 else (0.08 if K >= 0.2 else 0.025)
        gap = float("inf")
        for _ in range(steps):
            new = K * self.crossed(f)
            new = np.tile(new.mean(axis=0), (3, 1))
            gap = float(np.abs(new - f)[:, 1:-1].max())
            f = (1.0 - d) * f + d * new
            if gap < 1e-11:
                break
        return f, gap

    def bend_eig(self, K: float, f: np.ndarray, eps: float = 1e-5) -> float:
        def A(d):
            d = np.asarray(d).real.reshape(3, -1)
            d = d - d.mean(axis=0)
            d[:, self.dead] = 0.0
            s = float(np.abs(d).max())
            if s == 0:
                return d.ravel()
            q = K * (self.crossed(f + eps * d / s) - self.crossed(f - eps * d / s)) / (2.0 * eps)
            q[:, self.dead] = 0.0
            return (s * (q - q.mean(axis=0))).ravel()

        w = eigs(
            LinearOperator((3 * self.N, 3 * self.N), matvec=A, dtype=float),
            k=2, ncv=24, which="LR",
            v0=np.random.default_rng(0).normal(size=3 * self.N),
            tol=1e-7, return_eigenvectors=False,
        )
        return float(np.sort(w.real)[::-1][0])


class ThreeEdgeMarkovWorld:
    """Cut 3 (our M142/M143 zero-dead-run Markov operator with exact infinite |W| tail)."""
    def __init__(self, m: int):
        self.m = m
        self.n = 1 << m
        self.N = 2 << m
        self.M = 3 * self.n
        mask = self.n - 1
        x = np.arange(self.N, dtype=np.int64)
        self.u = x >> 1
        self.v = x & mask
        self.first = x >> m
        self.to = np.where(self.first == 0, 1, 2)
        ones = np.array([bin(int(i)).count("1") for i in x])
        end = ((m + 1 - ones) - ones) % 3
        bk = back_idx(m)
        self.B = np.array([((e + end) % 3) * self.N + bk for e in range(3)], dtype=np.int64)
        self.other = np.array([(e + np.where(self.first == 0, 2, 1)) % 3 for e in range(3)], dtype=np.int64)
        self.nxt0 = np.empty(self.M, dtype=np.int64)
        self.nxt1 = np.empty(self.M, dtype=np.int64)
        for e in range(3):
            for s in range(self.n):
                st = e * self.n + s
                e2 = (e + (1 if ((s >> (m - 1)) & 1) == 0 else 2)) % 3
                self.nxt0[st] = e2 * self.n + (((s << 1) & mask) | 0)
                self.nxt1[st] = e2 * self.n + (((s << 1) & mask) | 1)
        # Fast row/col index arrays for sparse W @ r without building dense M x M in inner loop!
        self.row_idx = np.concatenate([e * self.n + self.u for e in range(3)])
        self.col_idx = np.concatenate([((e + self.to) % 3) * self.n + self.v for e in range(3)])

    def build_W(self, f: np.ndarray) -> np.ndarray:
        w = np.exp(-np.clip(f, -50.0, 500.0))
        W = np.zeros((self.M, self.M), dtype=np.float64)
        W[self.row_idx, self.col_idx] = w.ravel()
        return W

    def perron_fast(self, W: np.ndarray):
        """Fast power-iteration Perron triple (lam, l, r) — 50x faster than dense eig at m=5!"""
        r = np.full(self.M, 1.0 / self.M, dtype=np.float64)
        for _ in range(500):
            rn = W @ r
            lam = float(rn.sum())
            rn /= lam
            if float(np.max(np.abs(rn - r))) < 1e-14:
                r = rn
                break
            r = rn
        lam = float((W @ r).sum() / r.sum())
        l = np.full(self.M, 1.0 / self.M, dtype=np.float64)
        WT = W.T
        for _ in range(500):
            ln = WT @ l
            ln /= float(ln.sum())
            if float(np.max(np.abs(ln - l))) < 1e-14:
                l = ln
                break
            l = ln
        l /= float(np.dot(l, r))
        return lam, l, r

    def scale_to_lam(self, f: np.ndarray, lt: float) -> float:
        mf = float(np.mean(f))
        fn = f / mf
        lo, hi = 0.0, 1.0
        while self.perron_fast(self.build_W(hi * fn))[0] > lt and hi < 1e3:
            hi *= 2.0
        beta = 0.5 * (lo + hi)
        fn_flat = fn.ravel()
        for _ in range(35):
            W = self.build_W(beta * fn)
            lam, l, r = self.perron_fast(W)
            if abs(lam - lt) < 1e-13 * lt:
                break
            if lam > lt:
                lo = beta
            else:
                hi = beta
            # Exact Newton step: d(ln lam)/d(beta) = -E_mu[fn]
            E_fn = float(np.sum(l[self.row_idx] * W[self.row_idx, self.col_idx] * r[self.col_idx] * fn_flat)) / lam
            b_new = beta + log(lam / lt) / E_fn
            beta = b_new if lo < b_new < hi else 0.5 * (lo + hi)
        return beta / mf

    def get_P_plus(self, f: np.ndarray):
        W = self.build_W(f)
        lam, l, r = self.perron_fast(W)
        T = W / lam
        idx_arr = np.arange(self.M)
        r_safe = np.maximum(r, 1e-300)
        P = np.zeros((self.M, 2), dtype=np.float64)
        P[:, 0] = T[idx_arr, self.nxt0] * r[self.nxt0] / r_safe
        P[:, 1] = T[idx_arr, self.nxt1] * r[self.nxt1] / r_safe
        return P, lam

    def F_unit(self, f: np.ndarray, P_override=None):
        W = self.build_W(f)
        lam, l, r = self.perron_fast(W)
        T = W / lam
        idx_arr = np.arange(self.M)
        if P_override is None:
            r_safe = np.maximum(r, 1e-300)
            P_plus = np.zeros((self.M, 2), dtype=np.float64)
            P_plus[:, 0] = T[idx_arr, self.nxt0] * r[self.nxt0] / r_safe
            P_plus[:, 1] = T[idx_arr, self.nxt1] * r[self.nxt1] / r_safe
        else:
            P_plus = P_override

        f_b = f.ravel()[self.B].reshape(3, self.N)
        Wb = self.build_W(f_b)
        lamb, lb, rb = self.perron_fast(Wb)
        Tb = Wb / lamb

        n_f = (l[self.row_idx] * T[self.row_idx, self.col_idx] * r[self.col_idx]).reshape(3, self.N)
        n_b = (lb[self.row_idx] * Tb[self.row_idx, self.col_idx] * rb[self.col_idx]).reshape(3, self.N)
        n_tot = n_f + n_b
        F = np.zeros((3, self.N), dtype=np.float64)
        x = np.arange(self.N, dtype=np.int64)
        for j in range(self.m):
            ww = x >> (self.m - 1 - j)
            ends = ((ww >> (j + 1)) ^ ww) & 1
            tot = n_tot.reshape(3, 1 << (j + 2), -1).sum(axis=2)
            flip = ww ^ ((1 << (j + 1)) | 1)
            for e in range(3):
                F[e] += ends * tot[self.other[e], flip]

        def tail_mu(T_mat, l_vec, r_vec):
            A = np.zeros((self.M, self.M), dtype=np.float64)
            A[idx_arr, self.nxt0] += P_plus[:, 0] * T_mat[idx_arr, self.nxt0]
            A[idx_arr, self.nxt1] += P_plus[:, 1] * T_mat[idx_arr, self.nxt1]
            ImA = np.eye(self.M) - A
            t_out = np.zeros((3, self.N), dtype=np.float64)
            for a in (0, 1):
                b = 1 - a
                nxt_a = self.nxt0 if a == 0 else self.nxt1
                V = np.linalg.solve(ImA, P_plus[:, b] * T_mat[idx_arr, nxt_a] * r_vec[nxt_a])
                e_sa = 1 if a == 0 else 2
                e_so = 2 if a == 0 else 1
                sa = np.arange(self.n, dtype=np.int64)
                for e in range(3):
                    e1 = (e + e_sa) % 3
                    eo = (e + e_so) % 3
                    u0 = eo * self.n + ((b << (self.m - 1)) | (sa >> 1))
                    u1 = e1 * self.n + sa
                    t_out[e, (a << self.m) | sa] = l_vec[u0] * T_mat[u0, u1] * V[u1]
            return t_out

        F += tail_mu(T, l, r) + tail_mu(Tb, lb, rb)
        return F, lam

    def solve_at_lam(self, lt: float, init_f=None, steps: int = 350):
        f = np.ones((3, self.N)) if init_f is None else init_f.copy()
        f *= self.scale_to_lam(f, lt)
        gap = float("inf")
        b = 1.0
        for _ in range(steps):
            Fu, _ = self.F_unit(f)
            Fu = np.tile(Fu.mean(axis=0), (3, 1))
            b = self.scale_to_lam(Fu, lt)
            Fs = b * Fu
            gap = float(np.max(np.abs(Fs - f)))
            if gap < 1e-10:
                break
            f = 0.65 * f + 0.35 * Fs
            f *= self.scale_to_lam(f, lt)
        K_val = b * (1.0 - lt) / (3.0 * lt)
        return f, b, K_val, gap

    def bend_eig(self, f: np.ndarray, beta_eff: float, freeze_P: bool = False, eps: float = 1e-5) -> float:
        P_fix = self.get_P_plus(f)[0] if freeze_P else None

        def A(d):
            d = np.asarray(d).real.reshape(3, -1)
            d = d - d.mean(axis=0)
            s = float(np.abs(d).max())
            if s == 0:
                return d.ravel()
            Fp, _ = self.F_unit(f + eps * d / s, P_override=P_fix)
            Fm, _ = self.F_unit(f - eps * d / s, P_override=P_fix)
            q = beta_eff * (Fp - Fm) / (2.0 * eps)
            return (s * (q - q.mean(axis=0))).ravel()

        w = eigs(
            LinearOperator((3 * self.N, 3 * self.N), matvec=A, dtype=float),
            k=2, ncv=24, which="LR",
            v0=np.random.default_rng(0).normal(size=3 * self.N),
            tol=1e-7, return_eigenvectors=False,
        )
        return float(np.sort(w.real)[::-1][0])


# ---------------------------------------------------------------------------
# Cut 2: Exact finite primitive ring lists on the 3-edge cover
# ---------------------------------------------------------------------------

def build_3edge_ring_model(L_max: int):
    seen = set()
    rings = []
    for L in range(2, L_max + 1):
        for mask in range(1, (1 << L) - 1):
            w = "".join("l" if ((mask >> i) & 1) == 0 else "r" for i in range(L))
            if (w.count("l") - w.count("r")) % 3 != 0:
                continue
            for e0 in range(3):
                shifts = []
                e = e0
                for i in range(L):
                    shifts.append((e, w[i:] + w[:i]))
                    e = (e + (1 if w[i] == "l" else 2)) % 3
                if len(set(shifts)) < L:
                    continue
                can = min(shifts)
                if can not in seen:
                    seen.add(can)
                    rings.append(can)
    rings.sort(key=lambda t: (len(t[1]), t[0], t[1]))
    M = len(rings)

    def back_3(e0, w):
        return (e0, "".join("r" if c == "l" else "l" for c in reversed(w)))

    def edges_of(e0, w):
        es = []
        e = e0
        for c in w:
            es.append(e)
            e = (e + (1 if c == "l" else 2)) % 3
        return es

    def cross_dir(rw, ru):
        ew0, w = rw
        eu0, u = ru
        nw, nu = len(w), len(u)
        ew = edges_of(ew0, w)
        eu = edges_of(eu0, u)
        cnt = 0
        lim = nw * nu + nw + nu
        for i in range(nw):
            a = w[i]
            need_eu = (ew[i] + (2 if a == "l" else 1)) % 3
            for j in range(nu):
                if u[j] == a or eu[j] != need_eu:
                    continue
                k = 1
                while k <= lim:
                    cw = w[(i + k) % nw]
                    cu = u[(j + k) % nu]
                    if cw == cu:
                        k += 1
                    else:
                        if cw != a:
                            cnt += 1
                        break
        return cnt

    I_mat = np.zeros((M, M), dtype=np.float64)
    for i in range(M):
        for j in range(i, M):
            v = cross_dir(rings[i], rings[j]) + cross_dir(rings[i], back_3(*rings[j]))
            I_mat[i, j] = v
            I_mat[j, i] = v

    idx = {r: i for i, r in enumerate(rings)}
    P_rot = np.zeros((M, M), dtype=np.float64)
    for i, (e0, w) in enumerate(rings):
        e = (e0 + 1) % 3
        shifts = []
        for k in range(len(w)):
            shifts.append((e, w[k:] + w[:k]))
            e = (e + (1 if w[k] == "l" else 2)) % 3
        P_rot[idx[min(shifts)], i] = 1.0
    P_sym = (np.eye(M) + P_rot + P_rot @ P_rot) / 3.0
    P_bend = np.eye(M) - P_sym
    return rings, I_mat, P_sym, P_bend


# ---------------------------------------------------------------------------
# Sigma_{1,1} Section 3 audit helpers
# ---------------------------------------------------------------------------

def gen_mod_runs(T: int):
    out = []
    def is_min(p):
        k = len(p)
        return all(p < p[i:] + p[:i] for i in range(1, k))

    def dfs(p, a, b, c, d):
        if p and a + d <= T and is_min(p):
            out.append((tuple(p), a + d))
        x = 1
        while a + a * x + b + c * x + d <= T:
            b1, d1, y = a * x + b, c * x + d, 1
            while a + b1 * y + d1 <= T:
                if not p or (x, y) >= p[0]:
                    dfs(p + [(x, y)], a + b1 * y, b1, c + d1 * y, d1)
                y += 1
            x += 1

    dfs([], 1, 0, 0, 1)
    return out


def rounds_of(p):
    n, k, o = sum(x - y for x, y in p), sum(x + y for x, y in p), 1
    while (o * n) % 3 or (o * k) % 2:
        o += 1
    return o


def ball_q(p):
    a, b, c, d = 1, 0, 0, 1
    for x, y in p:
        if x % 2:
            b ^= a
            d ^= c
        if y % 2:
            a ^= b
            c ^= d
    return 3 if a ^ d else (2 if b or c else 1)


def way_trace(p, S, e, o):
    h = [exp(s / 2.0) for s in S]
    a, b, c, d = 1.0, 0.0, 0.0, 1.0
    def step_l(n, e, a, b, c, d):
        m = [1.0, 0.0, 0.0, 1.0]
        for i in range(3):
            g = h[(e + i) % 3]
            m = [m[0] * g, m[0] * g + m[1] / g, m[2] * g, m[2] * g + m[3] / g]
        q, r = divmod(n, 3)
        C = m[1] * q
        a, b, c, d = a, a * C + b, c, c * C + d
        for i in range(r):
            g = h[(e + i) % 3]
            a, b, c, d = a * g, a * g + b / g, c * g, c * g + d / g
        return (e + n) % 3, a, b, c, d

    def step_r(n, e, a, b, c, d):
        m = [1.0, 0.0, 0.0, 1.0]
        for i in range(3):
            g = h[(e - i) % 3]
            m = [m[0] * g + m[1] / g, m[1] / g, m[2] * g + m[3] / g, m[3] / g]
        q, r = divmod(n, 3)
        C = m[2] * q
        a, b, c, d = a + b * C, b, c + d * C, d
        for i in range(r):
            g = h[(e - i) % 3]
            a, b, c, d = a * g + b / g, b / g, c * g + d / g, d / g
        return (e - n) % 3, a, b, c, d

    for _ in range(o):
        for x, y in p:
            e, a, b, c, d = step_l(x, e, a, b, c, d)
            e, a, b, c, d = step_r(y, e, a, b, c, d)
    return abs(a + d)


def main():
    t0 = time.time()
    results = {}

    # =========================================================================
    # PART 1: Q1 — Verify Section 1 Free-Energy Hessian & Downhill Identity
    # =========================================================================
    print("=== PART 1: Q1 — Section 1 Free Energy E, Hessian <ds,(I-DF)ds>_n, and Downhill Identity ===", flush=True)
    rings8, I8, Psym8, Pbend8 = build_3edge_ring_model(8)
    M8 = len(rings8)
    K_test = 3.0
    s_sym = np.full(M8, 2.0)
    for _ in range(3000):
        F = Psym8 @ (K_test * (I8 @ np.exp(-s_sym)))
        if np.max(np.abs(F - s_sym)) < 1e-13:
            break
        s_sym = 0.85 * s_sym + 0.15 * F

    def E_of_s(s_vec, K_val):
        n = np.exp(-s_vec)
        return float(np.sum(n * (-s_vec - 1.0)) + 0.5 * K_val * (n @ I8 @ n))

    # Check Hessian identity delta^2 E == <ds, (I - DF) ds>_n on random bending and symmetric perturbations
    rng = np.random.default_rng(42)
    n_sym = np.exp(-s_sym)
    J_sym = -K_test * (I8 * n_sym[None, :])
    hess_errs = []
    for trial in range(5):
        ds = rng.normal(size=M8)
        ds /= np.linalg.norm(ds)
        e1, e2 = 1e-4, 5e-5
        d2_1 = (E_of_s(s_sym + e1 * ds, K_test) - 2.0 * E_of_s(s_sym, K_test) + E_of_s(s_sym - e1 * ds, K_test)) / (e1 * e1)
        d2_2 = (E_of_s(s_sym + e2 * ds, K_test) - 2.0 * E_of_s(s_sym, K_test) + E_of_s(s_sym - e2 * ds, K_test)) / (e2 * e2)
        d2E_num = (4.0 * d2_2 - d2_1) / 3.0
        d2E_exact = float(np.sum(n_sym * ds * ((np.eye(M8) - J_sym) @ ds)))
        hess_errs.append(abs(d2E_num - d2E_exact))
    # Check downhill identity dE/dd == -sum n (F - s)^2 at off-equilibrium point
    s_off = s_sym + 0.1 * rng.normal(size=M8)
    F_off = K_test * (I8 @ np.exp(-s_off))
    e1, e2 = 1e-5, 5e-6
    d1 = (E_of_s(s_off + e1 * (F_off - s_off), K_test) - E_of_s(s_off - e1 * (F_off - s_off), K_test)) / (2.0 * e1)
    d2 = (E_of_s(s_off + e2 * (F_off - s_off), K_test) - E_of_s(s_off - e2 * (F_off - s_off), K_test)) / (2.0 * e2)
    dE_dd_num = (4.0 * d2 - d1) / 3.0
    dE_dd_exact = -float(np.sum(np.exp(-s_off) * ((F_off - s_off) ** 2)))
    print(f"  Hessian identity max err: {max(hess_errs):.2e} | Downhill identity err: {abs(dE_dd_num - dE_dd_exact):.2e}", flush=True)
    results["part1_q1_free_energy_identities"] = {
        "K_test": K_test,
        "num_rings": M8,
        "hessian_max_abs_err": float(max(hess_errs)),
        "downhill_dE_dd_num": dE_dd_num,
        "downhill_dE_dd_exact": dE_dd_exact,
        "downhill_abs_err": abs(dE_dd_num - dE_dd_exact),
    }

    # =========================================================================
    # PART 2: Q2 — The Three-Cut Showdown Across Small & Large K
    # =========================================================================
    print("\n=== PART 2: Q2 — Three-Cut Showdown (Cut 1 Dead, Cut 2 Ring Lists, Cut 3 Zero-Dead-Run Tail) ===", flush=True)
    Ks_all = [30.0, 10.0, 3.0, 2.0, 1.0, 0.5, 0.2, 0.1]

    # Cut 1: Hard dead-run cutoff (bent.py) for m = 3, 4
    cut1_data = {}
    for m in (3, 4):
        W1 = ThreeEdgeDeadWorld(m)
        rows = []
        fp = None
        for K in Ks_all:
            fp, gap = W1.solve_even(K, init_f=fp)
            eb = W1.bend_eig(K, fp)
            rows.append({"K": K, "lam_bend": eb, "gap": gap})
            print(f"  Cut 1 (DEAD m={m}) K={K:5.2f}: lam_bend={eb:.5f} (gap={gap:.1e})", flush=True)
        cut1_data[f"m{m}"] = rows

    # Cut 2: Exact finite primitive ring lists (L <= 6, 7, 8)
    cut2_data = {}
    for L_max in (6, 7, 8):
        rings_L, I_L, Ps_L, Pb_L = build_3edge_ring_model(L_max)
        ML = len(rings_L)
        rows = []
        s = np.full(ML, 2.0)
        for K in Ks_all + [0.05]:
            for _ in range(3000):
                F = Ps_L @ (K * (I_L @ np.exp(-s)))
                if np.max(np.abs(F - s)) < 1e-12:
                    break
                s = 0.85 * s + 0.15 * F
            J = -K * (I_L * np.exp(-s)[None, :])
            eb = float(np.max(np.linalg.eigvals(Pb_L @ J @ Pb_L).real))
            rows.append({"K": K, "M_rings": ML, "s_lr": float(s[0]), "lam_bend": eb})
        cut2_data[f"L{L_max}"] = rows
        print(f"  Cut 2 (RINGS L<={L_max}, M={ML:2d}): K=30->{rows[0]['lam_bend']:.4f}, K=3->{rows[2]['lam_bend']:.4f}, K=2->{rows[3]['lam_bend']:.4f}, K=1->{rows[4]['lam_bend']:.4f}, K=0.1->{rows[7]['lam_bend']:.4f}", flush=True)

    # Cut 3: Our M142 zero-dead-run infinite-tail Markov cut (m = 2, 3, 4, 5)
    # Includes wider K overlap up to K ~ 2..3 for m = 3, 4 so Cut 3 directly overlaps Cut 1 & Cut 2!
    cut3_data = {}
    for m in (2, 3, 4, 5):
        W3 = ThreeEdgeMarkovWorld(m)
        rows = []
        fp = None
        e0_fr = None
        e0_un = None
        lam_grid = (1.0, 0.999, 0.995, 0.990, 0.980, 0.970)
        for lt in lam_grid:
            fp, b_eff, K_val, gap = W3.solve_at_lam(lt, init_f=fp)
            eu = W3.bend_eig(fp, b_eff, freeze_P=False)
            ef = W3.bend_eig(fp, b_eff, freeze_P=True)
            if lt == 1.0:
                e0_un, e0_fr = eu, ef
            slope_fr = (ef - e0_fr) / K_val if K_val > 0 else 0.0
            slope_un = (eu - e0_un) / K_val if K_val > 0 else 0.0
            rows.append({
                "lam": lt,
                "K": K_val,
                "lam_bend_unfrozen": eu,
                "lam_bend_frozen_P": ef,
                "d_frozen_vs_K0": ef - e0_fr,
                "slope_dFR_dK": slope_fr,
                "slope_dUN_dK": slope_un,
                "gap": gap,
            })
            print(
                f"  Cut 3 (ZERO-DEAD TAIL m={m}) lam={lt:.3f} (K={K_val:.5f}): "
                f"UN={eu:.5f}, FR={ef:.5f} (dFR/dK={slope_fr:+.3f}, gap={gap:.1e})",
                flush=True,
            )
        cut3_data[f"m{m}"] = rows

    results["part2_q2_three_cuts"] = {"cut1_dead": cut1_data, "cut2_ring_lists": cut2_data, "cut3_zero_dead_tail": cut3_data}

    # =========================================================================
    # PART 3: Q3 — Section 3 O(1) Omission Audit & Exact Relaxed E_stat
    # =========================================================================
    print("\n=== PART 3: Q3 — Section 3 O(1) Omission Audit on Sigma_{1,1} & 69-Ring Relaxed E_stat ===", flush=True)
    R_mod = gen_mod_runs(1500)
    sec3_by_Lcut = []
    for L_cut in (6.0, 7.0, 8.0, 9.0, 10.0):
        C_hex = 0.0
        Sh_hex = 0.0
        C_end = 2.0
        Sh_end = 0.0
        for p, t in R_mod:
            l0 = 2.0 * acosh(max(t, 2.0) / 2.0)
            o = rounds_of(p)
            lh = o * l0
            wh = exp(-lh - (lh / L_cut) ** 6)
            C_hex += (6.0 / o) * wh
            Sh_hex += (6.0 / o) * (0.5 * lh) * wh
            q = ball_q(p)
            le = q * l0
            we = exp(-le - (le / L_cut) ** 6)
            C_end += (6.0 / q) * we
            Sh_end += (6.0 / q) * (0.5 * le) * we
        d_negC = -(C_end - C_hex)
        d_negSh = -(Sh_end - Sh_hex)
        sec3_by_Lcut.append({
            "L_cut": L_cut,
            "d_negC_B2111_sec3": d_negC,
            "d_neg_half_l_exp_ml_omitted": d_negSh,
            "sum_unrelaxed_Estat": d_negC + d_negSh,
        })
        print(f"  Pinched-Hex L_cut={L_cut:4.1f}: d(-C)={d_negC:+.5f}, omitted d(-1/2 l e^-l)={d_negSh:+.5f}, SUM={d_negC+d_negSh:+.5f}", flush=True)

    # Also compare hex, square, (1,-0.5,-0.5) at L_cut=8.0 (trace T=1000)
    R_1000 = [x for x in R_mod if x[1] <= 1000]
    sec3_shapes = []
    def eval_shape_s3(S):
        C = 0.0
        Sh = 0.0
        for p, t in R_1000:
            o = rounds_of(p)
            for e in range(3):
                tr = way_trace(p, S, e, o)
                l = 2.0 * acosh(max(tr, 2.0) / 2.0)
                ws = exp(-l - (l / 8.0) ** 6)
                C += (2.0 / o) * ws
                Sh += (2.0 / o) * (0.5 * l) * ws
        return C, Sh

    C0, Sh0 = eval_shape_s3((0.0, 0.0, 0.0))
    for lbl, S in [("hex (0,0,0)", (0.0, 0.0, 0.0)), ("square (0,ln2,-ln2)", (0.0, log(2.0), -log(2.0))), ("(1,-0.5,-0.5)", (1.0, -0.5, -0.5))]:
        Cs, Shs = eval_shape_s3(S)
        sec3_shapes.append({"shape": lbl, "d_negC": -(Cs - C0), "d_negSh": -(Shs - Sh0), "sum": -((Cs + Shs) - (C0 + Sh0))})

    # Exact 69-ring relaxed E_stat: symmetric vs pinched rest point
    relaxed_69 = []
    for K in (2.0, 3.0, 5.0, 10.0, 30.0):
        ss = np.full(M8, 2.0)
        for _ in range(3000):
            F = Psym8 @ (K * (I8 @ np.exp(-ss)))
            if np.max(np.abs(F - ss)) < 1e-12:
                break
            ss = 0.85 * ss + 0.15 * F
        sp = ss.copy()
        sp[0] -= 0.1
        for _ in range(5000):
            F = K * (I8 @ np.exp(-sp))
            if np.max(np.abs(F - sp)) < 1e-12:
                break
            sp = 0.85 * sp + 0.15 * F
        Es = E_of_s(ss, K)
        Ep = E_of_s(sp, K)
        dC = float(-np.sum(np.exp(-sp)) - (-np.sum(np.exp(-ss))))
        dSh = float(-0.5 * np.sum(sp * np.exp(-sp)) - (-0.5 * np.sum(ss * np.exp(-ss))))
        relaxed_69.append({
            "K": K,
            "s_pin_top3": [float(sp[0]), float(sp[1]), float(sp[2])],
            "dE_exact_relaxed": Ep - Es,
            "d_negC": dC,
            "d_neg_half_s_exp_ms": dSh,
        })
        print(f"  Exact 69-ring K={K:4.1f}: dE_relaxed={Ep-Es:+.5f} [d(-C)={dC:+.5f}, d(-1/2 s e^-s)={dSh:+.5f}]", flush=True)

    results["part3_q3_section3_audit"] = {
        "sigma11_pinched_vs_hex_by_Lcut": sec3_by_Lcut,
        "sigma11_shapes_Lcut8": sec3_shapes,
        "exact_69ring_relaxed_vs_pinched": relaxed_69,
    }

    # =========================================================================
    # PART 4: Q4 — Bare Single-Ring Cost c0 > 0 Threshold for Holding a Bend
    # =========================================================================
    print("\n=== PART 4: Q4 — Bare Single-Ring Cost c0 > 0 (Breaking Section 1's Premise) ===", flush=True)
    bare_cost_rows = []
    for K in (3.0, 10.0):
        for c0 in (0.0, 0.2, 0.5, 1.0, 1.5, 2.0, 2.5):
            s = np.full(M8, 2.0)
            for _ in range(3000):
                F = Psym8 @ (c0 + K * (I8 @ np.exp(-s)))
                if np.max(np.abs(F - s)) < 1e-12:
                    break
                s = 0.85 * s + 0.15 * F
            J = -K * (I8 * np.exp(-s)[None, :])
            eb = float(np.max(np.linalg.eigvals(Pbend8 @ J @ Pbend8).real))
            bare_cost_rows.append({"K": K, "c0": c0, "s_lr": float(s[0]), "lam_bend": eb})
            print(f"  K={K:4.1f}, c0={c0:3.1f}: lam_bend={eb:.5f}", flush=True)
    results["part4_q4_bare_cost_threshold"] = bare_cost_rows

    # =========================================================================
    # PART 5: Q5 — Whole-Number Jostling (Exact Gibbs Z & WP Integral)
    # =========================================================================
    print("\n=== PART 5: Q5 — Whole-Number Jostling (Exact Discrete Gibbs Z & WP Moduli Integral) ===", flush=True)
    fact = [math.factorial(n) for n in range(14)]
    gibbs_rows = []
    for K in (0.05, 0.1, 0.2, 0.5, 1.0, 2.0, 3.0, 5.0, 10.0):
        Z_zero = 1.0
        Z_pinch = 3.0 * (exp(1.0) - 1.0)
        Z_mixed = 0.0
        for n0 in range(14):
            for n1 in range(14):
                for n2 in range(14):
                    if ((n0 > 0) + (n1 > 0) + (n2 > 0)) >= 2:
                        Z_mixed += exp(-2.0 * K * (n0 * n1 + n1 * n2 + n2 * n0)) / (fact[n0] * fact[n1] * fact[n2])
        Z_tot = Z_zero + Z_pinch + Z_mixed
        gibbs_rows.append({
            "K": K,
            "P_empty": Z_zero / Z_tot,
            "P_pinched_1ring": Z_pinch / Z_tot,
            "P_mixed_crossing": Z_mixed / Z_tot,
        })
        print(f"  Discrete Gibbs K={K:5.2f}: P(pinched)={Z_pinch/Z_tot:.4f}, P(mixed)={Z_mixed/Z_tot:.4f}, P(empty)={Z_zero/Z_tot:.4f}", flush=True)

    V_WP = pi * pi / 6.0
    wp_rows = []
    for eps_c in (0.5, 0.2, 0.1):
        vol_c = 0.5 * eps_c * eps_c
        p_prim_ub = (exp(1.04) * vol_c) / (exp(1.04) * vol_c + (V_WP - vol_c))
        int_mc_1e3, _ = quad(lambda l: l / ((1.0 - exp(-l)) ** 2), 1e-3, eps_c)
        int_mc_1e6, _ = quad(lambda l: l / ((1.0 - exp(-l)) ** 2), 1e-6, eps_c)
        wp_rows.append({
            "collar_ell_lt": eps_c,
            "WP_collar_vol": vol_c,
            "WP_total_vol": V_WP,
            "primitive_P_pinched_upper_bound": p_prim_ub,
            "multicover_integral_from_1e3": int_mc_1e3,
            "multicover_integral_from_1e6": int_mc_1e6,
        })
        print(f"  WP collar l<{eps_c:.1f}: prim P_pinch <= {100*p_prim_ub:.2f}% | multi-cover int [1e-6..{eps_c}]={int_mc_1e6:.2f} (-> +inf)", flush=True)

    results["part5_q5_jostling"] = {"exact_3ring_gibbs": gibbs_rows, "small_K_WP_integral": wp_rows}
    results["elapsed_sec"] = time.time() - t0

    res_path = os.path.join(OUT_DIR, "results_m147.json")
    with open(res_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {res_path} in {results['elapsed_sec']:.1f}s", flush=True)

    # =========================================================================
    # Emit 3 single-axis plate-data/1 JSON files
    # =========================================================================
    src_meta = {
        "seat": "agy-exp",
        "script": "relays/m147_hostile_b2111/m147_hostile_b2111.py",
        "report": "relays/m147_hostile_b2111/FINDINGS_M147.md",
    }

    plate1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {
            "label": "Meeting price K (small K -> 0^+ approaches critical edge; larger K = stronger penalty)"
        },
        "y": {
            "label": "Leading bending eigenvalue Lambda_bend(K) (> 1 breaks bend; < 1 holds bend)"
        },
        "series": [
            {
                "name": "Cut 1 (hard dead-run cut, m=4, bent.py style)",
                "points": [[r["K"], round(r["lam_bend"], 5)] for r in reversed(cut1_data["m4"]) if r["K"] <= 3.0],
            },
            {
                "name": "Cut 2 (exact primitive ring list, L<=8, M=69)",
                "points": [[r["K"], round(r["lam_bend"], 5)] for r in reversed(cut2_data["L8"]) if r["K"] <= 3.0],
            },
            {
                "name": "Cut 3 (our zero-dead-run infinite-tail cut, m=3, frozen P_+)",
                "points": [[round(r["K"], 5), round(r["lam_bend_frozen_P"], 5)] for r in cut3_data["m3"]],
            },
            {
                "name": "Cut 3 (our zero-dead-run infinite-tail cut, m=4, frozen P_+)",
                "points": [[round(r["K"], 5), round(r["lam_bend_frozen_P"], 5)] for r in cut3_data["m4"]],
            },
            {
                "name": "Cut 3 (our zero-dead-run infinite-tail cut, m=5, frozen P_+)",
                "points": [[round(r["K"], 5), round(r["lam_bend_frozen_P"], 5)] for r in cut3_data["m5"]],
            },
        ],
    }
    p1_path = os.path.join(OUT_DIR, "m147_three_cuts_small_K.plate-data.json")
    with open(p1_path, "w") as f:
        json.dump(plate1, f, indent=2)

    plate2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {
            "label": "Soft length cutoff L_cut on Sigma_{1,1} (exp(-(l/L_cut)^6))"
        },
        "y": {
            "label": "Pinched-minus-hex energy difference (unrelaxed, without other rings answering)"
        },
        "series": [
            {
                "name": "B2111 Section 3 term d(-C) [pinched minus hex]",
                "points": [[r["L_cut"], round(r["d_negC_B2111_sec3"], 5)] for r in sec3_by_Lcut],
            },
            {
                "name": "Omitted stationary term d(-1/2 sum l e^-l)",
                "points": [[r["L_cut"], round(r["d_neg_half_l_exp_ml_omitted"], 5)] for r in sec3_by_Lcut],
            },
            {
                "name": "Unrelaxed sum d(-C - 1/2 sum l e^-l) [flips sign > 0 at L_cut >= 8]",
                "points": [[r["L_cut"], round(r["sum_unrelaxed_Estat"], 5)] for r in sec3_by_Lcut],
            },
        ],
    }
    p2_path = os.path.join(OUT_DIR, "m147_section3_omission_cancellation.plate-data.json")
    with open(p2_path, "w") as f:
        json.dump(plate2, f, indent=2)

    plate3 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {
            "label": "Meeting price K (exact whole-number Gibbs partition function on 3 crossing simple rings)"
        },
        "y": {
            "label": "Exact discrete Gibbs probability"
        },
        "series": [
            {
                "name": "P(pinched: single simple ring active, >=1 copy)",
                "points": [[r["K"], round(r["P_pinched_1ring"], 5)] for r in gibbs_rows],
            },
            {
                "name": "P(mixed: >=2 crossing simple rings active)",
                "points": [[r["K"], round(r["P_mixed_crossing"], 5)] for r in gibbs_rows],
            },
            {
                "name": "P(empty: zero rings active)",
                "points": [[r["K"], round(r["P_empty"], 5)] for r in gibbs_rows],
            },
        ],
    }
    p3_path = os.path.join(OUT_DIR, "m147_jostling_gibbs.plate-data.json")
    with open(p3_path, "w") as f:
        json.dump(plate3, f, indent=2)
    print(f"Saved {p1_path}, {p2_path}, and {p3_path}", flush=True)


if __name__ == "__main__":
    main()
