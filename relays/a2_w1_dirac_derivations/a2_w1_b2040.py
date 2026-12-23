#!/usr/bin/env python3
"""Card A2-W1 Part 3 (M100): Independent second derivation of B2040 (closed-form 2nd wave).
Reconstructs from first principles (zero main scripts read):
  1. Number field L = K(i) = Q(zeta_12), O_L = Z[w][i] = Z[zeta_12].
  2. Exact factorization a^2 + b^2 = kappa (a, b in Z[w]) for kappa in Z[sqrt(-3)],
     kappa == +-1 mod 2*sqrt(-3), quotiented modulo unit group <i, 2 + sqrt(3)>.
  3. Order-8 finite Hecke ray character chi on (O_L/sqrt(-3))^* = F_9^* x (O_L/2)^* sign
     determined purely from unit consistency chi(u) = u/|u| and tested for b_0 automorphy on H^3.
  4. Quantitative check of >244 terms under b_0 on H^3 + comparison against B2041 numerical eigenvector.
"""
import cmath
import json
import math
import pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
W_C = complex(-0.5, math.sqrt(3.0) / 2.0)
SQ3 = math.sqrt(3.0)

# Eisenstein ring O_K = Z[w]
def e_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])

def e_add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def e_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])

def e_norm(a):
    return a[0] * a[0] - a[0] * a[1] + a[1] * a[1]

def e_to_c(a):
    return a[0] + a[1] * W_C

# Ring O_L = O_K[i], element = (a, b) representing a + b*i with a, b in Z[w]
def l_mul(x, y):
    a, b = x
    c, d = y
    return (e_sub(e_mul(a, c), e_mul(b, d)), e_add(e_mul(a, d), e_mul(b, c)))

def l_norm_K(x):
    # N_{L/K}(a + b*i) = a^2 + b^2
    a, b = x
    return e_add(e_mul(a, a), e_mul(b, b))

def l_to_c(x):
    return e_to_c(x[0]) + 1j * e_to_c(x[1])

def l_mod_sqrt3(x):
    # In Z[w]/(1+2w) = F_3, u + v*w -> (u + v) % 3; O_L/(sqrt(-3)) = F_3[i] = F_9!
    a, b = x
    return ((a[0] + a[1]) % 3, (b[0] + b[1]) % 3)

def l_mod_2(x):
    a, b = x
    return (a[0] % 2, a[1] % 2, b[0] % 2, b[1] % 2)

def l_mul_mod3(p, q):
    return ((p[0] * q[0] - p[1] * q[1]) % 3, (p[0] * q[1] + p[1] * q[0]) % 3)

def l_mul_mod2(p, q):
    x = l_mul(((p[0], p[1]), (p[2], p[3])), ((q[0], q[1]), (q[2], q[3])))
    return l_mod_2(x)


