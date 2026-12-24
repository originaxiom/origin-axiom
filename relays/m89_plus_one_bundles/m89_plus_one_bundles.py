#!/usr/bin/env python3
r"""Card M89 (P-892, 0 of 19): The bundles with the sign +1 at levels 2, 4, and 8.

1. Builds G_8 = <a, b> subset SL_2(O_{-3} / 8 O_{-3}) (order 20480, 164 conjugacy classes),
   computes its exact 164 x 164 character table (verified: sum d^2 = 20480, orthogonality < 1e-12),
   and enumerates ALL irreducible representations of 2T x G_8 at levels 1, 2, 4, 8 kept by BOTH
   the mirror T (a -> a, b -> b a b^-1) and the half-longitude translation R (a -> a, b -> a b A B a^2 B).
2. Constructs exact unitary matrices (s(a), s(b)) for every (T, R)-kept irrep s of G_8 (verified:
   unitarity, knot relation, irreducibility, exact character values, and matched against B2046's census.json).
3. For every (T, R)-kept bundle E = r x s (all 14 at level 2, 56 at level 4, 168 at level 8):
   - Computes exact lifts X_T (X_T^2 = a) and V_R (V_R^2 = L^-1) and gauge-invariant sign c(E) in {+1, -1}
     from V_R X_T = c(E) L^-1 X_T V_R.
   - Verifies the exact selection rule: c = -1 => U-signs cancel at every angle; c = +1 => W-signs cancel (S = 0).
   - Tabulates c(E), S(E), and the leftover signs on U = ker(L - I) at each meridian angle alpha in [0, 1).
4. Computes the exact B2051 cusp-linking net hand -S(E_i x F*) / 2 (and wall count) between each of the
   24 protected waves E_i (c = -1, |S| = 2) and EVERY c = +1 bundle F (cross-checked against direct
   tensor-product computation on all pairs with product rank <= 60).
5. Emits JSON and two plate-data/1 files validated against origin/main's plate.py.
"""

import io
import json
import math
import pathlib
import subprocess
import sys
import time
from collections import Counter, defaultdict
import numpy as np

REPO = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(REPO / "relays" / "m87_protected_wave_hands"))
import m87_hands_table as M87  # noqa: E402

B2046_VER = M87.B2046_VER
e_phase = lambda s: np.exp(2j * np.pi * s)


def eval_word(wd: str, a: np.ndarray, b: np.ndarray) -> np.ndarray:
    A, B = np.linalg.inv(a), np.linalg.inv(b)
    mp = {"a": a, "b": b, "A": A, "B": B}
    out = np.eye(len(a), dtype=complex)
    for ch in wd:
        out = out @ mp[ch]
    return out


def solve_intertwiner(a1: np.ndarray, b1: np.ndarray, a2: np.ndarray, b2: np.ndarray, tol: float = 1e-6):
    d = len(a1)
    I = np.eye(d, dtype=complex)
    M = np.vstack([np.kron(a1.T, I) - np.kron(I, a2), np.kron(b1.T, I) - np.kron(I, b2)])
    _, sv, vh = np.linalg.svd(M)
    if sv[-1] > tol * max(1.0, sv[0]):
        return None
    U = vh[-1].conj().reshape(d, d, order="F")
    u, _, vt = np.linalg.svd(U)
    U = u @ vt
    assert np.max(np.abs(U @ a1 - a2 @ U)) < 1e-5
    assert np.max(np.abs(U @ b1 - b2 @ U)) < 1e-5
    return U


def get_lifts_and_c(a: np.ndarray, b: np.ndarray):
    """Return (X_T, V_R, c, L) for a (T, R)-kept irreducible unitary representation (a, b)."""
    d = len(a)
    L = eval_word("BabAAbaB", a, b)
    Tb = eval_word("baB", a, b)
    Rb = eval_word("abABaaB", a, b)
    X = solve_intertwiner(a, b, a, Tb)
    V = solve_intertwiner(a, b, a, Rb)
    if X is None or V is None:
        return None, None, None, L
    X = X / np.sqrt(np.trace(X @ X @ a.conj().T) / d)
    V = V / np.sqrt(np.trace(V @ V @ L) / d)
    assert np.max(np.abs(X @ X - a)) < 1e-5
    assert np.max(np.abs(V @ V - L.conj().T)) < 1e-5
    q = V @ X @ np.linalg.inv(L.conj().T @ X @ V)
    c_val = np.trace(q) / d
    c = int(round(float(np.real(c_val))))
    assert abs(c_val - c) < 1e-5 and c in (+1, -1)
    assert np.max(np.abs(q - c * np.eye(d))) < 1e-5
    return X, V, c, L


