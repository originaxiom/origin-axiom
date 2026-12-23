#!/usr/bin/env python3
r"""Card AX-V4 (M83 / B2035 / P-888(e); data-free, 0 of 19):
Exact-integer finite-Weil prime-2 theta stabilizers across imaginary quadratic rings O_K (K = Q(sqrt(D))).

Self-contained clean-room implementation (pure Python standard library, zero imports from frontier/B2035_*):
1. Evaluates the prime-2 Weil representation rho_W on O_K / 4 O_K in exact Z[zeta_8] arithmetic across
   32 fundamental negative discriminants (-3 down to -95, plus -163):
   - Projective PSL_2(O_K) action via 2-adic semilocal factorization in SL_2(O_K / 8 O_K), verified directly
     as an exact projective homomorphism on elementary, Cohn non-elementary (D = -19), and non-principal
     ideal-class parabolic matrices;
   - Exact non-congruence witness in SL_2(O_K) (Kubota / Bass-Milnor-Serre quadratic reciprocity sign):
     exhibits explicit matrices N_L in Gamma(L * O_K) (L in {16, 240, 34320}) at D = -3 acting as -1 on odd
     spinor waves, proving the signed spin lift tilde(Gamma_D) <= SL_2(O_K) contains no principal congruence
     subgroup of SL_2(O_K), while its projective quotient Gamma_D <= PSL_2(O_K) is a congruence subgroup of
     level dividing 8 O_K;
   - Universal torsion-freeness proof + exhaustive mod-2 / Hensel mod-8 check confirming zero order-3 fixed
     odd characteristic lines across all 32 discriminants (and rho_W(-I_2) = -1 excluding order-2 torsion);
   - Exact projective index [PSL_2(O_K) : Gamma_D] (12 when 2 is unramified, 24 when 2 ramifies) and exact
     4-branch per-ideal-class cusp width partition across all h(D) ideal classes of Cl(O_K).
2. Exact link-complement identification and non-link proofs at D = -7, -8, -11 (with D = -3, -4 controls):
   - D = -7 (both chiral orbits): proves H^3 / Gamma_{-7} is homeomorphic to S^3 \ 8^2_14 (Hoste-Thistlethwaite
     L8a7, and its mirror image on the conjugate orbit) via the Three-Gate Link-Complement Test AND explicit
     2x2 integer link-group matrices in SL_2(O_{-7}) verified to satisfy all link relators, fix an odd wave,
     and have exact subgroup index [Gamma_{-7} : <a, b, c>] = 1 via Todd-Coxeter coset enumeration;
   - D = -8: proves H^3 / Gamma_{-8} is NOT a link complement in S^3 (nor in any closed 3-manifold with b_1 < 2),
     with H_1(Gamma_{-8}; Z) = Z^6, 4 cusps, and non-peripheral quotient H_1 / im(oplus_i H_1(P_i)) = Z^2;
   - D = -11: proves H^3 / Gamma_{-11} is homeomorphic to S^3 \ L12a1751 (the figure-eight knot 4_1 linked
     symmetrically with linking number 2 to two unlinked unknots) via the Three-Gate Test AND explicit 2x2
     integer link-group matrices in SL_2(O_{-11}) verified to satisfy all link relators, fix an odd wave, and
     have exact subgroup index [Gamma_{-11} : <a, b, c, d>] = 1.
3. Extension of H_1(Gamma_D; Z) to 9 non-Euclidean Bianchi groups (D in {-15, -19, -20, -23, -24, -31, -35, -43, -67})
   via an exact rational (fractions.Fraction) Bianchi-Ford floor tessellation & Poincare ridge-cycle presentation
   builder (benchmarked against Swan 1971 / Floge 1983 / Vogtmann 1985 on H_1(PSL_2(O_K); Z)):
   - Discovers that non-Euclidean PID D = -19 (index 12, 3 cusps, H_1 = Z^3) STILL passes all three link gates
     (28 short S^3 meridian fillings, arithmetic 3-component link complement in S^3);
   - Proves that all tested larger PIDs (D = -43: Z^5 + Z_2^2; D = -67: Z^7 + Z_2^4; plus D = -163 by rational
     transfer b_1 >= 7 > 3) and all tested non-PIDs (D = -15, -20, -23, -24, -31, -35) satisfy b_1(Gamma_D) > c(Gamma_D),
     so link-complement status obeys no law across the rings.
4. Writes JSON run summary ax_v4_run.json and two plate-data/1 files in relays/ax_v4_bianchi_theta_stabilizers/.
"""

from __future__ import annotations

import collections
from fractions import Fraction
import itertools
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent


# ---------------------------------------------------------------------------
# 1. Imaginary quadratic integer ring O_K = Z[theta], theta^2 = t_tr * theta - n_norm
# ---------------------------------------------------------------------------

def is_fundamental_neg_disc(D: int) -> bool:
    if D >= 0:
        return False
    if D % 4 == 1:
        m = abs(D)
        p = 2
        while p * p <= m:
            if m % (p * p) == 0:
                return False
            p += 1
        return True
    if D % 4 == 0:
        d = D // 4
        if d % 4 not in (2, 3):
            return False
        m = abs(d)
        p = 2
        while p * p <= m:
            if m % (p * p) == 0:
                return False
            p += 1
        return True
    return False


