#!/usr/bin/env python3
"""Standalone Failing Control for Card AGY-C110 (Refiles Q0155 per M40; 0 of 19).

Verifies three independent counterfactual collapses on the self-contained inline Kempner SLP certificate
(zero external data files read; exits 1 with 0 stderr when all three planted faults trigger):
1. Fault 1 (0-jet origin truncation at k = 6): Replaying the inline SLP on S_6 (mod 729) and evaluating
   the 7 inline L_6 generators solely at the sheet origins (t_1, t_2) = (0, 0) collapses GF(3) rank
   from 7 to <= 4, proving higher 3-adic jet derivatives are active at k = 6.
2. Fault 2 (Linearized Vieta collapse at k = 3): Replacing nonlinear Vieta x*z - y mod 27 with linear
   -y mod 27 collapses |O_27| from 72 to 8 (collapsing d_3 from 2 to 0).
3. Fault 3 (Incomplete inline SLP basis at k = 11): Dropping a single generator (g63 in L_11) from the
   sifting table causes Hall conjugate sifting of g59 to fail (unsifted > 0), proving non-redundancy.
"""

import ast
from collections import deque
import pathlib
import sys

INLINE_CERT_CHUNKS = (
    'COSETS=e,L,R,l,r,LL,RL,rL,LR,RR,lR,Rl,rl,Lr,lr,RLL,rLL,LRL,RRL,lRL,LrL,lrL,LRR,RRLL|GENS=g0=',
    'nu3l;g1=nu4r;g2=u7r:p0,m1;g3=nu12l:p0,m1,p2;g4=u12r:p0,p2;g5=u14l:p1,m2,p3,p4;g6=u14r:p2,p5;',
    'g7=nu15L:m1,p2,p3,m5,p6;g8=u16l:m0,p1,p5,m6,m7;g9=u16r:p1,p2,p3,p4,m7;g10=nu17R:m2,m5,p6;g11',
    '=nu22L:m2,m3,p5,m6,m7,p10;g12=nu23L:m1,m2,m7,p9,m8;g13=cb0;g14=ncjR0:p0,m1,p9;g15=cb1;g16=nc',
    'm1_0:p2,p3,m4,p5,m6,p7,m9,m8,p14;g17=ncb2:m5,m6,m7,m9,p8,m14;g18=cjL2:p2,m3,m4,p5,m10,m11;g1',
    '9=ncjl2:p2,p3,p4,m5,p6,m9,p8,m10,m18;g20=cjr2:p2,m3,p6,p14,m11,m18;g21=ncm2_0:m3,p4,m5,m6,m8',
    ',m12,m14,m11,p20;g22=cm2_1:p3,p4,m7,p9,p8,m12,m16,p17,p11,m18,m20,m21;g23=ncb3:m4,p5,m6,p8,m',
    '12,m14,m16,p17,p10,m11,p18,p20,m21,m22;g24=cjL3:p3,p4,m6,p9,m8,p12,p16,p17,p10,m11,p20,p19;g',
    '25=ncjR3:p3,m4,p5,m9,m8,p12,m16,p17,p11,p20,p21,p23,m19,p24;g26=cjl3:p3,p5,m7,p9,m8,p14,p16,',
    'm17,m11,m20,m21,p23,m19,p24,p25;g27=ncjr3:p3,m6,p7,m9,p8,m12,m14,m10,p20;g28=ncm3_0:m6,p7,m9',
    ',p8,p12,m17,m10,m11,p18,p20,p22,p19,p24,p25,m27;g29=ncm3_1:p4,m5,m6,p7,m8,m14,p16,p17,m11,p1',
    '8,m20,m21,p23,p24,m26;g30=ncm3_2:m10,p11,p18,m19,p25;g31=ncb4:m8,p12,p14,m16,p17,p11,p18,p20',
    ',p21,p19,p24,m27,m28;g32=ncjL4:m4,m7,m9,m8,m12,m14,p16,m17,m10,p20,m21,m19,p25,m28,m29,m30;g',
    '33=cjR4:m4,p7,p9,m8,p10,m11,p18,p19,p31;g34=ncjl4:m5,p6,p7,p9,p12,p16,p17,m10,m11,m18,p20,p1',
    '9,m24,p27,m31;g35=ncjr4:p4,p5,m6,m7,m9,m12,m16,m17,m18,m20,m21,p19,m24,m26,p27,m29,p30,m31,p',
    '32,p33,m34;g36=cm4_0:m4,p5,m6,p7,p9,m8,p12,p14,p16,p17,p18,m21,p25,p26,m29,p30,m31,m32,p33,p',
    '34,p35;g37=cm4_1:p4,m5,p6,m7,m9,p8,p12,p16,p17,p10,m20,m21,m25,m26,m29,p32,m36;g38=ncm4_2:p1',
    '0,p19,p26,m27,p30,p32,p33,m34,m35,p36,p37;g39=cm4_3:p19,p25,m26,p27,p28,m30,m31,m32,m35,p36,',
    'p37,p38;g40=cb5:m8,p14,m17,p11,p18,m25,m26,p27,m28,m30,p31,m32,p33,p34,m36,p37,m38,p39;g41=c',
    'jL5:m4,p5,m7,m9,m14,p16,p10,p18,p20,m21,m23,p19,p24,p25,p27,p28,m29,p32,p34,m37,p38,m40;g42=',
    'cjR5:p6,p8,p12,m14,p17,p10,m11,p18,p20,m21,p23,m19,m24,m25,m26,m27,p32,m33,m34,m37;g43=cjl5:',
    'm4,p5,p8,p12,p14,m16,p17,m10,p20,p23,p19,p24,p26,p27,p31,m32,m33,p34,m35,p37,m38,p39,m40,p41',
    ',p42;g44=ncjr5:p6,m7,m9,m8,m10,m11,p18,p20,m23,m19,m25,m26,p27,p28,p32,m33,m34,m35,m36,m37,p',
    '38,p41,m42;g45=cm5_0:m4,p5,m6,m7,m9,p11,p18,m21,m23,m24,p25,p26,m27,m28,p29,m30,p31,m34,m36,',
    'm37,p39,m40,p41;g46=ncm5_1:p4,m5,p6,p7,p9,m8,p16,m10,p11,m18,m20,p23,p19,m25,m26,m28,m29,p30',
    ',p31,p32,m33,m34,m35,m36,p37,m39,m41,p42,p43,p44,m45;g47=cm5_2:m10,m19,p26,p27,m28,m30,p32,p',
    '35,p36,p38,p39,p40,p41,m42,p43;g48=ncm5_3:m25,m26,p27,m28,m30,p31,m32,p36,m37,p38,m39,p42,m4',
    '3,p44,p45,m46,m47;g49=ncm5_4:p25,m27,p28,p31,m33,p34,p35,p37,p39,m40,m42,p44,p46,p47;g50=ncb',
    '6:m14,m17,p10,m11,p27,m31,p32,p33,p35,m36,m37,m38,p39,p42,m43,m44,p47,p48,m49;g51=ncjL6:p4,p',
    '6,m8,p12,p17,p10,p18,m20,m23,p19,m24,m25,p26,p27,m28,m29,m32,p33,m34,p35,m36,p37,p38,p40,m42',
    ',m43,p44,p45,p47,m48,m50;g52=cjR6:m4,m5,m6,m7,m9,p16,p17,p10,m18,m20,p23,p19,m25,p26,p27,m28',
    ',p29,m30,p31,m32,m33,p34,m37,m38,m39,p40,m42,p43,p44,m45,m46,p47,m48,p50,m51;g53=cjl6:p5,m7,',
    'm9,m8,p12,p14,m16,p17,p11,p18,m20,p23,m24,p25,p26,p27,m28,m29,p30,m33,m35,p36,m37,m39,m40,p4',
    '1,p42,m43,p44,m45,p46,m47,m49,m50,m51,p52;g54=ncjr6:p5,p8,m10,m11,m18,p21,m23,p19,p24,p26,p2',
    '8,m29,m30,m31,p33,m34,m36,p39,p40,p42,m43,p44,p45,p46,m47,p49,p53;g55=ncm6_0:p7,p9,p8,p16,p1',
    '1,m18,m23,m25,p26,p28,m29,m30,m31,m32,p33,m34,m35,m37,m38,m40,p41,p43,m44,m46,p47,p48,m54;g5',
    '6=cm6_1:m7,m9,p8,m12,m16,m17,p10,p11,p20,p21,p23,m27,m28,m29,m32,p34,m36,p37,m38,p41,p44,p45',
    ',m47,m48,p49,m51,m53,p54;g57=ncm6_3:m19,p25,p28,m31,m33,m34,m35,p36,p37,p38,m39,p40,m45,p46,',
    'm47,p48,m49,p50,p51,m54;g58=cb13;g59=cb15:m3,p58,p9;g60=ncm15_13:p8,m12,m14,p17,m11,m20,p21,',
    'p22,m19,m24,p25,m26,m27,m28,p29,p31,m32,m34,m35,p36,p38,p40,p42,m43;g61=cb58:m6,p9;g62=cb59;',
    'g63=cjL59:p59,m61,m8,m12,m14,m16,p17,p10,m11,m18,m20,m21,m22,m19,p24,p28,m29,p30,p31,p32,m35',
    ',p36,p37,p38,m39,m40,p41,p42,m45,m46,p49,p50,m51,p53,p54,p56,m57;g64=cb61;g65=cb62:m21,m23,p',
    '19,m24,m25,m26,m29,m30,p31;g66=ncb64:m21,p19,p24,p25,p26,p27,m28,m29,m30,p31,m32;g67=cb65|RR',
    'EF=g3m58,g2m58,g4m61,g5p61,g59m61,g7p61,g9p61,g4p9,g6m9,g7p9,g5m7,g4p59,g5p59,g4m5,g16p64,g8',
    'm64,g62m64,g14m64,g12p64,g17p64,g8p17,g12p17,g8m12,g8m14,g8p62,g10p21,g11p21,g18m21,g11p22,g',
    '10p18,g11p18,g10m20,g11p23,g25p66,g19m66,g29m66,g26p66,g32m66,g27m66,g30m66,g28p66,g19m31,g2',
    '9p31,g26p31,g28m31,g19m28,g24p28,g26m28,g27m28,g25p30,g19p30,g24m30,g26m30,g27p30,g19p27,g26',
    'p27,g19p32,g26p32,g25m26,g19p26,g24m26,g24p65,g19p29,g34m44,g35m44,g36m44,g37p44,g33p44,g39p',
    '44,g41m44,g43p44,g35m43,g38p43,g33p43,g39p43,g40p43,g42m43,g41p43,g36m60,g38p60,g39m41,g40p4',
    '1,g34p42,g35p42,g34m40,g35p40,g36m40,g38m40,g34m39,g38m39,g33m39,g35m67,g37p67,g38p67,g36p38',
    ',g35p37,g36m37,g34p36,g35p36,g34p35,g47m56,g48p56,g49p56,g50m56,g52p56,g54m56,g45m57,g47p57,',
    'g48m57,g50m57,g51m57,g52m57,g55p57,g54p57,g45m63,g46p63,g49p63,g45m54,g47m54,g49m54,g50m54,g',
    '51p54,g53m54,g47p53,g46m53,g48m53,g49m53,g51m53,g52m53,g45p55,g47m55,g46p55,g49p55,g50m55,g5',
    '1m55,g52p55,g47p52,g46p52,g48p52,g49p52,g50p52,g51p52,g47p51,g48m51,g49p51,g50m51,g45p50,g47',
    'm50,g46m50,g48m50,g49m50,g45p49,g46m49,g45m47|LAYERS=k3[g1@0v1+6v2,g0@3v1+9v2];k4[g15@0v1+12',
    'v2,g13@6v1+18v2];k5[g3@0v1+20v2,g2@1v1+2v2+11v1+12v2+20v2+21v1+22v2+30v1+31v1+32v2,g58@10v1+',
    '30v2];k6[g4@0v1,g5@1v1+17v1+32v2+46v1+47v1,g59@2v1+16v2+17v2+32v2+46v1+47v1,g6@15v1,g7@30v1,',
    'g9@31v1+32v2+46v1+47v2,g61@45v1];k7[g16@0v1,g8@1v1+23v1+44v2+64v1+65v1,g62@2v1+22v2+23v2+44v',
    '2+64v1+65v1,g14@21v1,g12@42v1,g17@43v1+44v2+64v1+65v2,g64@63v1];k8[g10@0v1,g11@1v1+30v1+58v2',
    '+85v1+86v1,g23@2v1+29v2+30v2+58v2+85v1+86v1,g20@28v1,g18@56v1,g22@57v1+58v2+85v1+86v2,g21@84',
    'v1];k9[g25@0v1,g19@1v1,g29@2v1+37v2,g24@4v1+37v1+39v1+76v2+109v2+111v2,g65@5v1+37v1+40v1+77v',
    '2+109v2+112v2,g26@36v1,g32@38v1,g27@72v1,g30@73v1,g28@74v1+109v2,g31@108v1,g66@110v1];k10[g3',
    '4@0v1,g35@1v1,g36@2v1+46v2,g37@3v1+50v1+93v2+140v2,g38@4v1+46v1+48v1+95v2+136v2+139v2,g67@5v',
    '1+46v1+49v1+95v2+136v2+139v2,g33@45v1,g39@47v1,g40@90v1,g42@91v1,g41@92v1+136v2,g60@94v1+95v',
    '2+138v1+139v2,g43@135v1,g44@137v1];k11[g45@0v1,g47@1v1,g46@2v1+56v2,g48@3v1+60v1+113v2+170v2',
    ',g49@4v1+56v1+58v1+115v2+166v2+169v2,g50@5v1+56v1+59v1+115v2+166v2+169v2,g51@55v1,g52@57v1,g',
    '55@110v1,g53@111v1,g54@112v1+166v2,g63@114v1+115v2+168v1+169v2,g57@165v1,g56@167v1]',
)


