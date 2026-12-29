#!/usr/bin/env python3
"""
Round 2 — Probe 3 Pure-Listening Notebook:
The Delta(2, 3, N) Double-Pincer Map Across N in {2, 3, 4, 5, 6, 7, 8}:
Finite Spherical (S_3, A_4, S_4, A_5) vs. Euclidean (Z_m^2 x| C_6) vs. Hyperbolic (PSL_2(F_7), PGL_2(F_7)).

Builds EVERY finite group / quotient directly from generators S, U (S^2 = U^3 = (SU)^N = 1,
L = S U, R = S U^{-1}), computes EVERY irreducible character automatically via Burnside
class-multiplication matrices (zero hard-coded tables!), and tabulates:
  1. Halmos all-allowed operator T_0 = (L + R)/2 spectral gap 1 - rho_nt(T_0),
  2. Chiral reversal asymmetry max |chi(w) - chi(rev(w))| & mirror asymmetry max |chi(w) - chi(JwJ)|,
  3. Co-emergent Turaev-paired chiral survivor S_chiral(chi) across all 224 primitive orbits (len 2..10),
  4. Frobenius-Schur indicator nu_2(chi) in {+1, 0, -1}.

Guardrails 7-11 strictly enforced; pure mathematical vocabulary only.
"""

import math
import sys
from collections import defaultdict
import numpy as np

sys.path.insert(0, "relays/a2_all_allowed_bridge_listening")
from listen_track1_bialgebra import turaev_cobracket

L2 = np.array([[1, 1], [0, 1]], dtype=np.int64)
R2 = np.array([[1, 0], [1, 1]], dtype=np.int64)


# =============================================================================
# 1. Generic Finite-Group Engine (Generators -> Cayley Table -> Burnside Irreps)
# =============================================================================
def generate_group(gen_dict, mult_fn, key_fn, ident):
    """Generate finite group elements and multiplication table via BFS."""
    elems = [ident]
    idx = {key_fn(ident): 0}
    q = [0]
    while q:
        u = q.pop(0)
        eu = elems[u]
        for g in gen_dict.values():
            prod = mult_fn(eu, g)
            kp = key_fn(prod)
            if kp not in idx:
                idx[kp] = len(elems)
                elems.append(prod)
                q.append(idx[kp])
    n = len(elems)
    mul = np.zeros((n, n), dtype=np.int32)
    for i in range(n):
        for j in range(n):
            mul[i, j] = idx[key_fn(mult_fn(elems[i], elems[j]))]
    inv = np.zeros(n, dtype=np.int32)
    for i in range(n):
        for j in range(n):
            if mul[i, j] == 0:
                inv[i] = j
                break
    gen_idx = {name: idx[key_fn(g)] for name, g in gen_dict.items()}
    return elems, mul, inv, gen_idx


def conjugacy_classes(mul, inv):
    n = mul.shape[0]
    seen = [False] * n
    classes = []
    elem_to_cls = np.zeros(n, dtype=np.int32)
    for x in range(n):
        if seen[x]:
            continue
        cls = set()
        for g in range(n):
            c = mul[mul[g, x], inv[g]]
            cls.add(int(c))
        cls_list = sorted(cls)
        cid = len(classes)
        for e in cls_list:
            seen[e] = True
            elem_to_cls[e] = cid
        classes.append(cls_list)
    return classes, elem_to_cls


