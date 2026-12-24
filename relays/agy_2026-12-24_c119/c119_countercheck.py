#!/usr/bin/env python3
"""Zero-Trust Disjoint Countercheck for Card AGY-C119 (Refiles Q0186 per M51; Guardrail 6, 0 of 19).

Independently verifies c119_out.json and the canonical inline Kempner SLP certificate with zero shared
imports, charts, or Stirling-number basis formulas:
1. RPF_1: Verifies zero JSON floats, schema integrity, and SHA-256 prefix (c0a5b8b05c44cab7) of the canonical
   inline certificate string (zero external JSON certificate files read).
2. RPF_2: Replays the inline COSETS + GENS + RREF SLP on the DISJOINT Klein-four chart
   S'_9 = {a_2 == 1, a_3 == 1 mod 3} (solving a_1 = delta + 3 Psi_delta(t_2, t_3)) and extracts GF(3)
   layer vectors by direct polynomial evaluation on the poised integer grid {(b_2, b_3) : v_3(b_2!) +
   v_3(b_3!) < k - 2} using base-3 digit-sum Legendre valuations (ZERO Stirling numbers!), verifying
   that all 40 inline RREF generators satisfy g * g^(-1) = id, triviality mod 3^(k-1), order 3 mod 3^k,
   and exact GF(3) step ranks [2, 2, 3, 7, 7, 7, 12].
3. RPF_3: Independently runs complete Hall polycyclic discovery from scratch on S'_9 (96 Schreier words,
   G_k conjugates, cubes, and 780 basis commutators) without using GENS or RREF, confirming dims,
   cubing ranks [2, 2, 3, 7, 7, 7], and |G_9| = 24 * 3^40.
"""

import ast
from collections import deque
import hashlib
import json
import pathlib
import sys

