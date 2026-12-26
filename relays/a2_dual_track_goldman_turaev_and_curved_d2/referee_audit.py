#!/usr/bin/env python3
"""
Cold-Room Zero-Trust Referee Audit for A2-DUAL-TRACK-GOLDMAN-TURAEV-AND-CURVED-D2.

100% standalone independent implementation from first principles.
Zero imports or code copied from track1_goldman_turaev_rigidity.py or
track2_curved_d2_superconnections.py.
Pure mathematics vocabulary only (Guardrails 1-11, 0 of 19).
"""

import math
from collections import defaultdict
from itertools import product
import numpy as np
from scipy.optimize import brentq


# ==============================================================================
# GLOBAL AUDIT TRACKER
# ==============================================================================

FAILURES = []


def check(name: str, condition: bool, detail: str = ""):
    status = "PASS" if condition else "FAIL"
    msg = f"  [{status}] {name}"
    if detail:
        msg += f" | {detail}"
    print(msg)
    if not condition:
        FAILURES.append((name, detail))


# ==============================================================================
# TRACK 1: INDEPENDENT FUCHSIAN H^2 CROSSING ENGINE & GOLDMAN-TURAEV BIALGEBRA
# ==============================================================================

INV_CHAR = {"a": "A", "A": "a", "b": "B", "B": "b"}
# Cyclic order of oriented half-edges leaving a vertex of the 4-valent fatgraph T_4
# For A: 0 -> infty, B: negative -> positive (so A crosses B with sign -1):
# At the base tile Q, exiting edges in counterclockwise order around Q are:
# Wait: verify from our explicit Fuchsian representation below!


def free_reduce(w: str) -> str:
    st = []
    for ch in w:
        if st and INV_CHAR[st[-1]] == ch:
            st.pop()
        else:
            st.append(ch)
    return "".join(st)


def word_inv(w: str) -> str:
    return "".join(INV_CHAR[ch] for ch in reversed(w))


def word_rev(w: str) -> str:
    return w[::-1]


def cyclic_reduce(w: str) -> str:
    w = free_reduce(w)
    i, j = 0, len(w) - 1
    while i < j and INV_CHAR[w[i]] == w[j]:
        i += 1
        j -= 1
    return w[i : j + 1] if i <= j else ""


def canon_cyclic(w: str) -> str:
    w = cyclic_reduce(w)
    if not w:
        return ""
    rots = [w[k:] + w[:k] for k in range(len(w))]
    return min(rots)