def burnside_character_table(mul, inv, classes, elem_to_cls):
    """Compute exact irreducible character table of ANY finite group directly from
    simultaneous diagonalization of its Burnside class-multiplication matrices!
    Zero hard-coded character tables!
    """
    n = mul.shape[0]
    k = len(classes)
    sizes = np.array([len(c) for c in classes], dtype=np.float64)

    # Build Burnside class-multiplication matrices N_r[s, t] = #{(a in C_r, b in C_s) : a*b = rep_t}!
    # Actually standard Burnside: C_r * C_s = sum_t N_{r,s}^t C_t, so matrix (M_r)_{t, s} = N_{r,s}^t!
    # The left/right eigenvectors of M_r give central characters omega_i(r) = |C_r| chi_i(r) / d_i!
    Ms = []
    for r in range(k):
        Mr = np.zeros((k, k), dtype=np.float64)
        for t in range(k):
            rep_t = classes[t][0]
            for a in classes[r]:
                b = mul[inv[a], rep_t]
                s = elem_to_cls[b]
                Mr[t, s] += 1.0
        Ms.append(Mr)

    # Take a random real linear combination M_comb = sum w_r M_r to separate all k 1D joint eigenspaces!
    rng = np.random.default_rng(12345)
    for attempt in range(10):
        ws = rng.standard_normal(k)
        M_comb = sum(w * M for w, M in zip(ws, Ms))
        evals, V = np.linalg.eig(M_comb)
        # Check all eigenvalues distinct:
        dists = [abs(evals[i] - evals[j]) for i in range(k) for j in range(i + 1, k)]
        if min(dists) > 1e-6:
            break

    # Extract each joint eigenvector v_i -> central characters omega_i(r) via M_r v_i = omega_i(r) v_i?
    # Note: for RIGHT eigenvectors of (M_r)^T (where (M_r^T)_{s, t} = N_{r, s}^t), let's check directly:
    #   If v is a right eigenvector of M_r: M_r v = lam v => lam = (v^dag M_r v) / (v^dag v)!
    #   Wait: in C[G], (sum_{a in C_r} a) * (sum_{b in C_s} b) = sum_t N_{r,s}^t (sum_{c in C_t} c).
    #   Evaluating central character omega_i on both sides:
    #     omega_i(r) * omega_i(s) = sum_t N_{r,s}^t omega_i(t) = (omega_i^T M_r)_s!
    #   So omega_i is a LEFT eigenvector of M_r (i.e. right eigenvector of M_r^T) with eigenvalue omega_i(r)!
    #   Use M_r.T right eigenvectors!
    M_comb_T = sum(w * M.T for w, M in zip(ws, Ms))
    evals, V = np.linalg.eig(M_comb_T)

    chars = []
    dims = []
    for col in range(k):
        v = V[:, col]
        # Normalize so v[0] = omega_i(id) = 1.0!
        v = v / v[0]
        # Verify v is a joint eigenvector of EVERY M_r.T:
        omegas = np.zeros(k, dtype=np.complex128)
        for r in range(k):
            mv = Ms[r].T @ v
            omegas[r] = (v.conj() @ mv) / (v.conj() @ v)
            assert np.linalg.norm(mv - omegas[r] * v) / max(1.0, np.linalg.norm(v)) < 1e-6
        # Recover irrep dimension d_i from orthogonality: sum_r |C_r| |chi_i(r)|^2 = |G|
        #   Since chi_i(r) = d_i * omega_i(r) / |C_r|,
        #   d_i^2 * sum_r |omega_i(r)|^2 / |C_r| = |G|  =>  d_i = sqrt(|G| / sum_r |omega_i(r)|^2 / |C_r|)!
        d_float = math.sqrt(n / float(np.sum((np.abs(omegas) ** 2) / sizes).real))
        d_int = int(round(d_float))
        assert abs(d_float - d_int) < 1e-5, f"Non-integer irrep dim {d_float}"
        chi = d_int * omegas / sizes
        chars.append(chi)
        dims.append(d_int)

    # Sort irreps by (dim, real/complex, first class value)
    order = sorted(range(k), key=lambda i: (dims[i], float(np.max(np.abs(chars[i].imag))) > 1e-6, -chars[i][1].real if k > 1 else 0))
    chars = [chars[i] for i in order]
    dims = [dims[i] for i in order]

    # Foundational assertions: sum d_i^2 == |G| and character orthogonality!
    assert sum(d * d for d in dims) == n, f"Sum d^2 != |G|: {sum(d*d for d in dims)} vs {n}"
    for i in range(k):
        for j in range(k):
            ip = float(np.sum(sizes * chars[i] * chars[j].conj()).real) / n
            assert abs(ip - (1.0 if i == j else 0.0)) < 1e-6, f"Orthogonality failed ({i},{j}): {ip}"
    return dims, chars