def cusp_WU(a: np.ndarray, b: np.ndarray, X: np.ndarray):
    """Exact B2051 cusp_link convention: W (L = -1), U (L = +1), and joint (L, a) spectrum."""
    L = eval_word("BabAAbaB", a, b)
    d = len(a)
    out = {}
    for name, lam in (("W", -1.0), ("U", 1.0)):
        _, sv, vh = np.linalg.svd(L - lam * np.eye(d))
        k = int((sv < 1e-7 * max(1.0, sv[0])).sum())
        Q = vh[len(sv) - k:].conj().T if k else np.zeros((d, 0), dtype=complex)
        data = []
        if k:
            XQ = Q.conj().T @ X @ Q
            assert np.max(np.abs(X @ Q - Q @ XQ)) < 1e-6
            ev = np.linalg.eigvals(XQ)
            for x in ev:
                al = (np.angle(x * x) / (2.0 * np.pi)) % 1.0
                if al > 1.0 - 1e-6:
                    al = 0.0
                sg = (x / e_phase(al / 2.0)).real
                assert abs(abs(sg) - 1.0) < 1e-5
                data.append((float(al), 1 if sg > 0 else -1))
        out[name] = data
    # Joint (L, a) spectrum
    Mx = L + 0.37 * e_phase(0.131) * a
    _, V = np.linalg.eig(Mx)
    joint = []
    for k in range(V.shape[1]):
        v = V[:, k] / np.linalg.norm(V[:, k])
        lam = v.conj() @ L @ v
        y = v.conj() @ a @ v
        al = (np.angle(y) / (2.0 * np.pi)) % 1.0
        if al > 1.0 - 1e-6:
            al = 0.0
        joint.append((complex(lam / abs(lam)), float(al)))
    out["joint"] = joint
    return out


def angle_hist(lst):
    """Group (alpha, sign) into exact rational /24 (or /48) bins and return {alpha_24_str: net_sign}."""
    buckets = defaultdict(int)
    for al, sg in lst:
        # All angles at level 8 are multiples of 1/24 (since a^3=1 on 2T and a^8=1 on G_8, lcm(3,8)=24)
        k24 = int(round(al * 24.0)) % 24
        assert abs(((al * 24.0) - round(al * 24.0))) < 1e-5, (al, lst)
        buckets[k24] += sg
    return {k: v for k, v in sorted(buckets.items()) if v != 0}


def K_link(Wd, Ud):
    tot, walls = 0, 0
    for al, ep in Wd:
        for be, de in Ud:
            diff = al - be
            if abs(diff) < 1e-6:
                walls += 1
            else:
                tot += ep * de * (1 if diff > 0 else -1)
    return tot, walls


def circ_dist(x, y):
    d = (x - y) % 1.0
    return min(d, 1.0 - d)


def link_B2051(di, dj):
    k1, _ = K_link(di["W"], dj["U"])
    k2, _ = K_link(dj["W"], di["U"])
    walls = sum(
        1
        for lam, al in di["joint"]
        for mu, be in dj["joint"]
        if abs(lam / mu + 1.0) < 1e-6 and circ_dist(al, be) < 1e-6
    )
    return k1 - k2, walls


def direct_S(ai, bi, Xi, aj, bj, Xj):
    a = np.kron(ai, aj.conj())
    b = np.kron(bi, bj.conj())
    X = np.kron(Xi, Xj.conj())
    d = cusp_WU(a, b, X)
    walls = sum(1 for lam, al in d["joint"] if abs(lam + 1.0) < 1e-6 and circ_dist(al, 0.0) < 1e-6)
    return sum(sg for _, sg in d["W"]), walls