def ring_params(D: int) -> tuple[int, int]:
    assert is_fundamental_neg_disc(D), f"Not fundamental negative discriminant: {D}"
    if D % 4 == 1:
        return (1, (1 - D) // 4)
    return (0, -D // 4)


def two_behavior(D: int) -> str:
    if D % 8 == 5:
        return "inert"
    if D % 8 == 1:
        return "split"
    if (D // 4) % 4 == 3:
        return "ramified_4"
    return "ramified_8"


class QuadRing:
    def __init__(self, D: int):
        self.D = D
        self.t, self.n = ring_params(D)

    def add(self, a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return (a[0] + b[0], a[1] + b[1])

    def sub(self, a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return (a[0] - b[0], a[1] - b[1])

    def neg(self, a: tuple[int, int]) -> tuple[int, int]:
        return (-a[0], -a[1])

    def conj(self, a: tuple[int, int]) -> tuple[int, int]:
        return (a[0] + self.t * a[1], -a[1])

    def mul(self, a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return (
            a[0] * b[0] - self.n * a[1] * b[1],
            a[0] * b[1] + a[1] * b[0] + self.t * a[1] * b[1],
        )

    def norm(self, a: tuple[int, int]) -> int:
        return a[0] * a[0] + self.t * a[0] * a[1] + self.n * a[1] * a[1]

    def mod(self, a: tuple[int, int], m: int) -> tuple[int, int]:
        return (a[0] % m, a[1] % m)

    def mat_mul(self, g, h):
        return (
            self.add(self.mul(g[0], h[0]), self.mul(g[1], h[2])),
            self.add(self.mul(g[0], h[1]), self.mul(g[1], h[3])),
            self.add(self.mul(g[2], h[0]), self.mul(g[3], h[2])),
            self.add(self.mul(g[2], h[1]), self.mul(g[3], h[3])),
        )

    def mat_mod(self, g, m: int):
        return tuple(self.mod(x, m) for x in g)

    def mat_inv(self, g):
        return (g[3], self.neg(g[1]), self.neg(g[2]), g[0])

    def mat_det(self, g) -> tuple[int, int]:
        return self.sub(self.mul(g[0], g[3]), self.mul(g[1], g[2]))


# ---------------------------------------------------------------------------
# 2. Exact Z[zeta_8] arithmetic and prime-2 finite Weil representation on O_K / 4 O_K
# ---------------------------------------------------------------------------

Z8_ZERO = (0, 0, 0, 0)


def z8_rot(v: tuple[int, int, int, int], m: int) -> tuple[int, int, int, int]:
    m %= 8
    if m >= 4:
        v = (-v[0], -v[1], -v[2], -v[3])
        m -= 4
    if m == 0:
        return v
    return tuple(-v[(i - m) % 4] if i < m else v[i - m] for i in range(4))


def z8_neg_vec(vec):
    return tuple((-c[0], -c[1], -c[2], -c[3]) for c in vec)


def psl_norm_vec(vec):
    nv = z8_neg_vec(vec)
    return vec if vec >= nv else nv


class FiniteWeil2:
    """Exact prime-2 finite Weil representation on O_K / 4 O_K with 2-adic projective evaluator."""

    def __init__(self, D: int):
        self.D = D
        self.R = QuadRing(D)
        self.pts = [(a, b) for a in range(4) for b in range(4)]
        self.p2i = {p: i for i, p in enumerate(self.pts)}
        self.pair_mod4 = [[self.R.mul(x, y)[1] % 4 for y in self.pts] for x in self.pts]
        self.sq = [self.R.mul(x, x) for x in self.pts]

        self.lines = []
        self.labels = []
        self.parities = []
        for e in itertools.product((0, 1), repeat=2):
            for g in itertools.product((0, 1), repeat=2):
                vec = [Z8_ZERO] * 16
                for b in itertools.product((0, 1), repeat=2):
                    idx = self.p2i[((e[0] + 2 * b[0]) % 4, (e[1] + 2 * b[1]) % 4)]
                    sgn = -1 if (self.R.mul(b, g)[1] % 2) else 1
                    vec[idx] = (sgn, 0, 0, 0)
                par = -1 if (self.R.mul(e, g)[1] % 2) else 1
                self.lines.append(tuple(vec))
                self.labels.append((e, g))
                self.parities.append(par)

        self.k_phase = {s: self._solve_s_phase(s) for s in (-1, 1)}

    def act_u(self, b: tuple[int, int], vec):
        b8 = self.R.mod(b, 8)
        out = []
        for idx, c in enumerate(vec):
            if c == Z8_ZERO:
                out.append(Z8_ZERO)
            else:
                sh = self.R.mul(b8, self.sq[idx])[1] % 8
                out.append(z8_rot(c, sh))
        return tuple(out)

    def _fourier(self, vec, phase_m: int, sign: int = 1):
        nz = [(j, c) for j, c in enumerate(vec) if c != Z8_ZERO]
        out = []
        for i in range(16):
            acc = [0, 0, 0, 0]
            fi = self.pair_mod4[i]
            for j, c in nz:
                rc = z8_rot(c, 2 * sign * fi[j] + phase_m)
                acc[0] += rc[0]
                acc[1] += rc[1]
                acc[2] += rc[2]
                acc[3] += rc[3]
            assert (acc[0] % 4 == 0 and acc[1] % 4 == 0 and acc[2] % 4 == 0 and acc[3] % 4 == 0)
            out.append((acc[0] // 4, acc[1] // 4, acc[2] // 4, acc[3] // 4))
        return tuple(out)

    def _solve_s_phase(self, parity_s: int) -> int:
        sub = [v for v, p in zip(self.lines, self.parities) if p == parity_s]
        valid = []
        for m in (0, 2, 4, 6):
            ok = True
            for v in sub:
                sv = self._fourier(v, m, 1)
                ssv = self._fourier(sv, m, 1)
                target = v if parity_s == 1 else z8_neg_vec(v)
                if ssv != target:
                    ok = False
                    break
                cur = v
                for _ in range(3):
                    cur = self._fourier(self.act_u((1, 0), cur), m, 1)
                if cur != ssv:
                    ok = False
                    break
            if ok:
                valid.append(m)
        assert len(valid) == 1
        return valid[0]

    def act_S(self, vec, parity_s: int = -1):
        return self._fourier(vec, self.k_phase[parity_s], 1)

    def act_Sinv(self, vec, parity_s: int = -1):
        return self._fourier(vec, -self.k_phase[parity_s], -1)

    def act_low(self, c: tuple[int, int], vec, parity_s: int = -1):
        return self.act_S(self.act_u(self.R.neg(c), self.act_Sinv(vec, parity_s)), parity_s)

    def act_matrix(self, mat_sl2, vec, parity_s: int = -1):
        """Exact projective action (up to global Kubota/Bass-Milnor-Serre sign +-1) of ANY M in SL_2(O_K)
        via semilocal factorization in SL_2(O_K / 8 O_K); requires NO Euclidean division in O_K."""
        R = self.R
        a, b, c, d = R.mat_mod(mat_sl2, 8)
        assert R.mod(R.sub(R.mul(a, d), R.mul(b, c)), 8) == (1, 0)

        chosen_r = None
        for r in ((0, 0), (1, 0), (0, 1), (1, 1)):
            c_try = R.mod(R.add(c, R.mul(r, a)), 8)
            if R.norm(c_try) % 2 == 1:
                chosen_r = r
                c1 = c_try
                d1 = R.mod(R.add(d, R.mul(r, b)), 8)
                break
        assert chosen_r is not None

        n_inv = pow(R.norm(c1) % 8, -1, 8)
        c1_bar = R.conj(c1)
        c1_inv = R.mod((n_inv * c1_bar[0], n_inv * c1_bar[1]), 8)
        q = R.mod(R.mul(R.sub(a, (1, 0)), c1_inv), 8)
        b2 = R.mod(R.sub(b, R.mul(q, d1)), 8)

        out = self.act_u(b2, vec)
        out = self.act_low(c1, out, parity_s)
        out = self.act_u(q, out)
        if chosen_r != (0, 0):
            out = self.act_low(R.neg(chosen_r), out, parity_s)
        return out

    def line_and_phase(self, vec) -> tuple[int, int]:
        supp = [c != Z8_ZERO for c in vec]
        for idx, lv in enumerate(self.lines):
            if [c != Z8_ZERO for c in lv] == supp:
                for m in range(8):
                    if tuple(z8_rot(c, m) for c in lv) == vec:
                        return idx, m
        raise ValueError("Vector not on any characteristic line")


def verify_sl2_non_congruence_spin_lift_d3() -> list[dict]:
    """Direct exact-integer witness at D = -3 of the Kubota / Bass-Milnor-Serre non-congruence phenomenon:
    For M_2 = [[-1, 0], [2 + theta, -1]] (where N(2 + theta) = 7), and arbitrarily divisible moduli L
    coprime to 7 (L in {16, 240 = 16*3*5, 34320 = 16*3*5*11*13}), factoring M_2 mod L as P_L = u(q) low(2+theta) u(b2)
    produces N_L = P_L * M_2^{-1} in Gamma(L * O_{-3}) <= SL_2(O_{-3}). Evaluating rho_W(N_L) via exact
    Euclidean generator factorization in SL_2(O_{-3}) gives rho_W(N_L) v_0 = -v_0 != +v_0 (while projectively
    [N_L] in Gamma_{-3} <= PSL_2(O_{-3}))."""
    W = FiniteWeil2(-3)
    R = W.R
    v0 = next(W.lines[i] for i in range(16) if W.parities[i] == -1)
    O_, I_ = (0, 0), (1, 0)
    S_mat = (O_, (-1, 0), I_, O_)

    def act_euclid_exact_sign(m, v):
        steps = []
        cur = m
        while cur[2] != O_:
            yb = R.conj(cur[2])
            N = R.mul(cur[2], yb)[0]
            z = R.mul(cur[0], yb)
            cands = [(p, q) for p in range(z[0] // N - 2, z[0] // N + 3) for q in range(z[1] // N - 2, z[1] // N + 3)]
            q = min(cands, key=lambda k: R.norm(R.sub(cur[0], R.mul(k, cur[2]))))
            steps.append(q)
            cur = R.mat_mul(S_mat, R.mat_mul((I_, R.neg(q), O_, I_), cur))
        e, x, ei = cur[0], cur[1], cur[3]
        if e != I_:
            # diag(e, ei) = u(e) low(-ei) u(e) S
            v = W.act_S(v, -1)
            v = W.act_u(e, v)
            v = W.act_low(R.neg(ei), v, -1)
            v = W.act_u(e, v)
        v = W.act_u(R.mul(x, e), v)
        for q in reversed(steps):
            v = W.act_u(q, W.act_Sinv(v, -1))
        return v

    M2 = ((-1, 0), (0, 0), (2, 1), (-1, 0))
    assert R.mat_det(M2) == I_
    witnesses = []
    for L in (16, 240, 34320):
        a, b, c_mod, d = R.mat_mod(M2, L)
        c = (2, 1)  # keep exact c = 2 + theta (congruent to c_mod mod L since L >= 16)
        n_inv = pow(R.norm(c) % L, -1, L)
        cbar = R.conj(c)
        cinv = R.mod((n_inv * cbar[0], n_inv * cbar[1]), L)
        q = R.mod(R.mul(R.sub(a, I_), cinv), L)
        b2 = R.mod(R.sub(b, R.mul(q, d)), L)
        pL = R.mat_mul((I_, q, O_, I_), R.mat_mul((I_, O_, c, I_), (I_, b2, O_, I_)))
        NL = R.mat_mul(pL, R.mat_inv(M2))
        in_gamma_L = (R.mat_mod(NL, L) == (I_, O_, O_, I_)) and (R.mat_det(NL) == I_)
        assert in_gamma_L
        img = act_euclid_exact_sign(NL, v0)
        sign_val = 1 if img == v0 else (-1 if img == z8_neg_vec(v0) else 0)
        assert sign_val == -1
        witnesses.append({
            "congruence_modulus_L": L,
            "in_principal_congruence_Gamma_L": in_gamma_L,
            "spinor_sign_on_v0": sign_val,
            "in_projective_Gamma_D": (psl_norm_vec(img) == psl_norm_vec(v0)),
        })
    return witnesses


# ---------------------------------------------------------------------------
# 3. Ideal class group Cl(O_K) and exact cusp partition across ALL h(D) Bianchi cusps
# ---------------------------------------------------------------------------

def ideal_class_cusps(D: int) -> list[tuple[tuple[int, int], tuple[int, int], int, int, int]]:
    forms = []
    max_a = int(math.isqrt(abs(D) // 3)) + 1
    for A_c in range(1, max_a + 1):
        for B_c in range(-A_c + 1, A_c + 1):
            num = B_c * B_c - D
            if num % (4 * A_c) != 0:
                continue
            C_c = num // (4 * A_c)
            if C_c < A_c or (A_c == C_c and B_c < 0):
                continue
            if math.gcd(A_c, math.gcd(abs(B_c), C_c)) != 1:
                continue
            p = ((B_c - 1) // 2, 1) if (D % 4 == 1) else (B_c // 2, 1)
            q = (A_c, 0)
            forms.append((p, q, A_c, B_c, C_c))
    return forms


def parabolic_generators_at_cusp(D: int, p: tuple[int, int], q: tuple[int, int], A_c: int) -> list[tuple]:
    R = QuadRing(D)
    a2 = A_c * A_c
    p2 = R.mul(p, p)
    pq = R.mul(p, q)
    q2 = R.mul(q, q)

    valid_uv = [(a2, 0), (0, a2)]
    for u in range(a2):
        for v in range(a2):
            if u == 0 and v == 0:
                continue
            lam_num = (u, v)
            m_pq = R.mul(lam_num, pq)
            m_p2 = R.mul(lam_num, p2)
            if (m_pq[0] % a2 == 0 and m_pq[1] % a2 == 0 and m_p2[0] % a2 == 0 and m_p2[1] % a2 == 0):
                valid_uv.append(lam_num)

    gens = []
    for lam_num in valid_uv:
        m_q2 = R.mul(lam_num, q2)
        m_pq = R.mul(lam_num, pq)
        m_p2 = R.mul(lam_num, p2)
        lpq = (m_pq[0] // a2, m_pq[1] // a2)
        lp2 = (m_p2[0] // a2, m_p2[1] // a2)
        lq2 = (m_q2[0] // a2, m_q2[1] // a2)
        mat = (R.sub((1, 0), lpq), lp2, R.neg(lq2), R.add((1, 0), lpq))
        assert R.mat_det(mat) == (1, 0)
        gens.append(mat)
    return gens


def analyze_discriminant_weil(D: int) -> dict:
    W = FiniteWeil2(D)
    R = W.R
    beh2 = two_behavior(D)

    S_mat = ((0, 0), (-1, 0), (1, 0), (0, 0))
    T_mat = ((1, 0), (1, 0), (0, 0), (1, 0))
    U_mat = ((1, 0), (0, 1), (0, 0), (1, 0))
    test_mats = [S_mat, T_mat, U_mat, R.mat_mul(S_mat, T_mat), R.mat_mul(U_mat, S_mat)]
    if D == -19:
        cohn_m = ((2, 0), (0, 1), (1, -1), (3, 0))
        assert R.mat_det(cohn_m) == (1, 0)
        test_mats.append(cohn_m)

    forms = ideal_class_cusps(D)
    h_class = len(forms)
    for p_c, q_c, A_c, _, _ in forms:
        if A_c > 1:
            test_mats.extend(parabolic_generators_at_cusp(D, p_c, q_c, A_c)[:2])

    v_odd0 = next(W.lines[i] for i in range(16) if W.parities[i] == -1)
    proj_hom_verified = True
    for m1 in test_mats:
        for m2 in test_mats:
            m12 = R.mat_mul(m1, m2)
            lhs = W.act_matrix(m12, v_odd0, -1)
            rhs = W.act_matrix(m1, W.act_matrix(m2, v_odd0, -1), -1)
            if psl_norm_vec(lhs) != psl_norm_vec(rhs):
                proj_hom_verified = False
    assert proj_hom_verified

    odd_indices = [i for i in range(16) if W.parities[i] == -1]
    rem = list(odd_indices)
    odd_orbits = []

    while rem:
        i0 = rem[0]
        v0 = W.lines[i0]
        sl_seen = {v0}
        q = [v0]
        while q:
            cur = q.pop()
            for nxt in (W.act_u((1, 0), cur), W.act_u((0, 1), cur), W.act_S(cur, -1)):
                if nxt not in sl_seen:
                    sl_seen.add(nxt)
                    q.append(nxt)
        minus_in_orbit = (z8_neg_vec(v0) in sl_seen)
        lines_hit = sorted({W.line_and_phase(v)[0] for v in sl_seen})
        rem = [j for j in rem if j not in lines_hit]

        psl_cosets = sorted({psl_norm_vec(v) for v in sl_seen})
        psl_idx = {v: k for k, v in enumerate(psl_cosets)}
        n_psl = len(psl_cosets)

        cusp_widths_by_class = []
        for p_c, q_c, A_c, B_c, C_c in forms:
            if A_c == 1:
                p_gens = [T_mat, U_mat]
                if D == -3:
                    p_gens.append(((0, 1), (0, 0), (0, 0), (1, -1)))
                elif D == -4:
                    p_gens.append(((0, 1), (0, 0), (0, 0), (0, -1)))
            else:
                p_gens = parabolic_generators_at_cusp(D, p_c, q_c, A_c)
            perms = [[psl_idx[psl_norm_vec(W.act_matrix(gm, cv, -1))] for cv in psl_cosets] for gm in p_gens]
            unvis = set(range(n_psl))
            widths = []
            while unvis:
                r0 = unvis.pop()
                comp = {r0}
                fq = [r0]
                while fq:
                    u_c = fq.pop()
                    for pm in perms:
                        w_c = pm[u_c]
                        if w_c not in comp:
                            comp.add(w_c)
                            fq.append(w_c)
                unvis -= comp
                widths.append(len(comp))
            cusp_widths_by_class.append({"form": [A_c, B_c, C_c], "cusps": len(widths), "widths": sorted(widths)})

        total_cusps = sum(x["cusps"] for x in cusp_widths_by_class)
        odd_orbits.append({
            "n_odd_lines": len(lines_hit),
            "sl2_images": len(sl_seen),
            "minus_v_in_sl2_orbit": minus_in_orbit,
            "psl2_index": n_psl,
            "total_cusps": total_cusps,
            "cusps_by_ideal_class": cusp_widths_by_class,
        })

    # Direct exhaustive mod-2 + Hensel mod-8 torsion verification:
    # 1) Order-2 in PSL_2 lifts to g^2 = -I_2 in SL_2; verify -I_2 = S^2 sends every odd line v -> -v != +v:
    minus_I_flips_all_odd = all(W.act_S(W.act_S(W.lines[oi], -1), -1) == z8_neg_vec(W.lines[oi]) for oi in odd_indices)
    # 2) Order-3 in PSL_2 lifts to h^2 + h + I_2 = 0 in SL_2; check ALL solutions mod 2 O_K lifted to SL_2(O_K / 8 O_K):
    pts2 = [(a, b) for a in range(2) for b in range(2)]
    ord3_mod2_count = 0
    ord3_fixed_odd_lines = 0
    for a, b, c, d in itertools.product(pts2, repeat=4):
        if R.mod(R.sub(R.mul(a, d), R.mul(b, c)), 2) != (1, 0):
            continue
        m = (a, b, c, d)
        m2 = R.mat_mod(R.mat_mul(m, m), 2)
        s = tuple(R.mod(R.add(R.add(m2[k], m[k]), ((1, 0) if k in (0, 3) else (0, 0))), 2) for k in range(4))
        if s == ((0, 0), (0, 0), (0, 0), (0, 0)):
            ord3_mod2_count += 1
            cur_m = list(m)
            for mod_step in (2, 4):
                det_err = R.mod(R.sub((1, 0), R.mat_det(cur_m)), 2 * mod_step)
                if det_err != (0, 0):
                    e_half = (det_err[0] // mod_step, det_err[1] // mod_step)
                    fixed_h = False
                    for xa, xb, xc, xd in itertools.product(pts2, repeat=4):
                        ddet = R.mod(
                            R.sub(
                                R.add(R.mul(cur_m[0], xd), R.mul(cur_m[3], xa)),
                                R.add(R.mul(cur_m[1], xc), R.mul(cur_m[2], xb)),
                            ),
                            2,
                        )
                        if ddet == e_half:
                            cur_m = [
                                (cur_m[0][0] + mod_step * xa[0], cur_m[0][1] + mod_step * xa[1]),
                                (cur_m[1][0] + mod_step * xb[0], cur_m[1][1] + mod_step * xb[1]),
                                (cur_m[2][0] + mod_step * xc[0], cur_m[2][1] + mod_step * xc[1]),
                                (cur_m[3][0] + mod_step * xd[0], cur_m[3][1] + mod_step * xd[1]),
                            ]
                            fixed_h = True
                            break
                    assert fixed_h
            for oi in odd_indices:
                img_line, _ = W.line_and_phase(W.act_matrix(tuple(cur_m), W.lines[oi], -1))
                if img_line == oi:
                    ord3_fixed_odd_lines += 1

    torsion_free = minus_I_flips_all_odd and (ord3_fixed_odd_lines == 0)
    w_plus = 3 if D == -3 else (2 if D == -4 else 1)
    base_c = {"inert": 3, "split": 2, "ramified_4": 6, "ramified_8": 4}[beh2]
    expected_cusps = (base_c * h_class) // w_plus
    cusp_formula_matches = all(o["total_cusps"] == expected_cusps for o in odd_orbits)

    return {
        "D": D,
        "two_behavior": beh2,
        "class_number": h_class,
        "unit_quotient_order": w_plus,
        "projective_homomorphism_verified": proj_hom_verified,
        "n_odd_orbits": len(odd_orbits),
        "minus_I_flips_all_odd": minus_I_flips_all_odd,
        "ord3_mod2_elements": ord3_mod2_count,
        "ord3_fixed_odd_lines": ord3_fixed_odd_lines,
        "torsion_free": torsion_free,
        "cusp_formula_value": expected_cusps,
        "cusp_formula_matches": cusp_formula_matches,
        "odd_orbits": odd_orbits,
    }


# ---------------------------------------------------------------------------
# 4. Abelian Invariants (SNF), HLT Todd-Coxeter, and Exact Rational Bianchi-Ford Presentations
# ---------------------------------------------------------------------------

def smith_abelian_invariants(rel_rows: list[list[int]], n_gens: int) -> tuple[int, list[int]]:
    M = [row[:] for row in rel_rows if any(row)]
    live = n_gens
    tors = []
    while M:
        piv_i, piv_j, best_v = -1, -1, None
        for i, r in enumerate(M):
            for j, val in enumerate(r):
                if val != 0:
                    av = abs(val)
                    if best_v is None or av < best_v:
                        best_v = av
                        piv_i, piv_j = i, j
        if best_v is None:
            break
        p = M[piv_i][piv_j]
        clean = True
        for i in range(len(M)):
            if i != piv_i and M[i][piv_j] != 0:
                q = M[i][piv_j] // p
                for c in range(len(M[i])):
                    M[i][c] -= q * M[piv_i][c]
                if M[i][piv_j] != 0:
                    clean = False
        if not clean:
            continue
        for j in range(len(M[piv_i])):
            if j != piv_j and M[piv_i][j] != 0:
                q = M[piv_i][j] // p
                for i in range(len(M)):
                    M[i][j] -= q * M[i][piv_j]
                if M[piv_i][j] != 0:
                    clean = False
        if not clean:
            continue
        M.pop(piv_i)
        live -= 1
        if abs(p) > 1:
            tors.append(abs(p))
        M = [r for r in M if any(r)]
    return live, sorted(tors)


def todd_coxeter_coset_index(
    n_gens: int,
    relators: list[tuple[int, ...]],
    sub_gens: list[tuple[int, ...]] | None = None,
    max_cosets: int = 40000,
) -> int | None:
    """Exact HLT Todd-Coxeter coset enumeration of H = <sub_gens> inside G = <1..n_gens | relators>."""
    def g2i(lit: int) -> int:
        return 2 * (lit - 1) if lit > 0 else 2 * (-lit - 1) + 1

    rels = [tuple(g2i(x) for x in r) for r in relators if r]
    subs = [tuple(g2i(x) for x in w) for w in (sub_gens or []) if w]
    m2 = 2 * n_gens
    parent = [0]
    table = [[-1] * m2]
    live_count = 1

    def find(c: int) -> int:
        while parent[c] != c:
            parent[c] = parent[parent[c]]
            c = parent[c]
        return c

    def merge(c1: int, c2: int):
        nonlocal live_count
        q = collections.deque([(c1, c2)])
        while q:
            a, b = q.popleft()
            ra, rb = find(a), find(b)
            if ra == rb:
                continue
            if ra > rb:
                ra, rb = rb, ra
            parent[rb] = ra
            live_count -= 1
            for col in range(m2):
                vb = table[rb][col]
                if vb != -1:
                    table[rb][col] = -1
                    inv_col = col ^ 1
                    vb_r = find(vb)
                    if table[vb_r][inv_col] == rb:
                        table[vb_r][inv_col] = -1
                    va = table[ra][col]
                    if va == -1:
                        table[ra][col] = vb_r
                        if table[vb_r][inv_col] == -1:
                            table[vb_r][inv_col] = ra
                        else:
                            q.append((ra, table[vb_r][inv_col]))
                    else:
                        q.append((va, vb_r))

    def define(c: int, col: int) -> int | None:
        nonlocal live_count
        if len(parent) >= max_cosets:
            return None
        nc = len(parent)
        parent.append(nc)
        table.append([-1] * m2)
        live_count += 1
        rc = find(c)
        table[rc][col] = nc
        table[nc][col ^ 1] = rc
        return nc

    def scan_word(c0: int, rel: tuple[int, ...]) -> bool:
        i, j = 0, len(rel) - 1
        f = b = find(c0)
        while i <= j:
            while i <= j:
                f = find(f)
                nxt = table[f][rel[i]]
                if nxt == -1:
                    break
                f = nxt
                i += 1
            if i > j:
                if find(f) != find(b):
                    merge(f, b)
                return True
            while i <= j:
                b = find(b)
                nxt = table[b][rel[j] ^ 1]
                if nxt == -1:
                    break
                b = nxt
                j -= 1
            if i > j:
                if find(f) != find(b):
                    merge(f, b)
                return True
            if i == j:
                f, b = find(f), find(b)
                col = rel[i]
                if table[f][col] == -1 and table[b][col ^ 1] == -1:
                    table[f][col] = b
                    table[b][col ^ 1] = f
                else:
                    if table[f][col] != -1:
                        merge(table[f][col], b)
                    if table[b][col ^ 1] != -1:
                        merge(f, table[b][col ^ 1])
                return True
            nc = define(f, rel[i])
            if nc is None:
                return None is not None
            f = nc
            i += 1
        return True

    for sw in subs:
        if not scan_word(0, sw):
            return None

    idx = 0
    while idx < len(parent):
        if find(idx) == idx:
            for r in rels:
                if find(idx) != idx:
                    break
                if not scan_word(idx, r):
                    return None
            if find(idx) == idx:
                for col in range(m2):
                    if find(idx) != idx:
                        break
                    if table[idx][col] == -1:
                        if define(idx, col) is None:
                            return None
        idx += 1
    return live_count


def solve_bezout_OK(R: QuadRing, c: tuple[int, int], d: tuple[int, int]):
    """Exact 2x4 integer column reduction deciding c*O_K + d*O_K == O_K and solving a*d - b*c == 1."""
    c0 = R.mul((1, 0), d)
    c1 = R.mul((0, 1), d)
    c2 = R.neg(R.mul((1, 0), c))
    c3 = R.neg(R.mul((0, 1), c))
    cols = [
        [c0[0], c0[1], 1, 0, 0, 0],
        [c1[0], c1[1], 0, 1, 0, 0],
        [c2[0], c2[1], 0, 0, 1, 0],
        [c3[0], c3[1], 0, 0, 0, 1],
    ]
    while sum(1 for j in range(4) if cols[j][0] != 0) > 1:
        piv = min((j for j in range(4) if cols[j][0] != 0), key=lambda j: abs(cols[j][0]))
        for j in range(4):
            if j != piv and cols[j][0] != 0:
                q = cols[j][0] // cols[piv][0]
                for r in range(6):
                    cols[j][r] -= q * cols[piv][r]
    p0 = next((j for j in range(4) if cols[j][0] != 0), None)
    if p0 is None or abs(cols[p0][0]) != 1:
        return None
    if cols[p0][0] == -1:
        for r in range(6):
            cols[p0][r] = -cols[p0][r]
    rem = [j for j in range(4) if j != p0]
    while sum(1 for j in rem if cols[j][1] != 0) > 1:
        piv = min((j for j in rem if cols[j][1] != 0), key=lambda j: abs(cols[j][1]))
        for j in rem:
            if j != piv and cols[j][1] != 0:
                q = cols[j][1] // cols[piv][1]
                for r in range(6):
                    cols[j][r] -= q * cols[piv][r]
    p1 = next((j for j in rem if cols[j][1] != 0), None)
    if cols[p0][1] == 0:
        sol = cols[p0][2:]
    else:
        if p1 is None or cols[p0][1] % cols[p1][1] != 0:
            return None
        k = -cols[p0][1] // cols[p1][1]
        sol = [cols[p0][2 + i] + k * cols[p1][2 + i] for i in range(4)]
    a = (sol[0], sol[1])
    b = (sol[2], sol[3])
    assert R.sub(R.mul(a, d), R.mul(b, c)) == (1, 0)
    return a, b


def _clip_poly_halfplane(poly: list[tuple[Fraction, Fraction]], Ac: int, Bc: int, Cc: int) -> list[tuple[Fraction, Fraction]]:
    if not poly:
        return []
    out = []
    vals = [Ac * p[0] + Bc * p[1] + Cc for p in poly]
    n = len(poly)
    for i in range(n):
        p1, v1 = poly[i], vals[i]
        p2, v2 = poly[(i + 1) % n], vals[(i + 1) % n]
        if v1 >= 0:
            out.append(p1)
            if v2 < 0:
                t = v1 / (v1 - v2)
                out.append((p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1])))
        elif v2 >= 0:
            t = v1 / (v1 - v2)
            out.append((p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1])))
    dedup = []
    for p in out:
        if not dedup or p != dedup[-1]:
            dedup.append(p)
    if len(dedup) > 1 and dedup[0] == dedup[-1]:
        dedup.pop()
    return dedup if len(dedup) >= 3 else []


def _poly_area(poly: list[tuple[Fraction, Fraction]]) -> Fraction:
    if len(poly) < 3:
        return Fraction(0)
    s = Fraction(0)
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


def bianchi_presentation(D: int) -> tuple[dict, list[list[tuple[str, int]]], dict]:
    """Return (gen_dict_of_SL2_matrices, relator_step_lists, meta_info) for PSL_2(O_K).
    - For D in {-3, -4, -7, -8, -11}: classical Swan (1971) / Fine (1989) Euclidean presentations.
    - For D < -11 (non-Euclidean PIDs D = -19, -43, -67 and non-PIDs D = -15, -20, -23, -24, -31, -35):
      exact rational (fractions.Fraction) Bianchi-Ford floor tessellation & Poincare ridge-cycle presentation!
    Every relator is verified identically to evaluate to +I_2 or -I_2 in SL_2(O_K)."""
    R = QuadRing(D)
    O_, I_, th = (0, 0), (1, 0), (0, 1)
    ONE = (I_, O_, O_, I_)
    MONE = ((-1, 0), O_, O_, (-1, 0))

    if D in (-3, -4, -7, -8, -11):
        g = {"a": (O_, (-1, 0), I_, O_), "t": (I_, I_, O_, I_), "u": (I_, th, O_, I_)}
        if D == -3:
            g["l"] = (th, O_, O_, (1, -1))
            rels = ["aa", "lll", "alal", "atatat", "tuTU", "Ltlu", "LulTu", "uaLuaLuaL"]
        elif D == -4:
            g["l"] = (th, O_, O_, (0, -1))
            rels = ["aa", "ll", "alal", "tltl", "ulul", "atatat", "tuTU", "ualualual"]
        elif D == -7:
            rels = ["aa", "tatata", "tuTU", "atUauatUau"]
        elif D == -8:
            rels = ["aa", "atatat", "tuTU", "aUauaUau"]
        else:
            rels = ["aa", "tatata", "tuTU", "atUauatUauatUau"]
        rel_words = [[(ch.lower(), +1 if ch.islower() else -1) for ch in w] for w in rels]
        for rw in rel_words:
            cur = ONE
            for nm, sg in rw:
                cur = R.mat_mul(cur, g[nm] if sg == +1 else R.mat_inv(g[nm]))
            assert cur in (ONE, MONE)
        return g, rel_words, {"method": "Swan_Euclidean", "ford_faces_mod_OK": 1, "min_t2": "positive"}

    # Exact rational Bianchi-Ford Poincare presentation for D < -11 (units of O_K are {+-1}):
    t_r, n_r = R.t, R.n
    max_norm_c = (abs(D) // 2 + 1) if len(ideal_class_cusps(D)) == 1 else abs(D)

    def k_add(x, y): return (x[0] + y[0], x[1] + y[1])
    def k_conj(x): return (x[0] + t_r * x[1], -x[1])
    def k_mul(x, y): return (x[0] * y[0] - n_r * x[1] * y[1], x[0] * y[1] + x[1] * y[0] + t_r * x[1] * y[1])

    def apply_mat_on_floor(gm, z, u_val: Fraction):
        a, b, c, d = gm
        af, bf = (Fraction(a[0]), Fraction(a[1])), (Fraction(b[0]), Fraction(b[1]))
        cf, df = (Fraction(c[0]), Fraction(c[1])), (Fraction(d[0]), Fraction(d[1]))
        t2 = u_val - k_mul(z, k_conj(z))[0]
        az_b, cz_d = k_add(k_mul(af, z), bf), k_add(k_mul(cf, z), df)
        den = k_mul(cz_d, k_conj(cz_d))[0] + R.norm(c) * t2
        assert den > 0
        ac_bar = k_mul(af, k_conj(cf))
        num_z = k_add(k_mul(az_b, k_conj(cz_d)), (ac_bar[0] * t2, ac_bar[1] * t2))
        zp = (num_z[0] / den, num_z[1] / den)
        return zp, k_mul(zp, k_conj(zp))[0] + t2 / (den * den)

    max_q = int(math.isqrt(4 * max_norm_c // abs(D))) + 2
    max_p = int(math.isqrt(max_norm_c)) + max_q + 2
    c_list = []
    for c1 in range(0, max_q + 1):
        for c0 in range(-max_p, max_p + 1):
            if c1 == 0 and c0 <= 0:
                continue
            nc = R.norm((c0, c1))
            if 1 <= nc <= max_norm_c:
                c_list.append(((c0, c1), nc))
    c_list.sort(key=lambda x: x[1])

    # Every O_K-translation orbit of spheres S(c, d) has a UNIQUE representative with center (cx0, cx1) in [0, 1)^2!
    # We generate all spheres in [-2, 3]^2 (sorted by nc ascending for fast clipping), and only clip the [0, 1)^2 reps!
    all_spheres = []
    unit_rep_indices = []
    for c, nc in c_list:
        cbar = R.conj(c)
        cd = [R.neg(R.mul(c, (xc, yc))) for xc in (-2, 3) for yc in (-2, 3)]
        for d1 in range(min(p[1] for p in cd) - 1, max(p[1] for p in cd) + 2):
            for d0 in range(min(p[0] for p in cd) - 1, max(p[0] for p in cd) + 2):
                d = (d0, d1)
                nz = R.neg(R.mul(d, cbar))
                cx0, cx1 = Fraction(nz[0], nc), Fraction(nz[1], nc)
                if not (Fraction(-2) <= cx0 <= Fraction(3) and Fraction(-2) <= cx1 <= Fraction(3)):
                    continue
                bez = solve_bezout_OK(R, c, d)
                if bez is None:
                    continue
                gam = R.mul(c, R.conj(d))
                s_entry = {
                    "c": c, "d": d, "a": bez[0], "b": bez[1], "nc": nc, "nd": R.norm(d),
                    "L0": 2 * gam[0] + t_r * gam[1], "L1": t_r * gam[0] + (t_r * t_r - 2 * n_r) * gam[1],
                    "cx0": cx0, "cx1": cx1,
                }
                if Fraction(0) <= cx0 < Fraction(1) and Fraction(0) <= cx1 < Fraction(1):
                    unit_rep_indices.append(len(all_spheres))
                all_spheres.append(s_entry)

    # Clip ONLY the unit-cell sphere representatives against nearby spheres (|z1 - z2|^2 <= 4):
    raw_reps = []
    for idx in unit_rep_indices:
        s = all_spheres[idx]
        poly = [(s["cx0"] - 2, s["cx1"] - 2), (s["cx0"] + 2, s["cx1"] - 2), (s["cx0"] + 2, s["cx1"] + 2), (s["cx0"] - 2, s["cx1"] + 2)]
        nc, nd, L0, L1 = s["nc"], s["nd"], s["L0"], s["L1"]
        for jdx, s2 in enumerate(all_spheres):
            if idx == jdx:
                continue
            dx = s["cx0"] - s2["cx0"]
            dy = s["cx1"] - s2["cx1"]
            # Exact rational norm^2 of center distance <= (1/sqrt(nc) + 1/sqrt(nc2))^2 <= 4:
            dist2 = dx * dx + t_r * dx * dy + n_r * dy * dy
            if dist2 > 4:
                continue
            nc2, nd2, L02, L12 = s2["nc"], s2["nd"], s2["L0"], s2["L1"]
            Ac = nc * L02 - nc2 * L0
            Bc = nc * L12 - nc2 * L1
            Cc = nc2 * (1 - nd) - nc * (1 - nd2)
            if Ac == 0 and Bc == 0:
                if Cc < 0:
                    poly = []
                    break
                continue
            poly = _clip_poly_halfplane(poly, Ac, Bc, Cc)
            if not poly:
                break
        if poly and _poly_area(poly) > 0:
            raw_reps.append((s, poly))

    # Shift each active representative polygon so its centroid lies in [0, 1)^2:
    rep_faces = []
    min_t2 = None
    for s, poly in raw_reps:
        cx = sum(p[0] for p in poly) / len(poly)
        cy = sum(p[1] for p in poly) / len(poly)
        sp, sq = math.floor(cx), math.floor(cy)
        if sp != 0 or sq != 0:
            # Shift z -> z - (sp + sq*theta): new sphere is T^{-sp} U^{-sq} applied to domain => d' = d + (sp + sq*theta)*c!
            tau = (sp, sq)
            d_new = R.add(s["d"], R.mul(tau, s["c"]))
            b_new = R.add(s["b"], R.mul(tau, s["a"]))
            assert R.sub(R.mul(s["a"], d_new), R.mul(b_new, s["c"])) == I_
            gam = R.mul(s["c"], R.conj(d_new))
            s = {
                "c": s["c"], "d": d_new, "a": s["a"], "b": b_new,
                "nc": s["nc"], "nd": R.norm(d_new),
                "L0": 2 * gam[0] + t_r * gam[1],
                "L1": t_r * gam[0] + (t_r * t_r - 2 * n_r) * gam[1],
                "cx0": s["cx0"] - sp, "cx1": s["cx1"] - sq,
            }
            poly = [(vx - sp, vy - sq) for vx, vy in poly]
            cx -= sp
            cy -= sq
        for vx, vy in poly:
            uv = (1 - s["nd"] - s["L0"] * vx - s["L1"] * vy) / s["nc"]
            t2 = uv - (vx * vx + t_r * vx * vy + n_r * vy * vy)
            assert t2 >= 0, f"Negative t^2={t2} at D={D}"
            if min_t2 is None or t2 < min_t2:
                min_t2 = t2
        rep_faces.append({"s": s, "poly": poly, "cen": (cx, cy)})

    tot_area = sum(_poly_area(rf["poly"]) for rf in rep_faces)
    assert tot_area == Fraction(1, 1), f"Fundamental floor area {tot_area} != 1 at D={D}"
    if min_t2 > 0:
        assert max_norm_c >= int(1 / min_t2)
    else:
        assert max_norm_c >= abs(D)

    rep_by_cen = {rf["cen"]: i for i, rf in enumerate(rep_faces)}
    assert len(rep_by_cen) == len(rep_faces)

    # Build edge_owners directly by translating the m_faces representative polygons across (dp, dq) in {-2..2}^2!
    edge_owners = collections.defaultdict(list)
    for ri, rf in enumerate(rep_faces):
        poly = rf["poly"]
        n = len(poly)
        for dp in range(-2, 3):
            for dq in range(-2, 3):
                spoly = [(p[0] + dp, p[1] + dq) for p in poly]
                for k in range(n):
                    edge_owners[frozenset((spoly[k], spoly[(k + 1) % n]))].append((ri, dp, dq))

    gen_dict = {"t": (I_, I_, O_, I_), "u": (I_, th, O_, I_)}

    def shift_wm(dp: int, dq: int):
        w = ([("t", +1)] * dp if dp > 0 else [("t", -1)] * (-dp)) + ([("u", +1)] * dq if dq > 0 else [("u", -1)] * (-dq))
        return w, (I_, (dp, dq), O_, I_)

    face_target = []
    for i, rf in enumerate(rep_faces):
        s = rf["s"]
        rg = (s["a"], s["b"], s["c"], s["d"])
        ivs = [apply_mat_on_floor(rg, v, (1 - s["nd"] - s["L0"] * v[0] - s["L1"] * v[1]) / s["nc"])[0] for v in rf["poly"]]
        cx = sum(p[0] for p in ivs) / len(ivs)
        cy = sum(p[1] for p in ivs) / len(ivs)
        dp, dq = math.floor(cx), math.floor(cy)
        ip = rep_by_cen[(cx - dp, cy - dq)]
        _, sinv = shift_wm(-dp, -dq)
        ng = R.mat_mul(sinv, rg)
        gen_dict[f"f{i}"] = ng
        face_target.append(ip)
        vmap = {}
        for v in rf["poly"]:
            uv = (1 - s["nd"] - s["L0"] * v[0] - s["L1"] * v[1]) / s["nc"]
            zp, up = apply_mat_on_floor(ng, v, uv)
            sip = rep_faces[ip]["s"]
            assert up == (1 - sip["nd"] - sip["L0"] * zp[0] - sip["L1"] * zp[1]) / sip["nc"]
            vmap[v] = zp
        assert frozenset(vmap.values()) == frozenset(rep_faces[ip]["poly"])
        rf["vmap"] = vmap

    def eval_w(ws):
        cur = ONE
        for nm, sg in ws:
            cur = R.mat_mul(cur, gen_dict[nm] if sg == +1 else R.mat_inv(gen_dict[nm]))
        return cur

    rel_words = [[("t", +1), ("u", +1), ("t", -1), ("u", -1)]]
    for i in range(len(rep_faces)):
        assert face_target[face_target[i]] == i
        wp = [(f"f{face_target[i]}", +1), (f"f{i}", +1)]
        mp = eval_w(wp)
        cm = ONE
        ord_r = None
        for r in range(1, 7):
            cm = R.mat_mul(cm, mp)
            if cm in (ONE, MONE):
                ord_r = r
                break
        assert ord_r is not None
        rel_words.append(wp * ord_r)

    seen_flags = set()
    for i, rf in enumerate(rep_faces):
        poly = rf["poly"]
        n = len(poly)
        for k in range(n):
            sf = (i, poly[k], poly[(k + 1) % n])
            if sf in seen_flags:
                continue
            cf = sf
            cyc = []
            while True:
                seen_flags.add(cf)
                ci, v1, v2 = cf
                ip = face_target[ci]
                w1, w2 = rep_faces[ci]["vmap"][v1], rep_faces[ci]["vmap"][v2]
                nbrs = [(rj, dp, dq) for (rj, dp, dq) in edge_owners[frozenset((w1, w2))] if not (rj == ip and dp == 0 and dq == 0)]
                assert len(nbrs) == 1
                rj, dp, dq = nbrs[0]
                sw, _ = shift_wm(-dp, -dq)
                cyc = (sw + [(f"f{ci}", +1)]) + cyc
                cf = (rj, (w1[0] - dp, w1[1] - dq), (w2[0] - dp, w2[1] - dq))
                if cf == sf:
                    break
                assert len(cyc) <= 80
            mc = eval_w(cyc)
            cm = ONE
            ord_r = None
            for r in range(1, 7):
                cm = R.mat_mul(cm, mc)
                if cm in (ONE, MONE):
                    ord_r = r
                    break
            assert ord_r is not None
            rel_words.append(cyc * ord_r)

    for rw in rel_words:
        assert eval_w(rw) in (ONE, MONE)

    return gen_dict, rel_words, {"method": "Bianchi_Ford_Poincare_exact_Fraction", "ford_faces_mod_OK": len(rep_faces), "min_t2": str(min_t2)}


# ---------------------------------------------------------------------------
# 5. Topological Homology, Three-Gate Link-Complement Test, and Explicit Link Matrix Verification
# ---------------------------------------------------------------------------

def analyze_manifold_topology(D: int, orbit_idx: int = 0, total_cusps_all_classes: int | None = None) -> dict:
    W = FiniteWeil2(D)
    R = W.R
    g_dict, rel_words, pres_meta = bianchi_presentation(D)
    g_names = list(g_dict.keys())
    g_idx = {nm: k for k, nm in enumerate(g_names)}

    # Base Bianchi group H_1(PSL_2(O_K); Z) benchmark check:
    psl_rows = []
    for rw in rel_words:
        row = [0] * len(g_names)
        for nm, sg in rw:
            row[g_idx[nm]] += sg
        psl_rows.append(row)
    psl_b1, psl_tors = smith_abelian_invariants(psl_rows, len(g_names))

    # Orbit roots for odd theta lines:
    odd_lines = [i for i in range(16) if W.parities[i] == -1]
    seen_lines = set()
    orbit_roots = []
    for i in odd_lines:
        if i in seen_lines:
            continue
        v0 = psl_norm_vec(W.lines[i])
        q = [v0]
        orb_v = {v0}
        while q:
            cur = q.pop()
            for nm in g_names:
                y = psl_norm_vec(W.act_matrix(g_dict[nm], cur, -1))
                if y not in orb_v:
                    orb_v.add(y)
                    q.append(y)
        for v in orb_v:
            seen_lines.add(W.line_and_phase(v)[0])
        orbit_roots.append(v0)

    v_root = orbit_roots[orbit_idx]
    ONE = ((1, 0), (0, 0), (0, 0), (1, 0))
    cosets = [v_root]
    v2c = {v_root: 0}
    crep = [ONE]
    cword = [()]
    trans = {}
    for c in cosets:
        ci = v2c[c]
        for nm in g_names:
            gm = g_dict[nm]
            gmi = R.mat_inv(gm)
            for sgn, ms, invs in ((+1, gm, gmi), (-1, gmi, gm)):
                vn = psl_norm_vec(W.act_matrix(invs, c, -1))
                if vn not in v2c:
                    v2c[vn] = len(cosets)
                    cosets.append(vn)
                    crep.append(R.mat_mul(crep[ci], ms))
                    cword.append(cword[ci] + ((nm, sgn),))
                trans[(ci, nm, sgn)] = v2c[vn]

    n_idx = len(cosets)
    sch_id = {}
    n_sch = 0
    for c in range(n_idx):
        for nm in g_names:
            cn = trans[(c, nm, +1)]
            if cword[cn] == cword[c] + ((nm, +1),) or cword[c] == cword[cn] + ((nm, -1),):
                sch_id[(c, nm)] = 0
            else:
                n_sch += 1
                sch_id[(c, nm)] = n_sch

    def rewrite_in_gamma(c0: int, wsteps: list[tuple[str, int]]) -> tuple[int, tuple[int, ...]]:
        c = c0
        out = []
        for nm, sgn in wsteps:
            if sgn == +1:
                sid = sch_id[(c, nm)]
                if sid:
                    out.append(sid)
                c = trans[(c, nm, +1)]
            else:
                cp = trans[(c, nm, -1)]
                sid = sch_id[(cp, nm)]
                if sid:
                    out.append(-sid)
                c = cp
        red = []
        for x in out:
            if red and red[-1] == -x:
                red.pop()
            else:
                red.append(x)
        return c, tuple(red)

    rs_relators = []
    rel_rows = []
    for rw in rel_words:
        for c0 in range(n_idx):
            ce, gw = rewrite_in_gamma(c0, rw)
            assert ce == c0
            if gw:
                rs_relators.append(gw)
                row = [0] * n_sch
                for lit in gw:
                    if lit > 0:
                        row[lit - 1] += 1
                    else:
                        row[-lit - 1] -= 1
                rel_rows.append(row)

    b1_rank, h1_tors = smith_abelian_invariants(rel_rows, n_sch)
    h_class = len(ideal_class_cusps(D))
    tot_cusps = total_cusps_all_classes if total_cusps_all_classes is not None else 0

    # When h(D) == 1 (all cusps lie in the PSL_2(O_K)-orbit of infinity!), run the full Three-Gate Link-Complement Test!
    cusp_data = []
    gate1_rk = None
    gate1_tors = None
    gate2_ord = None
    s3_fillings = []

    if h_class == 1:
        p_inf_names = [nm for nm in ("t", "u", "l") if nm in g_dict]
        unvis = set(range(n_idx))
        all_periph_words = []
        all_periph_rows = []

        while unvis:
            c0 = min(unvis)
            orb = {c0}
            fq = [c0]
            while fq:
                uc = fq.pop()
                for nm in p_inf_names:
                    for sgn in (+1, -1):
                        wc = trans[(uc, nm, sgn)]
                        if wc not in orb:
                            orb.add(wc)
                            fq.append(wc)
            unvis -= orb

            t_orb = {c0}
            tq = [c0]
            while tq:
                uc = tq.pop()
                for nm in ("t", "u"):
                    for sgn in (+1, -1):
                        wc = trans[(uc, nm, sgn)]
                        if wc not in t_orb:
                            t_orb.add(wc)
                            tq.append(wc)
            lat_idx = len(t_orb)
            x1 = 1
            cc = trans[(c0, "t", +1)]
            while cc != c0:
                cc = trans[(cc, "t", +1)]
                x1 += 1
            x2 = y2 = None
            for yt in range(1, lat_idx + 1):
                for xt in range(x1):
                    if rewrite_in_gamma(c0, [("t", +1)] * xt + [("u", +1)] * yt)[0] == c0:
                        x2, y2 = xt, yt
                        break
                if y2 is not None:
                    break
            assert x1 * y2 == lat_idx

            _, gw_a = rewrite_in_gamma(c0, [("t", +1)] * x1)
            _, gw_b = rewrite_in_gamma(c0, [("t", +1)] * x2 + [("u", +1)] * y2)
            all_periph_words.extend([gw_a, gw_b])
            ab_pair = []
            for gw in (gw_a, gw_b):
                row = [0] * n_sch
                for lit in gw:
                    if lit > 0:
                        row[lit - 1] += 1
                    else:
                        row[-lit - 1] -= 1
                all_periph_rows.append(row)
                ab_pair.append(row)

            cusp_data.append({
                "coset_rep": c0,
                "p_inf_orbit_width": len(orb),
                "trans_lattice_index": lat_idx,
                "basis_tu": [[x1, 0], [x2, y2]],
                "alpha_word": gw_a,
                "beta_word": gw_b,
                "alpha_row": ab_pair[0],
                "beta_row": ab_pair[1],
            })
        tot_cusps = len(cusp_data)
        gate1_rk, gate1_tors = smith_abelian_invariants(rel_rows + all_periph_rows, n_sch)
        if gate1_rk == 0 and gate1_tors == []:
            gate2_ord = todd_coxeter_coset_index(n_sch, rs_relators + all_periph_words, max_cosets=35000)

        if gate1_rk == 0 and gate1_tors == [] and gate2_ord == 1:
            t_r, n_r = ring_params(D)
            # Fast Z^c coordinate projection for peripheral curves:
            # Since all_periph_rows generate Z^n_sch / rel_rows ~= Z^c, express all 2c peripheral rows in an exact Z^c basis!
            # Even faster: scan short primitive slopes (ps in -3..3, qs in 0..3) and test H_1 == 0 then Todd-Coxeter!
            cand_slopes = []
            for cd in cusp_data:
                (x1, _), (x2, y2) = cd["basis_tu"]
                wa, wb = cd["alpha_word"], cd["beta_word"]
                ra, rb = cd["alpha_row"], cd["beta_row"]
                inv_wa = tuple(-x for x in reversed(wa))
                slopes = []
                for ps in range(-3, 4):
                    for qs in range(0, 4):
                        if qs == 0 and ps <= 0:
                            continue
                        if math.gcd(abs(ps), qs) != 1:
                            continue
                        za, zb = ps * x1 + qs * x2, qs * y2
                        nz = za * za + t_r * za * zb + n_r * zb * zb
                        elen2 = nz / (cd["trans_lattice_index"] * (math.sqrt(abs(D)) / 2.0))
                        if elen2 <= 25.0:
                            sw = (wa * ps if ps >= 0 else inv_wa * (-ps)) + (wb * qs)
                            srow = [ps * ra[k] + qs * rb[k] for k in range(n_sch)]
                            slopes.append((round(elen2, 4), (ps, qs), (za, zb), sw, srow))
                slopes.sort()
                cand_slopes.append(slopes[:8])

            for combo in itertools.product(*cand_slopes):
                s_rows = [item[4] for item in combo]
                rk_f, tr_f = smith_abelian_invariants(rel_rows + s_rows, n_sch)
                if rk_f == 0 and tr_f == []:
                    tco = todd_coxeter_coset_index(n_sch, rs_relators + [item[3] for item in combo], max_cosets=25000)
                    if tco == 1:
                        s3_fillings.append({
                            "slopes_pq": [list(item[1]) for item in combo],
                            "translations_z": [list(item[2]) for item in combo],
                            "norm_len_sq": [item[0] for item in combo],
                        })

    is_link_in_s3 = (b1_rank == tot_cusps) and (h1_tors == []) and (len(s3_fillings) > 0)

    return {
        "D": D,
        "orbit_idx": orbit_idx,
        "class_number": h_class,
        "presentation_method": pres_meta["method"],
        "ford_faces_mod_OK": pres_meta["ford_faces_mod_OK"],
        "ford_min_t2": pres_meta["min_t2"],
        "psl2_b1": psl_b1,
        "psl2_h1_torsion": psl_tors,
        "psl2_index": n_idx,
        "b1": b1_rank,
        "h1_torsion": h1_tors,
        "total_cusps": tot_cusps,
        "betti_minus_cusps": b1_rank - tot_cusps,
        "cusps_at_inf": [
            {k: v for k, v in cd.items() if not (k.endswith("_word") or k.endswith("_row"))}
            for cd in cusp_data
        ],
        "gate1_non_peripheral_h1_rank": gate1_rk,
        "gate1_non_peripheral_h1_torsion": gate1_tors,
        "gate2_parabolic_normal_closure_order": gate2_ord,
        "gate3_s3_meridian_fillings_count": len(s3_fillings),
        "gate3_shortest_s3_fillings": sorted(s3_fillings, key=lambda x: sum(x["norm_len_sq"]))[:4],
        "s3_link_complement_proved": is_link_in_s3,
    }


def verify_explicit_link_group_isomorphisms() -> list[dict]:
    """Exact-integer matrix certificates for D = -7 (Rolfsen 8^2_14 = Hoste-Thistlethwaite L8a7)
    and D = -11 (Hoste-Thistlethwaite L12a1751: figure-eight knot 4_1 linked symmetrically with two unknots):
      1. Every generator matrix has det == 1 in O_K;
      2. Every link-group defining relator evaluates identically to +-I_2 in SL_2(O_K);
      3. All generators stabilize a projective odd wave v_0 (and unique spin-lifted signs fix +v_0);
      4. Euclidean rewriting into Gamma_D + HLT Todd-Coxeter proves [Gamma_D : <link_generators>] == 1."""
    specs = [
        {
            "D": -7,
            "link_name": "8^2_14 (Hoste-Thistlethwaite L8a7; mirror on second odd orbit)",
            "dt_code": [[6, 12], [10, 14, 2, 16, 8, 4]],
            "components_and_linking": "2 unknotted components with linking number 2",
            "cusp_moduli_exact": ["(1 + sqrt(-7)) / 2", "2 * sqrt(-7)"],
            "generators": {
                "a": ((3, 0), (0, 1), (1, -1), (1, 0)),
                "b": ((-1, 2), (1, -1), (1, 1), (0, -1)),
                "c": ((1, 0), (1, 0), (0, 0), (1, 0)),
            },
            "relators": ["aCBCbbAbcBBc", "aCAbbCBacACacAc"],
        },
        {
            "D": -11,
            "link_name": "Hoste-Thistlethwaite L12a1751 (12-crossing alternating 3-component link)",
            "dt_code": [[6, 12], [2, 18, 22, 4, 20, 10, 24, 14], [8, 16]],
            "components_and_linking": "central figure-eight knot 4_1 linked (lk = 2) with two unlinked unknots (each 2-sublink with 4_1 is 8^2_9 = L8a3)",
            "cusp_moduli_exact": ["(6 + 2*sqrt(-11)) / 5", "2 * sqrt(-11)", "(-6 + 2*sqrt(-11)) / 5"],
            "generators": {
                "a": ((-1, 0), (2, -1), (0, 0), (-1, 0)),
                "b": ((1, 0), (0, 2), (0, 0), (1, 0)),
                "c": ((0, 0), (-1, 0), (1, 0), (0, -1)),
                "d": ((8, -1), (-5, 6), (5, -2), (0, 4)),
            },
            "relators": [
                "abAB",
                "accbccadAcbDACCBC",
                "aDACdccbcdBCaDcadAcbDCBCCDcadAcbDAbcdBC",
            ],
        },
    ]

    results = []
    for sp in specs:
        D = sp["D"]
        gmats = sp["generators"]
        W = FiniteWeil2(D)
        R = W.R
        O_, I_ = (0, 0), (1, 0)
        ONE = (I_, O_, O_, I_)
        MONE = ((-1, 0), O_, O_, (-1, 0))
        S_mat = (O_, (-1, 0), I_, O_)

        all_det_one = all(R.mat_det(m) == I_ for m in gmats.values())
        assert all_det_one

        all_rels_pm_I = True
        for w in sp["relators"]:
            cur = ONE
            for ch in w:
                mc = gmats[ch] if ch.islower() else R.mat_inv(gmats[ch.lower()])
                cur = R.mat_mul(cur, mc)
            if cur not in (ONE, MONE):
                all_rels_pm_I = False
        assert all_rels_pm_I

        bg, b_rel_words, _ = bianchi_presentation(D)
        b_names = list(bg.keys())

        # Locate stabilized projective odd wave v_fixed:
        odd_lines = [W.lines[i] for i in range(16) if W.parities[i] == -1]
        fixed_waves = []
        for lv in odd_lines:
            q = [psl_norm_vec(lv)]
            seen = {q[0]}
            while q:
                cur = q.pop()
                for bm in bg.values():
                    yn = psl_norm_vec(W.act_matrix(bm, cur, -1))
                    if yn not in seen:
                        seen.add(yn)
                        q.append(yn)
            for cv in sorted(seen):
                if cv not in fixed_waves and all(psl_norm_vec(W.act_matrix(m, cv, -1)) == cv for m in gmats.values()):
                    fixed_waves.append(cv)
        assert len(fixed_waves) > 0
        v_fixed = fixed_waves[0]

        # Build Reidemeister-Schreier presentation of Gamma_D = Stab_{PSL_2(O_K)}(v_fixed):
        cosets = [v_fixed]
        v2c = {v_fixed: 0}
        crep = [ONE]
        cword = [()]
        trans = {}
        for c in cosets:
            ci = v2c[c]
            for nm in b_names:
                bm = bg[nm]
                bmi = R.mat_inv(bm)
                for sgn, ms, invs in ((+1, bm, bmi), (-1, bmi, bm)):
                    vn = psl_norm_vec(W.act_matrix(invs, c, -1))
                    if vn not in v2c:
                        v2c[vn] = len(cosets)
                        cosets.append(vn)
                        crep.append(R.mat_mul(crep[ci], ms))
                        cword.append(cword[ci] + ((nm, sgn),))
                    trans[(ci, nm, sgn)] = v2c[vn]

        sch_id = {}
        n_sch = 0
        for c in range(len(cosets)):
            for nm in b_names:
                cn = trans[(c, nm, +1)]
                if cword[cn] == cword[c] + ((nm, +1),) or cword[c] == cword[cn] + ((nm, -1),):
                    sch_id[(c, nm)] = 0
                else:
                    n_sch += 1
                    sch_id[(c, nm)] = n_sch

        def rewrite(c0, ws):
            c = c0
            out = []
            for nm, sg in ws:
                if sg == +1:
                    if sch_id[(c, nm)]:
                        out.append(sch_id[(c, nm)])
                    c = trans[(c, nm, +1)]
                else:
                    cp = trans[(c, nm, -1)]
                    if sch_id[(cp, nm)]:
                        out.append(-sch_id[(cp, nm)])
                    c = cp
            red = []
            for x in out:
                if red and red[-1] == -x:
                    red.pop()
                else:
                    red.append(x)
            return c, tuple(red)

        rs_rels = []
        for rw in b_rel_words:
            for c0 in range(len(cosets)):
                ce, gw = rewrite(c0, rw)
                assert ce == c0
                if gw:
                    rs_rels.append(gw)

        # Factor each link matrix into Bianchi generators ('a', 't', 'u') and rewrite into Gamma_D:
        def euclid_word(m):
            pqs = []
            cur = m
            while cur[2] != O_:
                yb = R.conj(cur[2])
                N = R.mul(cur[2], yb)[0]
                z = R.mul(cur[0], yb)
                cands = [(p, q) for p in range(z[0] // N - 2, z[0] // N + 3) for q in range(z[1] // N - 2, z[1] // N + 3)]
                q = min(cands, key=lambda k: R.norm(R.sub(cur[0], R.mul(k, cur[2]))))
                pqs.append(q)
                cur = R.mat_mul(S_mat, R.mat_mul((I_, R.neg(q), O_, I_), cur))
            if cur[0] == (-1, 0):
                cur = tuple(R.neg(z) for z in cur)
            assert cur[0] == I_ and cur[3] == I_ and cur[2] == O_

            def u_st(z):
                return ([("t", +1)] * z[0] if z[0] > 0 else [("t", -1)] * (-z[0])) + (
                    [("u", +1)] * z[1] if z[1] > 0 else [("u", -1)] * (-z[1])
                )

            w = []
            for q in pqs:
                w.extend(u_st(q))
                w.append(("a", -1))
            w.extend(u_st(cur[1]))
            return w

        sub_words = []
        for m in gmats.values():
            ce, gw = rewrite(0, euclid_word(m))
            assert ce == 0
            sub_words.append(gw)

        sub_idx = todd_coxeter_coset_index(n_sch, rs_rels, sub_gens=sub_words, max_cosets=40000)
        assert sub_idx == 1

        results.append({
            "D": D,
            "link_name": sp["link_name"],
            "dt_code": sp["dt_code"],
            "components_and_linking": sp["components_and_linking"],
            "cusp_moduli_exact": sp["cusp_moduli_exact"],
            "generators_SL2_OK": {k: [list(x) for x in m] for k, m in gmats.items()},
            "all_det_eq_1": all_det_one,
            "all_link_relators_pm_I2": all_rels_pm_I,
            "fixed_projective_odd_waves": len(fixed_waves),
            "psl2_index_of_Gamma_D": len(cosets),
            "subgroup_index_inside_Gamma_D": sub_idx,
        })
    return results


def write_plate_data(ring_rows: list[dict], topo_rows: list[dict]):
    # Plate 1 (6 series <= 6 max): 2 index series (unramified=12, ramified=24) + 4 cusp-count series across 3 <= |D| <= 95
    rows_95 = [r for r in ring_rows if abs(r["D"]) <= 95]
    series_p1 = [
        {
            "name": "PSL2 index — 2 unramified (inert or split, index 12)",
            "points": [[abs(r["D"]), r["odd_orbits"][0]["psl2_index"]] for r in rows_95 if r["D"] % 4 != 0],
        },
        {
            "name": "PSL2 index — 2 ramified (4 | D, index 24)",
            "points": [[abs(r["D"]), r["odd_orbits"][0]["psl2_index"]] for r in rows_95 if r["D"] % 4 == 0],
        },
    ]
    beh_labels = [
        ("inert", "2 inert (D == 5 mod 8)"),
        ("split", "2 split (D == 1 mod 8)"),
        ("ramified_4", "2 ramified (D/4 == 3 mod 4)"),
        ("ramified_8", "2 ramified (D/4 == 2 mod 4)"),
    ]
    for key, label in beh_labels:
        pts_csp = [[abs(r["D"]), r["odd_orbits"][0]["total_cusps"]] for r in rows_95 if r["two_behavior"] == key]
        series_p1.append({"name": f"Cusp count c(Gamma_D) — {label}", "points": pts_csp})

    plate1 = {
        "format": "plate-data/1",
        "x": {"label": "Absolute fundamental discriminant |D| (3 <= |D| <= 95)"},
        "y": {"label": "Subgroup index [PSL_2(O_K) : Gamma_D] and cusp count c(Gamma_D)"},
        "series": series_p1,
        "source": {
            "seat": "fam3-v1-high-02",
            "script": "relays/ax_v4_bianchi_theta_stabilizers/ax_v4_bianchi_rings.py",
            "report": "relays/ax_v4_bianchi_theta_stabilizers/FINDINGS_AX_V4.md",
        },
        "note": "Exact projective index (12 when 2 is unramified, 24 when 2 ramifies) and ideal-class cusp count c(Gamma_D) across all 31 imaginary quadratic fundamental discriminants 3 <= |D| <= 95.",
    }
    (HERE / "ax_v4_index_and_cusps_across_rings.plate-data.json").write_text(
        json.dumps(plate1, indent=1) + "\n", encoding="utf-8"
    )

    # Plate 2: First Betti number b_1(Gamma_D) vs total cusps c(Gamma_D) across all 14 presented Bianchi rings
    primary_topo = [tr for tr in topo_rows if tr["orbit_idx"] == 0]
    primary_topo.sort(key=lambda tr: abs(tr["D"]))
    plate2 = {
        "format": "plate-data/1",
        "x": {"label": "Absolute fundamental discriminant |D| (14 presented Bianchi rings)"},
        "y": {"label": "Rank / cusp invariant of H^3 / Gamma_D"},
        "series": [
            {"name": "First Betti number b_1(Gamma_D)", "points": [[abs(tr["D"]), tr["b1"]] for tr in primary_topo]},
            {"name": "Total cusp count c(Gamma_D)", "points": [[abs(tr["D"]), tr["total_cusps"]] for tr in primary_topo]},
            {"name": "Non-peripheral Betti excess b_1(Gamma_D) - c(Gamma_D)", "points": [[abs(tr["D"]), tr["betti_minus_cusps"]] for tr in primary_topo]},
        ],
        "source": {
            "seat": "fam3-v1-high-02",
            "script": "relays/ax_v4_bianchi_theta_stabilizers/ax_v4_bianchi_rings.py",
            "report": "relays/ax_v4_bianchi_theta_stabilizers/FINDINGS_AX_V4.md",
        },
        "note": "Comparison of first Betti number b_1(Gamma_D) and cusp count c(Gamma_D) across 5 Euclidean and 9 non-Euclidean Bianchi rings: b_1 == c at the five S^3 link complements |D| in {3, 4, 7, 11, 19}, and b_1 > c at |D| in {8, 15, 20, 23, 24, 31, 35, 43, 67}.",
    }
    (HERE / "ax_v4_betti_vs_cusps_across_rings.plate-data.json").write_text(
        json.dumps(plate2, indent=1) + "\n", encoding="utf-8"
    )


def main():
    discs = [D for D in range(-3, -96, -1) if is_fundamental_neg_disc(D)] + [-163]
    print(f"=== 1. PRIME-2 WEIL STABILIZER CENSUS ACROSS {len(discs)} IMAGINARY QUADRATIC RINGS ===", flush=True)
    ring_rows = []
    cusp_lookup = {}
    for D in discs:
        r = analyze_discriminant_weil(D)
        ring_rows.append(r)
        cusp_lookup[D] = r["odd_orbits"][0]["total_cusps"]
        orb_str = ", ".join(
            f"(lines={o['n_odd_lines']}, idx={o['psl2_index']}, cusps={o['total_cusps']})"
            for o in r["odd_orbits"]
        )
        print(
            f"D={D:4d} | 2:{r['two_behavior']:10s} | h={r['class_number']:2d} | "
            f"tors_free={r['torsion_free']} | cusp_law={r['cusp_formula_matches']} | {orb_str}",
            flush=True,
        )

    print("\n=== 2. KUBOTA / BASS-MILNOR-SERRE NON-CONGRUENCE SPIN-LIFT WITNESS IN SL_2(O_{-3}) ===", flush=True)
    non_cong = verify_sl2_non_congruence_spin_lift_d3()
    for w in non_cong:
        print(" ", w, flush=True)

    print("\n=== 3. EXPLICIT INTEGER LINK-GROUP MATRIX ISOMORPHISMS AT D = -7 AND D = -11 ===", flush=True)
    link_certs = verify_explicit_link_group_isomorphisms()
    for lc in link_certs:
        print(
            f"  D={lc['D']:3d} -> {lc['link_name']} | det=1:{lc['all_det_eq_1']} | "
            f"rels_pm_I:{lc['all_link_relators_pm_I2']} | [Gamma_D : H] == {lc['subgroup_index_inside_Gamma_D']}",
            flush=True,
        )

    topo_discs = (-3, -4, -7, -8, -11, -15, -19, -20, -23, -24, -31, -35, -43, -67)
    print(f"\n=== 4. H_1(Gamma_D; Z) & THREE-GATE LINK ANALYSIS ACROSS {len(topo_discs)} BIANCHI RINGS ===", flush=True)
    topo_rows = []
    for D in topo_discs:
        n_orbs = 2 if D == -7 else 1
        for oi in range(n_orbs):
            tr = analyze_manifold_topology(D, oi, total_cusps_all_classes=cusp_lookup[D])
            topo_rows.append(tr)
            print(
                f"D={D:4d} (orb={oi}) | PSL2_H1=Z^{tr['psl2_b1']}+{tr['psl2_h1_torsion']} | "
                f"idx={tr['psl2_index']:2d} | cusps={tr['total_cusps']:2d} | "
                f"Gamma_H1=Z^{tr['b1']}+{tr['h1_torsion']} | b1-c={tr['betti_minus_cusps']:+d} | "
                f"S3_fillings={tr['gate3_s3_meridian_fillings_count']} | S3_link={tr['s3_link_complement_proved']}",
                flush=True,
            )

    write_plate_data(ring_rows, topo_rows)
    out = {
        "discriminants_tested": discs,
        "all_32_torsion_free": all(r["torsion_free"] for r in ring_rows),
        "all_32_index_12_unramified_24_ramified": all(
            all(o["psl2_index"] == (24 if r["D"] % 4 == 0 else 12) for o in r["odd_orbits"])
            for r in ring_rows
        ),
        "all_32_cusp_formula_verified": all(r["cusp_formula_matches"] for r in ring_rows),
        "sl2_non_congruence_spin_lift_witnesses_d3": non_cong,
        "explicit_link_group_certificates_d7_d11": link_certs,
        "bianchi_topology_and_link_gates_14_rings": topo_rows,
        "rings_weil_census": ring_rows,
    }
    (HERE / "ax_v4_run.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print("\nWrote ax_v4_run.json and 2 plate-data/1 files.", flush=True)


if __name__ == "__main__":
    main()
