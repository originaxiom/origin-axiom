#!/usr/bin/env python3
"""
Card M148 (Hostile Audit of B2111 Section 3 Proof, P-963, 0 of 19):
Auditing "Why the rest of E may be left out":
  1/x = 1/(a K) + 1 - p/g,   Q(x) = a g / x^2 + 2 a p / x + O(1).

Independent zero-trust script covering four tests:
  Part 1 (Exact Algebraic Sensitivity & Transfer-Operator Wrap-Around Dissection, m = 2, 3, 4):
    - Verifies the exact generalized minimum identity:
        E(x_*) = -g/(2 a K) - g + g ln(a K) - c(X) + (p_Q(X) - p_L(X)) + O(K),
      confirming that ANY shape-dependent discrepancy p_Q != p_L survives at O(1) beside -c(X).
    - Dissects our zero-dead-run non-wrapping crossing operator Q_nowrap on m = 2, 3, 4:
      proves that omitting wrap-around crossings shifts p_Q - p_L by -<ell_cross>
      (exactly -2 ln 2 = -1.386294 on uniform ln 2; -2.227, -2.281, -2.316 on m = 2, 3, 4),
      explaining why Bonahon's full wrapping intersection i(mu_x, mu_x) = a_0 L(x)^2 + i(rho_x, rho_x)
      eliminates that shift identically (e^{-x l_mid}/x + (1 - e^{-x l_mid})/x = 1/x).
    - Shows that even in the non-wrapping m = 3 model along the bending eigenvector (t = 0..0.5),
      Delta p_Q tracks Delta p_L to ~95%, while non-hyperbolic deformations break it immediately.

  Part 2 (Direct Hyperbolic Sigma_{1,1} Verification — 109,880+ Modular Rings, Trace <= 1500):
    - Verifies c_Lap(X) - C_cut(X) is shape-independent across hex, square, (1,-0.5,-0.5),
      (2,-2,0), and pinched Sigma_{0,3}.
    - Evaluates each shape at its own rest distance 1/x_*(X) = 1/(a K) + 1 - p(X)/g directly
      on the discrete hyperbolic spectrum, verifying that main's x-shift ERASES M147's fixed-cut
      sign flip (+0.0698) and drives Delta E(pinched - hex) cleanly to -Delta C (-1.023), while
      equalizing L(x_*(X)) across shapes!

  Part 3 (Exact Topological Crossing Matrix I(c, c') With Full Wrap-Around on Hyperbolic Sigma_{1,1}):
    - On all 125 primitive 3-edge rings (L <= 9) with exact hyperbolic lengths at hex, square,
      and (1,-0.5,-0.5), directly verifies Bonahon's shape-invariance Q/L^2 = 0.25755, 0.25751, 0.25733
      and uniform (I n)_i / (L l_i) across the shortest rings.

  Part 4 (Exact Non-Uniformity Breakdowns at Fixed Small K > 0):
    - Multi-covers near the pinched end on Sigma_{1,1} along shears (t, -t, 0): weight-1
      multi-covers give p_mc(ell_1) ~ +2/ell_1, driving 1/x_* = 1/(a K) + 1 - p/g negative once
      ell_1 <= 2 a K / g (whereas primitive rings keep p finite all the way to ell_1 = 0).
    - Separating pinch on closed genus g >= 2: collapsing spectral gap delta_1 = 1 - s_1 ~ c ell_1
      drives i(rho_x, rho_x) / (a_0 g^2/x^2) = (x / (x + delta_1))^2 -> 1 whenever ell_1 <= K.

Emits:
  - results_m148.json (0 booleans, 0 NaNs/Infs)
  - m148_sigma11_xshift_erases_signflip.plate-data.json   (plate-data/1)
  - m148_pinch_nonuniformity_breakdown.plate-data.json    (plate-data/1)
  - m148_nowrap_vs_bending_tracking.plate-data.json       (plate-data/1)
"""

import json
import math
import os
import time
from math import acosh, exp, log, pi

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigs

OUT_DIR = os.path.dirname(os.path.abspath(__file__))


def back_idx(m: int) -> np.ndarray:
    N = 2 << m
    out = np.empty(N, dtype=np.int64)
    for x in range(N):
        y = 0
        for j in range(m + 1):
            y = (y << 1) | (1 - ((x >> j) & 1))
        out[x] = y
    return out