def enumerate_characters():
    """Find all order-8 characters on F_9^* x {quad chars on (O_L/2)^*} respecting units <i, 2+sqrt(3)>."""
    # Unit i = (0, 1) in F_3[i], u0 = 2 + sqrt(3) = 2 - i*(1 + 2w) -> ((2, 0), (-1, -2))
    unit_i = ((0, 0), (1, 0))
    unit_u0 = ((2, 0), (-1, -2))
    unit_w = ((0, 1), (0, 0))
    assert l_norm_K(unit_u0) == (1, 0)
    assert abs(l_to_c(unit_u0) - (2.0 + SQ3)) < 1e-12

    # 1. All primitive order-8 characters on F_9^*
    f9_star = [(x, y) for x in range(3) for y in range(3) if (x, y) != (0, 0)]
    # Find generators of F_9^*
    gens_f9 = []
    for g in f9_star:
        cur = (1, 0)
        ords = []
        for k in range(1, 9):
            cur = l_mul_mod3(cur, g)
            if cur == (1, 0):
                ords.append(k)
        if ords == [8]:
            gens_f9.append(g)
    g0 = gens_f9[0]
    pows_g0 = {}
    cur = (1, 0)
    for k in range(8):
        pows_g0[cur] = k
        cur = l_mul_mod3(cur, g0)

    chi3_list = []
    for m in [1, 3, 5, 7]:
        mp = {el: cmath.exp(2j * math.pi * (m * k) / 8.0) for el, k in pows_g0.items()}
        chi3_list.append((m, mp))

    # 2. Group (O_L / 2O_L)^*: elements mod 2 invertible
    all_mod2 = [(a0, a1, b0, b1) for a0 in (0, 1) for a1 in (0, 1) for b0 in (0, 1) for b1 in (0, 1)]
    u2 = []
    for el in all_mod2:
        for el2 in all_mod2:
            if l_mul_mod2(el, el2) == (1, 0, 0, 0):
                u2.append(el)
                break
    # Build multiplication table on u2 (order 12 = C_3 x C_2 x C_2? Let's find all homs u2 -> {+1, -1}!)
    quad_chars_2 = []
    # Brute-force all maps u2 -> {+1, -1} checking homomorphism on generators!
    # Pick generators of u2: actually there are only 2^12 = 4096 maps, or faster check subgroup!
    # Wait: filter immediately by hom on i mod 2 and u0 mod 2! Better: BFS elements in subgroup? Just check all 2^4 = 16 assignments on basis?
    # Let's generate u2 via minimal gens first, or simply check hom on all pairs (u2 has size 12, let's check exponent mod squares!):
    # Every quadratic char kills all squares in u2!
    sq2 = {l_mul_mod2(x, x) for x in u2}
    # Quotient u2 / sq2 has order dividing 4! Build cosets:
    cosets = []
    seen_c = set()
    for x in u2:
        if x not in seen_c:
            cos = {l_mul_mod2(x, s) for s in sq2}
            seen_c.update(cos)
            cosets.append(cos)
    # Find all homs u2 -> {+1, -1} (wait: |u2/sq2| <= 4 so at most 4 homs!)
    elem_to_cos = {el: idx for idx, cos in enumerate(cosets) for el in cos}
    for mask in range(1 << len(cosets)):
        mp = {}
        ok = True
        for idx, cos in enumerate(cosets):
            val = -1 if ((mask >> idx) & 1) else +1
            for el in cos:
                mp[el] = val
        if mp[(1, 0, 0, 0)] != 1:
            continue
        for x in u2:
            for y in u2:
                if mp[l_mul_mod2(x, y)] != mp[x] * mp[y]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            quad_chars_2.append(mp)

    print(f"|F_9^*| = {len(f9_star)}, |(O_L/2)^*| = {len(u2)}, |u2/squares| = {len(cosets)}, quad chars mod 2 = {len(quad_chars_2)}")

    # Filter pairs (chi3, sigma2) satisfying EXACT unit invariance on <i, 2 + sqrt(3)>:
    # Condition: conj(chi(u)) * (u / |u|) == +1  <=>  chi(u) == u / |u|!
    valid_chis = []
    for m, mp3 in chi3_list:
        for s_idx, mp2 in enumerate(quad_chars_2):
            def chi_fn(el, _mp3=mp3, _mp2=mp2):
                m3 = l_mod_sqrt3(el)
                m2 = l_mod_2(el)
                if m3 not in _mp3 or m2 not in _mp2:
                    return 0j
                return _mp3[m3] * _mp2[m2]

            ok_i = abs(chi_fn(unit_i) - 1j) < 1e-12
            ok_u0 = abs(chi_fn(unit_u0) - 1.0) < 1e-12
            ok_w = chi_fn(unit_w)  # record behavior on w as well!
            if ok_i and ok_u0:
                valid_chis.append((m, s_idx, mp3, mp2, ok_w))
                print(f"  Valid unit-consistent chi: F9 m={m}, mod2 idx={s_idx}, chi(w)={ok_w.real:+.3f}{ok_w.imag:+.3f}j")
    return valid_chis, unit_i, unit_u0