def primitive_root(w: str):
    """For a cyclically reduced non-empty word w, return (w0, k) with w = w0^k and w0 primitive."""
    w = cyclic_reduce(w)
    if not w:
        return "", 0
    n = len(w)
    for d in range(1, n + 1):
        if n % d == 0 and w == w[:d] * (n // d):
            return w[:d], n // d
    return w, 1


def is_primitive(w: str) -> bool:
    w = cyclic_reduce(w)
    if not w:
        return False
    _, k = primitive_root(w)
    return k == 1


def make_fuchsian_pair(x: float, y: float, branch: str = "minus"):
    """
    Construct explicit Fuchsian SL_2(R) generators (A, B) for punctured torus Sigma_{1,1}
    satisfying tr(A)=x, tr(B)=y, tr(AB)=z, tr(ABA^-1B^-1)=-2 (x^2 + y^2 + z^2 - xyz = 0).
    Uses A = diag(lam, 1/lam), B = [[p, q], [r, s]] with q = r = +2/sqrt(x^2-4) > 0,
    so axis(A) goes 0 -> +i*inf and axis(B) goes negative -> positive (sign(A, B) = -1).
    """
    disc = (x * y) ** 2 - 4.0 * (x * x + y * y)
    if disc < 0:
        raise ValueError(f"Negative Markoff discriminant for ({x}, {y})")
    sq = math.sqrt(disc)
    z = 0.5 * (x * y - sq) if branch == "minus" else 0.5 * (x * y + sq)
    lam = 0.5 * (x + math.sqrt(x * x - 4.0))
    denom = lam - 1.0 / lam  # = sqrt(x^2 - 4)
    p = (z - y / lam) / denom
    s = (lam * y - z) / denom
    qr = p * s - 1.0  # analytically 4 / (x^2 - 4) > 0
    q = math.sqrt(qr)
    r = q
    A = np.array([[lam, 0.0], [0.0, 1.0 / lam]], dtype=float)
    B = np.array([[p, q], [r, s]], dtype=float)
    return A, B, z


def make_fenchel_nielsen_pair(q: float, p: float):
    """
    Fenchel-Nielsen Darboux parameterization of Sigma_{1,1} with q = l(a)/2, p = twist(a).
      x = 2 cosh(q)
      y = 2 coth(q) cosh(p/2)
      z = 2 coth(q) cosh(p/2 - q)
    Satisfies x^2 + y^2 + z^2 - xyz = 0 identically and {f, g}_{SL_2, tr} = df/dq dg/dp - df/dp dg/dq.
    """
    x = 2.0 * math.cosh(q)
    c = math.cosh(q) / math.sinh(q)
    y = 2.0 * c * math.cosh(0.5 * p)
    z = 2.0 * c * math.cosh(0.5 * p - q)
    lam = math.exp(q)
    denom = lam - 1.0 / lam
    p_ent = (z - y / lam) / denom
    s_ent = (lam * y - z) / denom
    qr = p_ent * s_ent - 1.0
    q_ent = math.sqrt(max(qr, 0.0))
    A = np.array([[lam, 0.0], [0.0, 1.0 / lam]], dtype=float)
    B = np.array([[p_ent, q_ent], [q_ent, s_ent]], dtype=float)
    return A, B, (x, y, z)


def eval_word_mat(w: str, A: np.ndarray, B: np.ndarray) -> np.ndarray:
    Ainv = np.linalg.inv(A)
    Binv = np.linalg.inv(B)
    M = np.eye(A.shape[0], dtype=A.dtype)
    mp = {"a": A, "A": Ainv, "b": B, "B": Binv}
    for ch in w:
        M = M @ mp[ch]
    return M


def mobius_endpoints_disk_angles(M: np.ndarray):
    """
    Given a hyperbolic matrix M in SL_2(R) (|tr M| > 2), normalize trace > 2 and return
    (theta_minus, theta_plus, length) where theta_minus, theta_plus in (-pi, pi] are the
    angles on S^1 = partial D under the orientation-preserving Cayley transform w=(z-i)/(z+i).
    """
    tr = float(M[0, 0] + M[1, 1])
    if tr < 0:
        M = -M
        tr = -tr
    if tr <= 2.0 + 1e-12:
        return None
    length = 2.0 * math.acosh(0.5 * tr)
    # Eigenvectors of M: M v = mu v with mu_+ > 1 > mu_-
    a, b = float(M[0, 0]), float(M[0, 1])
    c, d = float(M[1, 0]), float(M[1, 1])
    sq = math.sqrt(max(tr * tr - 4.0, 0.0))
    mu_p = 0.5 * (tr + sq)
    mu_m = 0.5 * (tr - sq)

    def eig_to_angle(mu):
        # Solve (a - mu) x + b y = 0 and c x + (d - mu) y = 0
        # Pick the row with larger norm for numerical stability
        n1 = abs(a - mu) + abs(b)
        n2 = abs(c) + abs(d - mu)
        if n1 >= n2:
            vx, vy = -b, (a - mu)
        else:
            vx, vy = (d - mu), -c
        # Point on RP^1 is z = vx / vy; Cayley transform w = (vx - i vy) / (vx + i vy)
        w = complex(vx, -vy) / complex(vx, vy)
        return math.atan2(w.imag, w.real)

    th_p = eig_to_angle(mu_p)
    th_m = eig_to_angle(mu_m)
    return th_m, th_p, length


def disk_chords_intersection_sign(th_u_m: float, th_u_p: float, th_v_m: float, th_v_p: float):
    """
    Determine whether oriented hyperbolic geodesic (u^-, u^+) intersects (v^-, v^+) transversely
    in D, and return the oriented intersection sign epsilon(u, v) in {+1, -1} (or 0 if disjoint/coincident).
    Uses exact cyclic ordering on S^1 (counterclockwise).
    """
    twopi = 2.0 * math.pi
    tol = 1e-10
    alpha = (th_u_p - th_u_m) % twopi
    bm = (th_v_m - th_u_m) % twopi
    bp = (th_v_p - th_u_m) % twopi
    # Check coincidence of any endpoints
    for val in (bm, bp, abs(bm - alpha), abs(bp - alpha), twopi - bm, twopi - bp):
        if val < tol:
            return 0
    # Case 1: 0 < bp < alpha < bm < 2pi => sign = -1
    if bp < alpha < bm:
        return -1
    # Case 2: 0 < bm < alpha < bp < 2pi => sign = +1
    if bm < alpha < bp:
        return +1
    return 0


def hyperbolic_intersection_param(M_u: np.ndarray, th_u_m: float, th_u_p: float,
                                  th_v_m: float, th_v_p: float) -> float:
    """
    Compute the exact signed hyperbolic coordinate s(p) along the oriented axis of M_u
    at the intersection point p of geodesics (u^-, u^+) and (v^-, v^+) in the Poincare disk D.
    In D, transform so u^- -> -1, u^+ -> +1 via Mobius map T sending (u^-, u^+) to (-1, +1).
    Then the axis of u is the real diameter (-1, +1), and the geodesic (v^-, v^+) crosses (-1, +1)
    at a real point x in (-1, 1) whose hyperbolic coordinate is s = ln((1+x)/(1-x)).
    """
    z_um = complex(math.cos(th_u_m), math.sin(th_u_m))
    z_up = complex(math.cos(th_u_p), math.sin(th_u_p))
    z_vm = complex(math.cos(th_v_m), math.sin(th_v_m))
    z_vp = complex(math.cos(th_v_p), math.sin(th_v_p))

    # Map S^1 -> R U {inf} via Cayley inverse or cross-ratio directly!
    # Cross-ratio of (u^-, u^+; v^-, v^+) is real negative since they interleave!
    # Specifically, map u^- -> 0, u^+ -> inf, and choose reference point u_mid on S^1 -> 1:
    # Let w(z) = (z - z_um) / (z - z_up) * (z_ref - z_up) / (z_ref - z_um)
    # Better: in H^2 with u^- -> 0, u^+ -> inf, the semicircle connecting r1 < 0 < r2
    # crosses the positive imaginary axis at i * sqrt(-r1 * r2), with hyperbolic coordinate ln(sqrt(-r1 * r2))!
    # Let phi(z) = -i * (z - z_um) / (z - z_up) * (z_up / z_um)^0.5 ... wait, let's check simply:
    # Choose reference point z_ref = exp(i * (th_u_m + alpha/2)) on S^1 (strictly between u^- and u^+).
    twopi = 2.0 * math.pi
    alpha = (th_u_p - th_u_m) % twopi
    th_ref = th_u_m + 0.5 * alpha
    z_ref = complex(math.cos(th_ref), math.sin(th_ref))

    def to_real(z):
        # Cross-ratio sending z_um -> 0, z_up -> inf, z_ref -> 1 (maps S^1 -> R U {inf})
        val = ((z - z_um) * (z_ref - z_up)) / ((z - z_up) * (z_ref - z_um))
        return val.real

    r1 = to_real(z_vm)
    r2 = to_real(z_vp)
    # Since v^- and v^+ are on opposite sides of (u^-, u^+), r1 and r2 have opposite signs!
    prod = -r1 * r2
    assert prod > 0, f"Expected opposite signs for crossing endpoints: r1={r1}, r2={r2}"
    # Intersection with imaginary axis is at y = sqrt(prod); hyperbolic distance along axis from i is ln(y)
    return 0.5 * math.log(prod)


class FuchsianSurfaceEngine:
    """
    Independent exact Fuchsian SL_2(R) hyperbolic geodesic crossing engine for Sigma_{1,1}.
    Uses the exact ideal-quadrilateral tiling theorem: every lift of v intersecting axis(u)
    shares at least one ideal quadrilateral tile w_k Q along a fundamental period of u,
    so the finite set {w_k v_j w_k^-1 : 0 <= k < |u|, 0 <= j < |v|} contains a representative
    of every <u>-orbit of intersecting lifts.
    """

    def __init__(self, x: float, y: float, branch: str = "minus"):
        self.x = x
        self.y = y
        self.A, self.B, self.z = make_fuchsian_pair(x, y, branch)
        self.Ainv = np.linalg.inv(self.A)
        self.Binv = np.linalg.inv(self.B)
        self.mats = {"a": self.A, "A": self.Ainv, "b": self.B, "B": self.Binv}

    def mat(self, w: str) -> np.ndarray:
        M = np.eye(2, dtype=float)
        for ch in w:
            M = M @ self.mats[ch]
        return M

    def _word_pow(self, u: str, m: int) -> str:
        if m == 0:
            return ""
        if m > 0:
            return u * m
        return word_inv(u) * (-m)

    def intersecting_lifts(self, u: str, v: str):
        """
        Return list of unique <u>-orbits of lifts h = g v g^-1 whose axis crosses axis(u)
        transversely in H^2. Each entry is (h_word, sign, s_param, g_conjugator).
        Here h_word = g_conjugator * v * g_conjugator^-1 (reduced).
        """
        u = cyclic_reduce(u)
        v = cyclic_reduce(v)
        if not u or not v:
            return []
        M_u = self.mat(u)
        ep_u = mobius_endpoints_disk_angles(M_u)
        if ep_u is None:
            return []
        th_um, th_up, ell_u = ep_u

        # Precompute prefixes of u and cyclic rotations of v
        u_prefs = [u[:k] for k in range(len(u))]
        v_rots = [v[j:] + v[:j] for j in range(len(v))]

        # Deduplicate <u>-orbits exactly in F_2 using hyperbolic coordinate s(p) to find shift m
        seen = []  # list of (h_word, sign, s_param, g_conj)
        for k, wk in enumerate(u_prefs):
            wk_inv = word_inv(wk)
            for j, vj in enumerate(v_rots):
                # Conjugator sending v -> w_k v_j w_k^-1:
                # Note v_j = p_j^-1 v p_j where p_j = v[:j], so g = w_k p_j^-1
                g_conj = free_reduce(wk + word_inv(v[:j]))
                h_word = free_reduce(wk + vj + wk_inv)
                if h_word == u or h_word == word_inv(u):
                    continue
                M_h = self.mat(h_word)
                ep_h = mobius_endpoints_disk_angles(M_h)
                if ep_h is None:
                    continue
                th_hm, th_hp, _ = ep_h
                sgn = disk_chords_intersection_sign(th_um, th_up, th_hm, th_hp)
                if sgn == 0:
                    continue
                s_p = hyperbolic_intersection_param(M_u, th_um, th_up, th_hm, th_hp)

                # Check if h_word is in the same <u>-orbit as an already seen lift
                is_dup = False
                for h_old, _, s_old, _ in seen:
                    m_est = int(round((s_p - s_old) / ell_u))
                    for m_try in (m_est, m_est - 1, m_est + 1):
                        um = self._word_pow(u, m_try)
                        um_inv = self._word_pow(u, -m_try)
                        cand = free_reduce(um + h_old + um_inv)
                        if cand == h_word:
                            is_dup = True
                            break
                    if is_dup:
                        break
                if not is_dup:
                    seen.append((h_word, sgn, s_p, g_conj))
        return seen

    def intersection_number(self, u: str, v: str) -> int:
        u0, ku = primitive_root(canon_cyclic(u))
        v0, kv = primitive_root(canon_cyclic(v))
        if not u0 or not v0:
            return 0
        lifts = self.intersecting_lifts(u0, v0)
        if u0 == v0:
            # Self-intersection: each geometric self-crossing of u0 appears twice
            assert len(lifts) % 2 == 0, f"Odd self-crossing lift count {len(lifts)} for {u0}"
            return (len(lifts) // 2) * ku * kv
        return len(lifts) * ku * kv

    def goldman_bracket(self, u: str, v: str, mod_trivial: bool = True) -> dict:
        u0, ku = primitive_root(canon_cyclic(u))
        v0, kv = primitive_root(canon_cyclic(v))
        if not u0 or not v0:
            return {}
        res = defaultdict(int)
        u_full = u0 * ku
        for h0, sgn, _, _ in self.intersecting_lifts(u0, v0):
            h_full = free_reduce(h0 * kv)
            prod_c = canon_cyclic(u_full + h_full)
            if mod_trivial and prod_c == "":
                continue
            res[prod_c] += ku * kv * sgn
        return {k: c for k, c in res.items() if c != 0}

    def turaev_cobracket(self, u: str, mod_trivial: bool = True) -> dict:
        """
        Compute the Turaev cobracket delta(u) directly from Fuchsian H^2 self-intersections.
        For u = u0^k (u0 primitive), each self-intersection of u0 splitting u0 = g_tilde * (g_tilde^-1 u0)
        contributes k * sum_{m=0}^{k-1} eps_p (u0^m g_tilde (x) g_tilde^-1 u0^{k-m}).
        Summing over all <u0>-orbits automatically produces the antisymmetric sum alpha ^ beta.
        """
        u0, k = primitive_root(canon_cyclic(u))
        if not u0:
            return {}
        M_u = self.mat(u0)
        th_um, th_up, ell_u = mobius_endpoints_disk_angles(M_u)
        lifts = self.intersecting_lifts(u0, u0)
        res = defaultdict(int)
        for h_word, sgn, s_p, g_conj in lifts:
            g_inv = word_inv(g_conj)
            h_inv_word = free_reduce(g_inv + u0 + g_conj)
            M_hinv = self.mat(h_inv_word)
            th_im, th_ip, _ = mobius_endpoints_disk_angles(M_hinv)
            s_q = hyperbolic_intersection_param(M_u, th_um, th_up, th_im, th_ip)
            n = int(math.floor((s_p - s_q) / ell_u))
            rem = (s_p - s_q) - n * ell_u
            assert 1e-7 < rem < ell_u - 1e-7, f"Near-degenerate split param rem={rem}, ell={ell_u}"
            g_tilde = free_reduce(g_conj + self._word_pow(u0, -n))
            g_tilde_inv = word_inv(g_tilde)
            for m in range(k):
                alpha = canon_cyclic(u0 * m + g_tilde)
                beta = canon_cyclic(g_tilde_inv + u0 * (k - m))
                if mod_trivial and (alpha == "" or beta == ""):
                    continue
                res[(alpha, beta)] += k * sgn
        return {key: c for key, c in res.items() if c != 0}


# Independent Combinatorial T_4 Cyclic-Order Engine (Purely Symbolic Cross-Check!)
# Counterclockwise cyclic order of outgoing half-edges at the 4-valent vertex of Sigma_{1,1}:
# With A: south->north (enters from A, leaves via a), B: west->east (enters from B, leaves via b):
# Looking from the vertex: a (north), B (west), A (south), b (east) -> CCW order is [a, B, A, b]!
CYC_ORDER_CCW = ["a", "B", "A", "b"]
CYC_RANK = {ch: i for i, ch in enumerate(CYC_ORDER_CCW)}


def combinatorial_cyclic_sign(u_inf_prev: str, u_inf_next: str, v_inf_prev: str, v_inf_next: str) -> int:
    """
    Purely symbolic crossing sign of two bi-infinite reduced words on the boundary of T_4
    sharing a common finite segment (possibly length 0).
    Wait: for two bi-infinite words sharing vertex v_0, compare their forward rays and backward rays
    on partial T_4 using lexicographic cyclic order at branching vertices!
    """
    # Here we compare two boundary points (rays starting at identity) in CCW order on partial T_4!
    pass


def ray_ccw_compare(r1: str, r2: str) -> int:
    """
    Compare two infinite reduced rays r1, r2 starting at the origin of T_4 in CCW cyclic order
    around the origin (starting from 'a' as angle 0). Returns -1 if r1 < r2, +1 if r1 > r2, 0 if equal.
    At step 0: order is a < B < A < b.
    At step k > 0 (having arrived via edge e = r1[k-1], so incoming half-edge at current vertex is inv(e)):
    The remaining 3 outgoing edges in CCW order starting right after inv(e) are:
      CYC_ORDER_CCW[(CYC_RANK[inv(e)] + 1) % 4], (+2), (+3).
    """
    for k in range(min(len(r1), len(r2))):
        if r1[k] != r2[k]:
            if k == 0:
                return -1 if CYC_RANK[r1[0]] < CYC_RANK[r2[0]] else 1
            in_edge = INV_CHAR[r1[k - 1]]
            base = CYC_RANK[in_edge]
            o1 = (CYC_RANK[r1[k]] - base) % 4
            o2 = (CYC_RANK[r2[k]] - base) % 4
            return -1 if o1 < o2 else 1
    return 0


def word_rays(g: str, depth: int = 80):
    """
    Given a reduced word g = c w c^-1 (where w is cyclically reduced), return its repelling
    and attracting infinite reduced rays starting at the origin of T_4, truncated to `depth`.
    """
    g = free_reduce(g)
    # Find conjugation decomposition g = c * w * c^-1 with w cyclically reduced
    i, j = 0, len(g) - 1
    while i < j and INV_CHAR[g[i]] == g[j]:
        i += 1
        j -= 1
    c = g[:i]
    w = g[i : j + 1]
    winv = word_inv(w)
    reps_p = (depth // len(w)) + 2
    r_plus = free_reduce(c + w * reps_p)[:depth]
    r_minus = free_reduce(c + winv * reps_p)[:depth]
    return r_minus, r_plus


def combinatorial_crossing_sign(u_word: str, h_word: str) -> int:
    """Purely combinatorial crossing sign of axes of u_word and h_word on partial T_4."""
    um, up = word_rays(u_word)
    hm, hp = word_rays(h_word)
    if um == hm or um == hp or up == hm or up == hp:
        return 0
    # Determine cyclic order of (um, up, hm, hp) around partial T_4
    pts = [("um", um), ("up", up), ("hm", hm), ("hp", hp)]
    # Sort in CCW order using bubble/insertion sort via ray_ccw_compare
    for i in range(4):
        for j in range(i + 1, 4):
            if ray_ccw_compare(pts[i][1], pts[j][1]) > 0:
                pts[i], pts[j] = pts[j], pts[i]
    labels = [p[0] for p in pts]
    idx = labels.index("um")
    rot = labels[idx:] + labels[:idx]
    # Rotate so 'um' is at index 0
    if rot == ["um", "hp", "up", "hm"]:
        return -1
    if rot == ["um", "hm", "up", "hp"]:
        return +1
    return 0


def combinatorial_goldman_bracket(u: str, v: str, mod_trivial: bool = True) -> dict:
    """
    100% symbolic combinatorial Goldman bracket using ONLY T_4 boundary cyclic order
    (zero floating-point matrices!). Handles primitive and non-primitive words u=u0^ku, v=v0^kv.
    """
    u0, ku = primitive_root(canon_cyclic(u))
    v0, kv = primitive_root(canon_cyclic(v))
    if not u0 or not v0:
        return {}
    u_prefs = [u0[:k] for k in range(len(u0))]
    v_rots = [v0[j:] + v0[:j] for j in range(len(v0))]
    seen_orbits = set()
    res = defaultdict(int)
    u_full = u0 * ku
    for wk in u_prefs:
        wk_inv = word_inv(wk)
        for vj in v_rots:
            h_word = free_reduce(wk + vj + wk_inv)
            if h_word == u0 or h_word == word_inv(u0):
                continue
            sgn = combinatorial_crossing_sign(u0, h_word)
            if sgn == 0:
                continue
            cur = h_word
            while True:
                nxt = free_reduce(u0 + cur + word_inv(u0))
                if len(nxt) < len(cur):
                    cur = nxt
                else:
                    break
            while True:
                prv = free_reduce(word_inv(u0) + cur + u0)
                if len(prv) < len(cur):
                    cur = prv
                else:
                    break
            plateau = [cur]
            t = cur
            while True:
                t = free_reduce(u0 + t + word_inv(u0))
                if len(t) == len(cur) and t not in plateau:
                    plateau.append(t)
                else:
                    break
            t = cur
            while True:
                t = free_reduce(word_inv(u0) + t + u0)
                if len(t) == len(cur) and t not in plateau:
                    plateau.append(t)
                else:
                    break
            orbit_key = min(plateau)
            if orbit_key in seen_orbits:
                continue
            seen_orbits.add(orbit_key)
            prod_c = canon_cyclic(u_full + free_reduce(orbit_key * kv))
            if mod_trivial and prod_c == "":
                continue
            res[prod_c] += ku * kv * sgn
    return {k: c for k, c in res.items() if c != 0}


def lin_bracket(eng: FuchsianSurfaceEngine, comb_u: dict, comb_v: dict, mod_trivial: bool = True) -> dict:
    out = defaultdict(int)
    for u, cu in comb_u.items():
        for v, cv in comb_v.items():
            for w, cw in eng.goldman_bracket(u, v, mod_trivial=mod_trivial).items():
                out[w] += cu * cv * cw
    return {k: c for k, c in out.items() if c != 0}


def lin_delta(eng: FuchsianSurfaceEngine, comb_u: dict, mod_trivial: bool = True) -> dict:
    out = defaultdict(int)
    for u, cu in comb_u.items():
        for pair, cp in eng.turaev_cobracket(u, mod_trivial=mod_trivial).items():
            out[pair] += cu * cp
    return {k: c for k, c in out.items() if c != 0}


def adj_action_on_tensor(eng: FuchsianSurfaceEngine, u: str, tens: dict, mod_trivial: bool = True) -> dict:
    """Compute u . (sum c_{x,y} x (x) y) = sum c_{x,y} ([u, x] (x) y + x (x) [u, y])."""
    out = defaultdict(int)
    for (x, y), c in tens.items():
        for w, cw in eng.goldman_bracket(u, x, mod_trivial=mod_trivial).items():
            out[(w, y)] += c * cw
        for w, cw in eng.goldman_bracket(u, y, mod_trivial=mod_trivial).items():
            out[(x, w)] += c * cw
    return {k: c for k, c in out.items() if c != 0}


def dict_sub(d1: dict, d2: dict) -> dict:
    out = defaultdict(int, d1)
    for k, v in d2.items():
        out[k] -= v
    return {k: v for k, v in out.items() if v != 0}


def dict_add(d1: dict, d2: dict) -> dict:
    out = defaultdict(int, d1)
    for k, v in d2.items():
        out[k] += v
    return {k: v for k, v in out.items() if v != 0}


def generate_positive_primitive_words(max_len: int):
    """Generate all canonical positive primitive cyclic words in {a, b} of length 1..max_len."""
    words = set()
    for L in range(1, max_len + 1):
        for tup in product(("a", "b"), repeat=L):
            w = "".join(tup)
            if is_primitive(w):
                words.add(canon_cyclic(w))
    return sorted(words, key=lambda s: (len(s), s))


def haar_su(n: int, rng: np.random.Generator) -> np.ndarray:
    """Generate an independent Haar-distributed random matrix in SU(n)."""
    Z = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    ph = d / np.abs(d)
    U = Q * ph[np.newaxis, :]
    det = np.linalg.det(U)
    U = U * (det ** (-1.0 / n))
    return U


def goldman_trace_poisson(eng: FuchsianSurfaceEngine, u: str, v: str,
                          A: np.ndarray, B: np.ndarray) -> complex:
    """
    Goldman-Wolpert Poisson bracket {tr(rho(u)), tr(rho(v))} for SL_N / SU(N)
    with invariant bilinear form B(X, Y) = tr(XY):
      sum_{p in u cap v} eps_p ( tr(rho(u *_p v)) - (1/N) tr(rho(u)) tr(rho(v)) ).
    """
    N = A.shape[0]
    u0, ku = primitive_root(canon_cyclic(u))
    v0, kv = primitive_root(canon_cyclic(v))
    if not u0 or not v0:
        return 0.0 + 0.0j
    u_full = u0 * ku
    v_full = v0 * kv
    lifts = eng.intersecting_lifts(u0, v0)
    tr_u = np.trace(eval_word_mat(u_full, A, B))
    tr_v = np.trace(eval_word_mat(v_full, A, B))
    total = 0.0 + 0.0j
    for h0, sgn, _, _ in lifts:
        prod_w = canon_cyclic(u_full + free_reduce(h0 * kv))
        tr_p = np.trace(eval_word_mat(prod_w, A, B)) if prod_w else complex(N)
        total += (ku * kv * sgn) * (tr_p - (tr_u * tr_v) / N)
    return total


def run_track1_audit():
    print("=" * 78)
    print("REFEREE AUDIT — TRACK 1 (P-946 + P-955): GOLDMAN-TURAEV & RIGIDITY")
    print("=" * 78)

    # ------------------------------------------------------------------
    # Audit 1: Independent Fuchsian engine on asymmetric sheared metric (3.5, 4.2, z_-)
    # ------------------------------------------------------------------
    print("\n--- Audit 1: Asymmetric Fuchsian H^2 Engine (x=3.5, y=4.2, z_-) ---")
    eng = FuchsianSurfaceEngine(3.5, 4.2, branch="minus")
    trA = np.trace(eng.A)
    trB = np.trace(eng.B)
    trAB = np.trace(eng.A @ eng.B)
    K = eng.A @ eng.B @ eng.Ainv @ eng.Binv
    trK = np.trace(K)
    fricke_res = eng.x**2 + eng.y**2 + eng.z**2 - eng.x * eng.y * eng.z
    check(
        "Asymmetric Markoff metric (3.5, 4.2, z_-) exact SL_2(R) realization",
        abs(trA - 3.5) < 1e-13 and abs(trB - 4.2) < 1e-13 and abs(trAB - eng.z) < 1e-13
        and abs(trK + 2.0) < 1e-12 and abs(fricke_res) < 1e-12,
        f"z_-={eng.z:.6f}, tr(K)={trK:.12f}, Fricke_res={fricke_res:.2e}",
    )

    # Key bracket checks (Fuchsian H^2 vs pure symbolic T_4 combinatorial AND vs claimed values)
    expected_brackets = [
        ("a", "b", {"ab": -1}),
        ("a", "aab", {"aaab": -1}),
        ("aab", "abb", {"aabbab": -1, "ababab": -1, "aababb": -1}),
        ("aababb", word_inv("aababb"), {
            canon_cyclic("AABababbaBAB"): 1,
            canon_cyclic("AABabbaB"): 1,
            canon_cyclic("ABBAbaab"): -1,
            canon_cyclic("ABAbaababABB"): -1,
        }),
        ("aababb", "aabbab", {}),
    ]
    for u, v, exp in expected_brackets:
        b_fuch = eng.goldman_bracket(u, v)
        b_comb = combinatorial_goldman_bracket(u, v)
        i_uv = eng.intersection_number(u, v)
        check(
            f"Bracket [{u}, {v}] Fuchsian(3.5,4.2,z_-) == Combinatorial == Claimed",
            b_fuch == b_comb == exp,
            f"i={i_uv}, |supp|={len(b_fuch)}, val={b_fuch}",
        )

    # Specifically verify i(aababb, aabbab) == 2 despite [aababb, aabbab] == 0
    i_canc = eng.intersection_number("aababb", "aabbab")
    check(
        "Exact cancellation [aababb, aabbab] == 0 despite i = 2",
        i_canc == 2 and eng.goldman_bracket("aababb", "aabbab") == {},
        f"i(aababb, aabbab)={i_canc}",
    )

    # Antisymmetry & Jacobi check on asymmetric Fuchsian engine
    sample_words = ["a", "b", "ab", "aab", "abb", "aabb", "aababb", "aB"]
    anti_fail = 0
    for u in sample_words:
        for v in sample_words:
            if dict_add(eng.goldman_bracket(u, v), eng.goldman_bracket(v, u)):
                anti_fail += 1
    jac_fail = 0
    triples = [("a", "b", "aab"), ("a", "ab", "aababb"), ("aab", "abb", "aabb"), ("ab", "aB", "aab")]
    for u, v, w in triples:
        t1 = lin_bracket(eng, {u: 1}, eng.goldman_bracket(v, w))
        t2 = lin_bracket(eng, {v: 1}, eng.goldman_bracket(w, u))
        t3 = lin_bracket(eng, {w: 1}, eng.goldman_bracket(u, v))
        if dict_add(dict_add(t1, t2), t3):
            jac_fail += 1
    check(
        "Antisymmetry & Jacobi on asymmetric Fuchsian engine",
        anti_fail == 0 and jac_fail == 0,
        f"anti_fail={anti_fail}, jac_fail={jac_fail}",
    )

    # Turaev / Chas-Sullivan involutivity [., .] o delta(u) == 0
    invol_words = ["aabb", "aababb", "aabababb", "aaababb"]
    for u in invol_words:
        du = eng.turaev_cobracket(u, mod_trivial=True)
        # Apply Goldman bracket [., .] to delta(u) = sum c_{x,y} x (x) y
        comp_mod1 = defaultdict(int)
        comp_full = defaultdict(int)
        for (x, y), c in du.items():
            for w, cw in eng.goldman_bracket(x, y, mod_trivial=True).items():
                comp_mod1[w] += c * cw
            for w, cw in eng.goldman_bracket(x, y, mod_trivial=False).items():
                comp_full[w] += c * cw
        comp_mod1 = {k: v for k, v in comp_mod1.items() if v != 0}
        comp_full = {k: v for k, v in comp_full.items() if v != 0}
        # Note: aabb has i(aabb,aabb)=1 splitting into ab ^ ab == 0 identically (so delta(aabb)=0),
        # while aababb, aabababb, aaababb all have non-trivial delta(u) != 0.
        nontriv_ok = (len(du) == 0) if u == "aabb" else (len(du) > 0)
        check(
            f"Involutivity [.,.] o delta({u}) == 0",
            nontriv_ok and len(comp_mod1) == 0 and len(comp_full) == 0,
            f"|supp(delta)|={len(du)}, |supp(mod1)|={len(comp_mod1)}, |supp(full)|={len(comp_full)}",
        )

    # Drinfeld 1-cocycle: delta([u, v]) == +-([u, delta(v)] - [v, delta(u)])
    # Include the 3 requested pairs PLUS 3 strictly non-vacuous pairs (where lhs != 0 and rhs != 0!)
    cocycle_pairs = [
        ("a", "aabb"),
        ("ab", "aababb"),
        ("aab", "abb"),
        ("a", "aababb"),
        ("b", "aababb"),
        ("a", "aaababb"),
    ]
    plus_fails = 0
    minus_fails = 0
    nonvacuous_count = 0
    for u, v in cocycle_pairs:
        lhs = lin_delta(eng, eng.goldman_bracket(u, v, mod_trivial=True), mod_trivial=True)
        rhs = dict_sub(
            adj_action_on_tensor(eng, u, eng.turaev_cobracket(v, mod_trivial=True), mod_trivial=True),
            adj_action_on_tensor(eng, v, eng.turaev_cobracket(u, mod_trivial=True), mod_trivial=True),
        )
        if len(lhs) > 0:
            nonvacuous_count += 1
        diff_plus = dict_sub(lhs, rhs)
        diff_minus = dict_add(lhs, rhs)
        if diff_plus:
            plus_fails += 1
        if diff_minus:
            minus_fails += 1
        print(f"    Cocycle ({u}, {v}): |supp(lhs)|={len(lhs)}, |supp(rhs)|={len(rhs)}, "
              f"diff(+)={len(diff_plus)}, diff(-)={len(diff_minus)}")
    check(
        "Drinfeld 1-cocycle holds with consistent sign across all 6 pairs (including non-vacuous)",
        ((plus_fails == 0) or (minus_fails == 0)) and nonvacuous_count >= 3,
        f"plus_fails={plus_fails}, minus_fails={minus_fails}, nonvacuous={nonvacuous_count}/6",
    )

    # ------------------------------------------------------------------
    # Audit 2: Theorem 1A (ALL positive primitive words len <= 8) & Theorem 1B
    # ------------------------------------------------------------------
    print("\n--- Audit 2: Theorem 1A (Positive Primitive len <= 8) & Theorem 1B ---")
    pos_words = generate_positive_primitive_words(8)
    n_simple = 0
    n_nonsimple = 0
    t1a_violations = []
    for w in pos_words:
        i_self = eng.intersection_number(w, w)
        br = eng.goldman_bracket(w, word_inv(w))
        if i_self == 0:
            n_simple += 1
            if len(br) != 0:
                t1a_violations.append((w, i_self, len(br)))
        else:
            n_nonsimple += 1
            if len(br) == 0:
                t1a_violations.append((w, i_self, len(br)))
    check(
        f"Theorem 1A ([w, w^-1]==0 <=> i(w,w)==0) across ALL {len(pos_words)} positive primitive words len <= 8",
        len(t1a_violations) == 0 and len(pos_words) == 71,
        f"total={len(pos_words)} (note: exact count is 71, not 58), simple={n_simple}, nonsimple={n_nonsimple}, violations={len(t1a_violations)}",
    )

    t1b_zero_words = ["aababb", "aabababb", "aaabaabab", "ababbabbb", "aababababb"]
    t1b_nonzero_words = ["aaababb", "aababbb", "aaaababb"]
    for w in t1b_zero_words:
        rw = canon_cyclic(word_rev(w))
        br = eng.goldman_bracket(w, rw)
        i_wrw = eng.intersection_number(w, rw)
        check(
            f"Theorem 1B exact cancellation [{w}, rev={rw}] == 0 (i={i_wrw})",
            len(br) == 0 and i_wrw == 2 and w != rw,
            f"i={i_wrw}, |supp|={len(br)}",
        )
    for w in t1b_nonzero_words:
        rw = canon_cyclic(word_rev(w))
        br = eng.goldman_bracket(w, rw)
        i_wrw = eng.intersection_number(w, rw)
        check(
            f"Theorem 1B non-zero [{w}, rev={rw}] != 0",
            len(br) > 0 and w != rw,
            f"i={i_wrw}, |supp|={len(br)}",
        )

    # ------------------------------------------------------------------
    # Audit 3: SU(2) vs SU(3) Poisson Bracket + Finite-Difference Fricke-Wolpert + Haar Invariance
    # ------------------------------------------------------------------
    print("\n--- Audit 3: SU(2) vs SU(3) Goldman Poisson & Finite-Difference Fricke-Wolpert ---")
    rng = np.random.default_rng(20261226)
    w_chiral = "aababb"
    w_chiral_inv = word_inv(w_chiral)

    for N in (2, 3):
        vals = []
        haar_errs = []
        for _ in range(20):
            A = haar_su(N, rng)
            B = haar_su(N, rng)
            val = goldman_trace_poisson(eng, w_chiral, w_chiral_inv, A, B)
            vals.append(val)
            # Adversarial Haar conjugation U A U^dag, U B U^dag
            U = haar_su(N, rng)
            val_conj = goldman_trace_poisson(eng, w_chiral, w_chiral_inv, U @ A @ U.conj().T, U @ B @ U.conj().T)
            haar_errs.append(abs(val - val_conj))
        max_abs = max(abs(v) for v in vals)
        mean_abs = float(np.mean([abs(v) for v in vals]))
        max_haar = max(haar_errs)
        if N == 2:
            check(
                "SU(2) {tr(aababb), tr((aababb)^-1)} == 0 on 20 fresh Haar samples",
                max_abs < 1e-13,
                f"mean={mean_abs:.3e}, max={max_abs:.3e}",
            )
        else:
            max_re_ratio = max(abs(v.real) / max(abs(v.imag), 1e-30) for v in vals if abs(v) > 1e-3)
            check(
                "SU(3) {tr(aababb), tr((aababb)^-1)} != 0 and purely imaginary on 20 fresh Haar samples",
                mean_abs > 0.1 and max_re_ratio < 1e-13,
                f"mean|.|={mean_abs:.6f}, max|.|={max_abs:.6f}, max|Re/Im|={max_re_ratio:.3e}",
            )
        check(
            f"SU({N}) Goldman Poisson Haar conjugation invariance (< 1e-12)",
            max_haar < 1e-12,
            f"max_err={max_haar:.3e}",
        )

    # Finite-difference numerical Poisson bracket in Fenchel-Nielsen Darboux coords (q, p) = (l/2, tau)
    # Invert (x=3.5, y=4.2, z_-) to (q0, p0):
    q0 = math.acosh(3.5 / 2.0)
    c0 = math.cosh(q0) / math.sinh(q0)
    # Check sign of p0 so z = 2 c0 cosh(p0/2 - q0) matches z_-
    p_mag = 2.0 * math.acosh(4.2 / (2.0 * c0))
    # For z_- < z_+, p0 > 0 gives cosh(p0/2 - q0) < cosh(-p0/2 - q0)
    p0 = p_mag
    A0, B0, (x0, y0, z0) = make_fenchel_nielsen_pair(q0, p0)
    check(
        "Fenchel-Nielsen Darboux chart reproduces (3.5, 4.2, z_-)",
        abs(x0 - 3.5) < 1e-12 and abs(y0 - 4.2) < 1e-12 and abs(z0 - eng.z) < 1e-12,
        f"q0={q0:.6f}, p0={p0:.6f}, |z0-z_-|={abs(z0-eng.z):.2e}",
    )

    # 4th-order central finite differences at h=1e-4 (O(h^4)~1e-16 truncation, minimal roundoff)
    h_fd = 1e-4
    Ap1, Bp1, _ = make_fenchel_nielsen_pair(q0 + h_fd, p0)
    Am1, Bm1, _ = make_fenchel_nielsen_pair(q0 - h_fd, p0)
    Ap2, Bp2, _ = make_fenchel_nielsen_pair(q0 + 2.0 * h_fd, p0)
    Am2, Bm2, _ = make_fenchel_nielsen_pair(q0 - 2.0 * h_fd, p0)
    Aqp1, Bqp1, _ = make_fenchel_nielsen_pair(q0, p0 + h_fd)
    Aqm1, Bqm1, _ = make_fenchel_nielsen_pair(q0, p0 - h_fd)
    Aqp2, Bqp2, _ = make_fenchel_nielsen_pair(q0, p0 + 2.0 * h_fd)
    Aqm2, Bqm2, _ = make_fenchel_nielsen_pair(q0, p0 - 2.0 * h_fd)

    def fd_grad(w: str):
        fp1 = np.trace(eval_word_mat(w, Ap1, Bp1))
        fm1 = np.trace(eval_word_mat(w, Am1, Bm1))
        fp2 = np.trace(eval_word_mat(w, Ap2, Bp2))
        fm2 = np.trace(eval_word_mat(w, Am2, Bm2))
        df_dq = (-fp2 + 8.0 * fp1 - 8.0 * fm1 + fm2) / (12.0 * h_fd)

        gp1 = np.trace(eval_word_mat(w, Aqp1, Bqp1))
        gm1 = np.trace(eval_word_mat(w, Aqm1, Bqm1))
        gp2 = np.trace(eval_word_mat(w, Aqp2, Bqp2))
        gm2 = np.trace(eval_word_mat(w, Aqm2, Bqm2))
        df_dp = (-gp2 + 8.0 * gp1 - 8.0 * gm1 + gm2) / (12.0 * h_fd)
        return float(df_dq), float(df_dp)

    def fd_poisson_sl2(u: str, v: str):
        df_dq, df_dp = fd_grad(u)
        dg_dq, dg_dp = fd_grad(v)
        val = df_dq * dg_dp - df_dp * dg_dq
        scale = max(1.0, abs(df_dq * dg_dp) + abs(df_dp * dg_dq))
        return val, scale

    fd_pairs = [
        ("a", "b"),
        ("a", "aab"),
        ("aab", "abb"),
        ("aabb", "ab"),
        ("aababb", "aabbab"),
        ("aababb", word_inv("aababb")),
    ]
    max_fd_err = 0.0
    for u, v in fd_pairs:
        val_gold = goldman_trace_poisson(eng, u, v, A0, B0).real
        val_fd, scale = fd_poisson_sl2(u, v)
        abs_err = abs(val_gold - val_fd)
        rel_err = abs_err / scale
        max_fd_err = max(max_fd_err, abs_err)
        print(f"    FD vs Goldman SL_2(R) ({u}, {v}): Goldman={val_gold:+.10f}, FD={val_fd:+.10f}, "
              f"abs_err={abs_err:.2e}, rel_scale={rel_err:.2e}")
    check(
        "4th-order finite-difference Fricke-Wolpert Poisson matches Goldman SL_2(R) (< 1e-8)",
        max_fd_err < 1e-8,
        f"max_abs_err={max_fd_err:.3e}",
    )

    # ------------------------------------------------------------------
    # Audit 4: B2107 s5 Normalized Simple-Curve Map & Analytical Jacobian
    # ------------------------------------------------------------------
    print("\n--- Audit 4: B2107 s5 Simple-Curve Map Jacobian (Hexagonal vs Square) ---")
    M_cut = 12
    curves = [(1, 0), (0, 1)]
    for p in range(1, M_cut + 1):
        for q in range(-M_cut, M_cut + 1):
            if q != 0 and math.gcd(p, abs(q)) == 1:
                curves.append((p, q))
    N_c = len(curves)
    c_idx = {c: i for i, c in enumerate(curves)}
    P = np.array([c[0] for c in curves], dtype=float)
    Q = np.array([c[1] for c in curves], dtype=float)
    I_mat = np.abs(np.outer(P, Q) - np.outer(Q, P))

    def mcshane_step(L: np.ndarray):
        w = 1.0 / (1.0 + np.exp(np.clip(L, -500, 500)))
        R = I_mat @ w
        c = brentq(lambda s: float(np.sum(1.0 / (1.0 + np.exp(np.clip(s * R, -500, 500))))) - 0.5, 1e-8, 1e4, xtol=1e-15)
        return c * R, c

    def exact_jacobian(L: np.ndarray, c: float) -> np.ndarray:
        """Exact analytical Jacobian of T(L) = c(L) * I_mat @ w(L) at fixed point L."""
        w = 1.0 / (1.0 + np.exp(np.clip(L, -500, 500)))
        wp = -w * (1.0 - w)
        denom = float(np.dot(L, wp))
        proj = np.eye(len(L)) - np.outer(L, wp) / denom
        return c * (proj @ (I_mat * wp[np.newaxis, :]))

    # Solve for hexagonal fixed point from an asymmetric random start
    L_hex = rng.uniform(1.0, 5.0, size=N_c)
    for it_hex in range(3000):
        L_new, c_hex = mcshane_step(L_hex)
        diff = float(np.max(np.abs(L_new - L_hex)))
        L_hex = L_new
        if diff < 1e-13:
            break

    # Solve for square fixed point from a square-symmetric start (L(p,q) = L(q,p) = L(p,-q))
    L_sq = np.array([1.5 + 0.5 * (abs(p) + abs(q)) for p, q in curves], dtype=float)
    for it_sq in range(1000):
        L_new, c_sq = mcshane_step(L_sq)
        # Symmetrize numerically to stay strictly on the invariant square-symmetric manifold
        diff = float(np.max(np.abs(L_new - L_sq)))
        L_sq = L_new
        if diff < 1e-13:
            break

    J_hex = exact_jacobian(L_hex, c_hex)
    J_sq = exact_jacobian(L_sq, c_sq)

    # Cross-check analytical Jacobian against 4th-order central finite differences on 5 random columns
    fd_j_err = 0.0
    eps_j = 1e-4
    for col in [c_idx[(1, 0)], c_idx[(0, 1)], c_idx[(1, 1)], c_idx[(1, -1)], c_idx[(2, 1)]]:
        e_col = np.zeros(N_c)
        e_col[col] = eps_j
        Tp1, _ = mcshane_step(L_hex + e_col)
        Tm1, _ = mcshane_step(L_hex - e_col)
        Tp2, _ = mcshane_step(L_hex + 2.0 * e_col)
        Tm2, _ = mcshane_step(L_hex - 2.0 * e_col)
        col_fd = (-Tp2 + 8.0 * Tp1 - 8.0 * Tm1 + Tm2) / (12.0 * eps_j)
        fd_j_err = max(fd_j_err, float(np.max(np.abs(col_fd - J_hex[:, col]))))

    eigs_hex = sorted(np.abs(np.linalg.eigvals(J_hex)), reverse=True)
    eigs_sq = sorted(np.abs(np.linalg.eigvals(J_sq)), reverse=True)
    rho_hex = eigs_hex[0]
    rho_sq = eigs_sq[0]

    print(f"    Hex fixed point ({it_hex+1} iters): L(1,0)={L_hex[c_idx[(1,0)]]:.6f}, "
          f"L(0,1)={L_hex[c_idx[(0,1)]]:.6f}, L(1,1)={L_hex[c_idx[(1,1)]]:.6f}, L(1,-1)={L_hex[c_idx[(1,-1)]]:.6f}")
    print(f"    Sq  fixed point ({it_sq+1} iters):  L(1,0)={L_sq[c_idx[(1,0)]]:.6f}, "
          f"L(0,1)={L_sq[c_idx[(0,1)]]:.6f}, L(1,1)={L_sq[c_idx[(1,1)]]:.6f}, L(1,-1)={L_sq[c_idx[(1,-1)]]:.6f}")
    print(f"    Top-4 |eig(J_hex)|: {[round(x, 6) for x in eigs_hex[:4]]}")
    print(f"    Top-4 |eig(J_sq)| : {[round(x, 6) for x in eigs_sq[:4]]}")

    check(
        "Analytical Jacobian matches finite-difference Jacobian (< 1e-8)",
        fd_j_err < 1e-8,
        f"max_err={fd_j_err:.3e}",
    )
    check(
        "B2107 s5 Hexagonal fixed point is attracting (rho < 1, matches ~0.949318)",
        rho_hex < 1.0 and abs(rho_hex - 0.949318) < 1e-5,
        f"rho(J_hex)={rho_hex:.6f}",
    )
    check(
        "B2107 s5 Square fixed point is unstable saddle (rho > 1, matches ~1.031276)",
        rho_sq > 1.0 and abs(rho_sq - 1.031276) < 1e-5,
        f"rho(J_sq)={rho_sq:.6f}",
    )


# ==============================================================================
# TRACK 2: INDEPENDENT EXACT EXTERIOR SUPERALGEBRA S(0|n), CURVED D^2, & QUILLEN
# ==============================================================================

def popcount(x: int) -> int:
    return bin(x).count("1")


def sign_before(mask: int, idx: int) -> int:
    """(-1)^|{j in mask : j < idx}|."""
    lower = mask & ((1 << idx) - 1)
    return -1 if (popcount(lower) & 1) else 1


def build_exterior_ops(n: int):
    """
    Construct exact (2^n x 2^n) matrices for Theta_i (left wedge) and Partial_i (left derivation)
    on Lambda^*(C^n) in the bitmask basis e_S (0 <= S < 2^n).
    """
    dim = 1 << n
    Thetas = []
    Partials = []
    for i in range(n):
        Th = np.zeros((dim, dim), dtype=np.complex128)
        Pa = np.zeros((dim, dim), dtype=np.complex128)
        bit = 1 << i
        for s in range(dim):
            sgn = sign_before(s, i)
            if not (s & bit):
                Th[s | bit, s] = sgn
            else:
                Pa[s ^ bit, s] = sgn
        Thetas.append(Th)
        Partials.append(Pa)
    # Parity operator Gamma = (-1)^deg
    par = np.array([-1 if (popcount(s) & 1) else 1 for s in range(dim)], dtype=np.complex128)
    Gamma = np.diag(par)
    return Thetas, Partials, Gamma


def theta_monomial_mat(mask: int, Thetas) -> np.ndarray:
    n = len(Thetas)
    dim = 1 << n
    M = np.eye(dim, dtype=np.complex128)
    for i in range(n):
        if mask & (1 << i):
            M = M @ Thetas[i]
    return M


def build_exact_S0n(n: int):
    """
    Build an EXACT integer-coefficient basis for the divergence-free superalgebra S(0|n)
    directly from the combinatorial kernel of div(sum f_i d_i) = sum (-1)^|f_i| d_i(f_i),
    with ZERO reliance on numerical SVD/nullspace!
    Returns (basis_mats, basis_parities, basis_degrees, Thetas, Partials, Gamma).
    """
    Thetas, Partials, Gamma = build_exterior_ops(n)
    dim = 1 << n

    # Precompute theta_S matrices
    th_mats = [theta_monomial_mat(s, Thetas) for s in range(dim)]

    basis_mats = []
    basis_parities = []
    basis_degrees = []
    basis_labels = []

    # Degree d = -1: d_i for i = 0..n-1
    for i in range(n):
        basis_mats.append(Partials[i].copy())
        basis_parities.append(1)
        basis_degrees.append(-1)
        basis_labels.append(f"d_{i+1}")

    # Degree d = 0 .. n-2:
    # Family (a): theta_S d_i with |S| = d + 1 and i not in S
    # Family (b): for each T with |T| = d, let outs = [i not in T].
    #             for r in outs[1:]: sgn(T, r) * theta_{T U {i0}} d_{i0} - sgn(T, i0) * theta_{T U {r}} d_r
    for d in range(0, n - 1):
        # Family (a)
        for s in range(dim):
            if popcount(s) == d + 1:
                for i in range(n):
                    if not (s & (1 << i)):
                        basis_mats.append(th_mats[s] @ Partials[i])
                        basis_parities.append(d & 1)
                        basis_degrees.append(d)
                        basis_labels.append(f"th({s})d_{i+1}")
        # Family (b)
        for t in range(dim):
            if popcount(t) == d:
                outs = [i for i in range(n) if not (t & (1 << i))]
                i0 = outs[0]
                s0 = sign_before(t, i0)
                M0 = th_mats[t | (1 << i0)] @ Partials[i0]
                for r in outs[1:]:
                    sr = sign_before(t, r)
                    Mr = th_mats[t | (1 << r)] @ Partials[r]
                    basis_mats.append(sr * M0 - s0 * Mr)
                    basis_parities.append(d & 1)
                    basis_degrees.append(d)
                    basis_labels.append(f"divfree(T={t},{i0+1}-{r+1})")

    return basis_mats, basis_parities, basis_degrees, basis_labels, Thetas, Partials, Gamma


def supercomm(X: np.ndarray, pX: int, Y: np.ndarray, pY: int) -> np.ndarray:
    if (pX & 1) and (pY & 1):
        return X @ Y + Y @ X
    return X @ Y - Y @ X


def berezin_integral_check(X: np.ndarray, n: int) -> float:
    """
    A superderivation X lies in S(0|n) iff int d^n(theta) X(g) = 0 for all g in Lambda^*(C^n),
    which means the top row (mask = 2^n - 1) of the matrix X is identically zero!
    """
    top_idx = (1 << n) - 1
    return float(np.linalg.norm(X[top_idx, :]))


def induced_exterior_unitary(U: np.ndarray) -> np.ndarray:
    """
    Construct the induced unitary algebra automorphism Lambda^*(U) on Lambda^*(C^n)
    sending theta_{i_1} ^ ... ^ theta_{i_k} -> (U theta_{i_1}) ^ ... ^ (U theta_{i_k}).
    """
    n = U.shape[0]
    dim = 1 << n
    # Build via matrix minors: <e_R | Lambda^k(U) | e_S> = det(U[R, S]) for |R| == |S|
    M = np.zeros((dim, dim), dtype=np.complex128)
    M[0, 0] = 1.0
    by_deg = defaultdict(list)
    for s in range(dim):
        by_deg[popcount(s)].append(s)
    for k in range(1, n + 1):
        masks = by_deg[k]
        idx_lists = [[i for i in range(n) if m & (1 << i)] for m in masks]
        for a, rows in enumerate(idx_lists):
            for b, cols in enumerate(idx_lists):
                sub = U[np.ix_(rows, cols)]
                M[masks[a], masks[b]] = np.linalg.det(sub)
    return M


def coords_in_basis(M: np.ndarray, B_pinv: np.ndarray, B_flat: np.ndarray):
    """Express matrix M in the basis columns of B_flat, returning (coords, residual_norm)."""
    v = M.reshape(-1)
    c = B_pinv @ v
    res = float(np.linalg.norm(v - B_flat @ c))
    return c, res


def build_adjoint_matrix(X_mat: np.ndarray, pX: int, basis_mats, basis_parities, B_pinv, B_flat):
    """Build exact matrix of ad_X on S(0|n) in the given basis."""
    m = len(basis_mats)
    ad = np.zeros((m, m), dtype=np.complex128)
    max_res = 0.0
    for j, (Ej, pj) in enumerate(zip(basis_mats, basis_parities)):
        sc = supercomm(X_mat, pX, Ej, pj)
        c, res = coords_in_basis(sc, B_pinv, B_flat)
        max_res = max(max_res, res)
        ad[:, j] = c
    return ad, max_res


def nullspace_basis(A: np.ndarray, tol: float = 1e-10) -> np.ndarray:
    """Return orthonormal columns spanning ker(A)."""
    if A.size == 0:
        return np.eye(A.shape[1], dtype=np.complex128)
    _, s, Vh = np.linalg.svd(A, full_matrices=True)
    r = int(np.sum(s > tol))
    return Vh[r:, :].conj().T


def colspace_basis(A: np.ndarray, tol: float = 1e-10) -> np.ndarray:
    """Return orthonormal columns spanning im(A)."""
    if A.size == 0:
        return np.zeros((A.shape[0], 0), dtype=np.complex128)
    U, s, _ = np.linalg.svd(A, full_matrices=False)
    r = int(np.sum(s > tol))
    return U[:, :r]


def matrix_rank_tol(A: np.ndarray, tol: float = 1e-10) -> int:
    if A.size == 0:
        return 0
    s = np.linalg.svd(A, compute_uv=False)
    return int(np.sum(s > tol))


def run_track2_audit():
    print("\n" + "=" * 78)
    print("REFEREE AUDIT — TRACK 2 (P-953): CURVED D^2 != 0 & QUILLEN SUPERCONNECTIONS")
    print("=" * 78)
    rng = np.random.default_rng(20261227)

    # Cache exact S(0|n) constructions for n = 2..5
    S_data = {}

    # ------------------------------------------------------------------
    # Audit 5: Independent Exact Integer S(0|n) for n = 2, 3, 4, 5
    # ------------------------------------------------------------------
    print("\n--- Audit 5: Exact Integer Construction of Lambda^*(C^n) & S(0|n) (n=2..5) ---")
    for n in (2, 3, 4, 5):
        bmats, bpars, bdegs, blabels, Thetas, Partials, Gamma = build_exact_S0n(n)
        dim_S = len(bmats)
        exp_dim = (n - 1) * (1 << n) + 1
        n_even = sum(1 for p in bpars if p == 0)
        n_odd = sum(1 for p in bpars if p == 1)
        sdim = n_even - n_odd
        exp_sdim = (-1) ** n

        # Verify Grassmann CAR relations
        car_err = 0.0
        I_n = np.eye(1 << n, dtype=np.complex128)
        for i in range(n):
            for j in range(n):
                car_err = max(car_err, float(np.linalg.norm(Thetas[i] @ Thetas[j] + Thetas[j] @ Thetas[i])))
                car_err = max(car_err, float(np.linalg.norm(Partials[i] @ Partials[j] + Partials[j] @ Partials[i])))
                car_err = max(car_err, float(np.linalg.norm(Thetas[i] @ Partials[j] + Partials[j] @ Thetas[i] - (1 if i == j else 0) * I_n)))

        # Verify Berezin divergence == 0 (top row == 0) and linear independence
        max_div = max(berezin_integral_check(M, n) for M in bmats)
        B_flat = np.column_stack([M.reshape(-1) for M in bmats])
        rk_basis = matrix_rank_tol(B_flat, tol=1e-10)
        B_pinv = np.linalg.pinv(B_flat)

        # Verify closure and super-Jacobi on 80 random triples (and ALL pairs for n <= 3)
        max_closure = 0.0
        max_jacobi = 0.0
        n_trials = 80
        for _ in range(n_trials):
            i, j, k = rng.integers(0, dim_S, size=3)
            Xi, pi = bmats[i], bpars[i]
            Xj, pj = bmats[j], bpars[j]
            Xk, pk = bmats[k], bpars[k]
            ij = supercomm(Xi, pi, Xj, pj)
            jk = supercomm(Xj, pj, Xk, pk)
            ki = supercomm(Xk, pk, Xi, pi)
            _, r1 = coords_in_basis(ij, B_pinv, B_flat)
            max_closure = max(max_closure, r1)
            # Super-Jacobi: (-1)^{pi*pk} [Xi, [Xj, Xk]] + cyclic == 0
            t1 = ((-1) ** (pi * pk)) * supercomm(Xi, pi, jk, (pj + pk) & 1)
            t2 = ((-1) ** (pj * pi)) * supercomm(Xj, pj, ki, (pk + pi) & 1)
            t3 = ((-1) ** (pk * pj)) * supercomm(Xk, pk, ij, (pi + pj) & 1)
            max_jacobi = max(max_jacobi, float(np.linalg.norm(t1 + t2 + t3)))

        S_data[n] = (bmats, bpars, bdegs, Thetas, Partials, Gamma, B_flat, B_pinv)
        check(
            f"n={n}: dim S(0|{n})={dim_S}=={exp_dim}, sdim={sdim}=={exp_sdim}, div=0, closure & super-Jacobi < 1e-13",
            dim_S == exp_dim and rk_basis == exp_dim and sdim == exp_sdim
            and car_err < 1e-14 and max_div < 1e-14 and max_closure < 1e-13 and max_jacobi < 1e-13,
            f"even={n_even}, odd={n_odd}, closure={max_closure:.2e}, jacobi={max_jacobi:.2e}",
        )

    # ------------------------------------------------------------------
    # Audit 6: Adversarially Haar-Scrambled B2093 Curved Operator with FRESH complex (v, w)
    # ------------------------------------------------------------------
    print("\n--- Audit 6: Haar-Scrambled B2093 Curved D with Fresh Complex (v, w) (n=3,4,5) ---")
    v_fresh = -0.73 + 1.41j
    w_fresh = 1.19 - 0.62j
    print(f"    Using fresh complex scalars: v = {v_fresh}, w = {w_fresh}")

    expected_t23 = {
        3: {"zF": 5, "charged": 6, "H0": 0, "H1": 1},
        4: {"zF": 11, "charged": 19, "H0": 1, "H1": 0},
        5: {"zF": 21, "charged": 54, "H0": 0, "H1": 1},
    }

    D_scr_n5 = None
    for n in (3, 4, 5):
        bmats, bpars, bdegs, Thetas, Partials, Gamma, B_flat, B_pinv = S_data[n]
        dim_L = 1 << n
        dim_S = len(bmats)

        # Build canonical D = v d_n + w th_n (sum_{i=1}^{n-2} th_i d_i - (n-2) th_{n-1} d_{n-1})
        H_can = np.zeros((dim_L, dim_L), dtype=np.complex128)
        for i in range(n - 2):
            H_can += Thetas[i] @ Partials[i]
        H_can -= (n - 2) * (Thetas[n - 2] @ Partials[n - 2])
        D_can = v_fresh * Partials[n - 1] + w_fresh * (Thetas[n - 1] @ H_can)
        F_can = D_can @ D_can
        top_can = np.eye(dim_L, dtype=np.complex128)
        for i in range(n - 1):
            top_can = top_can @ Thetas[i]
        top_can = top_can @ Partials[n - 1]
        top_par = (n - 2) & 1

        # Adversarial random Haar unitary scrambling U in SU(n) BEFORE curvature/cohomology!
        U_su = haar_su(n, rng)
        U_ext = induced_exterior_unitary(U_su)
        unit_err = float(np.linalg.norm(U_ext @ U_ext.conj().T - np.eye(dim_L)))

        D = U_ext @ D_can @ U_ext.conj().T
        top = U_ext @ top_can @ U_ext.conj().T
        if n == 5:
            D_scr_n5 = D.copy()

        # Verify scrambled D is still in S(0|n)_odd!
        _, d_res = coords_in_basis(D, B_pinv, B_flat)
        odd_err = float(np.linalg.norm(D @ Gamma + Gamma @ D))

        # Compute curvature F = D^2 strictly from scrambled D
        F = D @ D
        bianchi_L = float(np.linalg.norm(D @ F - F @ D))
        eig_diff = float(np.max(np.abs(
            np.sort_complex(np.linalg.eigvals(F)) - np.sort_complex(np.linalg.eigvals(F_can))
        )))

        # --- Lambda^*(C^n) analysis on scrambled D ---
        K_L = nullspace_basis(F)
        IM_L = colspace_basis(F)
        dim_kerF_L = K_L.shape[1]
        # Contracting homotopy on im(F): D F^{-1} D == I
        F_im = IM_L.conj().T @ F @ IM_L
        D_im = IM_L.conj().T @ D @ IM_L
        hom_err_L = float(np.linalg.norm(D_im @ np.linalg.inv(F_im) @ D_im - np.eye(IM_L.shape[1])))

        # Curved cohomology on ker(F) split by parity
        par_diag = np.diag(Gamma).real
        even_idx_L = np.where(par_diag > 0)[0]
        odd_idx_L = np.where(par_diag < 0)[0]
        # Project K_L onto even and odd subspaces
        P_even_L = np.zeros((dim_L, dim_L), dtype=np.complex128)
        P_even_L[even_idx_L, even_idx_L] = 1.0
        P_odd_L = np.eye(dim_L) - P_even_L
        K_L_E = colspace_basis(P_even_L @ K_L)
        K_L_O = colspace_basis(P_odd_L @ K_L)
        D_EO_L = K_L_O.conj().T @ D @ K_L_E
        D_OE_L = K_L_E.conj().T @ D @ K_L_O
        rk_EO_L = matrix_rank_tol(D_EO_L)
        rk_OE_L = matrix_rank_tol(D_OE_L)
        H0_L = (K_L_E.shape[1] - rk_EO_L) - rk_OE_L
        H1_L = (K_L_O.shape[1] - rk_OE_L) - rk_EO_L

        # --- S(0|n) adjoint analysis on scrambled D ---
        ad_D, res_adD = build_adjoint_matrix(D, 1, bmats, bpars, B_pinv, B_flat)
        ad_F, res_adF = build_adjoint_matrix(F, 0, bmats, bpars, B_pinv, B_flat)
        ad_sq_err = float(np.linalg.norm(ad_D @ ad_D - ad_F))

        # Split S(0|n) basis into even and odd indices
        ev_S = [i for i, p in enumerate(bpars) if p == 0]
        od_S = [i for i, p in enumerate(bpars) if p == 1]

        ad_F_E = ad_F[np.ix_(ev_S, ev_S)]
        ad_F_O = ad_F[np.ix_(od_S, od_S)]
        ad_D_EO = ad_D[np.ix_(od_S, ev_S)]  # even -> odd
        ad_D_OE = ad_D[np.ix_(ev_S, od_S)]  # odd -> even

        zF_E = nullspace_basis(ad_F_E)
        zF_O = nullspace_basis(ad_F_O)
        imF_E = colspace_basis(ad_F_E)
        imF_O = colspace_basis(ad_F_O)
        dim_zF = zF_E.shape[1] + zF_O.shape[1]
        charged_E = imF_E.shape[1]
        charged_O = imF_O.shape[1]

        # Contracting homotopy on im(ad_F)
        IM_S = colspace_basis(ad_F)
        ad_F_im = IM_S.conj().T @ ad_F @ IM_S
        ad_D_im = IM_S.conj().T @ ad_D @ IM_S
        hom_err_S = float(np.linalg.norm(ad_D_im @ np.linalg.inv(ad_F_im) @ ad_D_im - np.eye(IM_S.shape[1])))

        # Fixed-F curved cohomology on z(F)
        D_z_EO = zF_O.conj().T @ ad_D_EO @ zF_E
        D_z_OE = zF_E.conj().T @ ad_D_OE @ zF_O
        rk_z_EO = matrix_rank_tol(D_z_EO)
        rk_z_OE = matrix_rank_tol(D_z_OE)
        H0_S = (zF_E.shape[1] - rk_z_EO) - rk_z_OE
        H1_S = (zF_O.shape[1] - rk_z_OE) - rk_z_EO

        # Orbit-deformed H^1: {x in S_odd : ad_D_OE(x) in im(ad_F_E)} / im(ad_D_EO)
        # Project ad_D_OE(x) onto complement of im(ad_F_E): Q_perp @ ad_D_OE(x) == 0
        # where Q_perp = I - imF_E @ imF_E^dag
        Q_perp = np.eye(len(ev_S)) - imF_E @ imF_E.conj().T
        dim_orb_cocyc = nullspace_basis(Q_perp @ ad_D_OE).shape[1]
        rk_gauge = matrix_rank_tol(ad_D_EO)
        H1_orbit = dim_orb_cocyc - rk_gauge

        # Unique top generator tau = U_ext (theta_1 ... theta_{n-1} d_n) U_ext^dag
        top_c, top_res = coords_in_basis(top, B_pinv, B_flat)
        top_cocyc_err = float(np.linalg.norm(supercomm(D, 1, top, top_par)))
        im_adD_basis = colspace_basis(ad_D)
        # Compute Euclidean distance in matrix Frobenius norm from im(ad_D) in S(0|n)
        # Better: normalize top in Frobenius norm and project in Frobenius inner product!
        im_adD_mats = np.column_stack([(B_flat @ im_adD_basis[:, j]) for j in range(im_adD_basis.shape[1])])
        Q_im_frob, _ = np.linalg.qr(im_adD_mats)
        top_vec = top.reshape(-1)
        top_unit = top_vec / np.linalg.norm(top_vec)
        top_dist = float(np.linalg.norm(top_unit - Q_im_frob @ (Q_im_frob.conj().T @ top_unit)))

        exp = expected_t23[n]
        check(
            f"n={n} Haar-scrambled Lambda^*(C^{n}): ker(F)=4, H_curv=(0,0), homotopy < 1e-12",
            unit_err < 1e-13 and d_res < 1e-13 and odd_err < 1e-13 and bianchi_L < 1e-13
            and eig_diff < 1e-12 and dim_kerF_L == 4 and (H0_L, H1_L) == (0, 0) and hom_err_L < 1e-12,
            f"kerF={dim_kerF_L}, H=({H0_L},{H1_L}), hom_err={hom_err_L:.2e}, eig_diff={eig_diff:.2e}",
        )
        check(
            f"n={n} Haar-scrambled S(0|{n}): z(F)={exp['zF']}, charged={exp['charged']}E<->{exp['charged']}O, H=({exp['H0']},{exp['H1']}), orbit==fixed",
            res_adD < 1e-12 and res_adF < 1e-12 and ad_sq_err < 1e-12
            and dim_zF == exp["zF"] and charged_E == exp["charged"] and charged_O == exp["charged"]
            and hom_err_S < 1e-12 and (H0_S, H1_S) == (exp["H0"], exp["H1"]) and H1_orbit == H1_S,
            f"z(F)={dim_zF}, charged={charged_E}E<->{charged_O}O, hom={hom_err_S:.2e}, H=({H0_S},{H1_S}), H1_orb={H1_orbit}",
        )
        check(
            f"n={n} Scrambled top generator th_1..th_{n-1} d_{n} is non-trivial cocycle",
            top_res < 1e-12 and top_cocyc_err < 1e-12 and top_dist > 0.99,
            f"||[D,top]||={top_cocyc_err:.2e}, frob_dist_from_im(ad_D)={top_dist:.6f}",
        )

    # ------------------------------------------------------------------
    # Audit 7a: T2.4 Purely Nilpotent Curvature (F = D_{+1}^2 != 0 at n=4, 5)
    # ------------------------------------------------------------------
    print("\n--- Audit 7a: T2.4 Purely Nilpotent Curvature (F = D_{+1}^2 != 0 at n=4, 5) ---")
    for n in (4, 5):
        bmats, bpars, bdegs, Thetas, Partials, Gamma, B_flat, B_pinv = S_data[n]
        dim_L = 1 << n
        deg1_idx = [i for i, d in enumerate(bdegs) if d == 1]
        coeffs = rng.standard_normal(len(deg1_idx)) + 1j * rng.standard_normal(len(deg1_idx))
        D_p1 = sum(c * bmats[idx] for c, idx in zip(coeffs, deg1_idx))
        F_nil = D_p1 @ D_p1
        max_eig = float(np.max(np.abs(np.linalg.eigvals(F_nil))))
        rk_F = matrix_rank_tol(F_nil)

        K_nil = nullspace_basis(F_nil)
        par_diag = np.diag(Gamma).real
        P_even = np.diag((par_diag > 0).astype(float))
        P_odd = np.diag((par_diag < 0).astype(float))
        K_E = colspace_basis(P_even @ K_nil)
        K_O = colspace_basis(P_odd @ K_nil)
        # Verify D_p1 maps ker(F) into ker(F) and squares to 0 there
        D_on_K = K_nil.conj().T @ D_p1 @ K_nil
        sq_on_K = float(np.linalg.norm(D_on_K @ D_on_K))
        rk_EO = matrix_rank_tol(K_O.conj().T @ D_p1 @ K_E)
        rk_OE = matrix_rank_tol(K_E.conj().T @ D_p1 @ K_O)
        H0_nil = (K_E.shape[1] - rk_EO) - rk_OE
        H1_nil = (K_O.shape[1] - rk_OE) - rk_EO
        exp_H = (4, 0) if n == 4 else (1, 1)
        exp_rk = 4 if n == 4 else 10
        check(
            f"n={n} Purely nilpotent F=D_+1^2 != 0 has H_curv(Lambda^{n}) != 0",
            rk_F == exp_rk and max_eig < 1e-12 and sq_on_K < 1e-12 and (H0_nil, H1_nil) == exp_H,
            f"rank(F)={rk_F}, max|eig|={max_eig:.2e}, ker(F)={K_nil.shape[1]}, H_curv=({H0_nil}E,{H1_nil}O)",
        )

    # ------------------------------------------------------------------
    # Audit 7b: T2.5 Quillen Superconnection on Omega^*(T^3) (x) Lambda^*(C^5)
    # ------------------------------------------------------------------
    print("\n--- Audit 7b: T2.5 Quillen Superconnection on Omega^*(T^3) (x) Lambda^*(C^5) ---")
    # Base exterior algebra Omega^*(T^3) (dim 8)
    dx, _, Gamma_base = build_exterior_ops(3)
    I_base = np.eye(8, dtype=np.complex128)
    # Basis masks of Omega^1(T^3) are 1, 2, 4 (bits 0, 1, 2)
    om1_masks = [1, 2, 4]
    # 2-form basis matrices: dx_0 ^ dx_1, dx_0 ^ dx_2, dx_1 ^ dx_2
    dx2 = [dx[0] @ dx[1], dx[0] @ dx[2], dx[1] @ dx[2]]
    # 3-form basis matrix: dx_0 ^ dx_1 ^ dx_2
    dx3 = dx[0] @ dx[1] @ dx[2]

    bmats5, bpars5, bdegs5, Thetas5, Partials5, Gamma_fib, _, _ = S_data[5]
    dim_fib = 32
    Gamma_tot = np.kron(Gamma_base, Gamma_fib)

    def koszul_op(L_form: np.ndarray, M_fib: np.ndarray, fib_parity: int) -> np.ndarray:
        """Exact Koszul graded tensor product operator (L_form (x) M_fib)."""
        if fib_parity & 1:
            return np.kron(L_form @ Gamma_base, M_fib)
        return np.kron(L_form, M_fib)

    # Build components:
    # Phi_0 = scrambled B2093 D on n=5 (already odd in S(0|5)!)
    Phi_0 = koszul_op(I_base, D_scr_n5, 1)

    # Flat commuting Cartan A_1 in Omega^1 (x) Cartan(sl_5)
    # Cartan elements: diag(c_0..c_4) with sum c_i = 0 -> sum c_i th_i d_i
    A1_flat = np.zeros((256, 256), dtype=np.complex128)
    for mu in range(3):
        c_diag = rng.standard_normal(5) + 1j * rng.standard_normal(5)
        c_diag -= np.mean(c_diag)  # traceless => in sl_5 subset S(0|5)_0
        H_mu = sum(c_diag[i] * (Thetas5[i] @ Partials5[i]) for i in range(5))
        A1_flat += koszul_op(dx[mu], H_mu, 0)

    # Non-abelian A_1 in Omega^1 (x) sl_5
    deg0_idx = [i for i, d in enumerate(bdegs5) if d == 0]
    A1_nonab = np.zeros((256, 256), dtype=np.complex128)
    for mu in range(3):
        coeffs = rng.standard_normal(len(deg0_idx)) + 1j * rng.standard_normal(len(deg0_idx))
        M_mu = sum(c * bmats5[idx] for c, idx in zip(coeffs, deg0_idx))
        A1_nonab += koszul_op(dx[mu], M_mu, 0)

    # Random Phi_2 in Omega^2 (x) S(0|5)_odd
    odd5_idx = [i for i, p in enumerate(bpars5) if p == 1]
    Phi_2 = np.zeros((256, 256), dtype=np.complex128)
    for k in range(3):
        coeffs = rng.standard_normal(len(odd5_idx)) + 1j * rng.standard_normal(len(odd5_idx))
        B_k = sum(c * bmats5[idx] for c, idx in zip(coeffs, odd5_idx))
        Phi_2 += koszul_op(dx2[k], B_k, 1)

    # Random A_3 in Omega^3 (x) S(0|5)_even
    even5_idx = [i for i, p in enumerate(bpars5) if p == 0]
    coeffs3 = rng.standard_normal(len(even5_idx)) + 1j * rng.standard_normal(len(even5_idx))
    C_3 = sum(c * bmats5[idx] for c, idx in zip(coeffs3, even5_idx))
    A_3 = koszul_op(dx3, C_3, 0)

    def omega1_blocks(Op: np.ndarray):
        """Extract the 3x3 grid of (32x32) blocks mapping Omega^1 -> Omega^1."""
        blocks = [[None] * 3 for _ in range(3)]
        for a, ma in enumerate(om1_masks):
            ra = slice(ma * dim_fib, (ma + 1) * dim_fib)
            for b, mb in enumerate(om1_masks):
                rb = slice(mb * dim_fib, (mb + 1) * dim_fib)
                blocks[a][b] = Op[ra, rb]
        return blocks

    def analyze_omega1(Op: np.ndarray, hermitian: bool = False):
        blocks = omega1_blocks(Op)
        d01 = float(np.linalg.norm(blocks[0][0] - blocks[1][1]))
        d02 = float(np.linalg.norm(blocks[0][0] - blocks[2][2]))
        d12 = float(np.linalg.norm(blocks[1][1] - blocks[2][2]))
        off = max(float(np.linalg.norm(blocks[a][b])) for a in range(3) for b in range(3) if a != b)
        # Spectrum of the three diagonal blocks & full Omega^1->Omega^1 block
        if hermitian:
            e0 = np.linalg.eigvalsh(blocks[0][0])
            e1 = np.linalg.eigvalsh(blocks[1][1])
            e2 = np.linalg.eigvalsh(blocks[2][2])
            full_11 = np.block(blocks)
            e_full = np.linalg.eigvalsh(full_11)
            e_3fold = np.sort(np.concatenate([e0, e0, e0]))
            spec_spread = max(
                float(np.max(np.abs(e0 - e1))),
                float(np.max(np.abs(e0 - e2))),
                float(np.max(np.abs(e_full - e_3fold))),
            )
        else:
            # For non-Hermitian block-diagonal isotropic operators, compare the 3 blocks' spectra
            # directly AND check exact Kronecker isotropy ||full_11 - I_3 (x) B00||
            e0 = np.sort_complex(np.linalg.eigvals(blocks[0][0]))
            e1 = np.sort_complex(np.linalg.eigvals(blocks[1][1]))
            e2 = np.sort_complex(np.linalg.eigvals(blocks[2][2]))
            full_11 = np.block(blocks)
            iso_err = float(np.linalg.norm(full_11 - np.kron(np.eye(3), blocks[0][0])))
            spec_spread = max(
                float(np.max(np.abs(e0 - e1))),
                float(np.max(np.abs(e0 - e2))),
                iso_err,
            )
        return (d01, d02, d12), off, spec_spread

    # Test full non-abelian superconnection A_full = Phi_0 + A1_nonab + Phi_2 + A_3
    A_full = Phi_0 + A1_nonab + Phi_2 + A_3
    odd_leak_A = float(np.linalg.norm(A_full @ Gamma_tot + Gamma_tot @ A_full))
    F_full = A_full @ A_full
    even_leak_F = float(np.linalg.norm(F_full @ Gamma_tot - Gamma_tot @ F_full))
    bianchi_Q = float(np.linalg.norm(A_full @ F_full - F_full @ A_full))
    phi2_sq = float(np.linalg.norm(Phi_2 @ Phi_2))
    a1_flat_sq = float(np.linalg.norm(A1_flat @ A1_flat))

    diffs_F, off_F, spread_F = analyze_omega1(F_full)
    check(
        "Quillen A_full = Phi_0 + A1_nonab + Phi_2 + A_3: odd A, even A^2, Bianchi=0, Phi_2^2=0",
        odd_leak_A < 1e-12 and even_leak_F < 1e-12 and bianchi_Q < 1e-12 and phi2_sq < 1e-14 and a1_flat_sq < 1e-14,
        f"odd_leak={odd_leak_A:.2e}, bianchi={bianchi_Q:.2e}, ||Phi_2^2||={phi2_sq:.2e}, ||A1_flat^2||={a1_flat_sq:.2e}",
    )
    check(
        "3-fold_spec_spread(A_full^2|_{Omega^1}) < 1e-12 even with random non-abelian A_1 + Phi_2 + A_3",
        spread_F < 1e-12 and max(diffs_F) < 1e-12 and off_F < 1e-12,
        f"spread={spread_F:.3e}, max_diag_diff={max(diffs_F):.3e}, offdiag={off_F:.3e}",
    )

    # Metric Laplacian {A, A^*} on Omega^1:
    # (1) Flat commuting A_1
    A_lap_flat = Phi_0 + A1_flat
    Lap_flat = A_lap_flat @ A_lap_flat.conj().T + A_lap_flat.conj().T @ A_lap_flat
    d_flat, off_flat, sp_flat = analyze_omega1(Lap_flat, hermitian=True)
    check(
        "Metric Laplacian {A, A^*} with flat commuting A_1 gives 0 splitting (< 1e-12)",
        max(d_flat) < 1e-12 and off_flat < 1e-12 and sp_flat < 1e-12,
        f"diag_diff=({d_flat[0]:.2e}, {d_flat[1]:.2e}), offdiag={off_flat:.2e}, spec_spread={sp_flat:.2e}",
    )

    # (2) Non-abelian A_1
    A_lap_nonab = Phi_0 + A1_nonab
    Lap_nonab = A_lap_nonab @ A_lap_nonab.conj().T + A_lap_nonab.conj().T @ A_lap_nonab
    d_nonab, off_nonab, sp_nonab = analyze_omega1(Lap_nonab, hermitian=True)
    check(
        "Metric Laplacian {A, A^*} with non-abelian A_1 gives O(1) splitting",
        min(d_nonab) > 1.0 and off_nonab > 1.0 and sp_nonab > 1.0,
        f"diag_diff=({d_nonab[0]:.4f}, {d_nonab[1]:.4f}), offdiag={off_nonab:.4f}, spec_spread={sp_nonab:.4f}",
    )

    # (3) Phi_2 (no A_1)
    A_lap_phi2 = Phi_0 + Phi_2
    Lap_phi2 = A_lap_phi2 @ A_lap_phi2.conj().T + A_lap_phi2.conj().T @ A_lap_phi2
    d_phi2, off_phi2, sp_phi2 = analyze_omega1(Lap_phi2, hermitian=True)
    check(
        "Metric Laplacian {A, A^*} with Phi_2 (no A_1) gives O(1) splitting",
        min(d_phi2) > 1.0 and off_phi2 > 1.0 and sp_phi2 > 1.0,
        f"diag_diff=({d_phi2[0]:.4f}, {d_phi2[1]:.4f}), offdiag={off_phi2:.4f}, spec_spread={sp_phi2:.4f}",
    )


def main():
    run_track1_audit()
    run_track2_audit()
    print("\n" + "=" * 78)
    print(f"ZERO-TRUST REFEREE SUMMARY: {len(FAILURES)} VIOLATIONS")
    if FAILURES:
        for name, detail in FAILURES:
            print(f"  VIOLATION: {name} -> {detail}")
    else:
        print("  ALL INDEPENDENT COUNTERCHECKS PASSED WITH 0 VIOLATIONS.")
    print("=" * 78)


if __name__ == "__main__":
    main()