INLINE_CERT_CHUNKS = (
    'COSETS=e,L,R,l,r,LL,RL,rL,LR,RR,lR,Rl,rl,Lr,lr,RLL,rLL,LRL,RRL,lRL,LrL,lrL,LRR,RRLL|GENS=g',
    '0=nu3l;g1=nu4r;g2=u7r:p0,m1;g3=nu12l:p0,m1,p2;g4=u12r:p0,p2;g5=u14l:p1,m2,p3,p4;g6=u14r:p2',
    ',p5;g7=nu15L:m1,p2,p3,m5,p6;g8=u16l:m0,p1,p5,m6,m7;g9=u16r:p1,p2,p3,p4,m7;g10=nu17R:m2,m5,',
    'p6;g11=nu22L:m2,m3,p5,m6,m7,p10;g12=nu23L:m1,m2,m7,p9,m8;g13=cb0;g14=ncjR0:p0,m1,p9;g15=cb',
    '1;g16=ncm1_0:p2,p3,m4,p5,m6,p7,m9,m8,p14;g17=ncb2:m5,m6,m7,m9,p8,m14;g18=cjL2:p2,m3,m4,p5,',
    'm10,m11;g19=ncjl2:p2,p3,p4,m5,p6,m9,p8,m10,m18;g20=cjr2:p2,m3,p6,p14,m11,m18;g21=ncm2_0:m3',
    ',p4,m5,m6,m8,m12,m14,m11,p20;g22=cm2_1:p3,p4,m7,p9,p8,m12,m16,p17,p11,m18,m20,m21;g23=ncb3',
    ':m4,p5,m6,p8,m12,m14,m16,p17,p10,m11,p18,p20,m21,m22;g24=cjL3:p3,p4,m6,p9,m8,p12,p16,p17,p',
    '10,m11,p20,p19;g25=ncjR3:p3,m4,p5,m9,m8,p12,m16,p17,p11,p20,p21,p23,m19,p24;g26=cjl3:p3,p5',
    ',m7,p9,m8,p14,p16,m17,m11,m20,m21,p23,m19,p24,p25;g27=ncjr3:p3,m6,p7,m9,p8,m12,m14,m10,p20',
    ';g28=ncm3_0:m6,p7,m9,p8,p12,m17,m10,m11,p18,p20,p22,p19,p24,p25,m27;g29=ncm3_1:p4,m5,m6,p7',
    ',m8,m14,p16,p17,m11,p18,m20,m21,p23,p24,m26;g30=ncm3_2:m10,p11,p18,m19,p25;g31=ncb4:m8,p12',
    ',p14,m16,p17,p11,p18,p20,p21,p19,p24,m27,m28;g32=ncjL4:m4,m7,m9,m8,m12,m14,p16,m17,m10,p20',
    ',m21,m19,p25,m28,m29,m30;g33=cb13;g34=cb15:m3,p33,p9;g35=cb33:m6,p9;g36=cb34;g37=cb35;g38=',
    'cb36:m21,m23,p19,m24,m25,m26,m29,m30,p31;g39=ncb37:m21,p19,p24,p25,p26,p27,m28,m29,m30,p31',
    ',m32|RREF=g3m33,g2m33,g4m35,g5p35,g34m35,g7p35,g9p35,g4p9,g6m9,g7p9,g5m7,g4p34,g5p34,g4m5,',
    'g16p37,g8m37,g36m37,g14m37,g12p37,g17p37,g8p17,g12p17,g8m12,g8m14,g8p36,g10p21,g11p21,g18m',
    '21,g11p22,g10p18,g11p18,g10m20,g11p23,g25p39,g19m39,g29m39,g26p39,g32m39,g27m39,g30m39,g28',
    'p39,g19m31,g29p31,g26p31,g28m31,g19m28,g24p28,g26m28,g27m28,g25p30,g19p30,g24m30,g26m30,g2',
    '7p30,g19p27,g26p27,g19p32,g26p32,g25m26,g19p26,g24m26,g24p38,g19p29|LAYERS=k3[g1@0v1+6v2,g',
    '0@3v1+9v2];k4[g15@0v1+12v2,g13@6v1+18v2];k5[g3@0v1+20v2,g2@1v1+2v2+11v1+12v2+20v2+21v1+22v',
    '2+30v1+31v1+32v2,g33@10v1+30v2];k6[g4@0v1,g5@1v1+17v1+32v2+46v1+47v1,g34@2v1+16v2+17v2+32v',
    '2+46v1+47v1,g6@15v1,g7@30v1,g9@31v1+32v2+46v1+47v2,g35@45v1];k7[g16@0v1,g8@1v1+23v1+44v2+6',
    '4v1+65v1,g36@2v1+22v2+23v2+44v2+64v1+65v1,g14@21v1,g12@42v1,g17@43v1+44v2+64v1+65v2,g37@63',
    'v1];k8[g10@0v1,g11@1v1+30v1+58v2+85v1+86v1,g23@2v1+29v2+30v2+58v2+85v1+86v1,g20@28v1,g18@5',
    '6v1,g22@57v1+58v2+85v1+86v2,g21@84v1];k9[g25@0v1,g19@1v1,g29@2v1+37v2,g24@4v1+37v1+39v1+76',
    'v2+109v2+111v2,g38@5v1+37v1+40v1+77v2+109v2+112v2,g26@36v1,g32@38v1,g27@72v1,g30@73v1,g28@',
    '74v1+109v2,g31@108v1,g39@110v1]',
)


def _check_ast_hygiene() -> int:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    bad = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad += 1
        if isinstance(node, ast.BoolOp):
            for val in node.values:
                if isinstance(val, ast.Constant) and isinstance(val.value, bool):
                    bad += 1
        if isinstance(node, ast.Lambda):
            bad += 1
    if bad != 0:
        raise AssertionError(f"AST hygiene failure count={bad}")
    return bad


def _v3_digits(n: int) -> int:
    if n <= 0:
        return 0
    s3, x = 0, n
    while x > 0:
        s3 += x % 3
        x //= 3
    return (n - s3) // 2


def _gf3_rank(rows) -> int:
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