def build_group_specs():
    """Return list of (N_label, group_name, is_finite_delta, elems, mul, inv, gen_idx)
    where gen_idx has 'S', 'U', 'L' (= S U), 'R' (= S U^-1)!
    """
    specs = []

    # Permutation helper for S_3, A_4, S_4, A_5:
    def perm_mul(p, q):
        return tuple(p[q[i]] for i in range(len(p)))

    def perm_key(p):
        return p

    # 1. N = 2: Delta(2,3,2) = S_3 (order 6): S=(0,1), U=(0,1,2) -> SU=(1,2) order 2!
    S = (1, 0, 2)
    U = (1, 2, 0)
    elems, mul, inv, g = generate_group({'S': S, 'U': U}, perm_mul, perm_key, (0, 1, 2))
    assert len(elems) == 6
    specs.append((2, "Delta(2,3,2)=S_3", True, elems, mul, inv, g))

    # 2. N = 3: Delta(2,3,3) = A_4 (order 12): S=(0,1)(2,3), U=(0,1,2) -> SU=(0,2,3) order 3!
    S = (1, 0, 3, 2)
    U = (1, 2, 0, 3)
    elems, mul, inv, g = generate_group({'S': S, 'U': U}, perm_mul, perm_key, (0, 1, 2, 3))
    assert len(elems) == 12
    specs.append((3, "Delta(2,3,3)=A_4", True, elems, mul, inv, g))

    # 3. N = 4: Delta(2,3,4) = S_4 (order 24): S=(0,1), U=(1,2,3) -> SU=(0,1,2,3) order 4!
    S = (1, 0, 2, 3)
    U = (0, 2, 3, 1)
    elems, mul, inv, g = generate_group({'S': S, 'U': U}, perm_mul, perm_key, (0, 1, 2, 3))
    assert len(elems) == 24
    specs.append((4, "Delta(2,3,4)=S_4", True, elems, mul, inv, g))

    # 4. N = 5: Delta(2,3,5) = A_5 (order 60): S=(0,1)(2,3), U=(1,2,4) -> SU=(0,1,4,2,3)? Check order!
    S = (1, 0, 3, 2, 4)
    U = (0, 2, 4, 3, 1)
    elems, mul, inv, g = generate_group({'S': S, 'U': U}, perm_mul, perm_key, (0, 1, 2, 3, 4))
    assert len(elems) == 60
    specs.append((5, "Delta(2,3,5)=A_5", True, elems, mul, inv, g))

    # 5. N = 6: Finite quotients of infinite Euclidean Delta(2,3,6) = Z^2 x| C_6:
    #    Action of C_6 on Eisenstein lattice Z[omega] mod m (represented by (a, b) in Z_m^2, omega^2 = -omega - 1):
    #      rotation r (order 6): (a, b) -> (-b, a + b) mod m (matrix [[0, -1], [1, 1]], r^2 = [[-1,-1],[1,0]], r^3 = -I!)
    #      S (order 2, half-turn about (1, 0)/2): (t, k) -> ((1,0) - t, k + 3 mod 6)
    #      U (order 3, rotation by 2*pi/3 about 0): (t, k) -> (r^2(t), k + 2 mod 6)
    #      Check SU: (t, k) -> ((1,0) - r^2(t), k + 5 mod 6) -> order 6!
    for m in (2, 4, 5):
        def rot_e(t, k):
            a, b = t
            for _ in range(k % 6):
                a, b = (-b) % m, (a + b) % m
            return (a, b)

        def euc_mul(g1, g2):
            (t1, k1), (t2, k2) = g1, g2
            rt2 = rot_e(t2, k1)
            return (((t1[0] + rt2[0]) % m, (t1[1] + rt2[1]) % m), (k1 + k2) % 6)

        S_e = ((1 % m, 0), 3)
        U_e = ((0, 0), 2)
        elems, mul, inv, g = generate_group({'S': S_e, 'U': U_e}, euc_mul, lambda x: x, ((0, 0), 0))
        assert len(elems) == 6 * m * m, f"m={m}: got {len(elems)}"
        specs.append((6, f"Delta(2,3,6)/{m}Z^2 (m={m})", False, elems, mul, inv, g))

    # 6. N = 7: Hurwitz quotient PSL_2(F_7) of infinite hyperbolic Delta(2,3,7) (order 168)!
    def psl_mul(p):
        def mul_fn(A, B):
            C = (A @ B) % p
            # Canonicalize sign in PSL_2(F_p): first nonzero entry in (0,0),(0,1),(1,0),(1,1) in {1..(p-1)//2}
            for r in range(2):
                for c in range(2):
                    v = int(C[r, c])
                    if v != 0:
                        if v > p // 2:
                            C = (-C) % p
                        return C
            return C
        return mul_fn

    def mat_key(A):
        return (int(A[0, 0]), int(A[0, 1]), int(A[1, 0]), int(A[1, 1]))

    m7 = psl_mul(7)
    I7 = np.eye(2, dtype=np.int64)
    S7 = m7(I7, np.array([[0, 6], [1, 0]], dtype=np.int64))
    U7 = m7(I7, np.array([[0, 1], [6, 6]], dtype=np.int64))  # det=1, tr=-1 => order 3; S7 U7 = [[1, 1], [0, 1]] order 7!
    elems, mul, inv, g = generate_group({'S': S7, 'U': U7}, m7, mat_key, I7)
    assert len(elems) == 168
    specs.append((7, "PSL_2(F_7) [quot Delta(2,3,7)]", False, elems, mul, inv, g))

    # 7. N = 8: PGL_2(F_7) quotient of Delta(2,3,8) (order 336)!
    #    In PGL_2(F_7), need S (order 2), U (order 3), S U (order 8)!
    #    Elements of order 8 in PGL_2(F_7) have tr^2/det = 2 + sqrt(2)? Check: in F_7, 3 is non-square (det=3)!
    #    Take M = [[a, b], [c, d]] with det = 3, tr = 2 (char poly x^2 - 2x + 3: roots 1 +- sqrt(-2) = 1 +- sqrt(5) in F_{49} -> order 8 in PGL_2(F_7)!)
    #    Even simpler: search S (order 2) with U7 (order 3) in PGL_2(F_7) such that S U7 has order 8!
    def pgl7_canon(A):
        A = A % 7
        for r in range(2):
            for c in range(2):
                v = int(A[r, c])
                if v != 0:
                    inv_v = pow(v, 5, 7)
                    return (A * inv_v) % 7
        return A

    def pgl7_mul(A, B):
        return pgl7_canon(A @ B)

    def pgl7_order(A):
        cur = np.eye(2, dtype=np.int64)
        for k in range(1, 20):
            cur = pgl7_mul(cur, A)
            if mat_key(cur) == (1, 0, 0, 1):
                return k
        return -1

    S8 = None
    U8 = pgl7_canon(U7)
    for a in range(7):
        for b in range(7):
            for c in range(7):
                d = (-a) % 7  # trace 0 => order 2 in PGL_2(F_7) (as long as det != 0)!
                det = (a * d - b * c) % 7
                if det == 0:
                    continue
                cand_S = pgl7_canon(np.array([[a, b], [c, d]], dtype=np.int64))
                if pgl7_order(cand_S) == 2 and pgl7_order(pgl7_mul(cand_S, U8)) == 8:
                    S8 = cand_S
                    break
            if S8 is not None:
                break
        if S8 is not None:
            break
    assert S8 is not None
    elems, mul, inv, g = generate_group({'S': S8, 'U': U8}, pgl7_mul, mat_key, np.eye(2, dtype=np.int64))
    assert len(elems) == 336
    specs.append((8, "PGL_2(F_7) [quot Delta(2,3,8)]", False, elems, mul, inv, g))

    return specs


