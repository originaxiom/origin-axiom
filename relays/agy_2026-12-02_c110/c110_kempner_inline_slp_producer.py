#!/usr/bin/env python3
"""Self-Contained Inline-SLP Producer for Card AGY-C110 (Refiles Q0155 per M40, 0 of 19).

Proves and verifies the Kempner 3-adic congruence tower law d_3..d_11 = [2, 2, 3, 7, 7, 7, 12, 14, 14]
(|G_11| = 24 * 3^68) from the inline group-SLP and sparse GF(3)-RREF certificate stated verbatim on
the claim card (zero external JSON or branch data files read; identifications: none, imports: none,
zero Standard-Model nouns, strictly 0 of 19):
1. Parses COSETS (24 G_2 Schreier coset words), GENS (68 Hall generator recipes), RREF (154 intra-layer
   Gauss-Jordan updates), and LAYERS (all 68 sparse GF(3)-RREF vectors across k = 3..11) from the
   canonical inline certificate string (SHA-256 prefix 77f5dc85b6d8199f).
2. Replays the inline SLP directly as literal permutations in Sym(52488) on the full unquotiented orbit
   O_729 = <L, R> . (3, 3, 3) mod 729 (zero V_4 quotient, zero Hensel chart), confirming |O_729| = 52488,
   all forward/inverse identities, exact fiber GF(3) ranks [2, 2, 3, 7] for k = 3..6, and exact identity
   action on O_729 for all 54 higher-layer generators in k = 7..11.
3. Replays the inline SLP in exact degree-<=9 Hensel-Kempner falling-factorial coordinates on S_11,
   verifying coordinate-for-coordinate equality with all 68 inline sparse GF(3)-RREF vectors (lower bound
   |G_11| >= 24 * 3^68), and sifts all 96 Reidemeister-Schreier words, all 272 G_k-conjugates, all 68
   cubes, and all 2278 unordered basis commutators to the identity (unsifted == 0, upper bound
   |G_11| <= 24 * 3^68), establishing cubing ranks [2, 2, 3, 7, 7, 7, 12, 14] and L_4 pure translations.
"""

import ast
from collections import deque
import hashlib
import json
import pathlib
import sys

import numpy as np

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
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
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


def v3_fact(n: int) -> int:
    c = 0
    while n >= 3:
        n //= 3
        c += n
    return c


def parse_inline_cert(cert_str: str) -> dict:
    clean = cert_str.replace(" ", "").replace("\n", "")
    sections = {}
    for part in clean.split("|"):
        k_s, v_s = part.split("=", 1)
        sections[k_s] = v_s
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
    layers = []
    for lspec in sections["LAYERS"].split(";"):
        ks, rest = lspec[:-1].split("[", 1)
        kl = int(ks[1:])
        entries = []
        for rspec in rest.split(","):
            gs, nzs = rspec.split("@", 1)
            gid = int(gs[1:])
            sparse = {}
            for pair_s in nzs.split("+"):
                cs, vs = pair_s.split("v", 1)
                sparse[int(cs)] = int(vs)
            entries.append((gid, sparse))
        layers.append((kl, entries))
    return {
        "canon": clean,
        "cosets": cosets,
        "gens": gens,
        "rref_ops": rref_ops,
        "layers": layers,
    }