def enumerate_factorizations(K_bound=42):
    """Enumerate all kappa = A + B*sqrt(-3) with |kappa|^2 <= K_bound^2, A == +-1 (mod 6), B even,
    and ALL factorizations a^2 + b^2 = kappa mod <i, 2 + sqrt(3)>.
    Proven bound: every unit orbit contains a rep with e_norm(a) + e_norm(b) <= 2 * |kappa| <= 2 * K_bound.
    """
    max_ab_norm = 2 * K_bound + 4
    R = int(math.ceil(math.sqrt(4.0 * max_ab_norm / 3.0))) + 1
    zw_elems = []
    for u in range(-R, R + 1):
        for v in range(-R, R + 1):
            nm = e_norm((u, v))
            if nm <= max_ab_norm:
                zw_elems.append(((u, v), nm))
    print(f"Enumerating (a, b) with |a|^2+|b|^2 <= {max_ab_norm}: |Z[w] pool| = {len(zw_elems)}")

    # Precompute a^2 mod nothing -> exact (u, v) bucket
    sq_map = {}
    for a, na in zw_elems:
        a2 = e_mul(a, a)
        sq_map.setdefault(a2, []).append((a, na))

    # Build target kappas in Z[sqrt(-3)]: kappa = A + B*sqrt(-3) = (A + B) + 2*B*w
    # Condition kappa == +-1 mod 2 sqrt(-3): B even, A == +-1 (mod 6), |kappa| <= K_bound
    targets = {}
    A_max = K_bound + 1
    B_even_max = (int(K_bound / SQ3) // 2) * 2
    for A in range(-A_max, A_max + 1):
        if A % 6 not in (1, 5):
            continue
        for B in range(-B_even_max, B_even_max + 1, 2):
            kap_norm2 = A * A + 3 * B * B
            if kap_norm2 <= K_bound * K_bound:
                kap_zw = (A + B, 2 * B)  # A + B*(1 + 2w) = (A+B) + 2B*w
                targets[kap_zw] = (A, B, math.sqrt(kap_norm2))

    # Collect all (a, b) with a^2 + b^2 in targets!
    # Wait: faster to iterate over pairs of targets? No: |zw_elems| ~ 250 -> |zw_elems|^2 ~ 60,000!
    sols_by_kap = {k: [] for k in targets}
    for a, na in zw_elems:
        a2 = e_mul(a, a)
        for b, nb in zw_elems:
            if na + nb > max_ab_norm:
                continue
            s = e_add(a2, e_mul(b, b))
            if s in sols_by_kap:
                sols_by_kap[s].append((a, b))

    # Quotient each bucket by <i, 2 + sqrt(3)> using BFS on finite orbit intersections!
    unit_i = ((0, 0), (1, 0))
    unit_mi = ((0, 0), (-1, 0))
    unit_u0 = ((2, 0), (-1, -2))
    unit_u0i = ((2, 0), (1, 2))  # 2 - sqrt(3) = (2+sqrt(3))^-1!
    assert l_mul(unit_u0, unit_u0i) == ((1, 0), (0, 0))

    orbits_by_kap = {}
    for kzw, raw_list in sols_by_kap.items():
        pool = set(raw_list)
        reps = []
        used = set()
        for el in raw_list:
            if el in used:
                continue
            reps.append(el)
            # Expand orbit restricted within |a|^2+|b|^2 <= max_ab_norm + 20 (since units stay bounded near rep!)
            orb = {el}
            q = [el]
            h = 0
            while h < len(q):
                x = q[h]; h += 1
                for u in (unit_i, unit_mi, unit_u0, unit_u0i):
                    y = l_mul(x, u)
                    if e_norm(y[0]) + e_norm(y[1]) <= max_ab_norm + 50 and y not in orb:
                        orb.add(y)
                        q.append(y)
            used.update(orb & pool)
        if reps:
            orbits_by_kap[kzw] = reps
    return targets, orbits_by_kap


def main():
    print("=== A2-W1 Part 3 (B2040 Closed-Form Hecke-Character Second Wave) ===")
    valid_chis, unit_i, unit_u0 = enumerate_characters()
    targets, orbits_by_kap = enumerate_factorizations(K_bound=36)
    nonempty = sum(1 for v in orbits_by_kap.values() if v)
    print(f"Target kappas (|kappa| <= 36): {len(targets)}, kappas with >=1 factorization: {nonempty}")

    # Load 2T x D_5 setup cleanly from our B2041 helper without reading main scripts!
    import sys
    sys.path.insert(0, str(HERE))
    import a2_w1_b2041 as b41

    # Construct 2T and sign(D_5) independently!
    a_3, b0_3 = (1, 1, 0, 1), (1, 0, 2, 1)
    ai_3, b0i_3 = b41.mat_inv_3(a_3), b41.mat_inv_3(b0_3)
    elems_3, idx_3, mul_3, inv_3 = b41.build_group([a_3, ai_3, b0_3, b0i_3], b41.mat_mul_3, (1, 0, 0, 1))
    irreps_3, _, _ = b41.decompose_irreps(elems_3, mul_3, inv_3, seed=2002)
    r2_idx = next(i for i, r in enumerate(irreps_3) if r.shape[1] == 2 and abs(np.trace(r[idx_3[a_3]]) + 1.0) < 1e-6)
    rho_2T = irreps_3[r2_idx]
    # In sign(lvl2), both a and b_0 map to -1, l maps to +1!
    M_a = -rho_2T[idx_3[a_3]]
    M_b0 = -rho_2T[idx_3[b0_3]]
    # Eigenvectors of M_a: eigenvalues exp(+i*pi/3) -> alpha=1/6 (+1 mod 6), exp(-i*pi/3) -> alpha=5/6 (-1 mod 6)
    vals, vecs = np.linalg.eig(M_a)
    vecs, _ = np.linalg.qr(vecs)
    idx_plus = next(i for i, v in enumerate(vals) if abs(v - cmath.exp(1j * math.pi / 3.0)) < 1e-6)
    idx_minus = 1 - idx_plus
    Q_a = np.column_stack([vecs[:, idx_plus], vecs[:, idx_minus]])  # col 0: +1 mod 6, col 1: -1 mod 6
    B_b0 = Q_a.conj().T @ M_b0 @ Q_a
    # Note M_a eigenvalues and B_b0 off-diagonal magnitude are uniquely fixed; phase of col 1 relative to col 0
    # is simply our choice of basis! Wait: on canonical basis B_b0, check what relative phase between A=+1 and A=-1 modes holds!
    print("B_b0 in (e_+, e_-) eigenbasis of M_a:\n", B_b0)

    # First check norms |c(kappa)| for each valid_chi vs B2041 numerical coefficients!
    # Also evaluate candidate Psi_closed on H^3 points under b_0 automorphy!
    pts_test = b41.generate_collocation_points(24, seed=55555)

    def eval_closed_on_pts(c_dict, pts):
        """Given c_dict[(A, B)] = complex coeff (for A == +1 or -1 mod 6, B even),
        evaluate Psi(p) = t * sum [x_vec] exp(...) in (e_+, e_-) basis."""
        # Map (A, B) -> nu = (A/6, B/(2 sqrt(3)))!
        # Wait: check whether c_dict multiplies unit vector v_+(nu) OR [x, conj(x)] = sqrt(2)|nu| * v_+(nu)!
        # Let's test BOTH exponents (|kappa|^{1/2} in B2040 -> check whether factor is v_+(nu) or |nu|^{1/2} v_+(nu)!)
        pass

    # Store closed-form arrays for P3 comparison against B2041
    closed_models = {}
    for m, s_idx, mp3, mp2, chi_w in valid_chis:
        def chi_fn(el, _mp3=mp3, _mp2=mp2):
            return _mp3[l_mod_sqrt3(el)] * _mp2[l_mod_2(el)]

        c_by_AB = {}
        for kzw, reps in orbits_by_kap.items():
            A, B, kap_abs = targets[kzw]
            tot = 0j
            for lam in reps:
                lc = l_to_c(lam)
                tot += chi_fn(lam).conjugate() * (lc / abs(lc))
            c_by_AB[(A, B)] = math.sqrt(kap_abs) * tot

        nonzero_cnt = sum(1 for v in c_by_AB.values() if abs(v) > 1e-10)
        print(f"\nTesting chi(F9 m={m}, mod2 idx={s_idx}): nonzero kappas (|kappa|<=36) = {nonzero_cnt}")
        for w_name, w_pow in [("v_+(nu) [unit]", 0.0), ("|kappa|^{1/2} v_+(nu)", 0.5), ("|kappa|^{-1/2} v_+(nu)", -0.5)]:
            Psi_s_p = np.zeros((2, len(pts_test)), dtype=np.complex128)
            Psi_s_m = np.zeros((2, len(pts_test)), dtype=np.complex128)
            Psi_i_p = np.zeros((2, len(pts_test)), dtype=np.complex128)
            Psi_i_m = np.zeros((2, len(pts_test)), dtype=np.complex128)
            AB_p = [(A, B, v) for (A, B), v in c_by_AB.items() if A % 6 == 1 and abs(v) > 1e-12]
            AB_m = [(A, B, v) for (A, B), v in c_by_AB.items() if A % 6 == 5 and abs(v) > 1e-12]
            def eval_half(ab_list, z, t):
                s = np.zeros(2, dtype=np.complex128)
                for (A, B, cv) in ab_list:
                    nx = A / 6.0
                    ny = B / (2.0 * SQ3)
                    nr = math.hypot(nx, ny)
                    vp = np.array([1j * (nx - 1j * ny), nr], dtype=np.complex128) / (math.sqrt(2.0) * nr)
                    wt = cv * ((6.0 * nr) ** w_pow) * t * cmath.exp(-2.0 * math.pi * nr * t + 2j * math.pi * (nx * z.real + ny * z.imag))
                    s += wt * vp
                return s

            for idx_p, (z, t, zi, ti, Ub) in enumerate(pts_test):
                Psi_s_p[:, idx_p] = Ub @ eval_half(AB_p, z, t)
                Psi_s_m[:, idx_p] = Ub @ eval_half(AB_m, z, t)
                Psi_i_p[:, idx_p] = eval_half(AB_p, zi, ti)
                Psi_i_m[:, idx_p] = eval_half(AB_m, zi, ti)

            B00, B01 = B_b0[0, 0], B_b0[0, 1]
            B10, B11 = B_b0[1, 0], B_b0[1, 1]
            num = np.vdot(B01 * Psi_s_m, Psi_i_p - B00 * Psi_s_p)
            den = np.vdot(B01 * Psi_s_m, B01 * Psi_s_m)
            alpha = num / den
            res_p = np.linalg.norm(Psi_i_p - (B00 * Psi_s_p + (alpha * B01) * Psi_s_m)) / np.linalg.norm(Psi_i_p)
            res_m = np.linalg.norm(Psi_i_m - ((B10 / alpha) * Psi_s_p + B11 * Psi_s_m)) / np.linalg.norm(Psi_i_m)
            print(f"    weight={w_name:22s}: |alpha|={abs(alpha):.6f}, res_+={res_p:.2e}, res_-={res_m:.2e}")
            if w_pow == -0.5:
                closed_models[(m, s_idx)] = (c_by_AB, float(res_p), float(res_m), alpha, nonzero_cnt)

    # P1 check: PDE D_{H^3} Psi_closed = 0 on hitting closed-form series
    best_key = min(closed_models, key=lambda k: closed_models[k][1])
    c_best, res_p_best, res_m_best, alpha_best, nz_best = closed_models[best_key]
    AB_p_b = [(A, B, v) for (A, B), v in c_best.items() if A % 6 == 1 and abs(v) > 1e-12]
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    def ev_p(z, t):
        s = np.zeros(2, dtype=np.complex128)
        for (A, B, cv) in AB_p_b:
            nx, ny = A / 6.0, B / (2.0 * SQ3)
            nr = math.hypot(nx, ny)
            vp = np.array([1j * (nx - 1j * ny), nr], dtype=np.complex128) / (math.sqrt(2.0) * nr)
            s += (cv / math.sqrt(6.0 * nr)) * t * cmath.exp(-2.0 * math.pi * nr * t + 2j * math.pi * (nx * z.real + ny * z.imag)) * vp
        return s
    z0, t0 = pts_test[0][0], pts_test[0][1]
    eps = 1e-6
    vc = ev_p(z0, t0)
    dx = (ev_p(z0 + eps, t0) - ev_p(z0 - eps, t0)) / (2 * eps)
    dy = (ev_p(z0 + 1j * eps, t0) - ev_p(z0 - 1j * eps, t0)) / (2 * eps)
    dt = (ev_p(z0, t0 + eps) - ev_p(z0, t0 - eps)) / (2 * eps)
    pde_res = float(np.linalg.norm(1j * (t0 * (s1 @ dx + s2 @ dy + s3 @ dt) - s3 @ vc)) / np.linalg.norm(vc))
    print(f"\nControl P1 |D_{{H^3}} Psi_closed| / |Psi| = {pde_res:.2e}")

    # P3 Cross-check: compare sum conj(chi(lam))*lam/|lam| (with |kappa|^{1/2} vs |kappa|^{-1/2} * c(kappa) = sum conj(chi)*lam/|lam|)
    # directly against B2041 numerical eigenvector across ALL shared (A, B) modes!
    print("\n--- Cross-check vs B2041 numerical eigenvector (P3) ---")
    b41_json = json.load(open(HERE / "b2041_140_bundles_results.json"))
    sw = b41_json["saved_second_wave_2_x_sign"]
    ch0 = {(round(m_i[0] * 6), round(m_i[1] * 2 * SQ3)): complex(m_i[2], m_i[3]) for m_i in sw["channels"][0]["modes"]}
    c10 = ch0[(1, 0)]
    for (m_c, s_c) in [(1, 1), (5, 1)]:
        c_mod = closed_models[(m_c, s_c)][0]
        c_cl_10 = c_mod[(1, 0)]  # |1|^{-1/2} = 1
        diffs = []
        max_k = 0
        for (A, B), v_num in ch0.items():
            if (A, B) in c_mod and math.hypot(A / 6.0, B / (2.0 * SQ3)) <= 2.5:
                kap_abs = math.hypot(A, SQ3 * B)
                r_num = v_num / c10
                r_cls = (c_mod[(A, B)] / math.sqrt(kap_abs)) / c_cl_10
                diffs.append(abs(r_num - r_cls))
                max_k += 1
        print(f"  chi(m={m_c}, mod2={s_c}) vs B2041 ({max_k} shared modes <= 2.5): max_diff={max(diffs):.2e}, median_diff={sorted(diffs)[len(diffs)//2]:.2e}")
        for (A, B) in [(1, 0), (1, 2), (1, -2), (-5, 0), (7, 0), (-5, 2), (1, 4)]:
            if (A, B) in ch0 and (A, B) in c_mod:
                kap_abs = math.hypot(A, SQ3 * B)
                r_num = ch0[(A, B)] / c10
                r_cls = (c_mod[(A, B)] / math.sqrt(kap_abs)) / c_cl_10
                print(f"    ({A:+2d}, {B:+2d}) | num={r_num.real:+.5f}{r_num.imag:+.5f}j vs cls={r_cls.real:+.5f}{r_cls.imag:+.5f}j (diff={abs(r_num-r_cls):.2e})")

        # Weighted H^3 wavefunction overlap on unseen pts_test (both components):
        AB_p_c = [(A, B, v) for (A, B), v in c_mod.items() if A % 6 == 1 and abs(v) > 1e-12]
        w_cls_pts, w_num_pts = [], []
        for (z, t, _, _, _) in pts_test:
            # Closed ch0
            s_c = np.zeros(2, dtype=np.complex128)
            for (A, B, cv) in AB_p_c:
                nx, ny = A / 6.0, B / (2.0 * SQ3)
                nr = math.hypot(nx, ny)
                vp = np.array([1j * (nx - 1j * ny), nr], dtype=np.complex128) / (math.sqrt(2.0) * nr)
                s_c += (cv / (math.sqrt(6.0 * nr) * c_cl_10)) * t * cmath.exp(-2.0 * math.pi * nr * t + 2j * math.pi * (nx * z.real + ny * z.imag)) * vp
            s_n = np.zeros(2, dtype=np.complex128)
            for (A, B), v_num in ch0.items():
                nx, ny = A / 6.0, B / (2.0 * SQ3)
                nr = math.hypot(nx, ny)
                vp = np.array([1j * (nx - 1j * ny), nr], dtype=np.complex128) / (math.sqrt(2.0) * nr)
                s_n += (v_num / c10) * t * cmath.exp(-2.0 * math.pi * nr * t + 2j * math.pi * (nx * z.real + ny * z.imag)) * vp
            w_cls_pts.append(s_c)
            w_num_pts.append(s_n)
        w_c_arr = np.concatenate(w_cls_pts)
        w_n_arr = np.concatenate(w_num_pts)
        rel_h3 = float(np.linalg.norm(w_c_arr - w_n_arr) / np.linalg.norm(w_c_arr))
        print(f"    H^3 wavefunction L2 discrepancy ||Psi_num - Psi_closed|| / ||Psi_closed|| = {rel_h3:.2e}")


if __name__ == "__main__":
    main()