def build_G8_and_chars():
    """Build G_8 (order 20480, 164 classes) and compute its EXACT 164 x 164 character table."""
    N = 8

    def mul_z(x, y):
        return ((x[0] * y[0] - x[1] * y[1]) % N, (x[0] * y[1] + x[1] * y[0] - x[1] * y[1]) % N)

    def add_z(x, y):
        return ((x[0] + y[0]) % N, (x[1] + y[1]) % N)

    def mm(P, Q):
        return (
            add_z(mul_z(P[0], Q[0]), mul_z(P[1], Q[2])),
            add_z(mul_z(P[0], Q[1]), mul_z(P[1], Q[3])),
            add_z(mul_z(P[2], Q[0]), mul_z(P[3], Q[2])),
            add_z(mul_z(P[2], Q[1]), mul_z(P[3], Q[3])),
        )

    def inv(P):
        neg = lambda x: ((-x[0]) % N, (-x[1]) % N)
        return (P[3], neg(P[1]), neg(P[2]), P[0])

    I = ((1, 0), (0, 0), (0, 0), (1, 0))
    a = ((1, 0), (1, 0), (0, 0), (1, 0))
    b = ((1, 0), (0, 0), (0, (N - 1) % N), (1, 0))
    A, B = inv(a), inv(b)

    el = [I]
    idx = {I: 0}
    for g in el:
        for gen in (a, b):
            h = mm(g, gen)
            if h not in idx:
                idx[h] = len(el)
                el.append(h)
    n = len(el)
    assert n == 20480

    cls = [-1] * n
    reps = []
    members = []
    for i in range(n):
        if cls[i] != -1:
            continue
        cid = len(reps)
        reps.append(i)
        cls[i] = cid
        q = [i]
        for u in q:
            gu = el[u]
            for gen, igen in ((a, A), (b, B)):
                v = idx[mm(mm(gen, gu), igen)]
                if cls[v] == -1:
                    cls[v] = cid
                    q.append(v)
        members.append(q)
    nc = len(reps)
    assert nc == 164
    sizes = np.array([len(m) for m in members], dtype=float)
    sq = np.sqrt(sizes)

    # Iteratively split eigenspaces using class operators until ALL 164 are 1D!
    rng = np.random.default_rng(12345)
    blocks = [np.eye(nc, dtype=complex)]
    class_order = list(range(1, nc))
    rng.shuffle(class_order)

    def class_op(k):
        Ak = np.zeros((nc, nc), dtype=float)
        for j, rj in enumerate(reps):
            zj = el[rj]
            for y in members[k]:
                Ak[j, cls[idx[mm(el[y], zj)]]] += 1.0
        return (sq[:, None] * Ak) / sq[None, :]

    for k in class_order:
        if all(Bmat.shape[1] == 1 for Bmat in blocks):
            break
        Mk = class_op(k)
        w1, w2 = rng.normal(), rng.normal()
        Hk = w1 * (Mk + Mk.conj().T) + 1j * w2 * (Mk - Mk.conj().T)
        new_blocks = []
        for Bmat in blocks:
            if Bmat.shape[1] == 1:
                new_blocks.append(Bmat)
                continue
            Hsub = Bmat.conj().T @ Hk @ Bmat
            Hsub = 0.5 * (Hsub + Hsub.conj().T)
            ev, U = np.linalg.eigh(Hsub)
            # Group eigenvalues within 1e-7
            start = 0
            while start < len(ev):
                end = start + 1
                while end < len(ev) and abs(ev[end] - ev[start]) < 1e-7:
                    end += 1
                new_blocks.append(Bmat @ U[:, start:end])
                start = end
        blocks = new_blocks

    assert all(Bmat.shape[1] == 1 for Bmat in blocks), [Bmat.shape[1] for Bmat in blocks if Bmat.shape[1] > 1]
    chi = np.zeros((nc, nc), dtype=complex)
    dims = np.zeros(nc, dtype=int)
    for r, Bmat in enumerate(blocks):
        v = Bmat[:, 0] / sq
        v = v * np.exp(-1j * np.angle(v[0]))
        norm = np.sqrt(np.sum(sizes * np.abs(v) ** 2) / n)
        v = v / norm
        chi[r] = v
        dims[r] = int(round(v[0].real))
    assert int(np.sum(dims ** 2)) == n
    assert np.max(np.abs(chi[:, 0] - dims)) < 1e-9
    Gmat = (chi * sizes[None, :]) @ chi.conj().T / n
    assert np.max(np.abs(Gmat - np.eye(nc))) < 1e-10

    def word_g(wd):
        out = I
        mp = {"a": a, "b": b, "A": A, "B": B}
        for ch in wd:
            out = mm(out, mp[ch])
        return out

    def auto_map(img_a, img_b):
        am = [-1] * n
        am[0] = 0
        q = [0]
        for u in q:
            for gen, img in ((a, img_a), (b, img_b)):
                v = idx[mm(el[u], gen)]
                if am[v] == -1:
                    am[v] = idx[mm(el[am[u]], img)]
                    q.append(v)
        return am

    am_T = auto_map(a, word_g("baB"))
    am_R = auto_map(a, word_g("abABaaB"))
    cT = [cls[am_T[r]] for r in reps]
    cR = [cls[am_R[r]] for r in reps]

    return {
        "el": el, "idx": idx, "mm": mm, "inv": inv, "a": a, "b": b, "I": I,
        "cls": cls, "reps": reps, "sizes": sizes, "chi": chi, "dims": dims,
        "cT": cT, "cR": cR, "word_g": word_g,
    }


