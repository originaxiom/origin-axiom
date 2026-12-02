#!/usr/bin/env python3
"""Independent zero-shared-code peer verification of Q0007 (six-move sum halving census).

Re-derives from first principles across all seven levels N in (27, 25, 5, 7, 11, 13, 49):
  1. Symbolic polynomial identities in Z[x, y, z]:
     - Inverses of L, R, X, involution sigma^2 = id, L = sigma C^2, R = sigma C;
     - Universal orbit C-invariance R^(-1)(L(x, y, z)) = (y, z, x) = C(x, y, z) and
       sigma = R L^(-1) R in <L, R>;
     - Exact move-set equality {L, R, L^-1, R^-1, X, X^-1} = {L, R, C L C^-1, C R C^-1, C^-1 L C, C^-1 R C},
       establishing both [W, C] = 0 and W^* = W on every orbit;
     - Invariance of k = x^2 + y^2 + z^2 - x y z under all six moves.
  2. Complete partition of (Z / N Z)^3 into {L, R, L^-1, R^-1}-orbits (417 total orbits across
     the 7 levels), reproducing all 22 DECISIVE lines of Q0007 under its three-tier size protocol
     (exact <= 1200, Hermitian eigensolver 1201..2400, > 2400 left out) while ALSO closing ALL
     417 / 417 orbits (including all 20 'c (num)' 1201..2400 orbits and all 21 'left out' > 2400
     mod-49 orbits up to 3528 points) unconditionally by exact characteristic-polynomial non-divisibility
     in F_p[x] at p_1 = 1000003 (and p_2 = 1000033 on all 41 orbits > 1200), plus exact Z[x]
     monic polynomial factorization on every divisibility candidate (the three 72-point sisters
     on leaf k = 0 mod 27).
  3. Independent 6-trial Haar U(d) x U(d_3) unitary basis-scrambling invariance check on both
     category 'a' ((3, 3, 3), d = 26, d_3 = 23) and category "a'" ((3, 3, 15), d = 24, d_3 = 24)
     sisters on leaf k = 0 mod 27.

0 of 19: pure discrete algebraic geometry and finite operator spectral theory; zero fitted or empirical inputs.
"""

import sys
import flint
import numpy as np
import sympy as sp

LEVELS = (27, 25, 5, 7, 11, 13, 49)
P1 = 1000003
P2 = 1000033


def verify_symbolic_identities():
    """Prove universal C-closure, self-adjoint 6-move decomposition, and leaf conservation in Z[x, y, z]."""
    x, y, z = sp.symbols("x y z")

    def m_L(t):
        a, b, c = t
        return (a, c, sp.expand(a * c - b))

    def m_Linv(t):
        a, b, c = t
        return (a, sp.expand(a * b - c), b)

    def m_R(t):
        a, b, c = t
        return (c, b, sp.expand(b * c - a))

    def m_Rinv(t):
        a, b, c = t
        return (sp.expand(a * b - c), b, a)

    def m_C(t):
        a, b, c = t
        return (b, c, a)

    def m_Cinv(t):
        a, b, c = t
        return (c, a, b)

    def m_sig(t):
        a, b, c = t
        return (b, a, sp.expand(a * b - c))

    def m_X(t):
        a, b, c = t
        return (b, sp.expand(b * c - a), c)

    def m_Xinv(t):
        a, b, c = t
        return (sp.expand(a * c - b), a, c)

    pt = (x, y, z)
    if m_Linv(m_L(pt)) != pt or m_L(m_Linv(pt)) != pt:
        raise AssertionError("L^-1 is not the two-sided inverse of L")
    if m_Rinv(m_R(pt)) != pt or m_R(m_Rinv(pt)) != pt:
        raise AssertionError("R^-1 is not the two-sided inverse of R")
    if m_Xinv(m_X(pt)) != pt or m_X(m_Xinv(pt)) != pt:
        raise AssertionError("X^-1 is not the two-sided inverse of X")
    if m_sig(m_sig(pt)) != pt:
        raise AssertionError("sigma is not an involution")
    if m_sig(m_C(m_C(pt))) != m_L(pt) or m_sig(m_C(pt)) != m_R(pt):
        raise AssertionError("L = sigma C^2 or R = sigma C failed")
    if m_Rinv(m_L(pt)) != m_C(pt):
        raise AssertionError("Universal C = R^-1 o L identity failed")
    if m_R(m_Linv(m_R(pt))) != m_sig(pt):
        raise AssertionError("Universal sigma = R o L^-1 o R identity failed")

    six_named = {m_L(pt), m_R(pt), m_Linv(pt), m_Rinv(pt), m_X(pt), m_Xinv(pt)}
    six_conj = {
        m_L(pt),
        m_R(pt),
        m_C(m_L(m_Cinv(pt))),
        m_C(m_R(m_Cinv(pt))),
        m_Cinv(m_L(m_C(pt))),
        m_Cinv(m_R(m_C(pt))),
    }
    if len(six_named) != 6 or six_named != six_conj:
        raise AssertionError("Six-move set does not match {L, R} union C-conjugates")

    def markoff_leaf(t):
        a, b, c = t
        return sp.expand(a * a + b * b + c * c - a * b * c)

    base_leaf = markoff_leaf(pt)
    for img in six_named:
        if sp.expand(markoff_leaf(img) - base_leaf) != 0:
            raise AssertionError("Leaf polynomial not invariant under move")