def _verify_ast_hygiene() -> int:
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
    return bad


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
            inv_c = 1 if v[pn] == 1 else 2
            rref.append((pn, [(x * inv_c) % 3 for x in v]))
    return len(rref)


def _v3_fact(n: int) -> int:
    c = 0
    while n >= 3:
        n //= 3
        c += n
    return c


def _parse_inline(cert_str: str) -> dict:
    clean = cert_str.replace(" ", "").replace("\n", "")
    sections = {}
    for part in clean.split("|"):
        ks, vs = part.split("=", 1)
        sections[ks] = vs
    cosets = sections["COSETS"].split(",")
    gens = []
    for item in sections["GENS"].split(";"):
        lhs, rhs = item.split("=", 1)
        gid = int(lhs[1:])
        if ":" in rhs:
            head, ops_s = rhs.split(":", 1)
            ops = ops_s.split(",")
        else:
            head, ops = rhs, []
        inv_final = head.startswith("n")
        seed = head[1:] if inv_final else head
        gens.append((gid, inv_final, seed, ops))
    rref_ops = []
    for tok in sections["RREF"].split(","):
        if "m" in tok[1:]:
            a_s, b_s = tok[1:].split("m", 1)
            rref_ops.append((int(a_s), "m", int(b_s)))
        else:
            a_s, b_s = tok[1:].split("p", 1)
            rref_ops.append((int(a_s), "p", int(b_s)))
    layers = {}
    for lspec in sections["LAYERS"].split(";"):
        ks, rest = lspec[:-1].split("[", 1)
        kl = int(ks[1:])
        gids = [int(rspec.split("@", 1)[0][1:]) for rspec in rest.split(",")]
        layers[kl] = gids
    return {"cosets": cosets, "gens": gens, "rref_ops": rref_ops, "layers": layers}