def _parse_inline_independent(text: str) -> dict:
    s = text.replace(" ", "").replace("\n", "")
    kv = dict(chunk.split("=", 1) for chunk in s.split("|"))
    cosets = kv["COSETS"].split(",")
    gens = []
    for g_tok in kv["GENS"].split(";"):
        _, rhs = g_tok.split("=", 1)
        if ":" in rhs:
            hd, tl = rhs.split(":", 1)
            steps = tl.split(",")
        else:
            hd, steps = rhs, []
        neg = hd.startswith("n")
        gens.append((neg, hd[1:] if neg else hd, steps))
    rref = []
    for op_tok in kv["RREF"].split(","):
        body = op_tok[1:]
        if "m" in body:
            lhs, rhs = body.split("m", 1)
            rref.append((int(lhs), "m", int(rhs)))
        else:
            lhs, rhs = body.split("p", 1)
            rref.append((int(lhs), "p", int(rhs)))
    layer_gids = []
    for l_tok in kv["LAYERS"].split(";"):
        ks, rest = l_tok[:-1].split("[", 1)
        gids = [int(x.split("@", 1)[0][1:]) for x in rest.split(",")]
        layer_gids.append((int(ks[1:]), gids))
    return {"canon": s, "cosets": cosets, "gens": gens, "rref": rref, "layer_gids": layer_gids}


