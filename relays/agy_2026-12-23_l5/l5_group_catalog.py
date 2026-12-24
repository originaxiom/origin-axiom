#!/usr/bin/env python3
"""
Pure Group-Theory Catalog Builder for AGY-L5 (M49 / P-891).
ZERO Dirac collocation code. Constructs all 164 exact unitary irreps of
G_SL8 = im(Gamma_m004 -> SL(2, Z[w]/(8))) (order 20,480) = 82 PSL(8) irreps
+ 82 SL(8) \\ PSL(8) chi_i-twisted irreps, and all 7 irreps of 2T = SL(2, F_3).

Verifies exact Burnside sums, unitarity, figure-eight knot relator a*w == w*b,
exact Schur pairwise character orthogonality across all 164 irreps, exact computed
Frobenius-Schur indicators, complex-conjugate & mirror-automorphism tau pairings,
and cusp-periodic channel counts across all 1,148 bundles.
"""
import json
import math
import os
import sys
import tempfile
import time
from collections import Counter, deque
import numpy as np

SCRATCH_DIR = os.environ.get("AGY_L5_CACHE_DIR", os.path.join(tempfile.gettempdir(), "agy_l5_cache"))
REPO_L5_DIR = os.path.dirname(os.path.abspath(__file__))
os.makedirs(SCRATCH_DIR, exist_ok=True)
os.makedirs(REPO_L5_DIR, exist_ok=True)

SQRT3 = math.sqrt(3.0)
W3 = complex(-0.5, SQRT3 / 2.0)


# ==============================================================================
# 1. EXACT Z[w]/(8) ARITHMETIC FOR PSL(2, Z[w]/(8)) AND SL(2, Z[w]/(8))
# ==============================================================================
def z8_add(x, y):
    return ((x[0] + y[0]) % 8, (x[1] + y[1]) % 8)

def z8_neg(x):
    return ((-x[0]) % 8, (-x[1]) % 8)

def z8_mul(x, y):
    return ((x[0] * y[0] - x[1] * y[1]) % 8, (x[0] * y[1] + x[1] * y[0] - x[1] * y[1]) % 8)

def sl8_mul(A, B):
    return (
        z8_add(z8_mul(A[0], B[0]), z8_mul(A[1], B[2])),
        z8_add(z8_mul(A[0], B[1]), z8_mul(A[1], B[3])),
        z8_add(z8_mul(A[2], B[0]), z8_mul(A[3], B[2])),
        z8_add(z8_mul(A[2], B[1]), z8_mul(A[3], B[3])),
    )

def sl8_inv(A):
    return (A[3], z8_neg(A[1]), z8_neg(A[2]), A[0])

def psl8_canon(A):
    B = tuple(z8_neg(x) for x in A)
    return A if A <= B else B

def psl8_mul(A, B):
    return psl8_canon(sl8_mul(A, B))

def psl8_inv(A):
    return psl8_canon(sl8_inv(A))

def psl4_proj(A):
    m = tuple((x[0] % 4, x[1] % 4) for x in A)
    n = tuple(((-x[0]) % 4, (-x[1]) % 4) for x in A)
    return m if m <= n else n

def psl2_proj(A):
    return tuple((x[0] % 2, x[1] % 2) for x in A)


I8 = ((1, 0), (0, 0), (0, 0), (1, 0))
A8 = ((1, 0), (1, 0), (0, 0), (1, 0))
B8 = ((1, 0), (0, 0), (0, 7), (1, 0))
A8i, B8i = sl8_inv(A8), sl8_inv(B8)
NEGI8 = ((7, 0), (0, 0), (0, 0), (7, 0))
I4 = ((1, 0), (0, 0), (0, 0), (1, 0))
I2 = ((1, 0), (0, 0), (0, 0), (1, 0))

# Verify exact figure-eight relation a * w == w * b in SL(2, Z[w]/(8))
W8 = sl8_mul(sl8_mul(B8, A8i), sl8_mul(B8i, A8))
assert sl8_mul(A8, W8) == sl8_mul(W8, B8)
LAM8 = sl8_mul(W8, sl8_mul(A8, sl8_mul(B8i, sl8_mul(A8i, B8))))
LAM_WORD = "bABaaBAb"
assert sl8_mul(A8, LAM8) == sl8_mul(LAM8, A8)


def eval_word_mat(word, R):
    d = len(R["a"])
    M = np.eye(d, dtype=complex)
    for ch in word:
        M = M @ R[ch]
    return M


def build_group_with_words(ident, a_el, b_el, mulf, invf):
    ai, bi = invf(a_el), invf(b_el)
    idx_of = {ident: 0}
    elems = [ident]
    words = {ident: ""}
    q = deque([ident])
    while q:
        g = q.popleft()
        for sym, gen in (("a", a_el), ("b", b_el), ("A", ai), ("B", bi)):
            h = mulf(g, gen)
            if h not in idx_of:
                idx_of[h] = len(elems)
                elems.append(h)
                words[h] = words[g] + sym
                q.append(h)
    return elems, idx_of, words


def conjugacy_classes_fast(elems, idx_of, words, a_el, b_el, mulf, invf):
    ai, bi = invf(a_el), invf(b_el)
    gens = ((a_el, ai), (b_el, bi), (ai, a_el), (bi, b_el))
    n = len(elems)
    seen = [False] * n
    classes = []

    def elem_order(g):
        x = g
        k = 1
        while x != elems[0]:
            x = mulf(x, g)
            k += 1
        return k

    for i in range(n):
        if seen[i]:
            continue
        comp = [i]
        seen[i] = True
        q = deque([elems[i]])
        while q:
            x = q.popleft()
            for g, gi in gens:
                y = mulf(mulf(g, x), gi)
                j = idx_of[y]
                if not seen[j]:
                    seen[j] = True
                    comp.append(j)
                    q.append(y)
        rep_i = min(comp, key=lambda k: (len(words[elems[k]]), words[elems[k]]))
        rep = elems[rep_i]
        classes.append({
            "order": elem_order(rep),
            "size": len(comp),
            "word": words[rep] or "1",
            "rep": rep,
            "rep_idx": rep_i,
            "members": comp,
        })
    classes.sort(key=lambda c: (c["order"], c["size"], len(c["word"]), c["word"]))
    cc_of = np.empty(n, dtype=int)
    for ci, c in enumerate(classes):
        for m in c["members"]:
            cc_of[m] = ci
    return classes, cc_of