def replay_group_slp(parsed: dict, id_el, atom_map: dict, comp_fn, o9_key_fn):
    inv_atom = {"L": "l", "l": "L", "R": "r", "r": "R"}

    def pair_mul(pa, pb):
        return (comp_fn(pa[0], pb[0]), comp_fn(pb[1], pa[1]))

    def pair_inv(pa):
        return (pa[1], pa[0])

    id_pair = (id_el, id_el)
    atom_pairs = {w: (atom_map[w], atom_map[inv_atom[w]]) for w in ("L", "R", "l", "r")}
    op_count = 0

    coset_pairs = []
    coset_keys = {}
    for idx_c, word in enumerate(parsed["cosets"]):
        cur = id_pair
        if word != "e":
            for ch in reversed(word):
                cur = pair_mul(atom_pairs[ch], cur)
                op_count += 1
        coset_pairs.append(cur)
        coset_keys[o9_key_fn(cur[0])] = idx_c

    next_coset = {}
    for idx_c, cp in enumerate(coset_pairs):
        for w in ("L", "R", "l", "r"):
            moved = comp_fn(atom_map[w], cp[0])
            next_coset[(idx_c, w)] = coset_keys[o9_key_fn(moved)]

    g_pairs = []
    for idx_g, (gid, inv_final, seed, ops) in enumerate(parsed["gens"]):
        if gid != idx_g:
            raise ValueError("Generator index mismatch")
        if seed.startswith("u"):
            w = seed[-1]
            ci = int(seed[1:-1])
            nc = next_coset[(ci, w)]
            cur = pair_mul(pair_inv(coset_pairs[nc]), pair_mul(atom_pairs[w], coset_pairs[ci]))
            op_count += 2
        elif seed.startswith("cb"):
            bi = int(seed[2:])
            bp = g_pairs[bi]
            cur = pair_mul(pair_mul(bp, bp), bp)
            op_count += 2
        elif seed.startswith("cj"):
            w = seed[2]
            bi = int(seed[3:])
            cur = pair_mul(atom_pairs[w], pair_mul(g_pairs[bi], pair_inv(atom_pairs[w])))
            op_count += 2
        elif seed.startswith("cm"):
            ia_s, ib_s = seed[2:].split("_", 1)
            pa, pb = g_pairs[int(ia_s)], g_pairs[int(ib_s)]
            cur = pair_mul(pair_mul(pa, pb), pair_mul(pair_inv(pa), pair_inv(pb)))
            op_count += 3
        else:
            raise ValueError(f"Unknown seed {seed}")
        for step in ops:
            kind = step[0]
            ri = int(step[1:])
            if kind == "p":
                cur = pair_mul(g_pairs[ri], cur)
            elif kind == "m":
                cur = pair_mul(pair_inv(g_pairs[ri]), cur)
            else:
                raise ValueError(f"Unknown step {step}")
            op_count += 1
        if inv_final:
            cur = pair_inv(cur)
        g_pairs.append(cur)

    for ga, kind, gb in parsed["rref_ops"]:
        if kind == "p":
            g_pairs[ga] = pair_mul(g_pairs[gb], g_pairs[ga])
        else:
            g_pairs[ga] = pair_mul(pair_inv(g_pairs[gb]), g_pairs[ga])
        op_count += 1

    return coset_pairs, next_coset, g_pairs, op_count


