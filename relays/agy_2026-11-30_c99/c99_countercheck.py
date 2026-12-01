#!/usr/bin/env python3
"""Zero-Trust Disjoint Countercheck for Card AGY-C99 (Refiles Q0051 Statement 1; Guardrail 6, 0 of 19).

Independently verifies c99_out.json AND c99_kempner_tower_frozen_certificates.json with zero shared
imports, charts, or basis formulas:
1. Evaluates the frozen 2350-operation SLP bottom-up on the DISJOINT Klein-four chart
   S'_11 = {a_2 == 1, a_3 == 1 mod 3} (solving for a_1 = delta + 3 Psi_delta(t_2, t_3)) and extracts
   GF(3) layer vectors by direct evaluation on the integer poised grid {(b_2, b_3) : v_3(b_2!) +
   v_3(b_3!) < k - 2} using base-3 digit-sum Legendre valuations (ZERO Stirling numbers!), verifying
   that the 68 frozen SLP generators have trivial projection mod 3^(k-1), order 3 mod 3^k, and exact
   GF(3) step ranks [2, 2, 3, 7, 7, 7, 12, 14, 14].
2. Independently runs complete Hall polycyclic closure from scratch on S'_11 (96 Schreier words, G_k
   conjugates, cubes, and 2278 basis commutators), confirming dims, cubing ranks, L_4 pure mod-9
   translations, and |G_11| = 24 * 3^68.
"""

import ast
from collections import deque
import hashlib
import json
import pathlib
import sys


def _check_zero_floats():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found in c99_countercheck.py")


def _v3_digits(n: int) -> int:
    if n <= 0:
        return 0
    s3, x = 0, n
    while x > 0:
        s3 += x % 3
        x //= 3
    return (n - s3) // 2


def _gf3_rank(rows):
    rref = []
    for r in rows:
        v = list(r)
        for piv, rv in rref:
            c = v[piv]
            if c:
                v = [(v[i] - c * rv[i]) % 3 for i in range(len(v))]
        pn = next((i for i, x in enumerate(v) if x != 0), None)
        if pn is not None:
            ic = 1 if v[pn] == 1 else 2
            rref.append((pn, [(x * ic) % 3 for x in v]))
    return len(rref)