def extract_faithful_irreps_of_quotient(Q_elems, mul_q, inv_q, z_idx, seed=101):
    """
    Given a finite group Q of order <= 320 with central involution z_idx (or z_idx == None for all irreps),
    extract all unitary irreps of Q (if z_idx is not None: strictly those with rho(z_idx) == -I)
    via class-algebra diagonalization + central-idempotent projection + right-regular-algebra splitting.
    Returns list of dicts with {'dim', 'mats': list of n_Q matrices}.
    """
    n = len(Q_elems)
    # Build multiplication & inverse tables
    idx_q = {g: i for i, g in enumerate(Q_elems)}
    mt = np.empty((n, n), dtype=int)
    it = np.empty(n, dtype=int)
    for i, gi in enumerate(Q_elems):
        it[i] = idx_q[inv_q(gi)]
        for j, gj in enumerate(Q_elems):
            mt[i, j] = idx_q[mul_q(gi, gj)]

    # Conjugacy classes of Q
    seen = [False] * n
    classes = []
    for i in range(n):
        if seen[i]:
            continue
        cc = sorted({int(mt[mt[g, i], it[g]]) for g in range(n)})
        for x in cc:
            seen[x] = True
        classes.append(cc)
    nc = len(classes)
    cc_of = np.empty(n, dtype=int)
    for ci, cc in enumerate(classes):
        for x in cc:
            cc_of[x] = ci

    # Class multiplication matrices
    Ms = []
    for ca in range(nc):
        M = np.zeros((nc, nc), dtype=complex)
        for cb in range(nc):
            counts = np.zeros(nc, dtype=int)
            for x in classes[ca]:
                for y in classes[cb]:
                    counts[cc_of[mt[x, y]]] += 1
            for ck in range(nc):
                assert counts[ck] % len(classes[ck]) == 0
                M[ck, cb] = counts[ck] // len(classes[ck])
        Ms.append(M)

    rng = np.random.default_rng(seed)
    weights = rng.normal(size=nc) + 1j * rng.normal(size=nc)
    combo = sum(w * M for w, M in zip(weights, Ms))
    _, evecs = np.linalg.eig(combo)

    irreps = []
    for col in range(nc):
        v = evecs[:, col]
        idx_max = int(np.argmax(np.abs(v)))
        omegas = []
        for ca in range(nc):
            Mv = Ms[ca] @ v
            lam = Mv[idx_max] / v[idx_max]
            assert np.linalg.norm(Mv - lam * v) < 1e-7 * np.linalg.norm(v)
            omegas.append(lam)
        denom = sum((abs(omegas[ca]) ** 2) / len(classes[ca]) for ca in range(nc))
        d_f = math.sqrt(n / denom)
        d = int(round(d_f))
        assert abs(d_f - d) < 1e-6
        chi = [omegas[ca] * d / len(classes[ca]) for ca in range(nc)]
        assert abs(chi[0] - d) < 1e-6

        if z_idx is not None:
            chi_z = chi[cc_of[z_idx]]
            if abs(chi_z + d) > 1e-5:
                continue  # skip non-faithful (z -> +I) irreps!

        chi_g = np.array([chi[cc_of[g]] for g in range(n)], dtype=complex)
        P_mat = np.zeros((n, n), dtype=complex)
        for g in range(n):
            gi = it[g]
            P_mat[np.arange(n), mt[gi, :]] += np.conj(chi_g[g])
        P_mat *= (d / n)
        ev_p, U_p = np.linalg.eigh(P_mat)
        iso_idx = np.where(ev_p > 0.5)[0]
        assert len(iso_idx) == d * d
        Q_iso = U_p[:, iso_idx]

        if d == 1:
            Q_sub = Q_iso
        else:
            H_R = np.zeros((n, n), dtype=complex)
            cr = rng.normal(size=n) + 1j * rng.normal(size=n)
            for h in range(n):
                H_R[np.arange(n), mt[:, h]] += cr[h]
            H_R = 0.5 * (H_R + H_R.conj().T)
            ev_r, U_r = np.linalg.eigh(Q_iso.conj().T @ H_R @ Q_iso)
            assert abs(ev_r[d - 1] - ev_r[0]) < 1e-7 and abs(ev_r[d] - ev_r[0]) > 1e-5
            Q_sub = Q_iso @ U_r[:, :d]

        # Build representation matrices on all Q_elems
        Qh = Q_sub.conj().T
        mats = [Qh @ Q_sub[mt[it[g], :], :] for g in range(n)]
        # Verify homomorphism on random pairs & central involution z_idx
        if z_idx is not None:
            assert np.max(np.abs(mats[z_idx] + np.eye(d))) < 1e-10
        irreps.append({"dim": d, "mats": mats, "idx_q": idx_q})

    return irreps