def main():
    print("=" * 100)
    print("PROBE 3: THE DELTA(2, 3, N) DOUBLE-PINCER MAP ACROSS N = 2, 3, 4, 5, 6, 7, 8 (ALL IRREPS)")
    print("=" * 100)

    # Precompute all 224 primitive hyperbolic orbits (len 2..10) and their exact reversal-odd Turaev scalar sigma_T(w)!
    def is_prim(w):
        n = len(w)
        return not any(n % d == 0 and w == w[:d] * (n // d) for d in range(1, n))

    def ccyc(w):
        return min(w[i:] + w[:i] for i in range(len(w)))

    def rev_inv_score(u):
        return sum(1 for i in range(len(u)) if u[i] == u[(i + 1) % len(u)])

    orbits = []
    seen = set()
    for n in range(2, 11):
        for mask in range(1 << n):
            w = ''.join('L' if ((mask >> i) & 1) == 0 else 'R' for i in range(n))
            if 'L' not in w or 'R' not in w or not is_prim(w):
                continue
            cw = ccyc(w)
            if cw in seen:
                continue
            seen.add(cw)
            M = np.eye(2, dtype=np.int64)
            for ch in cw:
                M = M @ (L2 if ch == 'L' else R2)
            ell = 2.0 * math.acosh(0.5 * int(M[0, 0] + M[1, 1]))
            dw = turaev_cobracket(cw.replace('L', 'a').replace('R', 'b'))
            st = sum(c * (rev_inv_score(x) - rev_inv_score(y)) for (x, y), c in dw.items())
            orbits.append((cw, ell, st, ccyc(cw[::-1]), ccyc(''.join('R' if c == 'L' else 'L' for c in cw))))

    assert len(orbits) == 224
    rs = np.linspace(1.0, 20.0, 191)
    ells = np.array([o[1] for o in orbits])
    sts = np.array([o[2] for o in orbits], dtype=np.float64)
    wts = np.exp(-0.5 * ells)
    cos_mat = np.cos(np.outer(rs, ells))

    specs = build_group_specs()
    for N, name, is_fin, elems, mul, inv, g in specs:
        G_ord = len(elems)
        idx_S, idx_U = g['S'], g['U']
        idx_Uinv = int(inv[idx_U])
        idx_L = int(mul[idx_S, idx_U])
        idx_R = int(mul[idx_S, idx_Uinv])

        # Verify exact triangle relations S^2 = 1, U^3 = 1, L^N = 1, R^N = 1!
        def g_pow(e, p):
            cur = 0
            for _ in range(p):
                cur = int(mul[cur, e])
            return cur
        assert g_pow(idx_S, 2) == 0 and g_pow(idx_U, 3) == 0
        assert g_pow(idx_L, N) == 0 and g_pow(idx_R, N) == 0

        # 1. Exact Halmos all-allowed operator T_0 = (L + R)/2 spectral gap on C[G]:
        T0 = np.zeros((G_ord, G_ord), dtype=np.float64)
        for j in range(G_ord):
            T0[mul[idx_L, j], j] += 0.5
            T0[mul[idx_R, j], j] += 0.5
        ev_T0 = np.sort(np.abs(np.linalg.eigvals(T0)))[::-1]
        # Exclude trivial |lam|=1 (note S_3 has an extra sign rep at |lam|=1!):
        nt_evs = ev_T0[ev_T0 < 1.0 - 1e-8]
        rho_nt = float(nt_evs[0]) if len(nt_evs) > 0 else 0.0
        n_unit = int(np.sum(ev_T0 >= 1.0 - 1e-8))

        # 2. Automatic Burnside character table:
        classes, elem_to_cls = conjugacy_classes(mul, inv)
        dims, chars = burnside_character_table(mul, inv, classes, elem_to_cls)

        # Precompute group element index for every orbit word w, rev(w), mirror(w):
        def eval_word_g(w):
            cur = 0
            for ch in w:
                cur = int(mul[cur, idx_L if ch == 'L' else idx_R])
            return cur

        w_cls = [elem_to_cls[eval_word_g(o[0])] for o in orbits]
        r_cls = [elem_to_cls[eval_word_g(o[3])] for o in orbits]
        m_cls = [elem_to_cls[eval_word_g(o[4])] for o in orbits]

        print(f"\n  === N = {N} | {name} | |G| = {G_ord} | Delta finite? {is_fin} | #irreps = {len(dims)} | "
              f"Halmos rho_nt = {rho_nt:.6f} (gap = {1.0 - rho_nt:.6f}, #unit={n_unit}) ===")
        print(f"  {'irrep':>7s} | {'dim':>3s} | {'FS nu_2':>7s} | {'max|chi(w)-chi(rev)|':>20s} | {'max|chi(w)-chi(mir)|':>20s} | {'RMS(S_chiral)':>14s} | {'chiral?':>7s}")

        any_chiral = False
        for i_ir, (d, chi) in enumerate(zip(dims, chars)):
            # Frobenius-Schur indicator nu_2(chi) = (1/|G|) sum_{g in G} chi(g^2):
            nu2 = sum(chi[elem_to_cls[mul[e, e]]] for e in range(G_ord)) / G_ord
            nu2_int = int(round(nu2.real))
            assert abs(nu2 - nu2_int) < 1e-5

            vals_w = np.array([chi[c] for c in w_cls])
            vals_r = np.array([chi[c] for c in r_cls])
            vals_m = np.array([chi[c] for c in m_cls])

            max_rev = float(np.max(np.abs(vals_w - vals_r)))
            max_mir = float(np.max(np.abs(vals_w - vals_m)))
            S_ch = cos_mat @ (sts * vals_w * wts)
            rms_ch = float(np.sqrt(np.mean(np.abs(S_ch) ** 2)))
            is_ch = rms_ch > 1e-10
            if is_ch:
                any_chiral = True
            print(f"  rho_{i_ir:02d}  | {d:3d} | {nu2_int:+7d} | {max_rev:20.6e} | {max_mir:20.6e} | {rms_ch:14.6e} | {'YES' if is_ch else 'ZERO':>7s}")
        print(f"  >>> SUMMARY N={N} ({name}): finite={is_fin}, Halmos_gap={1-rho_nt:.6f}, ANY_CHIRAL_IRREP={any_chiral}")


if __name__ == '__main__':
    main()