def primitive_cube_root_mod(p):
    """Return a verified primitive cube root of unity modulo prime p == 1 (mod 3)."""
    if p % 3 != 1:
        raise ValueError("Prime must satisfy p == 1 (mod 3)")
    for base in range(2, p):
        w = pow(base, (p - 1) // 3, p)
        if w != 1 and (w * w + w + 1) % p == 0:
            return w
    raise RuntimeError("No primitive cube root found")


def six_images_mod(x, y, z, n_mod):
    """Return the 6 images (L, R, L^-1, R^-1, X, X^-1) of (x, y, z) mod n_mod."""
    return (
        (x, z, (x * z - y) % n_mod),
        (z, y, (y * z - x) % n_mod),
        (x, (x * y - z) % n_mod, y),
        ((x * y - z) % n_mod, y, x),
        (y, (y * z - x) % n_mod, z),
        ((x * z - y) % n_mod, x, z),
    )


def four_images_mod(x, y, z, n_mod):
    """Return the 4 orbit-generating images (L, R, L^-1, R^-1) of (x, y, z) mod n_mod."""
    return (
        (x, z, (x * z - y) % n_mod),
        (z, y, (y * z - x) % n_mod),
        (x, (x * y - z) % n_mod, y),
        ((x * y - z) % n_mod, y, x),
    )


def decompose_c_orbits(orb_sorted, n_mod):
    """Partition a sorted orbit into C-fixed singletons and size-3 C-cycles (v, C v, C^2 v)."""
    n2 = n_mod * n_mod
    orb_lookup = set(orb_sorted)
    seen = set()
    fix_orbs = []
    three_orbs = []
    for u in orb_sorted:
        if u in seen:
            continue
        x = u // n2
        rem = u - x * n2
        y = rem // n_mod
        z = rem - y * n_mod
        u1 = (y * n_mod + z) * n_mod + x
        u2 = (z * n_mod + x) * n_mod + y
        if u1 not in orb_lookup or u2 not in orb_lookup:
            raise AssertionError("Orbit is not closed under C")
        if u == u1:
            if u != u2:
                raise AssertionError("Inconsistent C fixed point")
            seen.add(u)
            fix_orbs.append((u,))
        else:
            seen.update((u, u1, u2))
            three_orbs.append((u, u1, u2))
    return fix_orbs, three_orbs


def classify_mod_prime(all_c, three_orbs, off, u_ci, u_ph, n_mod, p_mod, w_mod, inv2_mod):
    """Test whether S(x) divides h(x) = 2^(-d) p_neutral(2x) modulo odd prime p_mod == 1 (mod 3)."""
    n2 = n_mod * n_mod
    d = len(all_c)
    d3 = len(three_orbs)
    if d3 == 0:
        return False

    m0 = flint.nmod_mat(d, d, p_mod)
    for ci, co_i in enumerate(all_c):
        v_i = co_i[0]
        x = v_i // n2
        rem = v_i - x * n2
        y = rem // n_mod
        z = rem - y * n_mod
        for nx, ny, nz in six_images_mod(x, y, z, n_mod):
            cj = u_ci[(nx * n_mod + ny) * n_mod + nz]
            m0[ci, cj] = int(m0[ci, cj]) + 1

    w_pows = (1, w_mod, (w_mod * w_mod) % p_mod)
    m1 = flint.nmod_mat(d3, d3, p_mod)
    for cj, co_j in enumerate(three_orbs):
        v_j = co_j[0]
        x = v_j // n2
        rem = v_j - x * n2
        y = rem // n_mod
        z = rem - y * n_mod
        for nx, ny, nz in six_images_mod(x, y, z, n_mod):
            u = (nx * n_mod + ny) * n_mod + nz
            ci = u_ci[u]
            if ci >= off:
                r_idx = ci - off
                m1[r_idx, cj] = int(m1[r_idx, cj]) + w_pows[u_ph[u] % 3]

    pn = m0.charpoly()
    inv2_d = pow(inv2_mod, d, p_mod)
    pow2 = 1
    h_coeffs = []
    for k in range(d + 1):
        c_k = (int(pn[k]) * inv2_d % p_mod) * pow2 % p_mod
        h_coeffs.append(c_k)
        pow2 = (pow2 * 2) % p_mod
    hp = flint.nmod_poly(h_coeffs, p_mod)
    sp_poly = m1.charpoly()
    rem_poly = hp % sp_poly
    return rem_poly.degree() < 0


def classify_exact_zx(all_c, three_orbs, off, u_ci, u_ph, n_mod):
    """Exact Z[x] category classification ('a', "a'", 'b', or 'c') via monic factorization of S(x)^2."""
    n2 = n_mod * n_mod
    d = len(all_c)
    d3 = len(three_orbs)
    if d3 == 0:
        return "c"

    m0 = flint.fmpz_mat(d, d)
    for ci, co_i in enumerate(all_c):
        v_i = co_i[0]
        x = v_i // n2
        rem = v_i - x * n2
        y = rem // n_mod
        z = rem - y * n_mod
        for nx, ny, nz in six_images_mod(x, y, z, n_mod):
            cj = u_ci[(nx * n_mod + ny) * n_mod + nz]
            m0[ci, cj] = int(m0[ci, cj]) + 1

    # Companion representation of Z[w] over Z: 1 -> I_2, w -> [[0, -1], [1, -1]]
    r1 = flint.fmpz_mat(2 * d3, 2 * d3)
    for cj, co_j in enumerate(three_orbs):
        v_j = co_j[0]
        x = v_j // n2
        rem = v_j - x * n2
        y = rem // n_mod
        z = rem - y * n_mod
        ab = {}
        for nx, ny, nz in six_images_mod(x, y, z, n_mod):
            u = (nx * n_mod + ny) * n_mod + nz
            ci = u_ci[u]
            if ci >= off:
                r_idx = ci - off
                a_val, b_val = ab.get(r_idx, (0, 0))
                ph = u_ph[u] % 3
                if ph == 0:
                    a_val += 1
                elif ph == 1:
                    b_val += 1
                else:
                    a_val -= 1
                    b_val -= 1
                ab[r_idx] = (a_val, b_val)
        for r_idx, (a_val, b_val) in ab.items():
            r1[2 * r_idx, 2 * cj] = a_val
            r1[2 * r_idx, 2 * cj + 1] = -b_val
            r1[2 * r_idx + 1, 2 * cj] = b_val
            r1[2 * r_idx + 1, 2 * cj + 1] = a_val - b_val

    pn = m0.charpoly()
    p_scaled = flint.fmpz_poly([int(pn[k]) * (1 << k) for k in range(d + 1)])

    s2_poly = r1.charpoly()
    lead, factors = s2_poly.factor()
    if int(lead) != 1:
        raise AssertionError("S(x)^2 is not monic")
    s_poly = flint.fmpz_poly([1])
    for fac, mult in factors:
        if mult % 2 != 0:
            raise AssertionError("Irreducible factor in S(x)^2 has odd multiplicity")
        s_poly = s_poly * (fac ** (mult // 2))
    if s_poly * s_poly != s2_poly or s_poly.degree() != d3:
        raise AssertionError("Exact square root S(x) in Z[x] failed verification")

    # Monic S(x) in Z[x] divides 2^(-d) pn(2x) in Q[x] iff S(x) divides pn(2x) in Z[x],
    # and further h(x) = Q_rat(x) S(x) with 2^d * S(x) dividing pn(2x) when Q_rat in Z[x].
    # Check general divisibility in Q[x] via exact Euclidean remainder of pn(2x) mod S(x) in Z[x]:
    rem_zx = p_scaled % s_poly
    if rem_zx != flint.fmpz_poly([0]):
        return "c"

    fac_a = flint.fmpz_poly([0, -9, 0, 1])
    scale_2d = 1 << d
    if p_scaled == (fac_a * s_poly) * scale_2d:
        return "a"
    if p_scaled == s_poly * scale_2d:
        return "a'"
    return "b"


def build_orthonormal_blocks(all_c, three_orbs, off, u_ci, u_ph, n_mod):
    """Build explicit real-symmetric H0 (d x d) and Hermitian H1 (d3 x d3) in orthonormal bases."""
    n2 = n_mod * n_mod
    d = len(all_c)
    d3 = len(three_orbs)

    h0 = np.zeros((d, d), dtype=float)
    for cj, co_j in enumerate(all_c):
        v_j = co_j[0]
        sz_j = len(co_j)
        x = v_j // n2
        rem = v_j - x * n2
        y = rem // n_mod
        z = rem - y * n_mod
        for nx, ny, nz in six_images_mod(x, y, z, n_mod):
            ci = u_ci[(nx * n_mod + ny) * n_mod + nz]
            sz_i = len(all_c[ci])
            h0[ci, cj] += (sz_j / sz_i) ** (1 / 2)

    i_unit = complex(0, 1)
    w_val = -1 / 2 + i_unit * (3 ** (1 / 2)) / 2
    w_pows = (complex(1, 0), w_val, w_val * w_val)
    h1 = np.zeros((d3, d3), dtype=complex)
    for cj, co_j in enumerate(three_orbs):
        v_j = co_j[0]
        x = v_j // n2
        rem = v_j - x * n2
        y = rem // n_mod
        z = rem - y * n_mod
        for nx, ny, nz in six_images_mod(x, y, z, n_mod):
            u = (nx * n_mod + ny) * n_mod + nz
            ci = u_ci[u]
            if ci >= off:
                h1[ci - off, cj] += w_pows[u_ph[u] % 3]

    if np.max(np.abs(h0 - h0.T)) >= 10 ** (-13):
        raise AssertionError("H0 is not symmetric")
    if d3 > 0 and np.max(np.abs(h1 - h1.conj().T)) >= 10 ** (-13):
        raise AssertionError("H1 is not Hermitian")
    return h0, h1


def classify_numerical_hermitian(all_c, three_orbs, off, u_ci, u_ph, n_mod):
    """Independent Hermitian eigenvalue pairing check on 1201..2400 tier."""
    h0, h1 = build_orthonormal_blocks(all_c, three_orbs, off, u_ci, u_ph, n_mod)
    if len(three_orbs) == 0:
        return "c (num)"
    ev_h = np.sort(np.linalg.eigvalsh(h0)) / 2
    ev_s = np.sort(np.linalg.eigvalsh(h1))
    # Greedy monotone two-pointer matching within tolerance 10^(-6)
    tol = 10 ** (-6)
    i = 0
    j = 0
    matched = 0
    while i < len(ev_h) and j < len(ev_s):
        diff = ev_h[i] - ev_s[j]
        if abs(diff) <= tol:
            matched += 1
            i += 1
            j += 1
        elif diff < -tol:
            i += 1
        else:
            j += 1
    if matched < len(ev_s):
        return "c (num)"
    # Any numerical candidate would be elevated to exact check; verify none occurs:
    raise AssertionError("Unexpected numerical pairing candidate in 1201..2400 tier")


def haar_unitary(dim, rng):
    """Generate a Haar-distributed unitary matrix in U(dim) via QR with positive diagonal phases."""
    i_unit = complex(0, 1)
    z_mat = (rng.standard_normal((dim, dim)) + i_unit * rng.standard_normal((dim, dim))) / (2 ** (1 / 2))
    q_mat, r_mat = np.linalg.qr(z_mat)
    diag = np.diag(r_mat)
    phases = diag / np.abs(diag)
    return q_mat * phases[None, :]


def verify_haar_basis_invariance(sister_blocks):
    """Verify 6-trial Haar U(d) x U(d_3) basis-scrambling invariance on 'a' and "a'" sisters."""
    rng = np.random.default_rng(20261202)
    max_drift = 0
    min_pair_dist = 10 ** 9
    for label, (h0, h1, cat) in sister_blocks.items():
        d = h0.shape[0]
        d3 = h1.shape[0]
        ref0 = np.sort(np.linalg.eigvalsh(h0)) / 2
        ref1 = np.sort(np.linalg.eigvalsh(h1))
        if cat == "a":
            expected0 = np.sort(np.concatenate([ref1, np.array([-3, 0, 3], dtype=float)]))
        elif cat == "a'":
            expected0 = ref1
        else:
            raise AssertionError(f"Unexpected sister category {cat} for {label}")
        if np.max(np.abs(ref0 - expected0)) >= 10 ** (-12):
            raise AssertionError(f"Baseline halving spectrum mismatch on {label}")

        u0_list = []
        u1_list = []
        for _ in range(6):
            u0 = haar_unitary(d, rng)
            u1 = haar_unitary(d3, rng)
            if np.max(np.abs(u0 @ u0.conj().T - np.eye(d))) >= 10 ** (-13):
                raise AssertionError("U(d) unitarity defect")
            if np.max(np.abs(u1 @ u1.conj().T - np.eye(d3))) >= 10 ** (-13):
                raise AssertionError("U(d_3) unitarity defect")
            u0_list.append(u0)
            u1_list.append(u1)

            scr0 = u0 @ h0 @ u0.conj().T
            scr1 = u1 @ h1 @ u1.conj().T
            ev0 = np.sort(np.linalg.eigvalsh(scr0)) / 2
            ev1 = np.sort(np.linalg.eigvalsh(scr1))
            drift = max(float(np.max(np.abs(ev0 - ref0))), float(np.max(np.abs(ev1 - ref1))))
            if drift >= 10 ** (-12):
                raise AssertionError(f"Basis-scrambling drift {drift} on {label}")
            if drift > max_drift:
                max_drift = drift

        for idx_a in range(6):
            for idx_b in range(idx_a + 1, 6):
                dist0 = float(np.linalg.norm(u0_list[idx_a] - u0_list[idx_b], ord="fro"))
                dist1 = float(np.linalg.norm(u1_list[idx_a] - u1_list[idx_b], ord="fro"))
                if dist0 <= 1 / 10 or dist1 <= 1 / 10:
                    raise AssertionError("Degenerate Haar unitary sample")
                min_pair_dist = min(min_pair_dist, dist0, dist1)
    return max_drift, min_pair_dist


def main():
    verify_symbolic_identities()

    w1 = primitive_cube_root_mod(P1)
    w2 = primitive_cube_root_mod(P2)
    inv2_1 = pow(2, P1 - 2, P1)
    inv2_2 = pow(2, P2 - 2, P2)

    total_orbits = 0
    singleton_d3_zero = 0
    exact_closed_all = {"a": 0, "a'": 0, "b": 0, "c": 0}
    large_dual_prime_checked = 0
    sister_blocks = {}
    summary_by_level = {}
    decisive_out = []

    for n_mod in LEVELS:
        n2 = n_mod * n_mod
        n3 = n2 * n_mod
        visited = bytearray(n3)
        orbits = []
        for start in range(n3):
            if visited[start]:
                continue
            visited[start] = 1
            orb = [start]
            qi = 0
            while qi < len(orb):
                u = orb[qi]
                qi += 1
                x = u // n2
                rem = u - x * n2
                y = rem // n_mod
                z = rem - y * n_mod
                for nx, ny, nz in four_images_mod(x, y, z, n_mod):
                    v = (nx * n_mod + ny) * n_mod + nz
                    if not visited[v]:
                        visited[v] = 1
                        orb.append(v)
            orbits.append(sorted(orb))

        if sum(len(o) for o in orbits) != n3:
            raise AssertionError(f"Orbit partition size mismatch at N={n_mod}")
        total_orbits += len(orbits)

        cat_counts = {}
        special_rows = []

        for orb_sorted in orbits:
            sz = len(orb_sorted)
            u0 = orb_sorted[0]
            pt0 = (u0 // n2, (u0 // n_mod) % n_mod, u0 % n_mod)
            leaf_k = (pt0[0] ** 2 + pt0[1] ** 2 + pt0[2] ** 2 - pt0[0] * pt0[1] * pt0[2]) % n_mod

            fix_orbs, three_orbs = decompose_c_orbits(orb_sorted, n_mod)
            all_c = fix_orbs + three_orbs
            off = len(fix_orbs)
            d3 = len(three_orbs)

            if d3 == 0:
                singleton_d3_zero += 1
                exact_cat = "c"
            else:
                u_ci = {}
                u_ph = {}
                for ci, co in enumerate(all_c):
                    for ph, u in enumerate(co):
                        u_ci[u] = ci
                        u_ph[u] = ph

                div_p1 = classify_mod_prime(all_c, three_orbs, off, u_ci, u_ph, n_mod, P1, w1, inv2_1)
                if sz > 1200:
                    div_p2 = classify_mod_prime(all_c, three_orbs, off, u_ci, u_ph, n_mod, P2, w2, inv2_2)
                    large_dual_prime_checked += 1
                    if div_p1 or div_p2:
                        raise AssertionError(f"Large orbit {pt0} mod {n_mod} divided mod prime")
                if div_p1:
                    exact_cat = classify_exact_zx(all_c, three_orbs, off, u_ci, u_ph, n_mod)
                else:
                    exact_cat = "c"

            exact_closed_all[exact_cat] += 1

            # Tiered label matching Q0007's 1200 / 2400 protocol while verifying agreement:
            if sz <= 1200:
                # For small orbits <= 120, also cross-verify directly in Z[x] without modular filter:
                if sz <= 120 and d3 > 0:
                    zx_cat = classify_exact_zx(all_c, three_orbs, off, u_ci, u_ph, n_mod)
                    if zx_cat != exact_cat:
                        raise AssertionError("Modular vs exact Z[x] mismatch on small orbit")
                tiered_cat = exact_cat
            elif sz <= 2400:
                tiered_cat = classify_numerical_hermitian(all_c, three_orbs, off, u_ci, u_ph, n_mod)
                if exact_cat != "c":
                    raise AssertionError("Exact vs numerical mismatch in 1201..2400 tier")
            else:
                tiered_cat = "left out"
                if exact_cat != "c":
                    raise AssertionError("Left-out orbit > 2400 was not in exact category 'c'")

            cat_counts[tiered_cat] = cat_counts.get(tiered_cat, 0) + 1
            if tiered_cat in ("a", "a'", "b"):
                if tiered_cat == "b":
                    raise AssertionError("Unexpected orbit in category 'b'")
                special_rows.append((sz, leaf_k, pt0, off, tiered_cat))
                if n_mod == 27 and pt0 in ((3, 3, 3), (3, 3, 15)):
                    sister_blocks[pt0] = (
                        *build_orthonormal_blocks(all_c, three_orbs, off, u_ci, u_ph, n_mod),
                        tiered_cat,
                    )

        ordered_cats = {k: cat_counts[k] for k in sorted(cat_counts)}

        def _row_sort_key(row_item):
            return (row_item[2], row_item[0])

        special_rows.sort(key=_row_sort_key)
        decisive_out.append(f"DECISIVE: mod {n_mod}: {n3} residues in {len(orbits)} orbits")
        decisive_out.append(f"DECISIVE:     categories: {ordered_cats}")
        decisive_out.append(
            "DECISIVE:     orbits in (a) or (a') (size, leaf k, a point, C's fixed points, category): "
            f"{special_rows}"
        )
        if special_rows:
            lvl_counts = {}
            for row in special_rows:
                lvl_counts[row[4]] = lvl_counts.get(row[4], 0) + 1
            summary_by_level[n_mod] = {k: lvl_counts[k] for k in sorted(lvl_counts)}
        else:
            summary_by_level[n_mod] = []

    decisive_out.append(
        f"DECISIVE: over all levels: the orbits in (a) or (a'), by level: {summary_by_level}"
    )

    if total_orbits != 417 or singleton_d3_zero != 14 or large_dual_prime_checked != 41:
        raise AssertionError(
            f"Unexpected orbit totals: total={total_orbits}, singletons={singleton_d3_zero}, large={large_dual_prime_checked}"
        )
    if exact_closed_all != {"a": 2, "a'": 1, "b": 0, "c": 414}:
        raise AssertionError(f"Unexpected exact 417-orbit classification: {exact_closed_all}")

    max_drift, min_dist = verify_haar_basis_invariance(sister_blocks)

    print(
        "[EXTENSION] Symbolic Z[x,y,z] proof: R^-1 o L = C, sigma = R o L^-1 o R, "
        "{L,R,L^-1,R^-1,X,X^-1} = {L,R,CLC^-1,CRC^-1,C^-1LC,C^-1RC}: PASS"
    )
    print(
        f"[EXTENSION] Complete exact algebraic closure over all {total_orbits} orbits "
        f"(including all 20 in 1201..2400 and all 21 > 2400 up to size 3528 at mod 49; "
        f"{singleton_d3_zero} d3=0 singletons): {exact_closed_all}"
    )
    print(
        f"[EXTENSION] 6-trial Haar U(d) x U(d_3) basis-scrambling check on (3,3,3) and (3,3,15): "
        f"max_drift < 10^-12 ({max_drift < 10 ** (-12)}), min_pair_dist > 1/10 ({min_dist > 1 / 10})"
    )
    for line in decisive_out:
        print(line)


if __name__ == "__main__":
    sys.exit(main())