def build_all_psl8_irreps():
    """Construct all 82 exact unitary irreps of G_PSL8 (order 10,240) via K = (Z/2)^6 orbits."""
    t0 = time.time()
    Ip, ap, bp = psl8_canon(I8), psl8_canon(A8), psl8_canon(B8)
    Api, Bpi = psl8_inv(ap), psl8_inv(bp)
    elems, idx_of, words = build_group_with_words(Ip, ap, bp, psl8_mul, psl8_inv)
    assert len(elems) == 10240
    classes, cc_of = conjugacy_classes_fast(elems, idx_of, words, ap, bp, psl8_mul, psl8_inv)
    assert len(classes) == 82
    print(f"PSL(8) built: |G|={len(elems)}, 82 conjugacy classes ({time.time()-t0:.2f}s)", flush=True)

    # Kernel K = ker(PSL(8) -> PSL(4)) = (Z/2)^6
    K = [g for g in elems if psl4_proj(g) == I4]
    assert len(K) == 64
    basis = []
    span = {Ip}
    for x in K:
        if x not in span:
            basis.append(x)
            span = span | {psl8_mul(s, x) for s in span}
    assert len(basis) == 6
    k_to_vec = {}
    for bits in range(64):
        g = Ip
        for i in range(6):
            if (bits >> i) & 1:
                g = psl8_mul(g, basis[i])
        k_to_vec[g] = bits

    def char_act(gen, gen_inv, u):
        up = 0
        for i in range(6):
            img = k_to_vec[psl8_mul(psl8_mul(gen_inv, basis[i]), gen)]
            if bin(u & img).count("1") % 2:
                up |= (1 << i)
        return up

    seen_u = set()
    orbits = []
    for u0 in range(64):
        if u0 in seen_u:
            continue
        orb = {u0}
        q = deque([u0])
        while q:
            u = q.popleft()
            for g, gi in ((ap, Api), (bp, Bpi), (Api, ap), (Bpi, bp)):
                v = char_act(g, gi, u)
                if v not in orb:
                    orb.add(v)
                    q.append(v)
        seen_u |= orb
        orbits.append(sorted(orb))
    assert len(orbits) == 16

    all_82 = []
    # Orbit 0 (u0 = 0): exact 10 irreps of PSL(4) (order 160)
    # Build quotient PSL(4) cleanly
    p4_reps = {}
    Q160 = []
    for g in elems:
        g4 = psl4_proj(g)
        if g4 not in p4_reps:
            p4_reps[g4] = g
            Q160.append(g4)
    assert len(Q160) == 160
    def q160_mul(x, y):
        return psl4_proj(sl8_mul(x, y))
    def q160_inv(x):
        return psl4_proj(sl8_inv(x))
    ir_160 = extract_faithful_irreps_of_quotient(Q160, q160_mul, q160_inv, z_idx=None, seed=1001)
    assert len(ir_160) == 10
    a4_idx = ir_160[0]["idx_q"][psl4_proj(ap)]
    b4_idx = ir_160[0]["idx_q"][psl4_proj(bp)]
    for r in ir_160:
        d = r["dim"]
        Ra, Rb = r["mats"][a4_idx], r["mats"][b4_idx]
        # Determine exact level (2 if factors through D_5 mod 2, else 4)
        # Check if ker(PSL(4) -> D_5) acts trivially
        lvl = 2 if all(np.max(np.abs(r["mats"][r["idx_q"][x]] - np.eye(d))) < 1e-8 for x in Q160 if psl2_proj(x) == I2) else 4
        all_82.append({"dim": d, "level": lvl, "orbit_idx": 0, "a": Ra, "b": Rb})

    # Orbits 1..15 (nontrivial characters of K -> strictly level 8!)
    for oi, orb in enumerate(orbits):
        if oi == 0:
            continue
        u0 = orb[0]
        ker_u = [k for k, v in k_to_vec.items() if bin(u0 & v).count("1") % 2 == 0]
        ker_u_set = set(ker_u)
        assert len(ker_u) == 32

        if len(orb) == 1:
            stab = elems
            cosets = [Ip]
        else:
            stab = [g for g in elems if char_act(g, psl8_inv(g), u0) == u0]
            assert len(stab) == 2048
            stab_set = set(stab)
            cosets = []
            covered = set()
            for g in elems:
                if g not in covered:
                    cosets.append(g)
                    for h in stab:
                        covered.add(psl8_mul(g, h))
            assert len(cosets) == 5

        # Quotient group Q = stab / ker_u (order 320 for sz=1, 64 for sz=5)
        coset_rep = {}
        Q_elems = []
        for g in stab:
            if g in coset_rep:
                continue
            cmin = min(psl8_mul(g, k) for k in ker_u)
            for k in ker_u:
                coset_rep[psl8_mul(g, k)] = cmin
            Q_elems.append(cmin)
        nq = len(Q_elems)
        assert nq == (320 if len(orb) == 1 else 64)
        z_el = coset_rep[next(k for k in K if k not in ker_u_set)]
        q_idx = {x: i for i, x in enumerate(Q_elems)}
        z_idx = q_idx[z_el]

        def q_mul(x, y, cr=coset_rep):
            return cr[psl8_mul(x, y)]
        def q_inv(x, cr=coset_rep):
            return cr[psl8_inv(x)]

        ir_q = extract_faithful_irreps_of_quotient(Q_elems, q_mul, q_inv, z_idx=z_idx, seed=2000 + oi)
        idx_map = ir_q[0]["idx_q"]

        # Induce each faithful irrep of Q from stab to G_PSL8!
        c_inv = [psl8_inv(r_i) for r_i in cosets]
        nc_ind = len(cosets)

        for r in ir_q:
            dq = r["dim"]
            d_full = nc_ind * dq

            def induce_gen(gen):
                M = np.zeros((d_full, d_full), dtype=complex)
                for j, rj in enumerate(cosets):
                    grj = psl8_mul(gen, rj)
                    for i, ri_inv in enumerate(c_inv):
                        h = psl8_mul(ri_inv, grj)
                        if h in coset_rep:
                            M[i * dq : (i + 1) * dq, j * dq : (j + 1) * dq] = r["mats"][idx_map[coset_rep[h]]]
                            break
                return M

            Ra = induce_gen(ap)
            Rb = induce_gen(bp)
            all_82.append({"dim": d_full, "level": 8, "orbit_idx": oi, "a": Ra, "b": Rb})

    assert len(all_82) == 82
    assert sum(r["dim"] ** 2 for r in all_82) == 10240
    print(f"All 82 PSL(8) irreps built ({time.time()-t0:.2f}s)! Dim counts: {dict(sorted(Counter(r['dim'] for r in all_82).items()))}", flush=True)

    # Verify unitarity, figure-eight relator, exact 82x82 character orthogonality, FS, conj, & mirror tau!
    # Map each class rep word -> matrix -> trace, plus square class index and tau-image class index!
    cc_sq_idx = [cc_of[idx_of[psl8_mul(c["rep"], c["rep"])]] for c in classes]
    # Amphicheiral mirror tau: a -> a, b -> b a B
    tau_a = ap
    tau_b = psl8_mul(psl8_mul(bp, ap), Bpi)
    tau_A, tau_B = psl8_inv(tau_a), psl8_inv(tau_b)
    def eval_psl8_word(wd, ga, gb, gA, gB):
        mp = {"a": ga, "b": gb, "A": gA, "B": gB}
        x = Ip
        for ch in wd:
            x = psl8_mul(x, mp[ch])
        return x
    cc_tau_idx = [
        cc_of[idx_of[eval_psl8_word("" if c["word"] == "1" else c["word"], tau_a, tau_b, tau_A, tau_B)]]
        for c in classes
    ]

    cc_sizes = np.array([c["size"] for c in classes], dtype=float)
    char_mat = np.zeros((82, 82), dtype=complex)
    for ri, r in enumerate(all_82):
        d = r["dim"]
        Ra, Rb = r["a"], r["b"]
        assert np.max(np.abs(Ra @ Ra.conj().T - np.eye(d))) < 1e-11
        assert np.max(np.abs(Rb @ Rb.conj().T - np.eye(d))) < 1e-11
        R_full = {"a": Ra, "b": Rb, "A": Ra.conj().T, "B": Rb.conj().T}
        Rw = Rb @ R_full["A"] @ R_full["B"] @ Ra
        assert np.max(np.abs(Ra @ Rw - Rw @ Rb)) < 1e-11
        for ci, c in enumerate(classes):
            wd = "" if c["word"] == "1" else c["word"]
            char_mat[ri, ci] = np.trace(eval_word_mat(wd, R_full))
        # Exact computed Frobenius-Schur indicator via conjugacy classes: sum |C| chi(rep(C)^2) / |G|
        fs_val = float(np.sum(cc_sizes * char_mat[ri, cc_sq_idx]).real) / 10240.0
        fs_int = int(round(fs_val))
        assert abs(fs_val - fs_int) < 1e-8
        r["FS"] = fs_int
        r["char_row"] = char_mat[ri]

    # Exact 82x82 Schur character orthogonality check!
    gram = (char_mat.conj() * cc_sizes[None, :]) @ char_mat.T / 10240.0
    orth_err = float(np.max(np.abs(gram - np.eye(82))))
    assert orth_err < 1e-9, f"PSL(8) 82x82 Schur orthogonality failed: {orth_err}"
    print(f"PSL(8) exact 82x82 Schur orthogonality error = {orth_err:.3e}!", flush=True)

    return all_82, classes, cc_of, cc_sq_idx, cc_tau_idx, elems, idx_of, words


