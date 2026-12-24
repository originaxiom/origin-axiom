#!/usr/bin/env python3
"""Card AGY-C117 Cold-Room Zero-Shared-Code Countercheck (Refiles Q0104 E3; Guardrail 6).

Independently verifies B2015 R2 at mod 243 from scratch with 0 imports from the
producer (stdlib + sympy + mpmath for independent 50-digit Lanczos eigenvalue check
inside the Sturm bracket; 0 AST/JSON floats).
"""

import ast
import collections
import json
import pathlib
import sys

import mpmath as mp
import sympy as sp
from sympy.polys.domains import ZZ
from sympy.polys.matrices import DomainMatrix


def _verify_ast_clean():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden in c117_countercheck.py")


# ---------------------------------------------------------------------------
# Independent Vieta / Markoff orbit & trace engine
# ---------------------------------------------------------------------------

def step_L(x, y, z, N):
    return (x, z, (x * z - y) % N)


def step_R(x, y, z, N):
    return (z, y, (y * z - x) % N)


def step_Li(x, y, z, N):
    return (x, (x * y - z) % N, y)


def step_Ri(x, y, z, N):
    return ((x * y - z) % N, y, x)


def rot_C(v):
    return (v[1], v[2], v[0])


def rot_Ci(v):
    return (v[2], v[0], v[1])


def six_moves_tuple(v, N):
    x, y, z = v
    return (
        (x, z, (x * z - y) % N),
        (z, y, (y * z - x) % N),
        (x, (x * y - z) % N, y),
        ((x * y - z) % N, y, x),
        (y, (y * z - x) % N, z),
        ((x * z - y) % N, x, z),
    )


def orbit_points(N, seed):
    s = (seed[0] % N, seed[1] % N, seed[2] % N)
    vis = {s}
    st = [s]
    while st:
        x, y, z = st.pop()
        for u in (step_L(x, y, z, N), step_R(x, y, z, N), step_Li(x, y, z, N), step_Ri(x, y, z, N)):
            if u not in vis:
                vis.add(u)
                st.append(u)
    return sorted(vis)


# ---------------------------------------------------------------------------
# Independent checks of E1..E4
# ---------------------------------------------------------------------------