def main() -> int:
    ast_bad = _check_ast_hygiene()
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 c119_countercheck.py <c119_out.json> <c119_countercheck_out.json>")

    prod_path = pathlib.Path(sys.argv[1])
    out_path = pathlib.Path(sys.argv[2])

    float_hits = []

    def _on_float(tok: str):
        float_hits.append(tok)

    prod = json.loads(prod_path.read_text(encoding="utf-8"), parse_float=_on_float)
    inline_s = "".join(INLINE_CERT_CHUNKS)
    parsed = _parse_inline_independent(inline_s)
    discrepancies = []

    rpf1_ok = (
        ast_bad == 0
        and len(float_hits) == 0
        and prod.get("card") == "AGY-C119"
        and prod.get("refiles") == "Q0186"
        and hashlib.sha256(parsed["canon"].encode("utf-8")).hexdigest()[:16] == prod.get("inline_cert_sha256_16")
    )
    if not rpf1_ok:
        discrepancies.append("RPF_1 schema/zero-float/inline-cert-sha check failed")

    # Build disjoint chart S'_9 = {a_2 = 1 + 3 t_2, a_3 = 1 + 3 t_3, a_1 = delta + 3 Psi_delta(t_2, t_3)}:
    k_max = 9
    m_max = 9
    mod_a = 3 ** (k_max - 1)
    mod_b = 3 ** (k_max - 2)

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
            rf = lin_comb(
                lin_comb(a2s, a3s, 1, mj),
                lin_comb(mul_trunc(a1, a1, mj), mul_trunc(a23_3, a1, mj), -1, mj),
                1,
                mj,
            )
            if rf:
                a1 = lin_comb(a1, rf, -inv2d, mj)
        chk = lin_comb(
            lin_comb(a2s, a3s, 1, mod_a),
            lin_comb(mul_trunc(a1, a1, mod_a), mul_trunc(a23_3, a1, mod_a), -1, mod_a),
            1,
            mod_a,
        )
        if chk:
            hensel_err += 1
        a1_poly[delta] = a1

    monoms = [(i, d - i) for d in range(m_max + 1) for i in range(d + 1)]
    m_idx = {mn: idx for idx, mn in enumerate(monoms)}
    n_mon = len(monoms)
    mul_idx = [
        [(idx2, m_idx[(i1 + i2, j1 + j2)]) for idx2, (i2, j2) in enumerate(monoms) if i1 + i2 + j1 + j2 <= m_max]
        for (i1, j1) in monoms
    ]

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

    def vf_sub(pq, r_p):
        return lin_comb({k: (3 * v) % mod_a for k, v in pq.items()}, r_p, -1, mod_a)

    def make_gen(tag):
        tgt, f2m, f3m = {}, {}, {}
        for delta in (1, 2):
            a2, a3, a1 = {(0, 0): 1, (1, 0): 3}, {(0, 0): 1, (0, 1): 3}, dict(a1_poly[delta])
            if tag == "L":
                na = (a1, a3, vf_sub(mul_trunc(a1, a3, mod_a), a2))
            elif tag == "R":
                na = (a3, a2, vf_sub(mul_trunc(a2, a3, mod_a), a1))
            elif tag == "l":
                na = (a1, vf_sub(mul_trunc(a1, a2, mod_a), a3), a2)
            else:
                na = (vf_sub(mul_trunc(a1, a2, mod_a), a3), a2, a1)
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
    gens = {w: make_gen(w) for w in ("L", "R", "l", "r")}
    inv_tag = {"L": "l", "l": "L", "R": "r", "r": "R"}

    def gsig(el, kl):
        return (
            eval_on_grid(el[1][1], kl),
            eval_on_grid(el[2][1], kl),
            eval_on_grid(el[1][2], kl),
            eval_on_grid(el[2][2], kl),
        )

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

    # RPF_2: Replay inline COSETS + GENS + RREF on disjoint chart S'_9:
    o9 = [(s1, s2, s3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
    i9 = {pt: idx for idx, pt in enumerate(o9)}
    g9 = {
        "L": tuple(i9[(a[0], a[2], -a[1])] for a in o9),
        "R": tuple(i9[(a[2], a[1], -a[0])] for a in o9),
        "l": tuple(i9[(a[0], -a[2], a[1])] for a in o9),
        "r": tuple(i9[(-a[2], a[1], a[0])] for a in o9),
    }

    def pmul_c(pa, pb):
        p9f = tuple(pa[0][0][pb[0][0][i]] for i in range(8))
        p9i = tuple(pb[1][0][pa[1][0][i]] for i in range(8))
        return ((p9f, comp_sp(pa[0][1], pb[0][1])), (p9i, comp_sp(pb[1][1], pa[1][1])))

    def pinv_c(pa):
        return (pa[1], pa[0])

    id_c = (tuple(range(8)), id_sp)
    id_cp = (id_c, id_c)
    atom_cp = {w: ((g9[w], gens[w]), (g9[inv_tag[w]], gens[inv_tag[w]])) for w in ("L", "R", "l", "r")}

    coset_cp = []
    ckey_map = {}
    for ci, w_str in enumerate(parsed["cosets"]):
        cur = id_cp
        if w_str != "e":
            for ch in reversed(w_str):
                cur = pmul_c(atom_cp[ch], cur)
        coset_cp.append(cur)
        ckey_map[cur[0][0]] = ci

    next_c = {}
    for ci, cp in enumerate(coset_cp):
        for w in ("L", "R", "l", "r"):
            mv9 = tuple(g9[w][cp[0][0][i]] for i in range(8))
            next_c[(ci, w)] = ckey_map[mv9]

    g_cp = []
    for neg, seed, steps in parsed["gens"]:
        if seed.startswith("u"):
            w = seed[-1]
            ci = int(seed[1:-1])
            nc = next_c[(ci, w)]
            cur = pmul_c(pinv_c(coset_cp[nc]), pmul_c(atom_cp[w], coset_cp[ci]))
        elif seed.startswith("cb"):
            bp = g_cp[int(seed[2:])]
            cur = pmul_c(pmul_c(bp, bp), bp)
        elif seed.startswith("cj"):
            w = seed[2]
            cur = pmul_c(atom_cp[w], pmul_c(g_cp[int(seed[3:])], pinv_c(atom_cp[w])))
        else:
            ia_s, ib_s = seed[2:].split("_", 1)
            pa, pb = g_cp[int(ia_s)], g_cp[int(ib_s)]
            cur = pmul_c(pmul_c(pa, pb), pmul_c(pinv_c(pa), pinv_c(pb)))
        for st in steps:
            ri = int(st[1:])
            cur = pmul_c(g_cp[ri] if st[0] == "p" else pinv_c(g_cp[ri]), cur)
        if neg:
            cur = pinv_c(cur)
        g_cp.append(cur)

    for ga, kind, gb in parsed["rref"]:
        g_cp[ga] = pmul_c(g_cp[gb] if kind == "p" else pinv_c(g_cp[gb]), g_cp[ga])

    slp_disjoint_ranks = []
    slp_err = 0
    for kl, gids in parsed["layer_gids"]:
        rows_k = []
        for gid in gids:
            f_el, i_el = g_cp[gid][0][1], g_cp[gid][1][1]
            if g_cp[gid][0][0] != id_c[0]:
                slp_err += 1
            if gsig(comp_sp(f_el, i_el), k_max) != id_sigs[k_max]:
                slp_err += 1
            if kl >= 4 and gsig(f_el, kl - 1) != id_sigs[kl - 1]:
                slp_err += 1
            if gsig(comp_sp(f_el, comp_sp(f_el, f_el)), kl) != id_sigs[kl]:
                slp_err += 1
            rows_k.append(layer_f3(f_el, kl))
        slp_disjoint_ranks.append(_gf3_rank(rows_k))

    rpf2_ok = (
        slp_err == 0
        and prod["hall_closure"]["cubes_sifted"] == 40
        and slp_disjoint_ranks == prod["dims_k3_k9"]
        and slp_disjoint_ranks == [2, 2, 3, 7, 7, 7, 12]
    )
    if not rpf2_ok:
        discrepancies.append("RPF_2 inline SLP replayed on disjoint S'_9 chart failed rank or inverse check")

    # RPF_3: Full independent Hall polycyclic discovery from scratch on S'_9:
    g_conj = [(gens[w], gens[inv_tag[w]]) for w in ("L", "R", "l", "r")]
    id9 = tuple(range(8))
    cosets = {id9: (id_sp, id_sp)}
    q = deque([id9])
    while q:
        cur = q.popleft()
        el, eli = cosets[cur]
        for gn in ("L", "R", "l", "r"):
            nc = tuple(g9[gn][cur[i]] for i in range(8))
            if nc not in cosets:
                cosets[nc] = (comp_sp(gens[gn], el), comp_sp(eli, gens[inv_tag[gn]]))
                q.append(nc)

    rs_pairs = []
    seen = {id_sigs[k_max]}
    for c_key, (uel, uinv) in cosets.items():
        for gn in ("L", "R", "l", "r"):
            nc = tuple(g9[gn][c_key[i]] for i in range(8))
            unc, unci = cosets[nc]
            sch = comp_sp(unci, comp_sp(gens[gn], uel))
            sg = gsig(sch, k_max)
            if sg not in seen:
                seen.add(sg)
                rs_pairs.append((sch, comp_sp(uinv, comp_sp(gens[inv_tag[gn]], unc))))

    def pmul(pa, pb):
        return (comp_sp(pa[0], pb[0]), comp_sp(pb[1], pa[1]))

    def pinv(pa):
        return (pa[1], pa[0])

    def pcube(pa):
        return pmul(pmul(pa, pa), pa)

    def pconj(gp, bp):
        return (comp_sp(gp[0], comp_sp(bp[0], gp[1])), comp_sp(gp[0], comp_sp(bp[1], gp[1])))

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
        and dims_cc == prod["dims_k3_k9"]
        and cubing_cc == prod["cubing_ranks_k3_k8"]
        and b_comms == prod["hall_closure"]["basis_commutators_sifted"]
        and b_comms == 780
        and str(24 * (3 ** sum(dims_cc))) == prod["G9_order_str"]
    )
    if not rpf3_ok:
        discrepancies.append("RPF_3 independent S'_9 Hall polycyclic closure disagreed with producer")

    cc_out = {
        "card": "AGY-C119",
        "countercheck_verdict": "PASS" if len(discrepancies) == 0 else "FAIL",
        "discrepancies": len(discrepancies),
        "discrepancy_list": discrepancies,
        "slp_disjoint_chart_ranks": slp_disjoint_ranks,
        "rpf_gates": {
            "RPF_1_schema_zero_floats_and_inline_sha": rpf1_ok,
            "RPF_2_inline_slp_on_disjoint_sprime_chart": rpf2_ok,
            "RPF_3_independent_hall_closure_on_sprime": rpf3_ok,
        },
    }
    out_path.write_text(json.dumps(cc_out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"COUNTERCHECK VERDICT: {cc_out['countercheck_verdict']} (discrepancies={len(discrepancies)}, ranks={dims_cc})")
    return 0 if len(discrepancies) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