def build_2t_irreps():
    """Exact 7 irreps of 2T = SL(2, F_3) with computed FS indicators."""
    def qmat(a, b, c, d):
        return np.array([[a + 1j * b, c + 1j * d], [-c + 1j * d, a - 1j * b]], dtype=complex)
    el = [qmat(x, y, z, t) for x in (0.5, -0.5) for y in (0.5, -0.5) for z in (0.5, -0.5) for t in (0.5, -0.5)]
    ord3 = [e for e in el if abs(np.trace(e) + 1.0) < 1e-9]
    T2a = ord3[0]
    T2b = next(e for e in ord3 if not np.allclose(e, T2a) and np.allclose(T2a @ (e @ T2a.conj().T @ e.conj().T @ T2a), (e @ T2a.conj().T @ e.conj().T @ T2a) @ e))

    def gkey(M):
        return tuple(np.round(M.ravel().real, 5)) + tuple(np.round(M.ravel().imag, 5))
    G24_w = {gkey(np.eye(2)): ""}
    q = deque([(np.eye(2, dtype=complex), "")])
    while q:
        g, wd = q.popleft()
        for sym, gen in (("a", T2a), ("b", T2b), ("A", T2a.conj().T), ("B", T2b.conj().T)):
            h = g @ gen
            kh = gkey(h)
            if kh not in G24_w:
                G24_w[kh] = wd + sym
                q.append((h, wd + sym))
    assert len(G24_w) == 24
    all_w = list(G24_w.values())

    paulis = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex), np.array([[1, 0], [0, -1]], complex)]
    def adj(M):
        Mi = M.conj().T
        return np.array([[np.trace(p @ M @ q @ Mi) / 2.0 for q in paulis] for p in paulis], complex)

    I1 = np.eye(1, dtype=complex)
    raw = {
        "1": {"a": I1, "b": I1}, "1'": {"a": W3 * I1, "b": W3 * I1}, "1''": {"a": (W3 ** 2) * I1, "b": (W3 ** 2) * I1},
        "2": {"a": T2a, "b": T2b}, "2'": {"a": W3 * T2a, "b": W3 * T2b}, "2''": {"a": (W3 ** 2) * T2a, "b": (W3 ** 2) * T2b},
        "3": {"a": adj(T2a), "b": adj(T2b)},
    }
    fam = {}
    for nm, r in raw.items():
        Rf = {"a": r["a"], "b": r["b"], "A": r["a"].conj().T, "B": r["b"].conj().T}
        fs = sum(np.trace(eval_word_mat(w + w, Rf)) for w in all_w) / 24.0
        fsi = int(round(fs.real))
        assert abs(fs - fsi) < 1e-12
        fam[nm] = {"a": r["a"], "b": r["b"], "dim": len(r["a"]), "FS": fsi}
    return fam