def _verify_full_o729_permutations(parsed: dict) -> dict:
    mod = 729
    rt = (3, 3, 3)
    pts = [rt]
    pos = {rt: 0}
    dq = deque([rt])
    while dq:
        x, y, z = dq.popleft()
        moves = (
            (x, z, (x * z - y) % mod),
            (z, y, (y * z - x) % mod),
            (x, (x * y - z) % mod, y),
            ((x * y - z) % mod, y, x),
        )
        for mv in moves:
            if mv not in pos:
                pos[mv] = len(pts)
                pts.append(mv)
                dq.append(mv)
    n_pts = len(pts)

    p_id = np.arange(n_pts, dtype=np.int32)
    atoms = {
        "L": np.array([pos[(x, z, (x * z - y) % mod)] for (x, y, z) in pts], dtype=np.int32),
        "R": np.array([pos[(z, y, (y * z - x) % mod)] for (x, y, z) in pts], dtype=np.int32),
        "l": np.array([pos[(x, (x * y - z) % mod, y)] for (x, y, z) in pts], dtype=np.int32),
        "r": np.array([pos[((x * y - z) % mod, y, x)] for (x, y, z) in pts], dtype=np.int32),
    }
    pts_arr = np.array(pts, dtype=np.int32)

    seen_o9 = {}
    o9_reps = []
    for idx_p, (x, y, z) in enumerate(pts):
        k9 = (x % 9, y % 9, z % 9)
        if k9 not in seen_o9:
            seen_o9[k9] = idx_p
            o9_reps.append(idx_p)
    o9_rep_arr = np.array(o9_reps, dtype=np.int32)

    def comp_perm(p2, p1):
        return p2[p1]

    def o9_key_perm(p):
        mapped = pts_arr[p[o9_rep_arr]] % 9
        return tuple(int(v) for v in mapped.reshape(-1))

    coset_pairs, _, g_pairs, _ = replay_group_slp(parsed, p_id, atoms, comp_perm, o9_key_perm)

    inv_failures = 0
    for pf, pi in coset_pairs:
        if not np.array_equal(pf[pi], p_id):
            inv_failures += 1
    for pf, pi in g_pairs:
        if not np.array_equal(pf[pi], p_id):
            inv_failures += 1

    direct_ranks = []
    trivial_below_failures = 0
    cube_failures = 0
    higher_kernel_checks = 0

    for kl, entries in parsed["layers"]:
        if kl <= 6:
            mk_prev = 3 ** (kl - 1)
            mk_cur = 3 ** kl
            seen_fib = {}
            fib_reps = []
            for idx_p, (x, y, z) in enumerate(pts):
                fk = (x % mk_prev, y % mk_prev, z % mk_prev)
                if fk not in seen_fib:
                    seen_fib[fk] = idx_p
                    fib_reps.append(idx_p)
            rep_idx = np.array(fib_reps, dtype=np.int32)
            base_xyz = pts_arr[rep_idx] % mk_cur

            rref = []
            for gid, _ in entries:
                pf = g_pairs[gid][0]
                if np.any((pts_arr[pf] - pts_arr) % mk_prev != 0):
                    trivial_below_failures += 1
                pf3 = pf[pf[pf]]
                if np.any((pts_arr[pf3] - pts_arr) % mk_cur != 0):
                    cube_failures += 1
                shift = (((pts_arr[pf[rep_idx]] % mk_cur - base_xyz) % mk_cur) // mk_prev) % 3
                vec = shift.reshape(-1).tolist()
                for piv, rv in rref:
                    c = vec[piv]
                    if c:
                        vec = [(vec[q] - c * rv[q]) % 3 for q in range(len(vec))]
                pn = next((q for q, x in enumerate(vec) if x != 0), None)
                if pn is not None:
                    ic = 1 if vec[pn] == 1 else 2
                    rref.append((pn, [(x * ic) % 3 for x in vec]))
            direct_ranks.append(len(rref))
        else:
            for gid, _ in entries:
                pf = g_pairs[gid][0]
                if not np.array_equal(pf, p_id):
                    trivial_below_failures += 1
                higher_kernel_checks += 1

    return {
        "o729_size": n_pts,
        "o9_size": len(o9_reps),
        "coset_count": len(coset_pairs),
        "direct_perm_ranks_k3_k6": direct_ranks,
        "higher_layer_ker_g6_verified": higher_kernel_checks,
        "inv_failures": inv_failures,
        "trivial_below_failures": trivial_below_failures,
        "cube_failures": cube_failures,
    }


def main() -> int:
    ast_bad = _verify_ast_hygiene()
    inline_cert = "".join(INLINE_CERT_CHUNKS)
    cert_sha16 = hashlib.sha256(inline_cert.encode("utf-8")).hexdigest()[:16]
    parsed = parse_inline_cert(inline_cert)

    k_max = 11
    m_max = k_max - 2
    mod_a = 3 ** (k_max - 1)
    mod_b = 3 ** m_max
    mod_full = 3 ** k_max

    def pmul_dict(p, q, mod):
        out = {}
        for (i1, j1), c1 in p.items():
            if c1:
                for (i2, j2), c2 in q.items():
                    if i1 + i2 + j1 + j2 <= m_max and c2:
                        key = (i1 + i2, j1 + j2)
                        out[key] = (out.get(key, 0) + c1 * c2) % mod
        return {k: v for k, v in out.items() if v}

    def padd_dict(p, q, sc, mod):
        out = dict(p)
        for k, v in q.items():
            nv = (out.get(k, 0) + sc * v) % mod
            if nv:
                out[k] = nv
            elif k in out:
                del out[k]
        return out

    a3_poly = {}
    hensel_failures = 0
    val_bound_checks = 0
    for eps in (1, 2):
        a1 = {(0, 0): 1, (1, 0): 3}
        a2 = {(0, 0): 1, (0, 1): 3}
        a3 = {(0, 0): eps}
        a1s, a2s = pmul_dict(a1, a1, mod_a), pmul_dict(a2, a2, mod_a)
        a12_3 = {k: (3 * v) % mod_a for k, v in pmul_dict(a1, a2, mod_a).items()}
        inv2 = 2 if eps == 1 else 1
        for st in range(2, k_max):
            mj = 3 ** st
            f = padd_dict(
                padd_dict(a1s, a2s, 1, mj),
                padd_dict(pmul_dict(a3, a3, mj), pmul_dict(a12_3, a3, mj), -1, mj),
                1,
                mj,
            )
            if f:
                a3 = padd_dict(a3, f, -inv2, mj)
        f_fin = padd_dict(
            padd_dict(a1s, a2s, 1, mod_a),
            padd_dict(pmul_dict(a3, a3, mod_a), pmul_dict(a12_3, a3, mod_a), -1, mod_a),
            1,
            mod_a,
        )
        if f_fin:
            hensel_failures += 1
        a3_poly[eps] = a3
        for k, c in a3.items():
            rem = (c - (eps if k == (0, 0) else 0)) % mod_a
            if rem % 3 != 0:
                hensel_failures += 1
            bv = (rem // 3) % mod_b
            if bv and (k[0] + k[1]) >= 1:
                if bv % (3 ** (k[0] + k[1] - 1)) != 0:
                    hensel_failures += 1
                val_bound_checks += 1

    poised_triples = set()
    poised_failures = 0
    for eps_g in (1, 2):
        for b1_g in range(3 * m_max):
            for b2_g in range(3 * m_max):
                if v3_fact(b1_g) + v3_fact(b2_g) < m_max:
                    a3_eval = 0
                    for (mi, mj_p), coeff_v in a3_poly[eps_g].items():
                        a3_eval = (a3_eval + coeff_v * (b1_g ** mi) * (b2_g ** mj_p)) % mod_a
                    xv = (3 * (1 + 3 * b1_g)) % mod_full
                    yv = (3 * (1 + 3 * b2_g)) % mod_full
                    zv = (3 * a3_eval) % mod_full
                    if (xv * xv + yv * yv + zv * zv - xv * yv * zv) % mod_full != 0:
                        poised_failures += 1
                    poised_triples.add((xv, yv, zv))

    monoms = [(i, deg - i) for deg in range(m_max + 1) for i in range(deg + 1)]
    m_idx = {mn: idx for idx, mn in enumerate(monoms)}
    n_mon = len(monoms)
    mul_pairs = [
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
                                exp_rem = m_cur - v3_fact(i) - v3_fact(j)
                                if exp_rem > 0:
                                    fall[(i, j)] = (fall.get((i, j), 0) + c * si * sj) % (3 ** exp_rem)
        out = []
        for deg in range(m_cur + 1):
            for i in range(deg + 1):
                exp_rem = m_cur - v3_fact(i) - v3_fact(deg - i)
                if exp_rem > 0:
                    out.append(fall.get((i, deg - i), 0) % (3 ** exp_rem))
        return tuple(out)

    def d2v(d):
        v = [0] * n_mon
        for k, val in d.items():
            if k in m_idx:
                v[m_idx[k]] = val % mod_b
        return tuple(v)

    def poly_sub3(pq, r_p):
        return padd_dict({k: (3 * v) % mod_a for k, v in pq.items()}, r_p, -1, mod_a)

    def build_gen(w):
        tgt, f1m, f2m = {}, {}, {}
        for eps in (1, 2):
            a1, a2, a3 = {(0, 0): 1, (1, 0): 3}, {(0, 0): 1, (0, 1): 3}, dict(a3_poly[eps])
            if w == "L":
                na = (a1, a3, poly_sub3(pmul_dict(a1, a3, mod_a), a2))
            elif w == "R":
                na = (a3, a2, poly_sub3(pmul_dict(a2, a3, mod_a), a1))
            elif w == "l":
                na = (a1, poly_sub3(pmul_dict(a1, a2, mod_a), a3), a2)
            else:
                na = (poly_sub3(pmul_dict(a1, a2, mod_a), a3), a2, a1)
            c0, c1, c2 = na[0].get((0, 0), 0) % 3, na[1].get((0, 0), 0) % 3, na[2].get((0, 0), 0) % 3
            s1, s2 = (1 if c0 == 1 else -1), (1 if c1 == 1 else -1)
            tgt[eps] = (s1 * s2 * c2) % 3
            f1m[eps] = d2v({k: ((s1 * v - (1 if k == (0, 0) else 0)) // 3) % mod_b for k, v in na[0].items()})
            f2m[eps] = d2v({k: ((s2 * v - (1 if k == (0, 0) else 0)) // 3) % mod_b for k, v in na[1].items()})
        return (tgt, f1m, f2m)

    def poly_vec_mul(u, v):
        res = [0] * n_mon
        for i1, c1 in enumerate(u):
            if c1:
                for i2, ki in mul_pairs[i1]:
                    if v[i2]:
                        res[ki] = (res[ki] + c1 * v[i2]) % mod_b
        return tuple(res)

    one_vec = tuple([1] + [0] * (n_mon - 1))

    def compose_sk(g2, g1):
        to, f1o, f2o = {}, {}, {}
        for eps in (1, 2):
            md = g1[0][eps]
            to[eps] = g2[0][md]
            y1, y2 = g1[1][eps], g1[2][eps]
            p1, p2 = [one_vec], [one_vec]
            for _ in range(1, m_max + 1):
                p1.append(poly_vec_mul(p1[-1], y1))
                p2.append(poly_vec_mul(p2[-1], y2))
            o1, o2 = g2[1][md], g2[2][md]
            r1, r2 = [0] * n_mon, [0] * n_mon
            for im, (i, j) in enumerate(monoms):
                c1, c2 = o1[im], o2[im]
                if c1 or c2:
                    pv = p2[j] if i == 0 else (p1[i] if j == 0 else poly_vec_mul(p1[i], p2[j]))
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

    id_f1, id_f2 = [0] * n_mon, [0] * n_mon
    id_f1[m_idx[(1, 0)]] = 1
    id_f2[m_idx[(0, 1)]] = 1
    id_sk = ({1: 1, 2: 2}, {1: tuple(id_f1), 2: tuple(id_f1)}, {1: tuple(id_f2), 2: tuple(id_f2)})
    gens_sk = {w: build_gen(w) for w in ("L", "R", "l", "r")}
    inv_atom = {"L": "l", "l": "L", "R": "r", "r": "R"}

    def kempner_sig(el, kl):
        mc = kl - 2
        return (
            to_falling(el[1][1], mc),
            to_falling(el[2][1], mc),
            to_falling(el[1][2], mc),
            to_falling(el[2][2], mc),
        )

    id_sigs = {k: kempner_sig(id_sk, k) for k in range(3, k_max + 1)}

    o9_pts = [(s1, s2, s3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]
    o9_idx = {pt: idx for idx, pt in enumerate(o9_pts)}
    g9_map = {
        "L": tuple(o9_idx[(a[0], a[2], -a[1])] for a in o9_pts),
        "R": tuple(o9_idx[(a[2], a[1], -a[0])] for a in o9_pts),
        "l": tuple(o9_idx[(a[0], -a[2], a[1])] for a in o9_pts),
        "r": tuple(o9_idx[(-a[2], a[1], a[0])] for a in o9_pts),
    }
    id_comb = (tuple(range(8)), id_sk)
    atoms_comb = {w: (g9_map[w], gens_sk[w]) for w in ("L", "R", "l", "r")}

    def comp_comb(c2, c1):
        p9 = tuple(c2[0][c1[0][i]] for i in range(8))
        return (p9, compose_sk(c2[1], c1[1]))

    def o9_key_comb(c_el):
        return c_el[0]

    coset_comb, next_coset, g_comb, slp_op_count = replay_group_slp(
        parsed, id_comb, atoms_comb, comp_comb, o9_key_comb
    )

    def f3_layer_vec(el, kl):
        mc = kl - 2
        sig = kempner_sig(el, kl)
        id_s = id_sigs[kl]
        vec = []
        for comp_idx in range(4):
            idx_c = 0
            for deg in range(mc + 1):
                for i in range(deg + 1):
                    exp_rem = mc - v3_fact(i) - v3_fact(deg - i)
                    if exp_rem > 0:
                        diff = (sig[comp_idx][idx_c] - id_s[comp_idx][idx_c]) % (3 ** exp_rem)
                        if diff % (3 ** (exp_rem - 1)) != 0:
                            raise ValueError(f"Element not in L_{kl}")
                        vec.append((diff // (3 ** (exp_rem - 1))) % 3)
                        idx_c += 1
        return vec

    coset_failures = 0 if len(coset_comb) == 24 else 1
    for cf_c, ci_c in coset_comb:
        prod_c = comp_comb(cf_c, ci_c)
        if prod_c[0] != id_comb[0] or kempner_sig(prod_c[1], k_max) != id_sigs[k_max]:
            coset_failures += 1

    frozen_layers = {}
    rref_failures = 0
    seen_gids = set()
    all_frozen_pairs = []

    for kl, entries in parsed["layers"]:
        pivs = []
        frozen_layers[kl] = []
        for gid, sparse_dict in entries:
            seen_gids.add(gid)
            f_c, i_c = g_comb[gid]
            if f_c[0] != id_comb[0] or i_c[0] != id_comb[0]:
                rref_failures += 1
            f_sk, i_sk = f_c[1], i_c[1]
            if kempner_sig(compose_sk(f_sk, i_sk), k_max) != id_sigs[k_max]:
                rref_failures += 1
            if kl >= 4 and kempner_sig(f_sk, kl - 1) != id_sigs[kl - 1]:
                rref_failures += 1
            cb_sk = compose_sk(f_sk, compose_sk(f_sk, f_sk))
            if kempner_sig(cb_sk, kl) != id_sigs[kl]:
                rref_failures += 1
            got_vec = f3_layer_vec(f_sk, kl)
            exp_vec = [sparse_dict.get(ci, 0) for ci in range(len(got_vec))]
            if got_vec != exp_vec:
                rref_failures += 1
            piv = min(sparse_dict.keys())
            pivs.append(piv)
            frozen_layers[kl].append((piv, got_vec, (f_sk, i_sk)))
            all_frozen_pairs.append((kl, (f_sk, i_sk)))
        if pivs != sorted(pivs) or len(set(pivs)) != len(pivs):
            rref_failures += 1
        for idx_r, (_, rvec, _) in enumerate(frozen_layers[kl]):
            for idx_o, piv_o in enumerate(pivs):
                if rvec[piv_o] != (1 if idx_r == idx_o else 0):
                    rref_failures += 1

    if seen_gids != set(range(68)):
        rref_failures += 1

    def p_mul(pa, pb):
        return (compose_sk(pa[0], pb[0]), compose_sk(pb[1], pa[1]))

    def p_inv(pa):
        return (pa[1], pa[0])

    def sifts_to_identity(pair, start_k=3):
        cur = pair
        for k in range(start_k, k_max + 1):
            vec = f3_layer_vec(cur[0], k)
            if not any(vec):
                continue
            for piv, bvec, bpair in frozen_layers[k]:
                c = vec[piv]
                if c == 1:
                    cur = p_mul(p_inv(bpair), cur)
                    vec = [(vec[q] - bvec[q]) % 3 for q in range(len(vec))]
                elif c == 2:
                    cur = p_mul(bpair, cur)
                    vec = [(vec[q] + bvec[q]) % 3 for q in range(len(vec))]
            if any(vec):
                return False
        return kempner_sig(cur[0], k_max) == id_sigs[k_max]

    unsifted_count = 0
    schreier_checked = 0
    for ci, (uf_c, ui_c) in enumerate(coset_comb):
        u_f, u_i = uf_c[1], ui_c[1]
        for gn in ("L", "R", "l", "r"):
            nc = next_coset[(ci, gn)]
            unc_f, unc_i = coset_comb[nc][0][1], coset_comb[nc][1][1]
            sch_f = compose_sk(unc_i, compose_sk(gens_sk[gn], u_f))
            sch_i = compose_sk(u_i, compose_sk(gens_sk[inv_atom[gn]], unc_f))
            schreier_checked += 1
            if not sifts_to_identity((sch_f, sch_i), 3):
                unsifted_count += 1

    g_conj_pairs = [(gens_sk[w], gens_sk[inv_atom[w]]) for w in ("L", "R", "l", "r")]
    conj_checked = 0
    cubes_checked = 0
    comms_checked = 0
    for idx_a, (ka, pa) in enumerate(all_frozen_pairs):
        cubes_checked += 1
        cb = p_mul(p_mul(pa, pa), pa)
        if ka < k_max:
            if not sifts_to_identity(cb, ka + 1):
                unsifted_count += 1
        else:
            if kempner_sig(cb[0], k_max) != id_sigs[k_max] or kempner_sig(cb[1], k_max) != id_sigs[k_max]:
                unsifted_count += 1
        for gf, gi in g_conj_pairs:
            conj_checked += 1
            cj = (compose_sk(gf, compose_sk(pa[0], gi)), compose_sk(gf, compose_sk(pa[1], gi)))
            if not sifts_to_identity(cj, ka):
                unsifted_count += 1
        for idx_b in range(idx_a):
            kb, pb = all_frozen_pairs[idx_b]
            comms_checked += 1
            ab = compose_sk(pa[0], pb[0])
            ba = compose_sk(pb[0], pa[0])
            if kempner_sig(ab, k_max) != kempner_sig(ba, k_max):
                cm = (compose_sk(ab, compose_sk(pa[1], pb[1])), compose_sk(ba, compose_sk(pb[1], pa[1])))
                if not sifts_to_identity(cm, max(ka, kb)):
                    unsifted_count += 1

    l4_trans_failures = 0
    for _, _, bp in frozen_layers[4]:
        el4 = bp[0]
        for eps in (1, 2):
            if (
                el4[1][eps][m_idx[(1, 0)]] % 9 != 1
                or el4[1][eps][m_idx[(0, 1)]] % 9 != 0
                or el4[2][eps][m_idx[(1, 0)]] % 9 != 0
                or el4[2][eps][m_idx[(0, 1)]] % 9 != 1
            ):
                l4_trans_failures += 1
            for qm in ((2, 0), (1, 1), (0, 2)):
                if el4[1][eps][m_idx[qm]] % 9 != 0 or el4[2][eps][m_idx[qm]] % 9 != 0:
                    l4_trans_failures += 1

    dims = [len(frozen_layers[k]) for k in range(3, k_max + 1)]
    cubing_ranks = []
    for k in range(3, k_max):
        rows = []
        for _, _, bpair in frozen_layers[k]:
            cb = p_mul(p_mul(bpair, bpair), bpair)
            v = f3_layer_vec(cb[0], k + 1)
            for rp, rv in rows:
                c = v[rp]
                if c:
                    v = [(v[q] - c * rv[q]) % 3 for q in range(len(v))]
            pn = next((q for q, x in enumerate(v) if x != 0), None)
            if pn is not None:
                ic = 1 if v[pn] == 1 else 2
                rows.append((pn, [(x * ic) % 3 for x in v]))
        cubing_ranks.append(len(rows))

    o729_check = _verify_full_o729_permutations(parsed)

    log3_k = []
    acc = 0
    for d in dims:
        acc += d
        log3_k.append(acc)
    g11_order_str = str(24 * (3 ** log3_k[-1]))

    rref_ok = rref_failures == 0
    all_ok = (
        ast_bad == 0
        and hensel_failures == 0
        and poised_failures == 0
        and len(poised_triples) == 540
        and coset_failures == 0
        and rref_ok
        and unsifted_count == 0
        and schreier_checked == 96
        and conj_checked == 272
        and cubes_checked == 68
        and comms_checked == 2278
        and l4_trans_failures == 0
        and dims == [2, 2, 3, 7, 7, 7, 12, 14, 14]
        and cubing_ranks == [2, 2, 3, 7, 7, 7, 12, 14]
        and o729_check["o729_size"] == 52488
        and o729_check["direct_perm_ranks_k3_k6"] == [2, 2, 3, 7]
        and o729_check["higher_layer_ker_g6_verified"] == 54
        and o729_check["inv_failures"] == 0
        and o729_check["trivial_below_failures"] == 0
        and o729_check["cube_failures"] == 0
    )
    if not all_ok:
        raise AssertionError("AGY-C110 internal verification failed")

    payload = {
        "card": "AGY-C110",
        "refiles": "Q0155",
        "inline_cert_sha256_16": cert_sha16,
        "inline_cert_len": len(inline_cert),
        "slp_group_compositions": slp_op_count,
        "poised_grid_points_verified": len(poised_triples),
        "valuation_bound_terms_checked": val_bound_checks,
        "o729_full_permutation_verification": o729_check,
        "hall_closure": {
            "schreier_words_sifted": schreier_checked,
            "conjugates_sifted": conj_checked,
            "cubes_sifted": cubes_checked,
            "basis_commutators_sifted": comms_checked,
            "unsifted_residuals": unsifted_count,
        },
        "l4_translation_failures_mod9": l4_trans_failures,
        "dims_k3_k11": dims,
        "cubing_ranks_k3_k10": cubing_ranks,
        "log3_K_k3_k11": log3_k,
        "G11_order_str": g11_order_str,
        "all_controls_passed": all_ok,
    }

    if len(sys.argv) > 1:
        pathlib.Path(sys.argv[1]).write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    direct_rk = o729_check["direct_perm_ranks_k3_k6"]
    ker_g6 = o729_check["higher_layer_ker_g6_verified"]
    print(
        f"DECISIVE: E1 inline SLP & O_729 check: "
        f"cert_sha={cert_sha16} slp_ops={slp_op_count} "
        f"o729_ranks={direct_rk} ker_g6={ker_g6} rref_ok={rref_ok}"
    )
    print(
        f"DECISIVE: E2 Hall polycyclic tower k=3..11: "
        f"dims={dims} cubing={cubing_ranks} log3K11={log3_k[-1]} "
        f"G11={g11_order_str} comms={comms_checked} unsifted={unsifted_count}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
