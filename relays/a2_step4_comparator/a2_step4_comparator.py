#!/usr/bin/env python3
"""
Fair Topology-First Root Comparator (A2-STEP4-COMPARATOR, Roadmap Step 4, 0 of 19).
Compares m004, m015 (knot 5_2), m016 (Lehmer twin), s447, m003 (control), plus
peer H1=Z 2T/248-lock census manifolds (m266, s136, s560, s850) and m207 = -(LR)^2,
under ONE IDENTICAL intrinsic topological, geometric, and representation pipeline.

No fibration assumed. No Frame C. Zero physics fitting. Strictly 0 of 19.
"""
import collections
import hashlib
import itertools
import json
import math
import pathlib
import time
import numpy as np
import sympy as sp

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
PROJ_PATH = REPO / "relays/a2_m81_frozen_census_refiles/a2_frozen_census_1199_proj.json"


# =============================================================================
# 1. EXACT TOPOLOGY & ALEXANDER / MAHLER / FIBREDNESS INDICATORS
# =============================================================================

def fox_alexander(m):
    gens = m["generators"]
    rels = m["relators"]
    ng = len(gens)
    gidx = {g: i for i, g in enumerate(gens)}
    if m["h1_torsion"]:
        return {"H1": m["homology"], "alex_coeffs": None, "degree": None, "monic": None, "mahler": None}
    def abel(w):
        v = [0] * ng
        for ch in w:
            if ch.islower(): v[gidx[ch]] += 1
            else: v[gidx[ch.lower()]] -= 1
        return v
    E = sp.Matrix([abel(r) for r in rels])
    ns = E.nullspace()
    if len(ns) != 1:
        return {"H1": m["homology"], "alex_coeffs": None, "degree": None, "monic": None, "mahler": None}
    vec = ns[0]
    lcm_d = 1
    for x in vec: lcm_d = sp.ilcm(lcm_d, x.q)
    iv = [int(x * lcm_d) for x in vec]
    g_all = 0
    for x in iv: g_all = math.gcd(g_all, abs(x))
    e = [x // g_all for x in iv]
    J_rows = []
    for r in rels:
        derivs = [{} for _ in range(ng)]
        p = 0
        for ch in r:
            if ch.islower(): k = gidx[ch]; derivs[k][p] = derivs[k].get(p, 0) + 1; p += e[k]
            else: k = gidx[ch.lower()]; p -= e[k]; derivs[k][p] = derivs[k].get(p, 0) - 1
        J_rows.append(derivs)
    k0 = next(k for k in range(ng) if e[k] != 0)
    cols = [k for k in range(ng) if k != k0]
    def dmul(d1, d2):
        o = {}
        for p1, c1 in d1.items():
            for p2, c2 in d2.items(): o[p1+p2] = o.get(p1+p2, 0) + c1*c2
        return {p: c for p, c in o.items() if c != 0}
    def dsub(d1, d2):
        o = dict(d1)
        for p, c in d2.items(): o[p] = o.get(p, 0) - c
        return {p: c for p, c in o.items() if c != 0}
    if ng == 2:
        md = J_rows[0][cols[0]]
    elif ng == 3 and len(rels) == 2:
        md = dsub(dmul(J_rows[0][cols[0]], J_rows[1][cols[1]]), dmul(J_rows[0][cols[1]], J_rows[1][cols[0]]))
    else:
        return {"H1": m["homology"], "alex_coeffs": None, "degree": None, "monic": None, "mahler": None}
    t = sp.Symbol("t")
    min_p = min(md)
    mpoly = sp.Poly(sum(c * (t**(p - min_p)) for p, c in md.items()), t, domain=sp.ZZ)
    ek = abs(e[k0])
    dpoly = sp.Poly(sum(t**j for j in range(ek)), t, domain=sp.ZZ)
    qp, rp = sp.div(mpoly, dpoly, domain=sp.ZZ)
    assert rp.is_zero
    terms = sorted(qp.terms())
    sh = terms[0][0][0]
    coeffs = [0] * (terms[-1][0][0] - sh + 1)
    for (pw,), c in terms: coeffs[pw - sh] = int(c)
    if sum(coeffs) == -1: coeffs = [-c for c in coeffs]
    monic = (abs(coeffs[0]) == 1 and abs(coeffs[-1]) == 1)
    deg = len(coeffs) - 1
    if deg == 0:
        mahler = 1.0
    else:
        roots = np.roots(coeffs[::-1])
        mahler = float(abs(coeffs[-1])) * float(np.prod([abs(r) for r in roots if abs(r) > 1.0 + 1e-12]))
    return {
        "H1": m["homology"], "alex_coeffs": coeffs,
        "degree": deg, "monic": monic, "mahler": round(mahler, 8),
    }


# =============================================================================
# 2. EXACT HYPERBOLIC GEOMETRY & AMPHICHIRALITY FROM GLUING_RECT
# =============================================================================

_GL16 = np.polynomial.legendre.leggauss(16)

def lobachevsky(x):
    if x < 0: return -lobachevsky(-x)
    x = x % math.pi
    if x > math.pi / 2.0: return -lobachevsky(math.pi - x)
    if x < 1e-15: return 0.0
    nodes, weights = _GL16
    t = 0.5 * x * (nodes + 1.0)
    val = float(np.sum(weights * (-np.log(np.sin(t) / t))) * (0.5 * x))
    return -x * math.log(2.0 * x) + x + val


def bloch_wigner(z):
    # D(z) = Im(Li_2(z)) + arg(1-z)*ln|z| = Lambda(arg z) + Lambda(arg(1/(1-z))) + Lambda(arg((z-1)/z))
    a1 = math.atan2(z.imag, z.real)
    a2 = math.atan2((1.0 / (1.0 - z)).imag, (1.0 / (1.0 - z)).real)
    a3 = math.atan2(((z - 1.0) / z).imag, ((z - 1.0) / z).real)
    return lobachevsky(a1) + lobachevsky(a2) + lobachevsky(a3)


def solve_shapes_and_chirality(m):
    T = m["tetrahedra"]
    rect = m["gluing_rect"]
    rhs_list = [0.0 if row[2] == 1 else math.pi for row in rect]
    A = np.array([row[0] for row in rect], dtype=np.float64)
    B = np.array([row[1] for row in rect], dtype=np.float64)
    target_im = np.array(rhs_list)

    seeds = [
        np.full(T, 0.5 + 0.8660254037844386j),
        np.full(T, 0.0 + 1.0j),
        np.full(T, 0.25 + 0.7j),
        np.full(T, 0.75 + 0.7j),
        np.full(T, -0.3 + 0.9j),
        np.full(T, 1.3 + 0.9j),
        np.full(T, 0.5 + 0.35j),
        np.exp(1j * np.linspace(0.5, 1.5, T)) * (0.85 + 0.25j),
        np.exp(1j * np.linspace(1.6, 0.6, T)) * (0.75 + 0.35j),
        np.array([0.4 + 0.9j if k % 2 == 0 else 0.7 + 0.6j for k in range(T)]),
        np.array([0.2 + 0.7j + 0.1j * ((k % 3) - 1) for k in range(T)]),
        np.array([0.8 + 0.5j if k % 3 == 0 else (0.1 + 0.9j if k % 3 == 1 else 0.5 + 1.3j) for k in range(T)]),
    ]
    for s_idx in range(128):
        rng = np.random.default_rng(s_idx)
        seeds.append(rng.uniform(-0.8, 1.8, T) + 1j * rng.uniform(0.2, 1.8, T))
    best_z = None; best_vol = None; best_res = 1e9
    for idx_s, z_init in enumerate(seeds):
        if idx_s >= 12 and best_z is not None and all(zk.imag > 0 for zk in best_z):
            break
        u = np.log(z_init); lam = 1e-6 if idx_s >= 12 else 1e-4
        for _ in range(250 if idx_s >= 12 else 100):
            z = np.exp(u)
            if np.any(np.abs(z - 1.0) < 1e-10) or np.any(np.abs(z) > 1e6): break
            F = A @ u + B @ np.log(1.0 - z)
            dF = F.real + 1j * (((F.imag - target_im + math.pi) % (2.0 * math.pi)) - math.pi)
            res = float(np.linalg.norm(dF))
            if res < 1e-11:
                pos = all(zk.imag > 0 for zk in z)
                vol = sum(bloch_wigner(zk) for zk in z)
                if vol > 0.5 and (best_vol is None or (pos and (not all(zk.imag > 0 for zk in best_z) or vol > best_vol - 1e-7))):
                    best_vol = vol; best_z = z; best_res = res
                break
            J = A - B * (z / (1.0 - z))[None, :]
            step = -np.linalg.solve(J.conj().T @ J + lam * np.eye(T), J.conj().T @ dF)
            sn = float(np.linalg.norm(step))
            if sn > 0.6: step *= 0.6 / sn
            uc = u + step; zc = np.exp(uc)
            if np.any(np.abs(zc - 1.0) < 1e-10): lam *= 10.0; continue
            Fc = A @ uc + B @ np.log(1.0 - zc)
            dFc = Fc.real + 1j * (((Fc.imag - target_im + math.pi) % (2.0 * math.pi)) - math.pi)
            if float(np.linalg.norm(dFc)) < res: u = uc; lam = max(lam * 0.3, 1e-12)
            else:
                lam *= 5.0
                if lam > 1e6: break

    # Check shape mirror symmetry: orientation reversal sends z -> conj(z)^{-1}, S3 orbit {z, 1/(1-z), (z-1)/z}
    def s3_orb(z): return [z, 1.0/(1.0 - z), (z - 1.0)/z]
    # Sum of dilogarithm real/imag check + greedy minimal S3-orbit distance between {z_j} and {1/conj(z_j)}
    shape_mirror_dist = None
    if best_z is not None:
        z_mir = [1.0 / np.conj(zk) for zk in best_z]
        orbs_a = [s3_orb(zk) for zk in best_z]
        orbs_b = [s3_orb(zk) for zk in z_mir]
        if T <= 6:
            best_d = 1e9
            for perm in itertools.permutations(range(T)):
                d_cur = max(min(abs(za - zb) for za in orbs_a[i] for zb in orbs_b[perm[i]]) for i in range(T))
                if d_cur < best_d: best_d = d_cur
            shape_mirror_dist = best_d

    return {
        "volume": round(best_vol, 8) if best_vol is not None else None,
        "gluing_res": float(f"{best_res:.2e}"),
        "all_pos_tets": bool(all(zk.imag > 0 for zk in best_z)) if best_z is not None else None,
        "shape_mirror_dist": round(shape_mirror_dist, 10) if shape_mirror_dist is not None else None,
        "shapes_re_im": [[round(float(zk.real), 6), round(float(zk.imag), 6)] for zk in best_z] if best_z is not None else None,
    }


# =============================================================================
# 3. FINITE & COMPLEX REPRESENTATION TOWER (D_5, BD_5, 2T, A_5, PSL(2,7)) + TWISTED 2T REIDEMEISTER TORSION
# =============================================================================

def eval_word(w, ops):
    # w string, ops maps lower -> (M, Mi)
    res = None
    for ch in w:
        M = ops[ch.lower()][0 if ch.islower() else 1]
        res = M if res is None else (res @ M)
    return res


def build_bd5():
    order = 20
    mul = [[0] * order for _ in range(order)]
    for s1 in (0, 1):
        for k1 in range(10):
            i = 10 * s1 + k1
            for s2 in (0, 1):
                for k2 in range(10):
                    j = 10 * s2 + k2
                    if s1 == 0 and s2 == 0: val = (k1 + k2) % 10
                    elif s1 == 0 and s2 == 1: val = 10 + (k2 - k1) % 10
                    elif s1 == 1 and s2 == 0: val = 10 + (k1 + k2) % 10
                    else: val = (5 + k2 - k1) % 10
                    mul[i][j] = val
    inv = [0] * order
    for i in range(order):
        for j in range(order):
            if mul[i][j] == 0: inv[i] = j; break
    return order, mul, inv


def count_finite_quotients(m):
    from relays.a2_l_b2_b3_followups.a2_l_b2_b3 import build_group, compute_aut_group_fast, generates_group
    gens = m["generators"]; rels = m["relators"]
    mer, lon = m["meridian"], m["longitude"]
    ng = len(gens); gidx = {g: i for i, g in enumerate(gens)}

    def parse_w(w):
        return [(gidx[ch.lower()], not ch.islower()) for ch in w]
    prels = [parse_w(r) for r in rels]
    pmer = parse_w(mer); plon = parse_w(lon)

    res = {}
    for gname in ("D5", "BD5", "2T", "A5", "PSL(2,7)"):
        if gname == "BD5":
            order, mul, inv = build_bd5()
        else:
            order, mul, inv = build_group(gname)
        if ng == 2 or gname in ("D5", "BD5", "2T"):
            # Count surjections cleanly up to Aut(G) or conjugation
            # For 2-gen: exhaustive on (g0, g1) or modulo Aut if A5/PSL(2,7)
            if ng == 2 and gname in ("A5", "PSL(2,7)"):
                auts = compute_aut_group_fast(order, mul)
                # Iterate over conjugacy class reps for g0!
                conj_reps = []
                seen_c = [False] * order
                for x in range(1, order):
                    if not seen_c[x]:
                        cls_sz = 0
                        for h in range(order):
                            y = mul[mul[h][x]][inv[h]]
                            if not seen_c[y]: seen_c[y] = True; cls_sz += 1
                        conj_reps.append((x, cls_sz))
                cnt_surj = 0
                for g0, csz in conj_reps:
                    for g1 in range(1, order):
                        ops = [(g0, inv[g0]), (g1, inv[g1])]
                        ok_r = True
                        for pr in prels:
                            cur = 0
                            for gi, is_i in pr:
                                cur = mul[cur][ops[gi][1 if is_i else 0]]
                            if cur != 0: ok_r = False; break
                        if ok_r and generates_group((g0, g1), order, mul):
                            cnt_surj += csz
                res[gname + "_surjs"] = cnt_surj
                res[gname + "_aut_orbits"] = cnt_surj // len(auts)
            elif ng <= 3:
                auts = compute_aut_group_fast(order, mul)
                cnt_surj = 0
                if ng == 2:
                    conj_reps = []
                    seen_c = [False] * order
                    for x in range(1, order):
                        if not seen_c[x]:
                            cls_sz = 0
                            for h in range(order):
                                y = mul[mul[h][x]][inv[h]]
                                if not seen_c[y]: seen_c[y] = True; cls_sz += 1
                            conj_reps.append((x, cls_sz))
                    for g0, csz in conj_reps:
                        for g1 in range(1, order):
                            ops = [(g0, inv[g0]), (g1, inv[g1])]
                            if all(
                                (lambda pr: (
                                    (cur := 0) or True) and all((cur := mul[cur][ops[gi][1 if ii else 0]]) is not None for gi, ii in pr) and cur == 0
                                )(pr) for pr in prels
                            ):
                                pass
                    # Simple clean loop
                    for g0, csz in conj_reps:
                        for g1 in range(order):
                            ops = [(g0, inv[g0]), (g1, inv[g1])]
                            ok_r = True
                            for pr in prels:
                                cur = 0
                                for gi, ii in pr: cur = mul[cur][ops[gi][1 if ii else 0]]
                                if cur != 0: ok_r = False; break
                            if ok_r and generates_group((g0, g1), order, mul):
                                cnt_surj += csz
                else:
                    for tup in itertools.product(range(order), repeat=3):
                        ops = [(x, inv[x]) for x in tup]
                        ok_r = True
                        for pr in prels:
                            cur = 0
                            for gi, ii in pr: cur = mul[cur][ops[gi][1 if ii else 0]]
                            if cur != 0: ok_r = False; break
                        if ok_r and generates_group(tup, order, mul):
                            cnt_surj += 1
                res[gname + "_surjs"] = cnt_surj
                res[gname + "_aut_orbits"] = cnt_surj // len(auts)
        else:
            res[gname + "_surjs"] = None
            res[gname + "_aut_orbits"] = None
    return res


def analyze_2t_complex_reps(m):
    # Lift 2T = SL(2, F_3) into the exact 2D binary tetrahedral subgroup of SL(2, C)
    # Canonical generators in SL(2, C) (Hurwitz quaternions -> 2x2 unitaries of order 4, 6):
    # Wait: even simpler! 2T has TWO faithful conjugate 2D irreps in SU(2) < SL(2, C),
    # generated by i = [[i, 0], [0, -i]], j = [[0, 1], [-1, 0]], w = (1 + i + j + k)/2!
    # Map SL(2, F_3) to Hurwitz quaternion basis or just represent SU(2) matrices explicitly!
    I2 = np.eye(2, dtype=np.complex128)
    qi = np.array([[1j, 0], [0, -1j]], dtype=np.complex128)
    qj = np.array([[0, 1.0], [-1.0, 0]], dtype=np.complex128)
    qk = np.array([[0, 1j], [1j, 0]], dtype=np.complex128)
    w_q = 0.5 * (-I2 + qi + qj + qk)  # order 3! tr = -1!
    # Check isomorphism with 2T: S = qi, T_w = w_q -> check subgroup size 24!
    def mat_key(M): return tuple(round(float(x.real), 6) + 1j * round(float(x.imag), 6) for x in M.ravel())
    # Generate all 24 SU(2) 2T matrices
    mats = [I2]; seen = {mat_key(I2)}; dq = collections.deque([I2])
    while dq:
        u = dq.popleft()
        for g in (qi, qj, w_q):
            for nxt in (u @ g, g @ u):
                k = mat_key(nxt)
                if k not in seen: seen.add(k); mats.append(nxt); dq.append(nxt)
    assert len(mats) == 24
    idx_m = {mat_key(M): i for i, M in enumerate(mats)}
    inv_m = [idx_m[mat_key(M.conj().T)] for M in mats]
    mul_m = [[idx_m[mat_key(mats[i] @ mats[j])] for j in range(24)] for i in range(24)]

    gens = m["generators"]; rels = m["relators"]
    ng = len(gens); gidx = {g: i for i, g in enumerate(gens)}
    prels = [[(gidx[ch.lower()], not ch.islower()) for ch in r] for r in rels]
    pmer = [(gidx[ch.lower()], not ch.islower()) for ch in m["meridian"]]
    plon = [(gidx[ch.lower()], not ch.islower()) for ch in m["longitude"]]

    def eval_idx(pw, ops):
        cur = 0
        for gi, ii in pw: cur = mul_m[cur][ops[gi][1 if ii else 0]]
        return cur

    from relays.a2_l_b2_b3_followups.a2_l_b2_b3 import generates_group
    # Find all Aut-orbits of 2T surjections and compute twisted Fox Jacobian det + peripheral traces!
    reps_found = []
    seen_op = set()
    for tup in itertools.product(range(24), repeat=ng):
        if tup in seen_op: continue
        ops = [(x, inv_m[x]) for x in tup]
        if not all(eval_idx(pr, ops) == 0 for pr in prels): continue
        if not generates_group(tup, 24, mul_m): continue
        # Canonicalize modulo conjugation in 2T (and mark conjugacy class!)
        orbit = {tuple(mul_m[mul_m[h][x]][inv_m[h]] for x in tup) for h in range(24)}
        seen_op.update(orbit)
        m_el = eval_idx(pmer, ops); l_el = eval_idx(plon, ops)
        tr_m = round(float(np.trace(mats[m_el]).real), 6)
        tr_l = round(float(np.trace(mats[l_el]).real), 6)

        # Twisted Reidemeister torsion numerator via 2x2 Fox Jacobian evaluated at SU(2) 2T rep:
        # Build (ng-1)*2 x (ng*2) block Fox matrix Phi(d r_i / d g_j)
        def mat_fox(r_str):
            blocks = [np.zeros((2, 2), dtype=np.complex128) for _ in range(ng)]
            cur_M = I2.copy()
            for ch in r_str:
                gi = gidx[ch.lower()]; M_g = mats[tup[gi]]
                if ch.islower():
                    blocks[gi] += cur_M
                    cur_M = cur_M @ M_g
                else:
                    cur_M = cur_M @ M_g.conj().T
                    blocks[gi] -= cur_M
            return blocks
        F_blocks = [mat_fox(r) for r in rels]
        # Delete the first generator column with det(M_g - I) != 0, take |det(Phi_sub)| / |det(M_g - I)|
        tau_rho = None
        if len(rels) == ng - 1:
            for del_k in range(ng):
                gk_det = abs(np.linalg.det(mats[tup[del_k]] - I2))
                if gk_det > 1e-8:
                    cols = [j for j in range(ng) if j != del_k]
                    big_M = np.block([[F_blocks[r][c] for c in cols] for r in range(ng - 1)])
                    tau_rho = abs(np.linalg.det(big_M)) / gk_det
                    break
        reps_found.append({
            "tr_mer": tr_m, "tr_lon": tr_l,
            "twisted_torsion_tau": round(float(tau_rho), 6) if tau_rho is not None else None,
        })
    return {"n_conj_classes_2T": len(reps_found), "classes": reps_found}


def main():
    t0 = time.time()
    proj = {m["name"]: m for m in json.loads(PROJ_PATH.read_text())["manifolds"]}
    targets = ["m004", "m015", "m016", "s447", "m003", "m207", "m266", "s136", "s560", "s850"]
    results = []
    for nm in targets:
        m = proj[nm]
        top = fox_alexander(m)
        geom = solve_shapes_and_chirality(m)
        reps = count_finite_quotients(m)
        tw2t = analyze_2t_complex_reps(m)
        rec = {
            "name": nm, "tets": m["tetrahedra"], "ngens": len(m["generators"]),
            "topology": top, "geometry": geom, "quotients": reps, "twisted_2T": tw2t,
        }
        results.append(rec)
        vstr = f"{geom['volume']:.6f}" if geom["volume"] is not None else "None"
        print(
            f"  {nm:5s} tets={m['tetrahedra']} H1={top['H1']:13s} deg={str(top['degree']):3s} monic={str(top['monic']):5s} "
            f"M={str(top['mahler']):9s} Vol={vstr:9s} mir_d={geom['shape_mirror_dist']} "
            f"D5={reps['D5_aut_orbits']} BD5={reps['BD5_aut_orbits']} "
            f"2T_orb={reps['2T_aut_orbits']} PSL27_orb={reps['PSL(2,7)_aut_orbits']} "
            f"tau2T={[c['twisted_torsion_tau'] for c in tw2t['classes']]} "
            f"trM={[c['tr_mer'] for c in tw2t['classes']]}",
            flush=True,
        )

    out = {
        "pack": "A2-STEP4-COMPARATOR",
        "firewall": "0 of 19",
        "manifolds": results,
        "seconds": round(time.time() - t0, 2),
    }
    out_bytes = (json.dumps(out, indent=2, sort_keys=True) + "\n").encode("utf-8")
    (HERE / "step4_comparator_out.json").write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    (HERE / "OUTPUT_SHA256.txt").write_text(f"{sha}  step4_comparator_out.json\n")

    src = {
        "seat": "agy-002",
        "script": "relays/a2_step4_comparator/a2_step4_comparator.py",
        "report": "relays/a2_step4_comparator/REPORT_STEP4_COMPARATOR.md",
    }
    plate = {
        "format": "plate-data/1",
        "x": {"label": "hyperbolic volume Vol(M)"},
        "y": {"label": "Alexander Mahler measure M(Delta_M) on H_1 = Z manifolds"},
        "series": [
            {
                "name": "volume vs Mahler measure (indexed comparator roots)",
                "points": [[r["geometry"]["volume"], r["topology"]["mahler"]] for r in results if r["topology"]["mahler"] is not None],
            },
        ],
        "source": src,
        "note": "Intrinsic hyperbolic volume vs Alexander Mahler measure across the Step 4 H_1=Z comparator family (m004, m015, m016, s447, m266, s136, s560, s850).",
    }
    (HERE / "step4_vol_vs_mahler_plate.json").write_text(json.dumps(plate, indent=2) + "\n")
    print(f"DONE STEP4 COMPARATOR in {time.time() - t0:.2f}s (sha={sha[:16]})")


if __name__ == "__main__":
    main()