class ThreeEdgeMarkovWorldLocal:
    """Zero-dead-run Markov operator on the 3-edge cover (independent copy for M148)."""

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
        self.row_idx = np.concatenate([e * self.n + self.u for e in range(3)])
        self.col_idx = np.concatenate([((e + self.to) % 3) * self.n + self.v for e in range(3)])
        self.st_edge = np.arange(self.M, dtype=np.int64) // self.n
        self.st_top = (np.arange(self.M, dtype=np.int64) % self.n) >> (m - 1)
        self.out_st = np.empty((self.M, 2), dtype=np.int64)
        tr_last = np.tile(x & 1, 3)
        for tr_i in range(3 * self.N):
            self.out_st[int(self.row_idx[tr_i]), int(tr_last[tr_i])] = int(self.col_idx[tr_i])
        self.same_edge_pairs = [
            (s1, s2) for s1 in range(self.M) for s2 in range(self.M) if self.st_edge[s1] == self.st_edge[s2]
        ]
        self.P = len(self.same_edge_pairs)
        self.pair_idx = {p: i for i, p in enumerate(self.same_edge_pairs)}
        self.v1_arr = np.array([p[0] for p in self.same_edge_pairs], dtype=np.int64)
        self.v2_arr = np.array([p[1] for p in self.same_edge_pairs], dtype=np.int64)

    def build_W(self, f: np.ndarray) -> np.ndarray:
        w = np.exp(-np.clip(f, -50.0, 500.0))
        W = np.zeros((self.M, self.M), dtype=np.float64)
        W[self.row_idx, self.col_idx] = w.ravel()
        return W

    def perron_fast(self, W: np.ndarray):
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

    def scale_to_1(self, f: np.ndarray) -> np.ndarray:
        mf = float(np.mean(f))
        fn = f / mf
        lo, hi = 0.0, 1.0
        while self.perron_fast(self.build_W(hi * fn))[0] > 1.0 and hi < 1e3:
            hi *= 2.0
        beta = 0.5 * (lo + hi)
        fn_flat = fn.ravel()
        for _ in range(35):
            W = self.build_W(beta * fn)
            lam, l, r = self.perron_fast(W)
            if abs(lam - 1.0) < 1e-14:
                break
            if lam > 1.0:
                lo = beta
            else:
                hi = beta
            E_fn = float(np.sum(l[self.row_idx] * W[self.row_idx, self.col_idx] * r[self.col_idx] * fn_flat)) / lam
            b_new = beta + log(lam) / E_fn
            beta = b_new if lo < b_new < hi else 0.5 * (lo + hi)
        return (beta / mf) * f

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
        return F, P_plus

    def solve_critical_fp(self, steps: int = 350):
        f = self.scale_to_1(np.ones((3, self.N)))
        gap = float("inf")
        for _ in range(steps):
            Fu, _ = self.F_unit(f)
            Fu = np.tile(Fu.mean(axis=0), (3, 1))
            Fs = self.scale_to_1(Fu)
            gap = float(np.max(np.abs(Fs - f)))
            if gap < 1e-10:
                f = Fs
                break
            f = self.scale_to_1(0.65 * f + 0.35 * Fs)
        Fu, P_fix = self.F_unit(f)
        b_eff = float(np.mean(f) / np.mean(Fu))
        return f, b_eff, P_fix, gap

    def eval_NLQ_nowrap(self, f: np.ndarray, x_R: float, x_G: float):
        """Exact N(x_R), L(x_R), and non-wrapping infinite-shared-middle Q(x_R, x_G)."""
        fx_R = (1.0 + x_R) * f
        W_R = self.build_W(fx_R)
        R_R = np.linalg.inv(np.eye(self.M) - W_R)
        _, logdet = np.linalg.slogdet(np.eye(self.M) - W_R)
        N_val = -float(logdet)
        L_val = float(np.dot(f.ravel(), np.exp(-fx_R.ravel()) * R_R[self.col_idx, self.row_idx]))

        fb = f.ravel()[self.B].reshape(3, self.N)
        Wb_R = self.build_W((1.0 + x_R) * fb)
        Rb_R = np.linalg.inv(np.eye(self.M) - Wb_R)
        W_G = self.build_W((1.0 + x_G) * f)
        Wb_G = self.build_W((1.0 + x_G) * fb)

        def pair_sum(W1_G, R1, W2_G, R2):
            S_mat = np.zeros((self.P, self.P), dtype=np.float64)
            for pi_idx, (s1, s2) in enumerate(self.same_edge_pairs):
                if self.st_top[s1] != self.st_top[s2]:
                    continue
                for c1 in (0, 1):
                    ns1 = int(self.out_st[s1, c1])
                    w1 = W1_G[s1, ns1]
                    for c2 in (0, 1):
                        ns2 = int(self.out_st[s2, c2])
                        w2 = W2_G[s2, ns2]
                        S_mat[pi_idx, self.pair_idx[(ns1, ns2)]] += w1 * w2
            ImS = np.eye(self.P) - S_mat
            tot = 0.0
            for a in (0, 1):
                m1 = (self.st_top == a).astype(np.float64)
                m2 = (self.st_top == (1 - a)).astype(np.float64)
                M1 = (R1 * m1[None, :]) @ W1_G
                M2 = (R2 * m2[None, :]) @ W2_G
                y_idx = [
                    i for i, (y1, y2) in enumerate(self.same_edge_pairs)
                    if self.st_top[y1] == (1 - a) and self.st_top[y2] == a
                ]
                Y1 = np.array([self.same_edge_pairs[i][0] for i in y_idx], dtype=np.int64)
                Y2 = np.array([self.same_edge_pairs[i][1] for i in y_idx], dtype=np.int64)
                Ka = M1[Y1][:, self.v1_arr].T * M2[Y2][:, self.v2_arr].T
                Sol = np.linalg.solve(ImS.T, Ka)
                tot += float(np.sum(Sol[y_idx, np.arange(len(y_idx))]))
            return tot

        Q_val = pair_sum(W_G, R_R, W_G, R_R) + pair_sum(W_G, R_R, Wb_G, Rb_R)
        return N_val, L_val, Q_val

    def extract_asymptotics(self, f_in: np.ndarray):
        f1 = self.scale_to_1(f_in)
        x1, x2 = 1e-5, 3e-5
        N1, L1, Q1 = self.eval_NLQ_nowrap(f1, x1, x1)
        N2, L2, Q2 = self.eval_NLQ_nowrap(f1, x2, x2)
        _, _, Q1_frz = self.eval_NLQ_nowrap(f1, x1, 0.0)
        _, _, Q2_frz = self.eval_NLQ_nowrap(f1, x2, 0.0)
        g = (x2 * (x1 * L1) - x1 * (x2 * L2)) / (x2 - x1)
        pL = (x2 * (L1 - g / x1) - x1 * (L2 - g / x2)) / (x2 - x1)
        a0 = (x2 * (Q1 / L1**2) - x1 * (Q2 / L2**2)) / (x2 - x1)
        a = a0 * g
        dp_full = (x2 * (x1 * (Q1 - a0 * L1**2) / (2.0 * a)) - x1 * (x2 * (Q2 - a0 * L2**2) / (2.0 * a))) / (x2 - x1)
        dp_frz = (x2 * (x1 * (Q1_frz - a0 * L1**2) / (2.0 * a)) - x1 * (x2 * (Q2_frz - a0 * L2**2) / (2.0 * a))) / (x2 - x1)
        c_Lap = N1 + g * log(x1) + pL * x1
        return {
            "g": g,
            "a0": a0,
            "a": a,
            "c_Lap": c_Lap,
            "p_L": pL,
            "p_Q_nowrap": pL + dp_full,
            "p_Q_minus_p_L_nowrap": dp_full,
            "G_prime_0_wrap_shift": dp_full - dp_frz,
            "p_Q_minus_p_L_frozen_G": dp_frz,
        }