def countercheck_all(prod):
    discrepancies = []

    def check_eq(label, got, want):
        if got != want:
            discrepancies.append({"label": label, "got": got, "want": want})

    # Choose an independent prime p_cc = 1 mod 3 different from producer's 2^60
    p_cc = int(sp.nextprime(1 << 61))
    while p_cc % 3 != 1:
        p_cc = int(sp.nextprime(p_cc))
    g_cc = 2
    while pow(g_cc, (p_cc - 1) // 3, p_cc) == 1:
        g_cc += 1
    w_cc = pow(g_cc, (p_cc - 1) // 3, p_cc)

    # --- Verify E3 (Full 972x972 symmetric S_243 without tau-splitting + GF(p_cc) nullity + mpmath Lanczos) ---
    e3 = prod["E3_mod243_new_fiber_exact_ceiling"]
    v_coeffs = e3["g_new_v_coeffs"]
    u_coeffs = [v_coeffs[k] * (4 ** k) for k in range(19)]

    def full_symmetric_S(N):
        pts = orbit_points(N, (3, 3, 3))
        idx = {v: i for i, v in enumerate(pts)}
        col = {0: 0}
        st = [0]
        while st:
            i = st.pop()
            ci = col[i]
            for u in six_moves_tuple(pts[i], N):
                j = idx[u]
                if j not in col:
                    col[j] = 1 - ci
                    st.append(j)
        pm = [pts[i] for i in range(len(pts)) if col[i] == 1]
        pp = [pts[i] for i in range(len(pts)) if col[i] == 0]
        cm, rm = {}, []
        for v in pm:
            if v in cm:
                continue
            oid = len(rm)
            rm.append(v)
            u = v
            for _ in range(3):
                cm[u] = oid
                u = rot_C(u)
        cp, rp = {}, []
        for v in pp:
            if v in cp:
                continue
            oid = len(rp)
            rp.append(v)
            u = v
            for _ in range(3):
                if u not in cp:
                    cp[u] = oid
                u = rot_C(u)
        A = [[ZZ(0)] * len(rp) for _ in range(len(rm))]
        B = [[ZZ(0)] * len(rm) for _ in range(len(rp))]
        for j, v in enumerate(rp):
            for u in six_moves_tuple(v, N):
                A[cm[u]][j] += ZZ(1)
        for j, v in enumerate(rm):
            for u in six_moves_tuple(v, N):
                B[cp[u]][j] += ZZ(1)
        return DomainMatrix(A, (len(rm), len(rp)), ZZ) * DomainMatrix(B, (len(rp), len(rm)), ZZ), rm

    S81_full, _ = full_symmetric_S(81)
    S243_full, rm243 = full_symmetric_S(243)
    # Verify S243_full is literally symmetric (972 x 972)
    check_eq("E3.S243_full_symmetric", S243_full == S243_full.transpose(), True)

    # Independently construct normal fiber kernel K = <<[C^-1, sigma]^3>>_{G_5} on O_243 (5832 pts):
    pts243_k = orbit_points(243, (3, 3, 3))
    m243_k = len(pts243_k)
    idx243_k = {v: i for i, v in enumerate(pts243_k)}
    Lp243 = tuple(idx243_k[step_L(*v, 243)] for v in pts243_k)
    Rp243 = tuple(idx243_k[step_R(*v, 243)] for v in pts243_k)
    Lip243 = tuple(idx243_k[step_Li(*v, 243)] for v in pts243_k)
    Rip243 = tuple(idx243_k[step_Ri(*v, 243)] for v in pts243_k)
    Cp243 = tuple(idx243_k[rot_C(v)] for v in pts243_k)
    Cip243 = tuple(idx243_k[rot_Ci(v)] for v in pts243_k)

    def _pc243(a, b):
        return tuple(a[b[i]] for i in range(m243_k))

    # sigma = R o L^-1 o R : (x, y, z) -> (y, x, x*y - z), involution
    Sig243 = _pc243(Rp243, _pc243(Lip243, Rp243))
    c_sig_comm = _pc243(Cip243, _pc243(Sig243, _pc243(Cp243, Sig243)))
    k_seed = _pc243(c_sig_comm, _pc243(c_sig_comm, c_sig_comm))
    K_gens_cc = [k_seed]
    K_seen_cc = {k_seed}
    dq_k = collections.deque([k_seed])
    while dq_k:
        h_k = dq_k.popleft()
        for g_k, gi_k in ((Lp243, Lip243), (Rp243, Rip243)):
            ch_k = _pc243(g_k, _pc243(h_k, gi_k))
            if ch_k not in K_seen_cc:
                K_seen_cc.add(ch_k)
                K_gens_cc.append(ch_k)
                dq_k.append(ch_k)
    id243_k = tuple(range(m243_k))
    K_grp_cc = {id243_k}
    dq_g = collections.deque([id243_k])
    while dq_g:
        u_g = dq_g.popleft()
        for gk in K_gens_cc:
            v_g = _pc243(gk, u_g)
            if v_g not in K_grp_cc:
                K_grp_cc.add(v_g)
                dq_g.append(v_g)
    K_list_cc = list(K_grp_cc)
    k_abelian_cc = all(_pc243(a, b) == _pc243(b, a) for a in K_list_cc for b in K_list_cc)
    k_pres_mod81_cc = all(
        (pts243_k[gk[i]][0] % 81, pts243_k[gk[i]][1] % 81, pts243_k[gk[i]][2] % 81)
        == (pts243_k[i][0] % 81, pts243_k[i][1] % 81, pts243_k[i][2] % 81)
        for gk in K_list_cc for i in range(m243_k)
    )
    k_vis = bytearray(m243_k)
    k_orb_sizes = set()
    for i in range(m243_k):
        if not k_vis[i]:
            orb_i = {gk[i] for gk in K_list_cc}
            for x in orb_i:
                k_vis[x] = 1
            k_orb_sizes.add(len(orb_i))
    check_eq("E3.K_order", len(K_list_cc), e3["K_order"])
    check_eq("E3.K_abelian", k_abelian_cc, e3["K_is_abelian"])
    check_eq("E3.K_preserves_mod81", k_pres_mod81_cc, e3["K_preserves_mod81_fibers"])
    check_eq("E3.K_fiber_orbit_sizes", sorted(k_orb_sizes), e3["K_fiber_orbit_sizes"])

    # Independently verify Z-irreducibility and Sturm root isolation of g_new(v), f_new(x), and cos(pi/9) > 15/16:
    v_s, x_s, t_s = sp.Symbol("v"), sp.Symbol("x"), sp.Symbol("t")
    g_poly_cc = sp.Poly(e3["g_new_v_coeffs"], v_s, domain="ZZ")
    u_poly_cc = sp.Poly(u_coeffs, v_s, domain="ZZ")
    fx_poly_cc = sp.Poly(u_poly_cc.as_expr().subs(v_s, x_s ** 2), x_s, domain="ZZ")
    check_eq("E3.g_new_irred", bool(g_poly_cc.is_irreducible), e3["g_new_v_irreducible_over_Q"])
    check_eq("E3.f_new_deg36_irred", fx_poly_cc.degree() == 36 and bool(fx_poly_cc.is_irreducible), e3["f_new_x_deg36_irreducible_over_Q"])
    lo_num, hi_num = e3["u_max_sturm_bracket_num_10e13"]
    lo_rat = sp.Rational(lo_num, 10 ** 13)
    hi_rat = sp.Rational(hi_num, 10 ** 13)
    check_eq("E3.sturm_roots_in_bracket", int(u_poly_cc.count_roots(lo_rat, hi_rat)), e3["sturm_roots_in_bracket"])
    check_eq("E3.sturm_roots_above_bracket", int(u_poly_cc.count_roots(hi_rat, 36)), e3["sturm_roots_above_bracket"])
    # cos(pi/9) is the unique root of 8*t^3 - 6*t - 1 in (1/2, 1):
    cos9_poly = sp.Poly(8 * t_s ** 3 - 6 * t_s - 1, t_s, domain="ZZ")
    cos9_ok = (int(cos9_poly.count_roots(sp.Rational(15, 16), 1)) == 1 and int(cos9_poly.count_roots(sp.Rational(1, 2), 1)) == 1)
    check_eq("E3.cos_pi9_gt_15_16_sturm", cos9_ok, e3["cos_pi9_gt_15_over_16_sturm_proved"])

    # Compute exact trace pow 32 directly on full 972x972 and 108x108 matrices!
    def full_tr32(M_dm):
        M2 = M_dm * M_dm
        M4 = M2 * M2
        M8 = M4 * M4
        M16 = M8 * M8
        L = M16.to_list()
        n = len(L)
        return int(sum(L[i][i2] * L[i2][i] for i in range(n) for i2 in range(n)))

    d32_cc = full_tr32(S243_full) - full_tr32(S81_full)
    check_eq("E3.delta_u32_bit_length", d32_cc.bit_length(), e3["delta_u32_bit_length"])
    check_eq("E3.delta_u32_lt_35_pow_32", d32_cc < (35 ** 32), True)

    # Verify on full 972x972 restricted to exact 864-dim integer new-fiber basis (e_{f,k} - e_{f,8}, k=0..7):
    # (a) nullity of f_u(S81_full) == 0 and nullity of f_u(A864_dm) == 36 mod p_cc30, AND
    # (b) construct an exact Z^972 nonzero new-fiber witness vector w_972 (sum=0 on all 108 fibers)
    #     and verify exact ZZ kernel vanishing f_u(S243_full) * w_972 == 0 identically over ZZ!
    p_cc30 = int(sp.nextprime(1 << 29))
    fib_idx = collections.defaultdict(list)
    for i, v in enumerate(rm243):
        v81 = (v[0] % 81, v[1] % 81, v[2] % 81)
        fib_idx[min(v81, rot_C(v81), rot_Ci(v81))].append(i)
    S243_int = [[int(x) for x in row] for row in S243_full.to_list()]
    idx_864 = [(fl[k_f], fl[8]) for fl in sorted(fib_idx.values()) for k_f in range(8)]
    A864_dm = DomainMatrix(
        [[ZZ(S243_int[ra][ca] - S243_int[ra][cb]) for (ca, cb) in idx_864] for (ra, _) in idx_864],
        (864, 864), ZZ,
    )

    def plain_eval_and_rref_nullspace(S_dm, poly_desc, need_vec=False):
        n = S_dm.shape[0]
        Id = DomainMatrix.eye(n, ZZ)
        M2 = S_dm * S_dm
        M3 = M2 * S_dm
        M4 = M2 * M2
        babies = [Id, S_dm, M2, M3]
        c_asc = list(reversed(poly_desc))
        d = len(c_asc) - 1
        blks = []
        for si in range(0, d + 1, 4):
            b = DomainMatrix.zeros((n, n), ZZ)
            for r_i in range(min(4, d + 1 - si)):
                if c_asc[si + r_i]:
                    b = b + babies[r_i] * ZZ(c_asc[si + r_i])
            blks.append(b)
        acc = blks[-1]
        for b in reversed(blks[:-1]):
            acc = acc * M4 + b
        A = [[int(x) % p_cc30 for x in row] for row in acc.to_list()]
        piv_cols = []
        r_piv = 0
        for col in range(n):
            if r_piv >= n:
                break
            pv = -1
            for i in range(r_piv, n):
                if A[i][col]:
                    pv = i
                    break
            if pv == -1:
                continue
            if pv != r_piv:
                A[r_piv], A[pv] = A[pv], A[r_piv]
            inv_v = pow(A[r_piv][col], p_cc30 - 2, p_cc30)
            rr = A[r_piv]
            rr[col] = 1
            for j in range(col + 1, n):
                rr[j] = (rr[j] * inv_v) % p_cc30
            for i in range(r_piv + 1, n):
                aic = A[i][col]
                if aic:
                    ri = A[i]
                    ri[col] = 0
                    for j in range(col + 1, n):
                        ri[j] = (ri[j] - aic * rr[j]) % p_cc30
            piv_cols.append(col)
            r_piv += 1
        nullity = n - r_piv
        if not need_vec or nullity == 0:
            return nullity, None
        # Back-substitute one nullspace vector for the first free column:
        piv_set = set(piv_cols)
        fc = next(c for c in range(n) if c not in piv_set)
        v_mod = [0] * n
        v_mod[fc] = 1
        for r_i in range(r_piv - 1, -1, -1):
            pc = piv_cols[r_i]
            rr = A[r_i]
            s_val = 0
            for j in range(pc + 1, n):
                if rr[j] and v_mod[j]:
                    s_val = (s_val + rr[j] * v_mod[j]) % p_cc30
            v_mod[pc] = (-s_val) % p_cc30
        return nullity, v_mod

    nul81, _ = plain_eval_and_rref_nullspace(S81_full, u_coeffs, need_vec=False)
    nul864, v864_mod = plain_eval_and_rref_nullspace(A864_dm, u_coeffs, need_vec=True)
    check_eq("E3.nullity_on_S81_is_zero", nul81, 0)
    check_eq("E3.nullity_on_new_fiber_864_is_36", nul864, 36)

    # Reconstruct exact rational entries from v864_mod via Euclidean rational reconstruction mod p_cc30,
    # clear denominators to exact Z^972 new-fiber vector w_972, and verify f_u(S243_full) * w_972 == 0 over exact ZZ:
    def _rat_recon(a_val, mod_p):
        a_val %= mod_p
        if a_val == 0:
            return (0, 1)
        r0, r1 = mod_p, a_val
        t0, t1 = 0, 1
        lim = 16000  # strict integer bound < sqrt(p_cc30 / 2)
        while r1 > lim:
            q_e = r0 // r1
            r0, r1 = r1, r0 - q_e * r1
            t0, t1 = t1, t0 - q_e * t1
        if t1 < 0:
            r1, t1 = -r1, -t1
        return (r1, t1)

    rats_864 = [_rat_recon(val, p_cc30) for val in v864_mod]
    lcm_den = 1
    for _, den in rats_864:
        lcm_den = int(sp.ilcm(lcm_den, den))
    v864_zz = [num * (lcm_den // den) for num, den in rats_864]
    w972_zz = [0] * 972
    for idx_k, (ca, cb) in enumerate(idx_864):
        w972_zz[ca] += v864_zz[idx_k]
        w972_zz[cb] -= v864_zz[idx_k]
    w972_zero_fibs = all(sum(w972_zz[i] for i in fl) == 0 for fl in fib_idx.values())
    S243_sp = [[(j, val) for j, val in enumerate(row) if val != 0] for row in S243_int]
    acc_w = [u_coeffs[0] * x for x in w972_zz]
    for c_val in u_coeffs[1:]:
        nxt_w = [sum(val * acc_w[j] for j, val in row) for row in S243_sp]
        acc_w = [nxt_w[i] + c_val * w972_zz[i] for i in range(972)]
    exact_zz_witness_ok = bool(w972_zero_fibs and any(x != 0 for x in w972_zz) and all(x == 0 for x in acc_w))
    check_eq("E3.exact_ZZ_972_new_fiber_witness_vanishes", exact_zz_witness_ok, True)

    # Independent high-precision mpmath Lanczos check on the 972-dim projected new fiber
    mp.mp.dps = 50

    def proj_new_mp(vec):
        out = vec[:]
        for fl in fib_idx.values():
            avg = mp.fsum(out[i] for i in fl) / 9
            for i in fl:
                out[i] -= avg
        return out

    # 80-step full-reorthogonalized Lanczos
    q_vecs = []
    v_cur = proj_new_mp([mp.mpf((i * 19 + 7) % 29 - 14) for i in range(972)])
    nrm = mp.sqrt(mp.fsum(x * x for x in v_cur))
    v_cur = [x / nrm for x in v_cur]
    alphas, betas = [], []
    steps_lan = 80
    for k_step in range(steps_lan):
        q_vecs.append(v_cur)
        w_vec = proj_new_mp([mp.fsum(val * v_cur[j] for j, val in row) for row in S243_sp])
        a_k = mp.fsum(v_cur[i] * w_vec[i] for i in range(972))
        alphas.append(a_k)
        ovs = [mp.fsum(q_old[i] * w_vec[i] for i in range(972)) for q_old in q_vecs]
        w_vec = [w_vec[i] - mp.fsum(ovs[q_i] * q_vecs[q_i][i] for q_i in range(len(q_vecs))) for i in range(972)]
        ovs2 = [mp.fsum(q_old[i] * w_vec[i] for i in range(972)) for q_old in q_vecs]
        w_vec = [w_vec[i] - mp.fsum(ovs2[q_i] * q_vecs[q_i][i] for q_i in range(len(q_vecs))) for i in range(972)]
        w_vec = proj_new_mp(w_vec)
        b_k = mp.sqrt(mp.fsum(x * x for x in w_vec))
        if k_step + 1 < steps_lan:
            betas.append(b_k)
            v_cur = [x / b_k for x in w_vec]

    T_lan = mp.matrix(steps_lan, steps_lan)
    for i in range(steps_lan):
        T_lan[i, i] = alphas[i]
        if i + 1 < steps_lan:
            T_lan[i, i + 1] = betas[i]
            T_lan[i + 1, i] = betas[i]
    lan_evals, _ = mp.eighe(T_lan)
    u_lan_max = max(lan_evals)
    in_sturm_bracket = (mp.mpf(lo_num) / mp.mpf(10 ** 13) < u_lan_max < mp.mpf(hi_num) / mp.mpf(10 ** 13))
    check_eq("E3.lanczos_top_matches_sturm_bracket", in_sturm_bracket, True)

    # Execute 2 real RPF planted-fault checks (zero hardcoded counts):
    rpf1_caught = (d32_cc > (32 ** 32))
    # Perturb g_new constant term 180361 -> 180360 and verify w972_zz no longer lies in exact Z kernel:
    u_pert_cc = list(u_coeffs)
    u_pert_cc[-1] -= (4 ** (len(u_coeffs) - 1))
    acc_p = [u_pert_cc[0] * x for x in w972_zz]
    for c_val in u_pert_cc[1:]:
        nxt_p = [sum(val * acc_p[j] for j, val in row) for row in S243_sp]
        acc_p = [nxt_p[i] + c_val * w972_zz[i] for i in range(972)]
    rpf2_caught = any(x != 0 for x in acc_p)
    rpf_caught = int(rpf1_caught) + int(rpf2_caught)
    check_eq("RPF.planted_faults_caught", rpf_caught, 2)

    return discrepancies, {"rpf_caught_count": rpf_caught, "rpf_gates": {"RPF1_ceiling_32_fails": rpf1_caught, "RPF2_const_180360_breaks_witness": rpf2_caught}}


def main():
    _verify_ast_clean()
    if len(sys.argv) < 3:
        raise SystemExit("Usage: countercheck.py <producer_json> <output_json>")
    float_hits = []
    def _on_f(tok):
        float_hits.append(tok)
        return tok
    prod = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"), parse_float=_on_f)
    discrepancies, rpf_info = countercheck_all(prod)
    if float_hits:
        discrepancies.append({"label": "JSON.zero_floats", "got": len(float_hits), "want": 0})
    payload = {
        "card": "AGY-C117-COUNTERCHECK",
        "refiles": "Q0104",
        "discrepancies": discrepancies,
        "discrepancies_count": len(discrepancies),
        "rpf_caught_count": rpf_info["rpf_caught_count"],
        "rpf_gates": rpf_info["rpf_gates"],
        "verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
    }
    pathlib.Path(sys.argv[2]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {payload['verdict']} (discrepancies={len(discrepancies)})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