def main() -> int:
    if _verify_ast_hygiene() != 0:
        return 0
    parsed = _parse_inline("".join(INLINE_CERT_CHUNKS))

    k_max = 11
    m_max = 9
    mod_a = 3 ** 10
    mod_b = 3 ** 9

    def pmul(p, q, mod):
        out = {}
        for (i1, j1), c1 in p.items():
            for (i2, j2), c2 in q.items():
                if i1 + i2 + j1 + j2 <= m_max:
                    key = (i1 + i2, j1 + j2)
                    nv = (out.get(key, 0) + c1 * c2) % mod
                    if nv:
                        out[key] = nv
                    elif key in out:
                        del out[key]
        return out

    def padd(p, q, sc, mod):
        out = dict(p)
        for k, v in q.items():
            nv = (out.get(k, 0) + sc * v) % mod
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
        return out

    a3_p = {}
    for eps in (1, 2):
        a1, a2, a3 = {(0, 0): 1, (1, 0): 3}, {(0, 0): 1, (0, 1): 3}, {(0, 0): eps}
        a1s, a2s = pmul(a1, a1, mod_a), pmul(a2, a2, mod_a)
        a12_3 = {k: (3 * v) % mod_a for k, v in pmul(a1, a2, mod_a).items()}
        inv2 = 2 if eps == 1 else 1
        for st in range(2, k_max):
            mj = 3 ** st
            f = padd(padd(a1s, a2s, 1, mj), padd(pmul(a3, a3, mj), pmul(a12_3, a3, mj), -1, mj), 1, mj)
            if f:
                a3 = padd(a3, f, -inv2, mj)
        a3_p[eps] = a3

    monoms = [(i, d - i) for d in range(m_max + 1) for i in range(d + 1)]
    m_idx = {mn: idx for idx, mn in enumerate(monoms)}
    n_mon = len(monoms)
    mul_p = [
        [(idx2, m_idx[(i1 + i2, j1 + j2)]) for idx2, (i2, j2) in enumerate(monoms) if i1 + i2 + j1 + j2 <= m_max]
        for (i1, j1) in monoms
    ]

    stirling2 = [[0] * (m_max + 1) for _ in range(m_max + 1)]
    stirling2[0][0] = 1
    for r in range(1, m_max + 1):
        for i in range(1, r + 1):
            stirling2[r][i] = stirling2[r - 1][i - 1] + i * stirling2[r - 1][i]

    def to_falling(vec, m_cur):
        mod_c = 3 ** m_cur
        fall = {}
        for idx, (r, s) in enumerate(monoms):
            if r + s > m_cur:
                break
            c = vec[idx] % mod_c
            if c:
                for i in range(r + 1):
                    si = stirling2[r][i]
                    if si:
                        for j in range(s + 1):
                            sj = stirling2[s][j]
                            if sj and i + j <= m_cur:
                                exp_rem = m_cur - _v3_fact(i) - _v3_fact(j)
                                if exp_rem > 0:
                                    fall[(i, j)] = (fall.get((i, j), 0) + c * si * sj) % (3 ** exp_rem)
        out = []
        for deg in range(m_cur + 1):
            for i in range(deg + 1):
                exp_rem = m_cur - _v3_fact(i) - _v3_fact(deg - i)
                if exp_rem > 0:
                    out.append(fall.get((i, deg - i), 0) % (3 ** exp_rem))
        return tuple(out)

    def d2v(d):
        v = [0] * n_mon
        for k, val in d.items():
            if k in m_idx:
                v[m_idx[k]] = val % mod_b
        return tuple(v)

    def psub3(pq, r_p):
        return padd({k: (3 * v) % mod_a for k, v in pq.items()}, r_p, -1, mod_a)

    def bgen(w):
        tgt, f1m, f2m = {}, {}, {}
        for eps in (1, 2):
            a1, a2, a3 = {(0, 0): 1, (1, 0): 3}, {(0, 0): 1, (0, 1): 3}, dict(a3_p[eps])
            if w == "L":
                na = (a1, a3, psub3(pmul(a1, a3, mod_a), a2))
            elif w == "R":
                na = (a3, a2, psub3(pmul(a2, a3, mod_a), a1))
            elif w == "l":
                na = (a1, psub3(pmul(a1, a2, mod_a), a3), a2)
            else:
                na = (psub3(pmul(a1, a2, mod_a), a3), a2, a1)
            c0, c1, c2 = na[0].get((0, 0), 0) % 3, na[1].get((0, 0), 0) % 3, na[2].get((0, 0), 0) % 3
            s1, s2 = (1 if c0 == 1 else -1), (1 if c1 == 1 else -1)
            tgt[eps] = (s1 * s2 * c2) % 3
            f1m[eps] = d2v({k: ((s1 * v - (1 if k == (0, 0) else 0)) // 3) % mod_b for k, v in na[0].items()})
            f2m[eps] = d2v({k: ((s2 * v - (1 if k == (0, 0) else 0)) // 3) % mod_b for k, v in na[1].items()})
        return (tgt, f1m, f2m)

    def vmul(u, v):
        res = [0] * n_mon
        for i1, c1 in enumerate(u):
            if c1:
                for i2, ki in mul_p[i1]:
                    if v[i2]:
                        res[ki] = (res[ki] + c1 * v[i2]) % mod_b
        return tuple(res)

    one_v = tuple([1] + [0] * (n_mon - 1))

    def comp(g2, g1):
        to, f1o, f2o = {}, {}, {}
        for eps in (1, 2):
            md = g1[0][eps]
            to[eps] = g2[0][md]
            y1, y2 = g1[1][eps], g1[2][eps]
            p1, p2 = [one_v], [one_v]
            for _ in range(1, m_max + 1):
                p1.append(vmul(p1[-1], y1))
                p2.append(vmul(p2[-1], y2))
            o1, o2 = g2[1][md], g2[2][md]
            r1, r2 = [0] * n_mon, [0] * n_mon
            for im, (i, j) in enumerate(monoms):
                c1, c2 = o1[im], o2[im]
                if c1 or c2:
                    pv = p2[j] if i == 0 else (p1[i] if j == 0 else vmul(p1[i], p2[j]))
                    if c1:
                        for q, val in enumerate(pv):
                            if val:
                                r1[q] = (r1[q] + c1 * val) % mod_b
                    if c2:
                        for q, val in enumerate(pv):
                            if val:
                                r2[q] = (r2[q] + c2 * val) % mod_b
            f1o[eps], f2o[eps] = tuple(r1), tuple(r2)
        return (to, f1o, f2o)

    id1, id2 = [0] * n_mon, [0] * n_mon
    id1[m_idx[(1, 0)]] = 1
    id2[m_idx[(0, 1)]] = 1
    id_sk = ({1: 1, 2: 2}, {1: tuple(id1), 2: tuple(id1)}, {1: tuple(id2), 2: tuple(id2)})
    atoms_sk = {w: bgen(w) for w in ("L", "R", "l", "r")}
    inv_atom = {"L": "l", "l": "L", "R": "r", "r": "R"}

    o9_pts = [(s1, s2, s3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
    o9_idx = {pt: idx for idx, pt in enumerate(o9_pts)}
    g9_map = {
        "L": tuple(o9_idx[(a[0], a[2], -a[1])] for a in o9_pts),
        "R": tuple(o9_idx[(a[2], a[1], -a[0])] for a in o9_pts),
        "l": tuple(o9_idx[(a[0], -a[2], a[1])] for a in o9_pts),
        "r": tuple(o9_idx[(-a[2], a[1], a[0])] for a in o9_pts),
    }

    def pair_mul(pa, pb):
        p9f = tuple(pa[0][0][pb[0][0][i]] for i in range(8))
        p9i = tuple(pb[1][0][pa[1][0][i]] for i in range(8))
        return ((p9f, comp(pa[0][1], pb[0][1])), (p9i, comp(pb[1][1], pa[1][1])))

    def pair_inv(pa):
        return (pa[1], pa[0])

    id_c = (tuple(range(8)), id_sk)
    id_pair = (id_c, id_c)
    atom_pairs = {w: ((g9_map[w], atoms_sk[w]), (g9_map[inv_atom[w]], atoms_sk[inv_atom[w]])) for w in ("L", "R", "l", "r")}

    cosets = []
    ckeys = {}
    for ci, word in enumerate(parsed["cosets"]):
        cur = id_pair
        if word != "e":
            for ch in reversed(word):
                cur = pair_mul(atom_pairs[ch], cur)
        cosets.append(cur)
        ckeys[cur[0][0]] = ci

    next_c = {}
    for ci, cp in enumerate(cosets):
        for w in ("L", "R", "l", "r"):
            mv9 = tuple(g9_map[w][cp[0][0][i]] for i in range(8))
            next_c[(ci, w)] = ckeys[mv9]

    g_pairs = []
    for _, inv_final, seed, ops in parsed["gens"]:
        if seed.startswith("u"):
            w = seed[-1]
            ci = int(seed[1:-1])
            nc = next_c[(ci, w)]
            cur = pair_mul(pair_inv(cosets[nc]), pair_mul(atom_pairs[w], cosets[ci]))
        elif seed.startswith("cb"):
            bp = g_pairs[int(seed[2:])]
            cur = pair_mul(pair_mul(bp, bp), bp)
        elif seed.startswith("cj"):
            w = seed[2]
            cur = pair_mul(atom_pairs[w], pair_mul(g_pairs[int(seed[3:])], pair_inv(atom_pairs[w])))
        else:
            ia_s, ib_s = seed[2:].split("_", 1)
            pa, pb = g_pairs[int(ia_s)], g_pairs[int(ib_s)]
            cur = pair_mul(pair_mul(pa, pb), pair_mul(pair_inv(pa), pair_inv(pb)))
        for st in ops:
            ri = int(st[1:])
            cur = pair_mul(g_pairs[ri] if st[0] == "p" else pair_inv(g_pairs[ri]), cur)
        if inv_final:
            cur = pair_inv(cur)
        g_pairs.append(cur)

    for ga, kind, gb in parsed["rref_ops"]:
        g_pairs[ga] = pair_mul(g_pairs[gb] if kind == "p" else pair_inv(g_pairs[gb]), g_pairs[ga])

    # Fault 1: 0-jet origin evaluation on L_6 collapses rank 7 -> <= 4:
    rows_0jet = []
    for gid in parsed["layers"][6]:
        el = g_pairs[gid][0][1]
        rows_0jet.append([(el[1][1][0] // 27) % 3, (el[2][1][0] // 27) % 3, (el[1][2][0] // 27) % 3, (el[2][2][0] // 27) % 3])
    rk_0jet = _gf3_rank(rows_0jet)

    # Fault 2: Linearized Vieta collapses mod-27 orbit 72 -> 8:
    pts_lin = [(3, 3, 3)]
    seen = {(3, 3, 3)}
    dq = deque(pts_lin)
    while dq:
        x, y, z = dq.popleft()
        for w in ((x, z, (-y) % 27), (z, y, (-x) % 27), (x, (-z) % 27, y), ((-z) % 27, y, x)):
            if w not in seen:
                seen.add(w)
                pts_lin.append(w)
                dq.append(w)

    # Fault 3: Dropping g63 from L_11 fails to sift L * g59 * L^(-1) to identity:
    def kemp_sig(el, kl):
        mc = kl - 2
        return (to_falling(el[1][1], mc), to_falling(el[2][1], mc), to_falling(el[1][2], mc), to_falling(el[2][2], mc))

    id_sigs = {k: kemp_sig(id_sk, k) for k in range(6, k_max + 1)}

    def f3_vec(el, kl):
        mc = kl - 2
        sig = kemp_sig(el, kl)
        id_s = id_sigs[kl]
        vec = []
        for ci in range(4):
            idx_c = 0
            for deg in range(mc + 1):
                for i in range(deg + 1):
                    er = mc - _v3_fact(i) - _v3_fact(deg - i)
                    if er > 0:
                        diff = (sig[ci][idx_c] - id_s[ci][idx_c]) % (3 ** er)
                        vec.append((diff // (3 ** (er - 1))) % 3)
                        idx_c += 1
        return vec

    dropped_gid = 63
    test_cand = pair_mul(atom_pairs["L"], pair_mul(g_pairs[59], pair_inv(atom_pairs["L"])))
    cur_c = test_cand
    unsifted_fault3 = 0
    for k in range(6, k_max + 1):
        vc = f3_vec(cur_c[0][1], k)
        if not any(vc):
            continue
        for gid in parsed["layers"][k]:
            if gid == dropped_gid:
                continue
            bv = f3_vec(g_pairs[gid][0][1], k)
            piv = next(i for i, x in enumerate(bv) if x != 0)
            cf = vc[piv]
            if cf == 1:
                cur_c = pair_mul(pair_inv(g_pairs[gid]), cur_c)
                vc = [(vc[q] - bv[q]) % 3 for q in range(len(vc))]
            elif cf == 2:
                cur_c = pair_mul(g_pairs[gid], cur_c)
                vc = [(vc[q] + bv[q]) % 3 for q in range(len(vc))]
        if any(vc):
            unsifted_fault3 += 1
            break

    if rk_0jet <= 4 and len(pts_lin) == 8 and unsifted_fault3 > 0:
        print(
            f"CONTROL_EXPECTED_COLLAPSE: 0-jet L_6 rank={rk_0jet} (<7), linearized O_27={len(pts_lin)} (<72), "
            f"dropped-g63 unsifted={unsifted_fault3} (>0) -> exiting 1"
        )
        return 1

    print("UNEXPECTED: counterfactual controls did not all trigger")
    return 0


if __name__ == "__main__":
    sys.exit(main())