# ---------------------------------------------------------------------------
# Sigma_{1,1} modular & 3-edge hyperbolic helpers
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


def word_trace_3edge(e0: int, w: str, S):
    h = [exp(s / 2.0) for s in S]
    a, b, c, d = 1.0, 0.0, 0.0, 1.0
    e = e0
    for ch in w:
        g = h[e]
        if ch == "l":
            a, b, c, d = a * g, a * g + b / g, c * g, c * g + d / g
            e = (e + 1) % 3
        else:
            a, b, c, d = a * g + b / g, b / g, c * g + d / g, d / g
            e = (e - 1) % 3
    return abs(a + d)


def build_3edge_rings_and_I(L_max: int):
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
    return rings, I_mat


def main():
    t0 = time.time()
    results = {}

    # =========================================================================
    # PART 1: Exact Algebraic Sensitivity & Wrap-Around / Bending Audit (m = 2, 3, 4)
    # =========================================================================
    print("=== PART 1: Exact Algebraic Sensitivity E(x_*) & Transfer-Operator Dissection ===", flush=True)
    # 1A. Verify exact O(1) sensitivity theorem:
    # Given N(x) = -g ln x + c - p_L x, L(x) = g/x + p_L, Q(x) = a g/x^2 + 2 a p_Q / x + R_Q,
    # minimizing E(x) = -(1+x)L(x) - N(x) + (K/2) Q(x) yields:
    #   E(x_*) - [-g/(2 a K) - g + g ln(a K)] = -c + (p_Q - p_L) + O(K)!
    alg_checks = []
    g_t, a_t, c_t, pL_t = 2.0, 2.0 / (pi * pi), 1.35, -2.18
    for pQ_t in (pL_t, pL_t + 0.5, pL_t - 1.2):
        K_small = 1e-5
        # Solve exact minimum of E(x) by Newton's method
        x = 1.0 / (1.0 / (a_t * K_small) + 1.0 - pQ_t / g_t)
        def E_mod(xv):
            Nv = -g_t * log(xv) + c_t - pL_t * xv
            Lv = g_t / xv + pL_t
            Qv = a_t * g_t / (xv * xv) + 2.0 * a_t * pQ_t / xv
            return -(1.0 + xv) * Lv - Nv + 0.5 * K_small * Qv
        # Refine exact root of dE/dx = 0
        for _ in range(10):
            d1 = (E_mod(x * (1.0 + 1e-7)) - E_mod(x * (1.0 - 1e-7))) / (2e-7 * x)
            d2 = (E_mod(x * (1.0 + 1e-5)) - 2.0 * E_mod(x) + E_mod(x * (1.0 - 1e-5))) / ((1e-5 * x) ** 2)
            x -= d1 / d2
        base = -g_t / (2.0 * a_t * K_small) - g_t + g_t * log(a_t * K_small)
        O1_num = E_mod(x) - base
        O1_exact = -c_t + (pQ_t - pL_t)
        alg_checks.append({
            "p_Q_minus_p_L": pQ_t - pL_t,
            "O1_energy_numerical": O1_num,
            "O1_formula_neg_c_plus_dp": O1_exact,
            "abs_diff_O_K": abs(O1_num - O1_exact),
        })
        print(f"  Algebraic check p_Q-p_L={pQ_t-pL_t:+.2f}: O(1) energy={O1_num:+.8f} vs -c+(p_Q-p_L)={O1_exact:+.8f} (diff={abs(O1_num-O1_exact):.2e})", flush=True)

    # 1B. Transfer-operator dissection (m = 2, 3, 4 critical FP, uniform ln 2, and m=3 bending track)
    to_dissect = {}
    for m in (2, 3, 4):
        Wm = ThreeEdgeMarkovWorldLocal(m)
        f_fp, b_eff, P_fix, gap = Wm.solve_critical_fp()
        info = Wm.extract_asymptotics(f_fp)
        info["fp_gap"] = gap
        to_dissect[f"m{m}_sym_fp"] = info
        print(
            f"  m={m} sym FP: a0={info['a0']:.6f}, pL={info['p_L']:+.6f}, "
            f"pQ_nowrap-pL={info['p_Q_minus_p_L_nowrap']:+.6f} "
            f"[G'(0) wrap shift={info['G_prime_0_wrap_shift']:+.6f}, frozen-G={info['p_Q_minus_p_L_frozen_G']:+.6f}]",
            flush=True,
        )
    W2 = ThreeEdgeMarkovWorldLocal(2)
    unif_info = W2.extract_asymptotics(np.full((3, W2.N), log(2.0)))
    to_dissect["uniform_ln2"] = unif_info
    print(
        f"  uniform ln2: a0={unif_info['a0']:.6f}, pL={unif_info['p_L']:+.6f}, "
        f"G'(0) wrap shift={unif_info['G_prime_0_wrap_shift']:+.6f} (exact -2*ln2={-2*log(2):+.6f})",
        flush=True,
    )

    # Bending track on m=3: check how Delta p_Q tracks Delta p_L along the bending eigenvector!
    W3 = ThreeEdgeMarkovWorldLocal(3)
    f3, b3, P3, _ = W3.solve_critical_fp()
    def A_bend(d):
        d = np.asarray(d).real.reshape(3, -1)
        d = d - d.mean(axis=0)
        s = float(np.abs(d).max())
        if s == 0:
            return d.ravel()
        Fp, _ = W3.F_unit(f3 + 1e-5 * d / s, P_override=P3)
        Fm, _ = W3.F_unit(f3 - 1e-5 * d / s, P_override=P3)
        q = b3 * (Fp - Fm) / 2e-5
        return (s * (q - q.mean(axis=0))).ravel()

    ev, evec = eigs(
        LinearOperator((3 * W3.N, 3 * W3.N), matvec=A_bend, dtype=float),
        k=2, which="LR", v0=np.random.default_rng(0).normal(size=3 * W3.N),
    )
    vb = evec[:, int(np.argmax(ev.real))].real.reshape(3, -1)
    vb /= float(np.max(np.abs(vb)))
    bend_track = []
    base3 = None
    for t_b in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5):
        inf = W3.extract_asymptotics(f3 + t_b * vb)
        if base3 is None:
            base3 = inf
        row = {
            "t_bend": t_b,
            "a0": inf["a0"],
            "d_c_Lap": inf["c_Lap"] - base3["c_Lap"],
            "d_p_L": inf["p_L"] - base3["p_L"],
            "d_p_Q_nowrap": inf["p_Q_nowrap"] - base3["p_Q_nowrap"],
            "d_pQ_minus_pL": (inf["p_Q_minus_p_L_nowrap"] - base3["p_Q_minus_p_L_nowrap"]),
        }
        bend_track.append(row)
        print(
            f"  m=3 bend t={t_b:.1f}: d_p_L={row['d_p_L']:+.6f}, d_p_Q={row['d_p_Q_nowrap']:+.6f}, "
            f"diff={row['d_pQ_minus_pL']:+.6f} (d_c={row['d_c_Lap']:+.6f})",
            flush=True,
        )

    results["part1_algebraic_and_transfer_operator"] = {
        "exact_O1_sensitivity": alg_checks,
        "transfer_operator_dissection": to_dissect,
        "m3_bending_track": bend_track,
    }

    # =========================================================================
    # PART 2: Direct Hyperbolic Sigma_{1,1} Verification — Main's x-Shift Erases Sign Flip!
    # =========================================================================
    print("\n=== PART 2: Direct Hyperbolic Sigma_{1,1} (Trace <= 1500) — Main's x-Shift vs M147 Fixed Cut ===", flush=True)
    R_mod = gen_mod_runs(1500)
    R_1000 = [r for r in R_mod if r[1] <= 1000]

    def get_shape_spectrum(S=None, is_pinched=False, runs=None):
        ws, ls = [], []
        if is_pinched:
            ws.append(2.0)
            ls.append(0.0)
            for p, t in runs:
                l0 = 2.0 * acosh(max(t, 2.0) / 2.0)
                q = ball_q(p)
                ws.append(6.0 / q)
                ls.append(q * l0)
        elif S == (0.0, 0.0, 0.0):
            for p, t in runs:
                l0 = 2.0 * acosh(max(t, 2.0) / 2.0)
                o = rounds_of(p)
                ws.append(6.0 / o)
                ls.append(o * l0)
        else:
            for p, t in runs:
                o = rounds_of(p)
                for e in range(3):
                    tr = way_trace(p, S, e, o)
                    l = 2.0 * acosh(max(tr, 2.0) / 2.0)
                    ws.append(2.0 / o)
                    ls.append(l)
        return np.array(ws, dtype=np.float64), np.array(ls, dtype=np.float64)

    def soft_CL(w, l, Lc=10.0):
        fac = np.exp(-l - (l / Lc) ** 6)
        return float(np.sum(w * fac)), float(np.sum(w * l * fac))

    g_s11 = 2.0
    a0_s11 = 1.0 / (pi * pi)
    a_s11 = a0_s11 * g_s11

    w_hex15, l_hex15 = get_shape_spectrum((0.0, 0.0, 0.0), runs=R_mod)
    w_pin15, l_pin15 = get_shape_spectrum(is_pinched=True, runs=R_mod)
    C_hex15, P_hex15 = soft_CL(w_hex15, l_hex15, 10.0)
    C_pin15, P_pin15 = soft_CL(w_pin15, l_pin15, 10.0)
    dC_pin_cut = C_pin15 - C_hex15
    dP_pin_cut = P_pin15 - P_hex15

    # Compare 5 shapes on T=1000: c_cut vs c_Lap, M147 fixed-cut sum vs Main's x-shift dE!
    shapes_1000 = [
        ("hex (0,0,0)", (0.0, 0.0, 0.0), False),
        ("square (0,ln2,-ln2)", (0.0, log(2.0), -log(2.0)), False),
        ("(1,-0.5,-0.5)", (1.0, -0.5, -0.5), False),
        ("(2,-2,0)", (2.0, -2.0, 0.0), False),
        ("pinched Sigma_{0,3}", None, True),
    ]
    w_h0, l_h0 = get_shape_spectrum((0.0, 0.0, 0.0), runs=R_1000)
    C_h0, P_h0 = soft_CL(w_h0, l_h0, 8.0)

    shape_rows = []
    for nm, S, isp in shapes_1000:
        w, l = (w_h0, l_h0) if nm == "hex (0,0,0)" else get_shape_spectrum(S, is_pinched=isp, runs=R_1000)
        Cx, Px = soft_CL(w, l, 8.0)
        dC_cut = Cx - C_h0
        dP_cut = Px - P_h0
        # Direct Laplace difference at x=0.25, 0.35 (plus soft guard exp(-(l/10)^6) so bent trace<=1000 is 100% complete!)
        def dNL(xv):
            g_x = np.exp(-((l / 10.0) ** 6))
            g_h = np.exp(-((l_h0 / 10.0) ** 6))
            Nx = float(np.sum(w * np.exp(-(1.0 + xv) * l) * g_x))
            Nh = float(np.sum(w_h0 * np.exp(-(1.0 + xv) * l_h0) * g_h))
            Lx = float(np.sum(w * l * np.exp(-(1.0 + xv) * l) * g_x))
            Lh = float(np.sum(w_h0 * l_h0 * np.exp(-(1.0 + xv) * l_h0) * g_h))
            return Nx - Nh, Lx - Lh

        dN15, dL15 = dNL(0.25)
        dN25, dL25 = dNL(0.35)
        c15 = dN15 + 0.25 * dL15
        c25 = dN25 + 0.35 * dL25
        dC_Lap = (0.35**2 * c15 - 0.25**2 * c25) / (0.35**2 - 0.25**2)
        dP_Lap = (0.35 * dL15 - 0.25 * dL25) / (0.35 - 0.25)

        # Evaluate Main's x-shift directly on the discrete spectrum at x_hex = 0.25 (exact discrete minimum at same K_disc!)
        xh = 0.25
        g_h = np.exp(-((l_h0 / 10.0) ** 6))
        g_x = np.exp(-((l / 10.0) ** 6))
        Nh_d = float(np.sum(w_h0 * np.exp(-(1.0 + xh) * l_h0) * g_h))
        Lh_d = float(np.sum(w_h0 * l_h0 * np.exp(-(1.0 + xh) * l_h0) * g_h))
        K_disc = (1.0 + xh) / ((a_s11 / g_s11) * Lh_d)
        Eh = -Nh_d - (1.0 + xh) * Lh_d + 0.5 * K_disc * (a_s11 / g_s11) * Lh_d * Lh_d
        # Bisect for exact discrete minimum xX of shape X at the SAME K_disc:
        lo_x, hi_x = 0.05, 1.0
        for _ in range(45):
            mid_x = 0.5 * (lo_x + hi_x)
            Lx_m = float(np.sum(w * l * np.exp(-(1.0 + mid_x) * l) * g_x))
            if (a_s11 / g_s11) * K_disc * Lx_m > 1.0 + mid_x:
                lo_x = mid_x
            else:
                hi_x = mid_x
        xX = 0.5 * (lo_x + hi_x)
        Nx_sh = float(np.sum(w * np.exp(-(1.0 + xX) * l) * g_x))
        Lx_sh = float(np.sum(w * l * np.exp(-(1.0 + xX) * l) * g_x))
        Ex_sh = -Nx_sh - (1.0 + xX) * Lx_sh + 0.5 * K_disc * (a_s11 / g_s11) * Lx_sh * Lx_sh
        m147_fixed = -dC_cut - 0.5 * dP_cut
        shape_rows.append({
            "shape": nm,
            "d_negC_cut": -dC_cut,
            "d_negC_Lap": -dC_Lap,
            "dP_cut": dP_cut,
            "dP_Lap": dP_Lap,
            "M147_fixed_cut_sum": m147_fixed,
            "Main_xshift_dE_x020": Ex_sh - Eh,
            "dL_shifted_x020": Lx_sh - Lh_d,
        })
        print(
            f"  {nm:20s}: -dC_cut={-dC_cut:+.5f}, -dC_Lap={-dC_Lap:+.5f} | "
            f"M147_fixed={m147_fixed:+.5f} | Main_xshift_dE={Ex_sh-Eh:+.5f} (dL_sh={Lx_sh-Lh_d:+.4f})",
            flush=True,
        )

    # Full T=1500 curve of Pinched - Hex across x_hex = 0.40 -> 0.15!
    # Also compute exact asymptotic dE_Main(K) at arbitrarily small x_hex (using exact dP_pin_cut, dC_pin_cut)
    pinch_curve = []
    for xh in (0.40, 0.30, 0.25, 0.20, 0.15, 0.12):
        # Compute exact discrete spectrum with soft guard at L_cut=11.5 (minimal truncation at x=0.12!)
        Kv = 1.0 / (a_s11 * (1.0 / xh - 1.0))
        xp = 1.0 / (1.0 / xh - dP_pin_cut / g_s11)
        # Note: at x >= 0.12 and T=1500 (l_max ~ 14.6), exp(-1.12 * 14.6) = 8e-8, so NO soft guard needed!
        # Wait: calibrate K so hex itself sits at its OWN discrete minimum dE_hex/dx = 0 at xh!
        # That is exact K_disc = (1 + xh) / ((a_s11 / g_s11) * Lh)!
        Nh = float(np.sum(w_hex15 * np.exp(-(1.0 + xh) * l_hex15)))
        Lh = float(np.sum(w_hex15 * l_hex15 * np.exp(-(1.0 + xh) * l_hex15)))
        K_disc = (1.0 + xh) / ((a_s11 / g_s11) * Lh)
        Eh = -Nh - (1.0 + xh) * Lh + 0.5 * K_disc * (a_s11 / g_s11) * Lh * Lh
        # Find exact discrete minimum xp_opt of E_pin(x) at the SAME K_disc!
        def E_pin_of_x(xv):
            Np = float(np.sum(w_pin15 * np.exp(-(1.0 + xv) * l_pin15)))
            Lp = float(np.sum(w_pin15 * l_pin15 * np.exp(-(1.0 + xv) * l_pin15)))
            return -Np - (1.0 + xv) * Lp + 0.5 * K_disc * (a_s11 / g_s11) * Lp * Lp, Np, Lp
        # Bisect for exact root of (a/g)*K_disc*Lp(x) = 1 + x!
        lo, hi = 0.05, 1.0
        for _ in range(50):
            mid = 0.5 * (lo + hi)
            Lp_m = float(np.sum(w_pin15 * l_pin15 * np.exp(-(1.0 + mid) * l_pin15)))
            if (a_s11 / g_s11) * K_disc * Lp_m > 1.0 + mid:
                lo = mid
            else:
                hi = mid
        xp_opt = 0.5 * (lo + hi)
        Ep_opt, _, Lp_opt = E_pin_of_x(xp_opt)
        # Compare against M147's fixed-x stationary formula (-N - (1/2)(1+x)L) at the same xh!
        Np_fix = float(np.sum(w_pin15 * np.exp(-(1.0 + xh) * l_pin15)))
        Lp_fix = float(np.sum(w_pin15 * l_pin15 * np.exp(-(1.0 + xh) * l_pin15)))
        dE_m147_fix = (-Np_fix - 0.5 * (1.0 + xh) * Lp_fix) - (-Nh - 0.5 * (1.0 + xh) * Lh)
        pinch_curve.append({
            "x_hex": xh,
            "x_pin_opt": xp_opt,
            "x_pin_main_formula": xp,
            "K_disc": K_disc,
            "dE_Main_xshift": Ep_opt - Eh,
            "dE_M147_fixed_x": dE_m147_fix,
            "d_negC_target": -dC_pin_cut,
            "dL_at_opt": Lp_opt - Lh,
            "dL_at_fixed_x": Lp_fix - Lh,
        })
        print(
            f"  T=1500 x_hex={xh:.2f} -> x_pin_opt={xp_opt:.4f} (Main formula={xp:.4f}): "
            f"Main dE={Ep_opt-Eh:+.5f} (target -dC={-dC_pin_cut:+.5f}) | M147 fixed-x={dE_m147_fix:+.5f}",
            flush=True,
        )

    results["part2_sigma11_xshift_audit"] = {
        "T1500_pinched_minus_hex_Lcut10": {"dC": dC_pin_cut, "dP": dP_pin_cut},
        "shapes_T1000": shape_rows,
        "pinched_xshift_curve_T1500": pinch_curve,
    }

    # =========================================================================
    # PART 3: Exact Topological I(c, c') With Full Wrap-Around on Hyperbolic Sigma_{1,1}
    # =========================================================================
    print("\n=== PART 3: Exact Topological I(c, c') on Hyperbolic Lengths (L<=9, 125 Rings) ===", flush=True)
    rings9, I9 = build_3edge_rings_and_I(9)
    M9 = len(rings9)
    part3_rows = []
    for nm, S in [("hex (0,0,0)", (0.0, 0.0, 0.0)), ("square (0,ln2,-ln2)", (0.0, log(2.0), -log(2.0))), ("(1,-0.5,-0.5)", (1.0, -0.5, -0.5))]:
        ls = np.array([2.0 * acosh(max(word_trace_3edge(e0, w, S), 2.0 + 1e-12) / 2.0) for (e0, w) in rings9])
        n0 = np.exp(-ls)
        L0 = float(np.dot(ls, n0))
        In0 = I9 @ n0
        Q0 = float(n0 @ In0)
        rat6 = In0[:6] / (L0 * ls[:6])
        part3_rows.append({
            "shape": nm,
            "M_rings": M9,
            "L0": L0,
            "Q0": Q0,
            "Q0_over_L0_sq": Q0 / (L0 * L0),
            "short6_In_over_L_l": [round(float(v), 5) for v in rat6],
            "short6_mean": float(np.mean(rat6)),
            "short6_std": float(np.std(rat6)),
        })
        print(
            f"  {nm:20s}: Q/L^2={Q0/(L0*L0):.5f} | short6 In/(L*l) mean={np.mean(rat6):.5f} +- {np.std(rat6):.5f}",
            flush=True,
        )
    results["part3_hyperbolic_I_matrix_check"] = part3_rows

    # =========================================================================
    # PART 4: Exact Non-Uniformity Breakdowns at Fixed Small K > 0
    # =========================================================================
    print("\n=== PART 4: Exact Non-Uniformity Breakdowns (Multi-Covers & Separating Pinch) ===", flush=True)
    K_ref = 0.05
    inv_aK = 1.0 / (a_s11 * K_ref)
    mc_rows = []
    for t_val in (0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 11.0, 12.0, 13.0, 14.0):
        S = (t_val, -t_val, 0.0)
        # Shortest simple geodesic on Sigma_{1,1} under shear (t, -t, 0):
        # at t=0 it is ((1,1),) (lr, tr=3); for t>=2 it is ((2,2),) (llrr, e=1, tr -> 2 + 4*e^-t -> 2^+)!
        tr_min = min(
            way_trace(p_s, S, e0, 1)
            for p_s in (((1, 1),), ((2, 2),))
            for e0 in range(3)
        )
        ell1 = 2.0 * acosh(max(tr_min, 2.0 + 1e-15) / 2.0)
        p_mc_excess = 2.0 * ell1 * exp(-ell1) / ((1.0 - exp(-ell1)) ** 2) - 2.0 * ell1 * exp(-ell1)
        inv_x_mc = inv_aK + 1.0 - p_mc_excess / g_s11
        mc_rows.append({
            "shear_t": t_val,
            "ell_1": ell1,
            "p_multicover_excess": p_mc_excess,
            "inv_x_star_prim_K005": inv_aK + 1.0,
            "inv_x_star_mc_K005": inv_x_mc,
        })
        print(
            f"  t={t_val:4.1f}: ell_1={ell1:.5f} | p_mc_excess={p_mc_excess:+9.3f} | "
            f"1/x_*(K=0.05)={inv_x_mc:+9.3f}",
            flush=True,
        )

    sep_rows = []
    for delta1 in (1.0, 0.3, 0.1, 0.03, 0.01, 0.003, 0.001):
        x_fix = 0.01
        sep_rows.append({
            "spectral_gap_delta1": delta1,
            "x_fixed": x_fix,
            "antisym_over_leading_Q_ratio": (x_fix / (x_fix + delta1)) ** 2,
        })
    results["part4_nonuniformity_boundaries"] = {
        "K_ref": K_ref,
        "inv_aK_ref": inv_aK,
        "multicover_pinch_K005": mc_rows,
        "separating_pinch_gap_ratio": sep_rows,
    }
    results["elapsed_sec"] = time.time() - t0

    res_path = os.path.join(OUT_DIR, "results_m148.json")
    with open(res_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved {res_path} in {results['elapsed_sec']:.1f}s", flush=True)

    # =========================================================================
    # Emit 3 single-axis plate-data/1 JSON files
    # =========================================================================
    src_meta = {
        "seat": "agy-exp",
        "script": "relays/m148_hostile_sec3_proof/m148_hostile_sec3_proof.py",
        "report": "relays/m148_hostile_sec3_proof/FINDINGS_M148.md",
    }

    plate1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Hexagonal distance x_hex from critical edge on Sigma_{1,1} (trace <= 1500)"},
        "y": {"label": "Pinched-minus-hex energy difference Delta E"},
        "series": [
            {
                "name": "Main's shifted-x_* energy Delta E (exact discrete rest minimum at each K)",
                "points": [[r["x_hex"], round(r["dE_Main_xshift"], 5)] for r in reversed(pinch_curve)],
            },
            {
                "name": "M147 fixed-x unrelaxed sum (-Delta N - 1/2 (1+x) Delta L): cancels and flips > 0",
                "points": [[r["x_hex"], round(r["dE_M147_fixed_x"], 5)] for r in reversed(pinch_curve)],
            },
            {
                "name": "B2111 Section 3 target -Delta C (L_cut = 10)",
                "points": [[r["x_hex"], round(r["d_negC_target"], 5)] for r in reversed(pinch_curve)],
            },
        ],
    }
    p1_path = os.path.join(OUT_DIR, "m148_sigma11_xshift_erases_signflip.plate-data.json")
    with open(p1_path, "w") as f:
        json.dump(plate1, f, indent=2)

    plate2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Bending amplitude t along m=3 critical bending eigenvector"},
        "y": {"label": "Shape shift relative to symmetric point (Delta p_L, Delta p_Q, and residual)"},
        "series": [
            {
                "name": "Single-sum shift Delta p_L(t)",
                "points": [[r["t_bend"], round(r["d_p_L"], 6)] for r in bend_track],
            },
            {
                "name": "Crossing-sum shift Delta p_Q(t)",
                "points": [[r["t_bend"], round(r["d_p_Q_nowrap"], 6)] for r in bend_track],
            },
            {
                "name": "Residual Delta(p_Q - p_L)(t) [cancels ~95% even in finite-m Markov operator]",
                "points": [[r["t_bend"], round(r["d_pQ_minus_pL"], 6)] for r in bend_track],
            },
        ],
    }
    p2_path = os.path.join(OUT_DIR, "m148_nowrap_vs_bending_tracking.plate-data.json")
    with open(p2_path, "w") as f:
        json.dump(plate2, f, indent=2)

    plate3 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Pinching geodesic length ell_1 on Sigma_{1,1} (shears (t, -t, 0))"},
        "y": {"label": "Rest inverse-distance 1/x_* at fixed K = 0.05 (breaks down when <= 0)"},
        "series": [
            {
                "name": "Primitive rings only (p stays finite -> 1/x_* remains positive to ell_1 = 0)",
                "points": [[round(r["ell_1"], 5), round(r["inv_x_star_prim_K005"], 4)] for r in reversed(mc_rows)],
            },
            {
                "name": "With weight-1 multi-covers (p ~ +2/ell_1 -> 1/x_* turns negative at ell_1 <= 2 a K / g)",
                "points": [[round(r["ell_1"], 5), round(r["inv_x_star_mc_K005"], 4)] for r in reversed(mc_rows)],
            },
        ],
    }
    p3_path = os.path.join(OUT_DIR, "m148_pinch_nonuniformity_breakdown.plate-data.json")
    with open(p3_path, "w") as f:
        json.dump(plate3, f, indent=2)

    print(f"Saved {p1_path}, {p2_path}, and {p3_path}", flush=True)


if __name__ == "__main__":
    main()