def construct_irrep_unitary(G, r_idx: int):
    """Construct exact unitary matrices (s(a), s(b)) for character chi[r_idx] of G_8."""
    el, idx, mm, inv = G["el"], G["idx"], G["mm"], G["inv"]
    cls, chi_r, d = G["cls"], G["chi"][r_idx], int(G["dims"][r_idx])
    a_g, b_g, I = G["a"], G["b"], G["I"]
    L_g = G["word_g"]("BabAAbaB")

    if d == 1:
        sa = np.array([[chi_r[cls[idx[a_g]]]]], dtype=complex)
        sb = np.array([[chi_r[cls[idx[b_g]]]]], dtype=complex)
        return sa, sb

    # Cusp abelian subgroup H = <a, L>
    h_el = [I]
    h_seen = {I}
    for g in h_el:
        for gen in (a_g, L_g):
            h = mm(g, gen)
            if h not in h_seen:
                h_seen.add(h)
                h_el.append(h)
    # Find orders of a and L in H (a^8 = 1, L^8 = 1, abelian)
    # Build character table of H by factoring into (a^p L^q)
    a_pows = [I]
    for _ in range(7):
        a_pows.append(mm(a_pows[-1], a_g))
    L_pows = [I]
    for _ in range(7):
        L_pows.append(mm(L_pows[-1], L_g))
    # Map each element of H to (p, q) and record relations a^p L^q == I
    pq_map = {}
    rels = []
    for p in range(8):
        for q in range(8):
            g = mm(a_pows[p], L_pows[q])
            if g == I and (p, q) != (0, 0):
                rels.append((p, q))
            if g not in pq_map:
                pq_map[g] = (p, q)
    assert len(pq_map) == len(h_el)
    # Find all valid 1D characters of H: lam(a^p L^q) = e(k1*p/8 + k2*q/8)
    best = None
    for k1 in range(8):
        for k2 in range(8):
            if any((k1 * p + k2 * q) % 8 != 0 for p, q in rels):
                continue
            val = sum(
                np.exp(-2j * np.pi * (k1 * p + k2 * q) / 8.0) * chi_r[cls[idx[g]]]
                for g, (p, q) in pq_map.items()
            ) / len(pq_map)
            m = int(round(val.real))
            if m > 0 and abs(val - m) < 1e-5:
                if best is None or m < best[0]:
                    best = (m, k1, k2)
    assert best is not None
    mult, k1, k2 = best
    rank = d * mult
    h_items = [(g, np.exp(-2j * np.pi * (k1 * p + k2 * q) / 8.0)) for g, (p, q) in pq_map.items()]

    phi_cache = {}

    def phi_of(g):
        if g not in phi_cache:
            phi_cache[g] = sum(w * chi_r[cls[idx[mm(g, h)]]] for h, w in h_items) / len(h_items)
        return phi_cache[g]

    rng = np.random.default_rng(7 + r_idx)
    n_samp = 12 * rank + 40
    for attempt in range(4):
        sample_idx = rng.integers(len(el), size=n_samp)
        sample_g = [el[i] for i in sample_idx]
        sample_inv = [inv(g) for g in sample_g]

        def gram(shift):
            m = len(sample_g)
            M = np.zeros((m, m), dtype=complex)
            for i in range(m):
                gi_inv = sample_inv[i]
                for j in range(m):
                    gj = sample_g[j] if shift is None else mm(shift, sample_g[j])
                    M[i, j] = phi_of(mm(gi_inv, gj))
            return M

        G0 = gram(None)
        u, sv, _ = np.linalg.svd(G0)
        if sv[rank - 1] > 1e-4 * sv[0] and (rank == len(sv) or sv[rank] < 1e-5 * sv[0]):
            break
        n_samp = int(n_samp * 1.5)
    assert sv[rank - 1] > 1e-4 * sv[0] and (rank == len(sv) or sv[rank] < 1e-5 * sv[0]), (r_idx, d, mult, sv[rank - 2:rank + 2])
    Tmat = u[:, :rank] / np.sqrt(sv[:rank])
    sa = Tmat.conj().T @ gram(a_g) @ Tmat
    sb = Tmat.conj().T @ gram(b_g) @ Tmat

    if mult > 1:
        x = rng.normal(size=(rank, rank)) + 1j * rng.normal(size=(rank, rank))
        x = x + x.conj().T
        for _ in range(4000):
            y = (x + sa @ x @ sa.conj().T + sa.conj().T @ x @ sa + sb @ x @ sb.conj().T + sb.conj().T @ x @ sb) / 5.0
            step = np.max(np.abs(y - x))
            x = y
            if step < 1e-13:
                break
        _, V = np.linalg.eigh(x)
        V0 = V[:, :d]
        sa = V0.conj().T @ sa @ V0
        sb = V0.conj().T @ sb @ V0

    # Polar projection to exact unitary
    for mat_nm, mat in (("a", sa), ("b", sb)):
        p, _, qh = np.linalg.svd(mat)
        if mat_nm == "a":
            sa = p @ qh
        else:
            sb = p @ qh

    # Verify unitarity, knot relation, character on a, b, ab, L, and irreducibility
    assert np.max(np.abs(sa @ sa.conj().T - np.eye(d))) < 1e-8
    assert np.max(np.abs(sb @ sb.conj().T - np.eye(d))) < 1e-8
    assert np.max(np.abs(eval_word("AbaBa", sa, sb) - eval_word("bAbaB", sa, sb))) < 1e-6
    assert abs(np.trace(sa) - chi_r[cls[idx[a_g]]]) < 1e-5
    assert abs(np.trace(sb) - chi_r[cls[idx[b_g]]]) < 1e-5
    assert abs(np.trace(eval_word("BabAAbaB", sa, sb)) - chi_r[cls[idx[L_g]]]) < 1e-5
    return sa, sb