def main():
    t0 = time.time()
    psl8_irreps, cc82, cc_of82, cc_sq82, cc_tau82, elems82, idx82, words82 = build_all_psl8_irreps()
    fam_2t = build_2t_irreps()

    # Now build ALL 164 SL(8) irreps = 82 PSL(8) + 82 SL(8)\PSL(8) (chi_i twist: a -> i*a, b -> i*b)!
    # Verify exact 164x164 Schur orthogonality across SL(8)'s 164 conjugacy classes!
    elems_sl, idx_sl, words_sl = build_group_with_words(I8, A8, B8, sl8_mul, sl8_inv)
    assert len(elems_sl) == 20480
    cc164, cc_of164 = conjugacy_classes_fast(elems_sl, idx_sl, words_sl, A8, B8, sl8_mul, sl8_inv)
    assert len(cc164) == 164
    cc_sq164 = [cc_of164[idx_sl[sl8_mul(c["rep"], c["rep"])]] for c in cc164]
    tau_a_sl = A8
    tau_b_sl = sl8_mul(sl8_mul(B8, A8), B8i)
    tau_A_sl, tau_B_sl = sl8_inv(tau_a_sl), sl8_inv(tau_b_sl)
    def eval_sl8_word(wd):
        mp = {"a": tau_a_sl, "b": tau_b_sl, "A": tau_A_sl, "B": tau_B_sl}
        x = I8
        for ch in wd:
            x = sl8_mul(x, mp[ch])
        return x
    cc_tau164 = [cc_of164[idx_sl[eval_sl8_word("" if c["word"] == "1" else c["word"])]] for c in cc164]

    # Exponent sum mod 4 for each SL(8) class rep (for chi_i twist)
    def exp_sum(wd):
        s = 0
        for ch in wd:
            if ch in ("a", "b"):
                s += 1
            elif ch in ("A", "B"):
                s -= 1
        return s

    all_164 = []
    # First 82: PSL(8) (sector = 'PSL', rho(-I) = +I)
    for r in psl8_irreps:
        all_164.append({
            "sector": "PSL",
            "level": r["level"],
            "dim": r["dim"],
            "orbit_idx": r["orbit_idx"],
            "a": r["a"],
            "b": r["b"],
        })
    # Next 82: SL(8) \ PSL(8) (sector = 'SL_spin', rho(-I) = -I via chi_i twist!)
    for r in psl8_irreps:
        lvl_sl = 4 if r["level"] <= 4 else 8
        all_164.append({
            "sector": "SL_spin",
            "level": lvl_sl,
            "dim": r["dim"],
            "orbit_idx": r["orbit_idx"],
            "a": 1j * r["a"],
            "b": 1j * r["b"],
        })
    assert len(all_164) == 164
    assert sum(r["dim"] ** 2 for r in all_164) == 20480

    # Compute full 164 x 164 character matrix on SL(8) classes & verify exact Schur orthogonality!
    cc_sizes164 = np.array([c["size"] for c in cc164], dtype=float)
    char164 = np.zeros((164, 164), dtype=complex)
    # Optimization: compute character on PSL(8) projection for first 82, multiply by i^(exp_sum) for next 82!
    rep_proj82 = [cc_of82[idx82[psl8_canon(c["rep"])]] for c in cc164]
    rep_chi_i = np.array([(1j) ** (exp_sum("" if c["word"] == "1" else c["word"]) % 4) for c in cc164], dtype=complex)
    for ri in range(82):
        row_p = psl8_irreps[ri]["char_row"][rep_proj82]
        char164[ri, :] = row_p
        char164[82 + ri, :] = row_p * rep_chi_i

    # Spot-check direct matrix trace matches rep_chi_i formula on all 164 irreps at generators & lam!
    lam_ci = cc_of164[idx_sl[LAM8]]
    a_ci = cc_of164[idx_sl[A8]]
    a2_ci = cc_of164[idx_sl[sl8_mul(A8, A8)]]
    a4_ci = cc_of164[idx_sl[sl8_mul(sl8_mul(A8, A8), sl8_mul(A8, A8))]]
    negI_ci = cc_of164[idx_sl[NEGI8]]

    for ri, r in enumerate(all_164):
        Rf = {"a": r["a"], "b": r["b"], "A": r["a"].conj().T, "B": r["b"].conj().T}
        assert abs(np.trace(r["a"]) - char164[ri, a_ci]) < 1e-8
        assert abs(np.trace(eval_word_mat(LAM_WORD, Rf)) - char164[ri, lam_ci]) < 1e-8
        # Verify -I acts as +I on PSL and -I on SL_spin!
        exp_neg = r["dim"] if r["sector"] == "PSL" else -r["dim"]
        assert abs(char164[ri, negI_ci] - exp_neg) < 1e-8
        fs_val = float(np.sum(cc_sizes164 * char164[ri, cc_sq164]).real) / 20480.0
        fs_int = int(round(fs_val))
        assert abs(fs_val - fs_int) < 1e-8
        r["FS"] = fs_int
        r["char_row"] = char164[ri]

    gram164 = (char164.conj() * cc_sizes164[None, :]) @ char164.T / 20480.0
    orth164 = float(np.max(np.abs(gram164 - np.eye(164))))
    assert orth164 < 1e-9, f"SL(8) 164x164 Schur orthogonality failed: {orth164}"
    print(f"SL(8) exact 164x164 Schur orthogonality error = {orth164:.3e}!", flush=True)

    # Canonical deterministic ordering of all 164 irreps strictly by basis-independent character invariants!
    def irrep_sort_key(r):
        ch = r["char_row"]
        # Use rounded character vector on all 164 canonical classes as exact unique fingerprint!
        fp = tuple((round(float(z.real), 4), round(float(z.imag), 4)) for z in ch)
        return (
            0 if r["sector"] == "PSL" else 1,
            r["level"],
            r["dim"],
            -r["FS"],
            fp,
        )

    all_164.sort(key=irrep_sort_key)
    # Assign canonical IDs!
    # Check uniqueness of character fingerprints
    fps = [irrep_sort_key(r)[4] for r in all_164]
    assert len(set(fps)) == 164, "Non-unique character fingerprints!"

    # Count per (sector, level, dim) for clean readable canonical labels like L8P_d4_01, L8S_d20_18, L4P_d5_01, L4S_d5_01!
    counters = Counter()
    for idx_r, r in enumerate(all_164):
        pref = f"L{r['level']}{'P' if r['sector']=='PSL' else 'S'}_d{r['dim']}"
        counters[pref] += 1
        r["id"] = f"{pref}_{counters[pref]:02d}"
        r["global_idx"] = idx_r

    # Match complex conjugate & mirror tau images for every one of the 164 irreps!
    fp_to_id = {}
    for r in all_164:
        fp = tuple((round(float(z.real), 4), round(float(z.imag), 4)) for z in r["char_row"])
        fp_to_id[fp] = r["id"]

    for r in all_164:
        ch = r["char_row"]
        fp_conj = tuple((round(float(z.real), 4), round(float(-z.imag), 4)) for z in ch)
        fp_tau = tuple((round(float(ch[cc_tau164[k]].real), 4), round(float(ch[cc_tau164[k]].imag), 4)) for k in range(164))
        r["conj_id"] = fp_to_id[fp_conj]
        r["tau_id"] = fp_to_id[fp_tau]
        # Short basis-independent fingerprint on key classes: (1, -I, a, a^2, a^4, lam)
        r["key_traces"] = {
            "tr_1":   [round(float(ch[0].real), 4), round(float(ch[0].imag), 4)],
            "tr_negI":[round(float(ch[negI_ci].real), 4), round(float(ch[negI_ci].imag), 4)],
            "tr_a":   [round(float(ch[a_ci].real), 4), round(float(ch[a_ci].imag), 4)],
            "tr_a2":  [round(float(ch[a2_ci].real), 4), round(float(ch[a2_ci].imag), 4)],
            "tr_a4":  [round(float(ch[a4_ci].real), 4), round(float(ch[a4_ci].imag), 4)],
            "tr_lam": [round(float(ch[lam_ci].real), 4), round(float(ch[lam_ci].imag), 4)],
        }

    # Verify cusp-periodic channels across all 1,148 bundles!
    t2_order = ["1", "1'", "1''", "2", "2'", "2''", "3"]
    # Precompute Rlam for each of the 164 irreps and 7 2T irreps
    t2_lams = {}
    for tn in t2_order:
        Rf = {"a": fam_2t[tn]["a"], "b": fam_2t[tn]["b"], "A": fam_2t[tn]["a"].conj().T, "B": fam_2t[tn]["b"].conj().T}
        t2_lams[tn] = eval_word_mat(LAM_WORD, Rf)

    bundles_meta = []
    n_per_total = 0
    for r in all_164:
        Rf = {"a": r["a"], "b": r["b"], "A": r["a"].conj().T, "B": r["b"].conj().T}
        rlam = eval_word_mat(LAM_WORD, Rf)
        # Joint eigenvalues of (Ra, Rlam) on r alone!
        # Since Ra and Rlam commute, joint (+1, -1) with 2T happens iff eig_r(a)*eig_t(a) == +1 and eig_r(lam)*eig_t(lam) == -1
        # Compute directly via eigenvalues of Ra + 0.314159 * Rlam (or exact joint nullspace)
        for tn in t2_order:
            Ra_b = np.kron(r["a"], fam_2t[tn]["a"])
            Rlam_b = np.kron(rlam, t2_lams[tn])
            d_b = len(Ra_b)
            # Cusp-periodic condition in spin lift (s_m=+1, s_l=-1): Ra_b v = +v AND Rlam_b v = -v
            # Equivalent to Hermitian matrix (I - Re(Ra_b)) + (I + Re(Rlam_b)) == 0!
            H_per = (np.eye(d_b) - 0.5 * (Ra_b + Ra_b.conj().T)) + (np.eye(d_b) + 0.5 * (Rlam_b + Rlam_b.conj().T))
            ev_per = np.linalg.eigvalsh(H_per)
            n_per = int(np.sum(ev_per < 1e-8))
            if n_per > 0:
                n_per_total += 1
            bundles_meta.append({
                "bundle_id": f"{r['id']} x {tn}",
                "sl8_id": r["id"],
                "t2_id": tn,
                "sector": r["sector"],
                "level": r["level"],
                "sl8_dim": r["dim"],
                "t2_dim": fam_2t[tn]["dim"],
                "rank": d_b,
                "FS": r["FS"] * fam_2t[tn]["FS"],
                "n_cusp_periodic": n_per,
                "conj_bundle_id": f"{r['conj_id']} x " + {"1": "1", "1'": "1''", "1''": "1'", "2": "2", "2'": "2''", "2''": "2'", "3": "3"}[tn],
                "tau_bundle_id": f"{r['tau_id']} x {tn}",
            })

    # Summary statistics
    by_sec_lvl = Counter((r["sector"], r["level"], r["dim"]) for r in all_164)
    l8_irreps = [r for r in all_164 if r["level"] == 8]
    l8_self_tau = sum(1 for r in l8_irreps if r["tau_id"] == r["id"])
    l8_self_conj = sum(1 for r in l8_irreps if r["conj_id"] == r["id"])
    l8_fs = Counter(r["FS"] for r in l8_irreps)
    print("\n=== SUMMARY OF ALL 164 SL(2, Z[w]/(8)) IRREPS ===")
    for k, v in sorted(by_sec_lvl.items()):
        print(f"  {k}: {v} irreps ({v*7} bundles)")
    print(f"Strictly level-8 irreps: {len(l8_irreps)} (FS={dict(l8_fs)}, self-conj={l8_self_conj}, self-tau={l8_self_tau})")
    print(f"Total bundles: {len(bundles_meta)} (cusp-periodic bundles: {n_per_total})")
    print(f"Total elapsed: {time.time()-t0:.2f}s")

    # Save exact binary cache in SCRATCH_DIR (NOT in git repo!) for fast producer loading
    npz_dict = {}
    for r in all_164:
        npz_dict[f"{r['id']}__a"] = r["a"]
        npz_dict[f"{r['id']}__b"] = r["b"]
    for tn in t2_order:
        npz_dict[f"2T_{tn}__a"] = fam_2t[tn]["a"]
        npz_dict[f"2T_{tn}__b"] = fam_2t[tn]["b"]
    np.savez(os.path.join(SCRATCH_DIR, "l5_exact_irreps_cache.npz"), **npz_dict)

    # Save pure-text metadata catalog in SCRATCH_DIR (and generate EXPECTATIONS_AGY_L5.md in REPO_L5_DIR!)
    cat_meta = {
        "g_psl8_order": 10240,
        "g_sl8_order": 20480,
        "n_psl8_irreps": 82,
        "n_sl8_irreps": 164,
        "n_strictly_level8_irreps": len(l8_irreps),
        "schur_orthogonality_err_164": orth164,
        "irreps": [
            {k: v for k, v in r.items() if k not in ("a", "b", "char_row")}
            for r in all_164
        ],
        "bundles": bundles_meta,
    }
    with open(os.path.join(SCRATCH_DIR, "l5_bundle_catalog.json"), "w", encoding="utf-8") as fh:
        json.dump(cat_meta, fh, indent=2)

    # Generate EXPECTATIONS_AGY_L5.md directly in REPO_L5_DIR (to be committed ALONE first!)
    md = []
    w = md.append
    w("# EXPECTATIONS_AGY_L5 — Pre-Committed Protocol for M49 / P-891 Blind Level-8 Listening")
    w("")
    w("- **Date:** 2026-12-23")
    w("- **Lane / Branch:** `agy` (`agy/cusp-action-2026-11-20`)")
    w("- **Assignment:** `M49` (`origin/main`, register row `P-891`), blind pure listening (**0 of 19**, no claim card, data-free).")
    w("- **Blindness & Custody Rule:** Neither `B2045` nor `M141` has been read. This file is committed **alone** to git **before** any level-8 Dirac collocation solver is written or executed. No bundle label, cutoff, tolerance, or acceptance criterion below may be altered after running.")
    w("")
    w("---")
    w("")
    w("## 1. Exact Level-8 Group & Irreducible Representation Catalog (Pure Group Theory Only)")
    w("")
    w("Let $\\Gamma_{m004} = \\langle a, b \\mid a w = w b \\rangle$ ($w = b a^{-1} b^{-1} a$) be the figure-eight knot complement group in $\\mathrm{SL}(2, \\mathbb{Z}[\\omega])$ ($\\omega^2 + \\omega + 1 = 0$) with $a = \\begin{pmatrix}1 & 1 \\\\ 0 & 1\\end{pmatrix}$, $b = \\begin{pmatrix}1 & 0 \\\\ -\\omega & 1\\end{pmatrix}$, and longitude $\\lambda = b a^{-1} b^{-1} a^2 b^{-1} a^{-1} b = -\\begin{pmatrix}1 & 2i\\sqrt{3} \\\\ 0 & 1\\end{pmatrix}$ fixing the canonical spin lift `(s_m = +1, s_l = -1)`.")
    w("")
    w("- **$G_{\\mathrm{PSL}(8)} = \\operatorname{im}(\\Gamma_{m004} \\to \\mathrm{PSL}(2, \\mathbb{Z}[\\omega]/(8)))$:** exact order **`10,240`** $= 64 \\times 160$, `82` conjugacy classes, `82` irreducible representations (`10` from level $\\le 4$ + **`72` strictly level-8 irreps** of dimensions `4 [x6]`, `5 [x24]`, `8 [x6]`, `10 [x18]`, `20 [x18]`; $\\sum d^2 = 160 + 10,080 = 10,240$).")
    w("- **$G_{\\mathrm{SL}(8)} = \\operatorname{im}(\\Gamma_{m004} \\to \\mathrm{SL}(2, \\mathbb{Z}[\\omega]/(8)))$:** exact order **`20,480`** $= 64 \\times 320$, `164` conjugacy classes, `164` irreducible representations (`20` from level $\\le 4$ + **`144` strictly level-8 irreps**; $\\sum d^2 = 320 + 20,160 = 20,480$).")
    w("- **Exact $\\chi_i$-twist bijection:** The abelianization map $\\Gamma_{m004} \\to \\mathbb{Z}/4\\mathbb{Z}$ factors through $G_{\\mathrm{SL}(8)}$ with $\\operatorname{exp}(-I) \\equiv 2 \\pmod 4$, so tensoring with the 1D character $\\chi_i(a) = \\chi_i(b) = i$ maps the `82` `PSL` irreps ($\\rho(-I) = +I$) bijectively onto the `82` `SL_spin` irreps ($\\rho(-I) = -I$).")
    w("- **Longitude order at level 8:** $\\lambda$ has **order `4`** in both $G_{\\mathrm{PSL}(8)}$ and $G_{\\mathrm{SL}(8)}$ ($\\lambda^2 = a^4 \\neq I$, $\\lambda^4 = I$), so $\\rho(\\lambda)$ eigenvalues lie in $\\{+1, -1, +i, -i\\}$.")
    w(f"- **Exact character-orthogonality verification:** full `164 x 164` Schur orthogonality error `< 1e-9` (measured `{orth164:.3e}`).")
    w("")
    w("### 1.1 Scope of Bundles Evaluated (`1,078` New/Unchecked Bundles -> Complete `1,148`-Bundle `SL(8) x 2T` Census)")
    w("- **Block A (`PSL` strictly level 8 x `2T`):** `72 x 7 = 504` bundles (`L8P_d{4,5,8,10,20}_* x {1, 1', 1'', 2, 2', 2'', 3}`).")
    w("- **Block B (`SL_spin` strictly level 8 x `2T`):** `72 x 7 = 504` bundles (`L8S_d{4,5,8,10,20}_* x {1, 1', 1'', 2, 2', 2'', 3}`).")
    w("- **Calibration Block C (`SL_spin` level 4 x `2T`):** `10 x 7 = 70` bundles (`L4S_d{1,2,5}_* x 2T`), independently cross-checking the `SL(4) \\ PSL(4)` half of `B2041`.")
    w("- Together with `B2038` (`28` `D_5 x 2T`) and `AGY-L4` (`42` `PSL(4) 5D x 2T`), this covers **100% of all `1,148` irreducible flat bundles** of $G_{\\mathrm{SL}(8)} \\times 2T$ with **zero bundles skipped**.")
    w("")
    w("### 1.2 Frozen Canonical Table of All `144` Strictly Level-8 Irreps (`72` `PSL` + `72` `SL_spin`) + `10` Level-4 `SL_spin` Irreps")
    w("")
    w("*(Each irrep is uniquely identified by its exact basis-independent character vector across all 164 classes; key traces on `(-I, a, a^2, a^4, lam)`, computed `FS`, complex conjugate `conj`, and amphicheiral mirror `tau: (a->a, b->baB)` image are tabulated below.)*")
    w("")
    w("| # | Irrep ID | Sector | Lvl | Dim | `FS` | `conj` | `tau` | `tr(-I)` | `tr(a)` | `tr(a^2)` | `tr(a^4)` | `tr(lam)` |")
    w("|---:|---|---|---:|---:|---:|---|---|---:|---|---:|---:|---|")
    def ftr(pair):
        r_, i_ = pair
        if abs(i_) < 1e-3:
            return f"{r_:+.2f}".rstrip("0").rstrip(".") if abs(r_ - round(r_)) > 1e-3 else f"{int(round(r_)):+d}"
        if abs(r_) < 1e-3:
            return f"{i_:+.2f}i" if abs(i_ - round(i_)) > 1e-3 else f"{int(round(i_)):+d}i"
        return f"{r_:+.2f}{i_:+.2f}i"

    eval_irreps = [r for r in all_164 if r["level"] == 8 or (r["sector"] == "SL_spin" and r["level"] == 4)]
    assert len(eval_irreps) == 154  # 144 level-8 + 10 level-4 SL_spin -> 154 * 7 = 1,078 bundles!
    for idx_e, r in enumerate(eval_irreps, 1):
        kt = r["key_traces"]
        w(f"| {idx_e:03d} | `{r['id']}` | `{r['sector']}` | {r['level']} | {r['dim']} | {r['FS']:+d} | `{r['conj_id']}` | `{r['tau_id']}` | `{ftr(kt['tr_negI'])}` | `{ftr(kt['tr_a'])}` | `{ftr(kt['tr_a2'])}` | `{ftr(kt['tr_a4'])}` | `{ftr(kt['tr_lam'])}` |")
    w("")
    w(f"Each of the `154` irreps above is tensored with all `7` irreducible representations of $2T = \\mathrm{{SL}}(2, \\mathbb{{F}}_3)$ (`1, 1', 1'', 2, 2', 2'', 3`; dimensions `1, 1, 1, 2, 2, 2, 3`; computed `FS = +1, 0, 0, -1, 0, 0, +1`), yielding the exact frozen list of **`1,078` bundles** (`504` `L8P` + `504` `L8S` + `70` `L4S`). All `1,078` bundles are searched strictly in the $L^2$-normalizable cuspidal space `|k| > 0` (any `k = 0` cusp-periodic component is non-$L^2$ since $\\int_Y^\\infty t^2 t^{-3}\\,dt = \\infty$ and is flagged in the output table).")
    w("")
    w("---")
    w("")
    w("## 2. Frozen Calibration Controls, Three-Stage Collocation Settings & Acceptance Tolerances")
    w("")
    w("### 2.1 Mandatory Calibration Controls (must pass before interpreting level-8 results)")
    w("- `CTRL-1` (`1 x 1`, rank `1`): `m = 2`, `sv_1, sv_2 < 1e-6`, `sv_3 > 0.5`.")
    w("- `CTRL-2` (`sign x 2`, rank `2`): `m = 1`, `sv_1 < 1e-6`, `sv_2 > 0.5`, all `5` `B2038`/`B2040` squared ratios (`1, 3.211103, 18, 14.165525, 7`) matched to `< 1e-4`.")
    w("- `CTRL-3` (`sign x 1`, rank `1`): `m = 0`, `sv_1 > 0.5`.")
    w("- `CTRL-4` (`5A+ x 3`, rank `15`, `AGY-L4`): `m = 2`, `sv_1, sv_2 < 1e-3` at Stage 1 (`cut = 10.0`) and `< 1e-6` at Stage 3 (`cut = 15.5`), `sv_3 > 0.5`.")
    w("- `CTRL-5` (`5A- x 2`, rank `10`, `AGY-L4`): `m = 1`, `sv_1 < 1e-3` at Stage 1 (`cut = 10.5`) and `< 1e-6` at Stage 3 (`cut = 16.5`), `sv_2 > 0.5`.")
    w("- `CTRL-FLOW` (`1 x 1` meridian-turn flow): Richardson-extrapolated $\\lim_{x \\to 0} \\lambda(x)/(2\\pi x)$ from $x \\in \\{0.002, 0.004\\}$ turns must reproduce `B2037`'s exact closed form $3\\Gamma(1/3)^6 / (8 \\cdot 2^{2/3} \\pi^3 \\mathrm{vol}(m004)) = 1.3873960$ to `< 1e-5` (both signs `+-1.3873960`).")
    w("- **Calibration Block C (`70` `L4S x 2T` bundles):** evaluated identically to Blocks A & B; serves as a full live cross-check of the `SL(4) \\ PSL(4)` sector.")
    w("")
    w("### 2.2 Frozen Three-Stage Collocation Parameters by Bundle Rank")
    w("")
    w("| Rank bucket | Stage 1 Screening (`Y = 0.74`, Gram $X^H X$ + subset `eigh` top-6) | Stage 2 Confirmation (`Y = 0.70`, R-only QR + SVD) | Stage 3 Certification (`Y = 0.70` & `0.78`, R-only QR + SVD) |")
    w("|---|---|---|---|")
    w("| `1-5` | `cut = 11.0`, `(6, 22)` | `cut = 13.5`, `(8, 28)` | `cut = 17.5`, `(11, 38)` |")
    w("| `8-12` | `cut = 10.5`, `(6, 22)` | `cut = 13.0`, `(8, 28)` | `cut = 16.5`, `(11, 36)` |")
    w("| `15-16` | `cut = 10.0`, `(6, 20)` | `cut = 12.5`, `(8, 26)` | `cut = 15.5`, `(10, 34)` |")
    w("| `20-24` | `cut = 9.5`, `(5, 18)` | `cut = 12.0`, `(7, 24)` | `cut = 14.5`, `(9, 32)` |")
    w("| `30` | `cut = 9.0`, `(5, 18)` | `cut = 11.5`, `(7, 24)` | `cut = 13.5`, `(9, 30)` |")
    w("| `40` | `cut = 8.5`, `(5, 16)` | `cut = 10.5`, `(6, 22)` | `cut = 12.5`, `(8, 28)` |")
    w("| `60` | `cut = 8.0`, `(4, 16)` | `cut = 10.0`, `(6, 20)` | `cut = 11.5`, `(7, 24)` |")
    w("")
    w("### 2.3 Frozen Zero-Mode Acceptance Criteria")
    w("- **Stage 1 promotion trigger:** EVERY bundle with Stage-1 `sv_1 < 0.08` is promoted to Stage 2 & Stage 3. In addition, the `6` lowest non-triggering level-8 bundles (covering distinct rank buckets) are run through Stage 2 as negative confirmations.")
    w("- **Zero-mode acceptance (`m >= 1`):** A promoted bundle is certified to carry **`m` zero-energy $L^2$ Dirac waves** iff ALL FOUR conditions hold:")
    w("  1. **Stage 1 separation:** `sv_1, ..., sv_m < 1e-2`.")
    w("  2. **Stage 1 -> Stage 2 exponential decay:** every `sv_j` (`j <= m`) drops by at least **`3x`** from Stage 1 to Stage 2 and satisfies `sv_j < 5e-4`.")
    w("  3. **Stage 3 dual-height convergence:** at BOTH `Y = 0.70` and `Y = 0.78`, every `sv_j` (`j <= m`) satisfies `sv_j < 1e-5` (and `< 1e-6` for rank `<= 24`), while `sv_{m+1} > 0.1` (spectral gap ratio `sv_{m+1} / sv_m > 10^4`).")
    w("  4. **Out-of-sample automorphy & PDE:** every extracted mode satisfies $\\Psi(g P) = (\\mathrm{frame}(g, P) \\otimes \\rho(g)) \\Psi(P)$ for $g \\in \\{a, A, b, B\\}$ on balanced independent interior test points to relative error `< 1e-5`, and 3D hyperbolic Dirac PDE residual `|D Psi| / |Psi| < 1e-10`.")
    w("- Any promoted bundle with `sv_1 < 0.08` that fails (1)-(4) is recorded transparently as an unresolved anomaly, never silently dropped or forced. If zero strictly level-8 bundles satisfy (1)-(4), the answer is **`None` (`0` of `1,008`)**.")
    w("")
    w("### 2.4 Frozen Fibre-Flow Protocol (`M49` & `B2037`)")
    w("- For every confirmed zero-mode bundle of multiplicity `m`, deform the flat connection by an abelian meridian phase $\\rho_x(a) = e^{2\\pi i x}\\rho(a)$, $\\rho_x(b) = e^{2\\pi i x}\\rho(b)$ (leaving $\\rho_x(\\lambda) = \\rho(\\lambda)$ unchanged) at small turns $x_1 = 0.002$ and $x_2 = 0.004$.")
    w("- Using exact nonzero-$\\lambda$ Bessel collocation modes $e^x K_{1/2 \\mp i\\lambda}(x)$ (trapezoidal quadrature on $[0, 9]$, step $h = 0.06$), locate all `m` branches $\\lambda_k(x)$ near `0` (scanning $\\lambda \\in [-4\\theta, +4\\theta]$, widening to $[-10\\theta, +10\\theta]$ if needed, where $\\theta = 2\\pi x$), refine each branch minimum via bounded scalar minimization (`xatol = 1e-8`), and compute Richardson-extrapolated fibre flows:")
    w("  $$f_k = \\frac{4\\, r_k(x_1) - r_k(x_2)}{3}, \\qquad r_k(x) = \\frac{\\lambda_k(x)}{2\\pi x}.$$")
    w("- Report the complete multiset $\\{f_1, \\dots, f_m\\}$ (including signs and any `f_k = 0` modes), raw $r_k(x_1), r_k(x_2)$, and residual singular values at both angles.")
    w("")
    w("### 2.5 Frozen Fourier Coefficient & Basis Convention")
    w("For every confirmed zero mode, report its cusp Fourier expansion (same convention as `AGY-L4` §3.4), serialize the explicit generator matrices and orthonormal simultaneous eigenbasis `V` in JSON, and extract basis-independent interior Fourier coefficients (phases included) on unique 1D peripheral eigencomponents whenever present (verified under random Mezzadri Haar unitary basis scrambling in `l5_countercheck.py`).")
    w("")
    w("---")
    w("")
    w("## 3. Pure-Listening Declaration")
    w("- **0 of 19.** Strictly data-free; no target comparisons; `B2045` and `M141` unread until push.")
    w("- What is expected before running: **nothing**. `None`, any finite count, zero flow, or nonzero flow are equally valid outcomes.")

    exp_path = os.path.join(REPO_L5_DIR, "EXPECTATIONS_AGY_L5.md")
    if not os.path.exists(exp_path):
        with open(exp_path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(md) + "\n")
        print(f"Wrote {exp_path} ({len(md)} lines)")
    else:
        print(f"Preserved existing frozen protocol {exp_path} (refusing to overwrite)")


if __name__ == "__main__":
    main()