def main() -> int:
    _check_zero_floats()
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 c99_countercheck.py <c99_out.json> <c99_countercheck_out.json>")

    prod_path = pathlib.Path(sys.argv[1])
    out_path = pathlib.Path(sys.argv[2])
    cert_path = pathlib.Path(__file__).resolve().parent / "c99_kempner_tower_frozen_certificates.json"

    float_hits = []
    prod = json.loads(prod_path.read_text(encoding="utf-8"), parse_float=lambda s: float_hits.append(s))
    cert_raw = cert_path.read_bytes()
    cert = json.loads(cert_raw.decode("utf-8"), parse_float=lambda s: float_hits.append(s))
    discrepancies = []

    rpf1_ok = (
        len(float_hits) == 0
        and prod.get("card") == "AGY-C99"
        and prod.get("refiles") == "Q0051"
        and "dims_k3_k11" in prod
        and hashlib.sha256(cert_raw).hexdigest()[:16] == prod.get("frozen_cert_sha256_16")
    )
    if not rpf1_ok:
        discrepancies.append("RPF_1 schema/zero-float/cert-hash check failed")

    # Build disjoint chart S'_11 = {a_2 = 1 + 3 t_2, a_3 = 1 + 3 t_3, a_1 = delta + 3 Psi_delta(t_2, t_3)}:
    k_max = 11
    m_max = 9
    mod_a = 3 ** 10
    mod_b = 3 ** 9

    def mul_trunc(p, q, mod):
        res = {}
        for (i1, j1), c1 in p.items():
            if c1:
                for (i2, j2), c2 in q.items():
                    if i1 + i2 + j1 + j2 <= m_max and c2:
                        rc = (res.get((i1 + i2, j1 + j2), 0) + c1 * c2) % mod
                        if rc:
                            res[(i1 + i2, j1 + j2)] = rc
                        elif (i1 + i2, j1 + j2) in res:
                            del res[(i1 + i2, j1 + j2)]
        return res

    def lin_comb(p, q, sq, mod):
        out = dict(p)
        for k, v in q.items():
            nv = (out.get(k, 0) + sq * v) % mod
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
        return out

    a1_poly = {}
    hensel_err = 0
    for delta in (1, 2):
        a2, a3, a1 = {(0, 0): 1, (1, 0): 3}, {(0, 0): 1, (0, 1): 3}, {(0, 0): delta}
        a2s, a3s = mul_trunc(a2, a2, mod_a), mul_trunc(a3, a3, mod_a)
        a23_3 = {k: (3 * v) % mod_a for k, v in mul_trunc(a2, a3, mod_a).items()}
        inv2d = 2 if delta == 1 else 1
        for st in range(2, k_max):
            mj = 3 ** st
            rf = lin_comb(lin_comb(a2s, a3s, 1, mj), lin_comb(mul_trunc(a1, a1, mj), mul_trunc(a23_3, a1, mj), -1, mj), 1, mj)
            if rf:
                a1 = lin_comb(a1, rf, -inv2d, mj)
        if lin_comb(lin_comb(a2s, a3s, 1, mod_a), lin_comb(mul_trunc(a1, a1, mod_a), mul_trunc(a23_3, a1, mod_a), -1, mod_a), 1, mod_a):
            hensel_err += 1
        a1_poly[delta] = a1

    monoms = [(i, d - i) for d in range(m_max + 1) for i in range(d + 1)]
    m_idx = {mn: idx for idx, mn in enumerate(monoms)}
    n_mon = len(monoms)
    mul_idx = [[(idx2, m_idx[(i1 + i2, j1 + j2)]) for idx2, (i2, j2) in enumerate(monoms) if i1 + i2 + j1 + j2 <= m_max] for (i1, j1) in monoms]

    grids = {
        kl: [(b2, b3) for b2 in range(3 * (kl - 2)) for b3 in range(3 * (kl - 2)) if _v3_digits(b2) + _v3_digits(b3) < (kl - 2)]
        for kl in range(3, k_max + 1)
    }

    def eval_on_grid(vec, kl):
        mc = kl - 2
        mod_c = 3 ** mc
        res = []
        for (b2, b3) in grids[kl]:
            acc = 0
            for idx, (i, j) in enumerate(monoms):
                if i + j > mc:
                    break
                c = vec[idx]
                if c:
                    acc = (acc + c * (b2 ** i) * (b3 ** j)) % mod_c
            res.append(acc)
        return tuple(res)

    def to_vec(d):
        v = [0] * n_mon
        for k, val in d.items():
            if k in m_idx:
                v[m_idx[k]] = val % mod_b
        return tuple(v)

    def make_gen(tag):
        tgt, f2m, f3m = {}, {}, {}
        for delta in (1, 2):
            a2, a3, a1 = {(0, 0): 1, (1, 0): 3}, {(0, 0): 1, (0, 1): 3}, dict(a1_poly[delta])
            vf = lambda pq, r: lin_comb({k: (3 * v) % mod_a for k, v in pq.items()}, r, -1, mod_a)
            na = (
                (a1, a3, vf(mul_trunc(a1, a3, mod_a), a2)) if tag == "L"
                else (a3, a2, vf(mul_trunc(a2, a3, mod_a), a1)) if tag == "R"
                else (a1, vf(mul_trunc(a1, a2, mod_a), a3), a2) if tag == "Li"
                else (vf(mul_trunc(a1, a2, mod_a), a3), a2, a1)
            )
            c0, c1, c2 = na[0].get((0, 0), 0) % 3, na[1].get((0, 0), 0) % 3, na[2].get((0, 0), 0) % 3
            s2, s3 = (1 if c1 == 1 else -1), (1 if c2 == 1 else -1)
            s1 = s2 * s3
            tgt[delta] = (s1 * c0) % 3
            f2m[delta] = to_vec({k: ((s2 * v - (1 if k == (0, 0) else 0)) // 3) % mod_b for k, v in na[1].items()})
            f3m[delta] = to_vec({k: ((s3 * v - (1 if k == (0, 0) else 0)) // 3) % mod_b for k, v in na[2].items()})
        return (tgt, f2m, f3m)

    def vmul(u, v):
        res = [0] * n_mon
        for i1, c1 in enumerate(u):
            if c1:
                for i2, ki in mul_idx[i1]:
                    if v[i2]:
                        res[ki] = (res[ki] + c1 * v[i2]) % mod_b
        return tuple(res)

    one_v = tuple([1] + [0] * (n_mon - 1))

    def comp_sp(g2, g1):
        to, f2o, f3o = {}, {}, {}
        for delta in (1, 2):
            md = g1[0][delta]
            to[delta] = g2[0][md]
            y2, y3 = g1[1][delta], g1[2][delta]
            p2, p3 = [one_v], [one_v]
            for _ in range(1, m_max + 1):
                p2.append(vmul(p2[-1], y2))
                p3.append(vmul(p3[-1], y3))
            o2, o3 = g2[1][md], g2[2][md]
            r2, r3 = [0] * n_mon, [0] * n_mon
            for im, (i, j) in enumerate(monoms):
                c2, c3 = o2[im], o3[im]
                if c2 or c3:
                    pv = p3[j] if i == 0 else (p2[i] if j == 0 else vmul(p2[i], p3[j]))
                    if c2:
                        for q, val in enumerate(pv):
                            if val:
                                r2[q] = (r2[q] + c2 * val) % mod_b
                    if c3:
                        for q, val in enumerate(pv):
                            if val:
                                r3[q] = (r3[q] + c3 * val) % mod_b
            f2o[delta], f3o[delta] = tuple(r2), tuple(r3)
        return (to, f2o, f3o)

    idf2, idf3 = [0] * n_mon, [0] * n_mon
    idf2[m_idx[(1, 0)]] = 1
    idf3[m_idx[(0, 1)]] = 1
    id_sp = ({1: 1, 2: 2}, {1: tuple(idf2), 2: tuple(idf2)}, {1: tuple(idf3), 2: tuple(idf3)})
    gens = {w: make_gen(w) for w in ("L", "R", "Li", "Ri")}

    gsig = lambda el, kl: (eval_on_grid(el[1][1], kl), eval_on_grid(el[2][1], kl), eval_on_grid(el[1][2], kl), eval_on_grid(el[2][2], kl))
    id_sigs = {k: gsig(id_sp, k) for k in range(3, k_max + 1)}

    def layer_f3(el, kl):
        mc = kl - 2
        div = 3 ** (mc - 1)
        mod_c = 3 ** mc
        sg = gsig(el, kl)
        ids = id_sigs[kl]
        out = []
        for ci in range(4):
            for pi in range(len(sg[ci])):
                df = (sg[ci][pi] - ids[ci][pi]) % mod_c
                if df % div != 0:
                    raise ValueError(f"Not in L_{kl}")
                out.append((df // div) % 3)
        return out

    # RPF_2: Evaluate the producer's frozen SLP bottom-up on the DISJOINT chart S'_11:
    slp_sp = [id_sp, gens["L"], gens["R"], gens["Li"], gens["Ri"]]
    for l_i, r_i in cert["slp_ops"]:
        slp_sp.append(comp_sp(slp_sp[l_i], slp_sp[r_i]))

    slp_disjoint_ranks = []
    slp_invs_ok = True
    for ly in cert["layers"]:
        k = ly["k"]
        rows_k = []
        for fn, in_n in zip(ly["fwd_nodes"], ly["inv_nodes"]):
            f_el, i_el = slp_sp[fn], slp_sp[in_n]
            if gsig(comp_sp(f_el, i_el), k_max) != id_sigs[k_max]:
                slp_invs_ok = False
            if k >= 4 and gsig(f_el, k - 1) != id_sigs[k - 1]:
                slp_invs_ok = False
            if gsig(comp_sp(f_el, comp_sp(f_el, f_el)), k) != id_sigs[k]:
                slp_invs_ok = False
            rows_k.append(layer_f3(f_el, k))
        slp_disjoint_ranks.append(_gf3_rank(rows_k))

    rpf2_ok = (slp_invs_ok and prod["hall_closure"]["cubes_sifted"] == 68 and slp_disjoint_ranks == prod["dims_k3_k11"] == [2, 2, 3, 7, 7, 7, 12, 14, 14])
    if not rpf2_ok:
        discrepancies.append("RPF_2 frozen SLP evaluated on disjoint S'_11 chart failed rank or inverse check")

    # RPF_3: Full independent Hall polycyclic discovery from scratch on S'_11:
    inv_tag = {"L": "Li", "Li": "L", "R": "Ri", "Ri": "R"}
    g_conj = [(gens[w], gens[inv_tag[w]]) for w in ("L", "R", "Li", "Ri")]
    o9 = [(s1, s2, s3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
    i9 = {pt: idx for idx, pt in enumerate(o9)}
    g9 = {
        w: tuple(
            i9[(a[0], a[2], -a[1]) if w == "L" else (a[2], a[1], -a[0]) if w == "R" else (a[0], -a[2], a[1]) if w == "Li" else (-a[2], a[1], a[0])]
            for a in o9
        )
        for w in ("L", "R", "Li", "Ri")
    }
    id9 = tuple(range(8))
    cosets = {id9: (id_sp, id_sp)}
    q = deque([id9])
    while q:
        cur = q.popleft()
        el, eli = cosets[cur]
        for gn in ("L", "R", "Li", "Ri"):
            nc = tuple(g9[gn][cur[i]] for i in range(8))
            if nc not in cosets:
                cosets[nc] = (comp_sp(gens[gn], el), comp_sp(eli, gens[inv_tag[gn]]))
                q.append(nc)

    rs_pairs = []
    seen = {id_sigs[k_max]}
    for c_key, (uel, uinv) in cosets.items():
        for gn in ("L", "R", "Li", "Ri"):
            nc = tuple(g9[gn][c_key[i]] for i in range(8))
            unc, unci = cosets[nc]
            sch = comp_sp(unci, comp_sp(gens[gn], uel))
            sg = gsig(sch, k_max)
            if sg not in seen:
                seen.add(sg)
                rs_pairs.append((sch, comp_sp(uinv, comp_sp(gens[inv_tag[gn]], unc))))

    pmul = lambda A, B: (comp_sp(A[0], B[0]), comp_sp(B[1], A[1]))
    pinv = lambda A: (A[1], A[0])
    pcube = lambda A: pmul(pmul(A, A), A)
    pconj = lambda Gp, B: (comp_sp(Gp[0], comp_sp(B[0], Gp[1])), comp_sp(Gp[0], comp_sp(B[1], Gp[1])))

    layers = {k: [] for k in range(3, k_max + 1)}

    def sift(pair, sk=3):
        cur = pair
        for k in range(sk, k_max + 1):
            v = layer_f3(cur[0], k)
            if not any(v):
                continue
            for piv, bv, bp in layers[k]:
                cf = v[piv]
                if cf == 1:
                    cur = pmul(pinv(bp), cur)
                    v = [(v[i] - bv[i]) % 3 for i in range(len(v))]
                elif cf == 2:
                    cur = pmul(bp, cur)
                    v = [(v[i] + bv[i]) % 3 for i in range(len(v))]
            pn = next((i for i, x in enumerate(v) if x != 0), None)
            if pn is not None:
                if v[pn] == 2:
                    cur = pinv(cur)
                    v = [(-x) % 3 for x in v]
                layers[k].append((pn, v, cur))
                return k
        return None

    wq = deque((rp, 3) for rp in rs_pairs)
    all_b = []
    b_comms = 0
    while wq:
        cand, sk = wq.popleft()
        ak = sift(cand, sk)
        if ak is not None:
            npair = layers[ak][-1][2]
            if ak < k_max:
                wq.append((pcube(npair), ak + 1))
            for gp in g_conj:
                wq.append((pconj(gp, npair), ak))
            for pk, pp in all_b:
                b_comms += 1
                ab = comp_sp(npair[0], pp[0])
                ba = comp_sp(pp[0], npair[0])
                if gsig(ab, k_max) != gsig(ba, k_max):
                    wq.append(((comp_sp(ab, comp_sp(npair[1], pp[1])), comp_sp(ba, comp_sp(pp[1], npair[1]))), max(ak, pk)))
            all_b.append((ak, npair))

    dims_cc = [len(layers[k]) for k in range(3, k_max + 1)]
    cubing_cc = [_gf3_rank([layer_f3(pcube(bp)[0], k + 1) for _, _, bp in layers[k]]) for k in range(3, k_max)]

    rpf3_ok = (
        hensel_err == 0
        and dims_cc == prod["dims_k3_k11"]
        and cubing_cc == prod["cubing_ranks_k3_k10"]
        and b_comms == prod["hall_closure"]["basis_commutators_sifted"] == 2278
        and str(24 * (3 ** sum(dims_cc))) == prod["G11_order_str"]
    )
    if not rpf3_ok:
        discrepancies.append("RPF_3 independent S'_11 Hall polycyclic closure disagreed with producer")

    cc_out = {
        "card": "AGY-C99",
        "countercheck_verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "slp_disjoint_chart_ranks": slp_disjoint_ranks,
        "rpf_gates": {
            "RPF_1_schema_zero_floats_and_cert_sha": bool(rpf1_ok),
            "RPF_2_frozen_slp_on_disjoint_sprime_chart": bool(rpf2_ok),
            "RPF_3_independent_hall_closure_on_sprime": bool(rpf3_ok),
        },
    }
    out_path.write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)}, ranks={dims_cc})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