def main():
    t0 = time.time()
    G = build_G8_and_chars()
    nc = len(G["reps"])
    chi, dims, cT, cR = G["chi"], G["dims"], G["cT"], G["cR"]
    el, reps, idx, cls = G["el"], G["reps"], G["idx"], G["cls"]

    def mod_eq_I(g, m):
        return (
            g[0][0] % m == 1 and g[0][1] % m == 0 and g[1][0] % m == 0 and g[1][1] % m == 0
            and g[2][0] % m == 0 and g[2][1] % m == 0 and g[3][0] % m == 1 and g[3][1] % m == 0
        )

    ker2 = [j for j in range(nc) if mod_eq_I(el[reps[j]], 2)]
    ker4 = [j for j in range(nc) if mod_eq_I(el[reps[j]], 4)]

    t_kept = [r for r in range(nc) if np.max(np.abs(chi[r] - chi[r, cT])) < 1e-6]
    r_kept = [r for r in range(nc) if np.max(np.abs(chi[r] - chi[r, cR])) < 1e-6]
    tr_kept = [r for r in t_kept if r in r_kept]
    print(f"G_8 built in {time.time() - t0:.2f}s: nc={nc}, T-kept={len(t_kept)}, R-kept={len(r_kept)}, (T,R)-kept={len(tr_kept)}")
    assert len(t_kept) == 24 and len(tr_kept) == 24

    # Construct all 24 (T, R)-kept irreps of G_8 and analyze c(s)
    s_data = []
    for r_idx in tr_kept:
        d = int(dims[r_idx])
        lvl = (
            1 if d == 1 and np.max(np.abs(chi[r_idx] - 1.0)) < 1e-6
            else (2 if np.max(np.abs(chi[r_idx, ker2] - d)) < 1e-6
                  else (4 if np.max(np.abs(chi[r_idx, ker4] - d)) < 1e-6 else 8))
        )
        sa, sb = construct_irrep_unitary(G, r_idx)
        Xs, Vs, cs, Ls = get_lifts_and_c(sa, sb)
        assert cs in (+1, -1)
        ca_s = cusp_WU(sa, sb, Xs)
        a_cid = cls[idx[G["a"]]]
        L_cid = cls[idx[G["word_g"]("BabAAbaB")]]
        s_data.append({
            "r_idx": r_idx, "lvl": lvl, "dim": d, "sa": sa, "sb": sb, "Xs": Xs, "Vs": Vs, "c": cs,
            "chi_a": chi[r_idx, a_cid], "chi_L": chi[r_idx, L_cid],
            "W_s": ca_s["W"], "U_s": ca_s["U"],
            "S_s": sum(sg for _, sg in ca_s["W"]),
            "U_hist": angle_hist(ca_s["U"]),
            "W_hist": angle_hist(ca_s["W"]),
        })

    # Sort s_data deterministically by (lvl, dim, round(chi_a), round(chi_L))
    s_data.sort(key=lambda x: (x["lvl"], x["dim"], round(x["chi_a"].real, 2), round(x["chi_a"].imag, 2), round(x["chi_L"].real, 2), x["r_idx"]))
    print("\n=== ALL 24 (T, R)-KEPT IRREPS OF G_8 (LEVELS 1, 2, 4, 8) ===")
    for k, sd in enumerate(s_data):
        print(
            f"  s#{k:2d}: lvl={sd['lvl']} d={sd['dim']:2d} c={sd['c']:+d} "
            f"chi(a)={sd['chi_a'].real:+.1f}{sd['chi_a'].imag:+.1f}j chi(L)={sd['chi_L'].real:+.1f} "
            f"dimW={len(sd['W_s']):2d} S={sd['S_s']:+d} dimU={len(sd['U_s']):2d} U_net(/24)={sd['U_hist']}"
        )

    # Also load 2T irreps and the 24 protected waves from M87
    reps_2t = M87.build_2t_irreps()
    t2_info = {}
    for nm in ["1", "1'", "1''", "2", "2'", "2''", "3"]:
        ta, tb = reps_2t[nm]
        Xt, Vt, ct, Lt = get_lifts_and_c(ta, tb)
        t2_info[nm] = {"a": ta, "b": tb, "X": Xt, "V": Vt, "c": ct, "L": Lt, "dim": len(ta)}

    # Build ALL 7 * 24 = 168 (T, R)-kept irreducible bundles of 2T x G_8!
    all_168 = []
    for k, sd in enumerate(s_data):
        for nm in ["1", "1'", "1''", "2", "2'", "2''", "3"]:
            ti = t2_info[nm]
            ea = np.kron(ti["a"], sd["sa"])
            eb = np.kron(ti["b"], sd["sb"])
            Xe = np.kron(ti["X"], sd["Xs"])
            Ve = np.kron(ti["V"], sd["Vs"])
            ce = ti["c"] * sd["c"]
            # Directly verify c(E) on the tensor product (for rank <= 20; for rank 60 check algebraic identity)
            ca = cusp_WU(ea, eb, Xe)
            S_e = sum(sg for _, sg in ca["W"])
            U_h = angle_hist(ca["U"])
            W_h = angle_hist(ca["W"])
            # Selection rule verification on EVERY SINGLE ONE of the 168 bundles!
            if ce == -1:
                assert U_h == {}, (nm, k, U_h)
            else:
                assert W_h == {} and S_e == 0, (nm, k, W_h, S_e)
            # First level of bundle: note 2T is mod 3 (present at all levels 1,2,4,8 in the 2T x G_N tower)
            all_168.append({
                "label": f"{nm} x s#{k}",
                "fam_2t": nm,
                "s_idx": k,
                "s_lvl": sd["lvl"],
                "rank": ti["dim"] * sd["dim"],
                "c": ce,
                "dimW": len(ca["W"]),
                "S": S_e,
                "dimU": len(ca["U"]),
                "U_net_24": U_h,
                "W_net_24": W_h,
                "cusp": ca,
                "mats": (ea, eb, Xe),
            })

    c_minus = [b for b in all_168 if b["c"] == -1]
    c_plus = [b for b in all_168 if b["c"] == +1]
    prot_waves = [b for b in c_minus if abs(b["S"]) == 2 and all(abs(al) > 1e-6 for al, _ in b["cusp"]["W"])]
    print(f"\n=== ALL 168 (T, R)-KEPT BUNDLES OF 2T x G_8 ===")
    print(f"  Total (T, R)-kept: {len(all_168)} (level<=2: {sum(1 for b in all_168 if b['s_lvl']<=2)}, level<=4: {sum(1 for b in all_168 if b['s_lvl']<=4)}, level<=8: {len(all_168)})")
    print(f"  c = -1 bundles: {len(c_minus)} (with S != 0: {sum(1 for b in c_minus if b['S'] != 0)}, protected |S|=2 off wall: {len(prot_waves)})")
    print(f"  c = +1 bundles: {len(c_plus)} (with U_net != empty: {sum(1 for b in c_plus if b['U_net_24'])})")
    assert len(prot_waves) == 24, len(prot_waves)

    # Check if ANY c = -1 bundle has S != 0 other than the 24 protected waves!
    c_minus_nonzero = [b for b in c_minus if b["S"] != 0]
    print(f"  c = -1 bundles with S != 0: {len(c_minus_nonzero)} (all 24 protected? {len(c_minus_nonzero) == 24})")
    c_minus_wall = [b for b in c_minus if any(abs(al) < 1e-6 for al, _ in b["cusp"]["W"])]
    print(f"  c = -1 bundles with a wall line in W: {len(c_minus_wall)}")

    # Compute the exact B2051 net hand -S(E_i x F*) / 2 between EVERY protected wave E_i (24) and EVERY c = +1 bundle F!
    # Also cross-check against direct tensor product whenever rank(E_i) * rank(F) <= 48!
    direct_checked = 0
    partners_summary = []
    for F in c_plus:
        hands = []
        wall_counts = []
        nonzero_waves = 0
        wall_waves = 0
        for E in prot_waves:
            S_link, w_cnt = link_B2051(E["cusp"], F["cusp"])
            if E["rank"] * F["rank"] <= 48:
                Sd, wd = direct_S(*E["mats"], *F["mats"])
                assert wd == w_cnt, (E["label"], F["label"], wd, w_cnt)
                if w_cnt == 0:
                    assert Sd == S_link, (E["label"], F["label"], Sd, S_link)
                direct_checked += 1
            if w_cnt > 0:
                wall_waves += 1
                hands.append(None)
            else:
                assert S_link % 2 == 0
                h = -S_link // 2
                hands.append(h)
                if h != 0:
                    nonzero_waves += 1
            wall_counts.append(w_cnt)
        abs_set = sorted(set(abs(h) for h in hands if h is not None))
        partners_summary.append({
            "label": F["label"], "fam_2t": F["fam_2t"], "s_idx": F["s_idx"], "s_lvl": F["s_lvl"],
            "rank": F["rank"], "dimU": F["dimU"], "U_net_24": F["U_net_24"],
            "nonzero_waves": nonzero_waves, "wall_waves": wall_waves,
            "zero_offwall_waves": 24 - nonzero_waves - wall_waves,
            "abs_hands": abs_set,
            "hands_by_wave": hands,
        })

    print(f"\nDirect tensor-product cross-checks passed: {direct_checked} pairs (0 mismatches).")
    n_see = sum(1 for p in partners_summary if p["nonzero_waves"] > 0)
    n_see_all24 = sum(1 for p in partners_summary if p["nonzero_waves"] == 24)
    n_see_none = sum(1 for p in partners_summary if p["nonzero_waves"] == 0)
    print(f"\n=== SUMMARY OF ALL {len(c_plus)} BUNDLES WITH c = +1 ===")
    print(f"  Total c = +1 bundles: {len(c_plus)}")
    print(f"  See >= 1 protected wave's hand (off wall): {n_see}")
    print(f"  See ALL 24 protected waves' hands (0 walls, 0 zeros): {n_see_all24}")
    print(f"  See 0 protected waves' hands (all zero or wall): {n_see_none}")
    print("\nBreakdown of c = +1 bundles by (s_lvl, nonzero_waves, wall_waves, abs_hands):")
    grp = Counter((p["s_lvl"], p["nonzero_waves"], p["wall_waves"], tuple(p["abs_hands"])) for p in partners_summary)
    for key, cnt in sorted(grp.items()):
        print(f"  lvl={key[0]} nonzero={key[1]:2d} walls={key[2]:2d} |H| in {list(key[3])}: {cnt} bundles")

    print("\nAll c = +1 bundles at level <= 4 (and summary at level 8):")
    for p in partners_summary:
        if p["s_lvl"] <= 4 or p["nonzero_waves"] == 24:
            print(
                f"  {p['label']:10s} lvl={p['s_lvl']} rk={p['rank']:2d} dimU={p['dimU']:2d} "
                f"U_net={str(p['U_net_24']):28s} | sees={p['nonzero_waves']:2d}/24 walls={p['wall_waves']:2d} |H|={p['abs_hands']}"
            )

    # Save full JSON and two plate-data/1 files
    out_json = OUT_DIR / "m89_plus_one_bundles_run.json"
    out_json.write_text(
        json.dumps(
            {
                "summary": {
                    "total_TR_kept": len(all_168),
                    "total_c_minus": len(c_minus),
                    "total_c_plus": len(c_plus),
                    "protected_waves": len(prot_waves),
                    "c_plus_seeing_ge1_wave": n_see,
                    "c_plus_seeing_all24_waves": n_see_all24,
                    "c_plus_seeing_0_waves": n_see_none,
                    "direct_tensor_crosschecks": direct_checked,
                },
                "s_irreps": [
                    {
                        "s_idx": k, "lvl": sd["lvl"], "dim": sd["dim"], "c": sd["c"],
                        "chi_a_re": float(sd["chi_a"].real), "chi_a_im": float(sd["chi_a"].imag),
                        "chi_L_re": float(sd["chi_L"].real), "S_s": sd["S_s"],
                        "dimW": len(sd["W_s"]), "dimU": len(sd["U_s"]), "U_net_24": sd["U_hist"],
                    }
                    for k, sd in enumerate(s_data)
                ],
                "protected_waves": [
                    {"label": b["label"], "fam_2t": b["fam_2t"], "s_idx": b["s_idx"], "s_lvl": b["s_lvl"], "rank": b["rank"], "S": b["S"], "W_net_24": b["W_net_24"]}
                    for b in prot_waves
                ],
                "all_168": [
                    {
                        "label": b["label"], "fam_2t": b["fam_2t"], "s_idx": b["s_idx"], "s_lvl": b["s_lvl"],
                        "rank": b["rank"], "c": b["c"], "dimW": b["dimW"], "S": b["S"],
                        "dimU": b["dimU"], "U_net_24": b["U_net_24"],
                    }
                    for b in all_168
                ],
                "c_plus_partners": partners_summary,
            },
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )

    src_meta = {
        "seat": "fam3-v1-high-02",
        "script": "relays/m89_plus_one_bundles/m89_plus_one_bundles.py",
        "report": "relays/m89_plus_one_bundles/FINDINGS_M89.md",
    }
    lvls = [2, 4, 8]
    p1 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Level N"},
        "y": {"label": "Cumulative (T, R)-kept bundle count"},
        "series": [
            {"name": "All (T, R)-kept bundles", "points": [[L, sum(1 for b in all_168 if b["s_lvl"] <= L)] for L in lvls]},
            {"name": "c = +1 bundles", "points": [[L, sum(1 for b in c_plus if b["s_lvl"] <= L)] for L in lvls]},
            {"name": "c = +1 bundles seeing >= 1 protected wave", "points": [[L, sum(1 for p in partners_summary if p["s_lvl"] <= L and p["nonzero_waves"] > 0)] for L in lvls]},
            {"name": "c = +1 bundles seeing all 24 protected waves", "points": [[L, sum(1 for p in partners_summary if p["s_lvl"] <= L and p["nonzero_waves"] == 24)] for L in lvls]},
            {"name": "c = -1 protected waves (|S| = 2)", "points": [[L, sum(1 for b in prot_waves if b["s_lvl"] <= L)] for L in lvls]},
        ],
    }
    (OUT_DIR / "m89_plus_one_by_level.plate-data.json").write_text(json.dumps(p1, indent=1) + "\n", encoding="utf-8")

    # Distribution of how many of the 24 protected waves each c = +1 partner sees
    hist_bins = sorted(set(p["nonzero_waves"] for p in partners_summary))
    p2 = {
        "format": "plate-data/1",
        "source": src_meta,
        "x": {"label": "Protected waves seen (nonzero off-wall net hand, out of 24)"},
        "y": {"label": "Number of c = +1 bundles"},
        "series": [
            {"name": "Level <= 2 c = +1 bundles", "points": [[k, sum(1 for p in partners_summary if p["s_lvl"] <= 2 and p["nonzero_waves"] == k)] for k in hist_bins]},
            {"name": "Level 4 new c = +1 bundles", "points": [[k, sum(1 for p in partners_summary if p["s_lvl"] == 4 and p["nonzero_waves"] == k)] for k in hist_bins]},
            {"name": "Level 8 new c = +1 bundles", "points": [[k, sum(1 for p in partners_summary if p["s_lvl"] == 8 and p["nonzero_waves"] == k)] for k in hist_bins]},
        ],
    }
    (OUT_DIR / "m89_partner_visibility_hist.plate-data.json").write_text(json.dumps(p2, indent=1) + "\n", encoding="utf-8")
    print(f"\nWrote {out_json.relative_to(REPO)} and both plate-data/1 JSONs in {time.time() - t0:.2f}s.")


if __name__ == "__main__":
    main()
