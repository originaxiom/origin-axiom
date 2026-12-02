#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0186 (refiling Q0155). The card's inline certificate replayed as permutations, through
k = 9. Standard library and numpy.

    python3 relays/claims/banking/code/sm2_Q0186_tower.py            # the checks (several hours: the k = 9 sift)
    python3 relays/claims/banking/code/sm2_Q0186_tower.py --control  # g61 (a layer-6 generator) dropped, at k = 6: the sift leaves residuals, exit 1

  * The certificate (COSETS, GENS, RREF, LAYERS) is the card's BEGIN_SLP ... END_SLP block, copied below. Its 6155
    non-space bytes from COSETS= to the end of k11[...] have SHA-256 prefix 77f5dc85b6d8199f, as the card says.
  * The replay, on any finite set on which L and R act:
    - the coset words u_c, composed right to left, and w(c) found on O_9;
    - g<m> from its seed: u<c><w> = u_w(c)^-1 o w o u_c, cb<i> = g_i^3, cj<w><i> = w g_i w^-1, and
      cm<i>_<j> = g_i g_j g_i^-1 g_j^-1;
    - the steps p<r> (left-multiply by g_r) and m<r> (by g_r^-1), then the prefix n (invert);
    - then the 154 RREF updates in order.
  * On the full orbit O_729 (52488 points):
    - layers 3..6 are trivial mod 3^(k-1), have exponent 3 mod 3^k, and have translation F_3-ranks [2, 2, 3, 7];
    - the 54 generators of layers 7..11 act as the identity.
  * On the card's Hensel section at k = 9 (S_9: the V_4-representatives a = x/3 mod 3^8 with a_1 = a_2 = 1 mod 3,
    2 * 9^7 = 9565938 points, L and R acting with the card's sign normalization; validated against the full orbit at
    k = 6 and k = 8):
    - each layer k <= 9 is trivial mod 3^(k-2) in a, has exponent 3, and has translation rank d_k;
    - the cubing ranks into k + 1;
    - the upper bound: every Schreier word (96), conjugate by L, R, l, r (160), cube (40) and commutator (780) of the 40
      generators of layers 3..9 sifts to the identity on S_9. The sift at each level solves for the F_3 coefficients on
      chosen coordinates, multiplies, and requires triviality mod the next power, so a wrong solve cannot pass.
    So the generators span K_9, and d_3 .. d_9 are exact.
Not computed: k = 10 and 11 (S_10 has 86 million points and S_11 775 million, beyond permutations here, and I have not
built the card's degree-truncated series chart), hence d_10, d_11 = 14, 14, the cubing ranks into them, and
|G_11| = 24 * 3^68.
"""
import numpy as np, re, sys, time, itertools, hashlib
CONTROL = "--control" in sys.argv
K = 6 if CONTROL else 9
CORE = 'COSETS=e,L,R,l,r,LL,RL,rL,LR,RR,lR,Rl,rl,Lr,lr,RLL,rLL,LRL,RRL,lRL,LrL,lrL,LRR,RRLL|GENS=g0=nu3l;g1=nu4r;g2=u7r:p0,m1;g3=nu12l:p0,m1,p2;g4=u12r:p0,p2;g5=u14l:p1,m2,p3,p4;g6=u14r:p2,p5;g7=nu15L:m1,p2,p3,m5,p6;g8=u16l:m0,p1,p5,m6,m7;g9=u16r:p1,p2,p3,p4,m7;g10=nu17R:m2,m5,p6;g11=nu22L:m2,m3,p5,m6,m7,p10;g12=nu23L:m1,m2,m7,p9,m8;g13=cb0;g14=ncjR0:p0,m1,p9;g15=cb1;g16=ncm1_0:p2,p3,m4,p5,m6,p7,m9,m8,p14;g17=ncb2:m5,m6,m7,m9,p8,m14;g18=cjL2:p2,m3,m4,p5,m10,m11;g19=ncjl2:p2,p3,p4,m5,p6,m9,p8,m10,m18;g20=cjr2:p2,m3,p6,p14,m11,m18;g21=ncm2_0:m3,p4,m5,m6,m8,m12,m14,m11,p20;g22=cm2_1:p3,p4,m7,p9,p8,m12,m16,p17,p11,m18,m20,m21;g23=ncb3:m4,p5,m6,p8,m12,m14,m16,p17,p10,m11,p18,p20,m21,m22;g24=cjL3:p3,p4,m6,p9,m8,p12,p16,p17,p10,m11,p20,p19;g25=ncjR3:p3,m4,p5,m9,m8,p12,m16,p17,p11,p20,p21,p23,m19,p24;g26=cjl3:p3,p5,m7,p9,m8,p14,p16,m17,m11,m20,m21,p23,m19,p24,p25;g27=ncjr3:p3,m6,p7,m9,p8,m12,m14,m10,p20;g28=ncm3_0:m6,p7,m9,p8,p12,m17,m10,m11,p18,p20,p22,p19,p24,p25,m27;g29=ncm3_1:p4,m5,m6,p7,m8,m14,p16,p17,m11,p18,m20,m21,p23,p24,m26;g30=ncm3_2:m10,p11,p18,m19,p25;g31=ncb4:m8,p12,p14,m16,p17,p11,p18,p20,p21,p19,p24,m27,m28;g32=ncjL4:m4,m7,m9,m8,m12,m14,p16,m17,m10,p20,m21,m19,p25,m28,m29,m30;g33=cjR4:m4,p7,p9,m8,p10,m11,p18,p19,p31;g34=ncjl4:m5,p6,p7,p9,p12,p16,p17,m10,m11,m18,p20,p19,m24,p27,m31;g35=ncjr4:p4,p5,m6,m7,m9,m12,m16,m17,m18,m20,m21,p19,m24,m26,p27,m29,p30,m31,p32,p33,m34;g36=cm4_0:m4,p5,m6,p7,p9,m8,p12,p14,p16,p17,p18,m21,p25,p26,m29,p30,m31,m32,p33,p34,p35;g37=cm4_1:p4,m5,p6,m7,m9,p8,p12,p16,p17,p10,m20,m21,m25,m26,m29,p32,m36;g38=ncm4_2:p10,p19,p26,m27,p30,p32,p33,m34,m35,p36,p37;g39=cm4_3:p19,p25,m26,p27,p28,m30,m31,m32,m35,p36,p37,p38;g40=cb5:m8,p14,m17,p11,p18,m25,m26,p27,m28,m30,p31,m32,p33,p34,m36,p37,m38,p39;g41=cjL5:m4,p5,m7,m9,m14,p16,p10,p18,p20,m21,m23,p19,p24,p25,p27,p28,m29,p32,p34,m37,p38,m40;g42=cjR5:p6,p8,p12,m14,p17,p10,m11,p18,p20,m21,p23,m19,m24,m25,m26,m27,p32,m33,m34,m37;g43=cjl5:m4,p5,p8,p12,p14,m16,p17,m10,p20,p23,p19,p24,p26,p27,p31,m32,m33,p34,m35,p37,m38,p39,m40,p41,p42;g44=ncjr5:p6,m7,m9,m8,m10,m11,p18,p20,m23,m19,m25,m26,p27,p28,p32,m33,m34,m35,m36,m37,p38,p41,m42;g45=cm5_0:m4,p5,m6,m7,m9,p11,p18,m21,m23,m24,p25,p26,m27,m28,p29,m30,p31,m34,m36,m37,p39,m40,p41;g46=ncm5_1:p4,m5,p6,p7,p9,m8,p16,m10,p11,m18,m20,p23,p19,m25,m26,m28,m29,p30,p31,p32,m33,m34,m35,m36,p37,m39,m41,p42,p43,p44,m45;g47=cm5_2:m10,m19,p26,p27,m28,m30,p32,p35,p36,p38,p39,p40,p41,m42,p43;g48=ncm5_3:m25,m26,p27,m28,m30,p31,m32,p36,m37,p38,m39,p42,m43,p44,p45,m46,m47;g49=ncm5_4:p25,m27,p28,p31,m33,p34,p35,p37,p39,m40,m42,p44,p46,p47;g50=ncb6:m14,m17,p10,m11,p27,m31,p32,p33,p35,m36,m37,m38,p39,p42,m43,m44,p47,p48,m49;g51=ncjL6:p4,p6,m8,p12,p17,p10,p18,m20,m23,p19,m24,m25,p26,p27,m28,m29,m32,p33,m34,p35,m36,p37,p38,p40,m42,m43,p44,p45,p47,m48,m50;g52=cjR6:m4,m5,m6,m7,m9,p16,p17,p10,m18,m20,p23,p19,m25,p26,p27,m28,p29,m30,p31,m32,m33,p34,m37,m38,m39,p40,m42,p43,p44,m45,m46,p47,m48,p50,m51;g53=cjl6:p5,m7,m9,m8,p12,p14,m16,p17,p11,p18,m20,p23,m24,p25,p26,p27,m28,m29,p30,m33,m35,p36,m37,m39,m40,p41,p42,m43,p44,m45,p46,m47,m49,m50,m51,p52;g54=ncjr6:p5,p8,m10,m11,m18,p21,m23,p19,p24,p26,p28,m29,m30,m31,p33,m34,m36,p39,p40,p42,m43,p44,p45,p46,m47,p49,p53;g55=ncm6_0:p7,p9,p8,p16,p11,m18,m23,m25,p26,p28,m29,m30,m31,m32,p33,m34,m35,m37,m38,m40,p41,p43,m44,m46,p47,p48,m54;g56=cm6_1:m7,m9,p8,m12,m16,m17,p10,p11,p20,p21,p23,m27,m28,m29,m32,p34,m36,p37,m38,p41,p44,p45,m47,m48,p49,m51,m53,p54;g57=ncm6_3:m19,p25,p28,m31,m33,m34,m35,p36,p37,p38,m39,p40,m45,p46,m47,p48,m49,p50,p51,m54;g58=cb13;g59=cb15:m3,p58,p9;g60=ncm15_13:p8,m12,m14,p17,m11,m20,p21,p22,m19,m24,p25,m26,m27,m28,p29,p31,m32,m34,m35,p36,p38,p40,p42,m43;g61=cb58:m6,p9;g62=cb59;g63=cjL59:p59,m61,m8,m12,m14,m16,p17,p10,m11,m18,m20,m21,m22,m19,p24,p28,m29,p30,p31,p32,m35,p36,p37,p38,m39,m40,p41,p42,m45,m46,p49,p50,m51,p53,p54,p56,m57;g64=cb61;g65=cb62:m21,m23,p19,m24,m25,m26,m29,m30,p31;g66=ncb64:m21,p19,p24,p25,p26,p27,m28,m29,m30,p31,m32;g67=cb65|RREF=g3m58,g2m58,g4m61,g5p61,g59m61,g7p61,g9p61,g4p9,g6m9,g7p9,g5m7,g4p59,g5p59,g4m5,g16p64,g8m64,g62m64,g14m64,g12p64,g17p64,g8p17,g12p17,g8m12,g8m14,g8p62,g10p21,g11p21,g18m21,g11p22,g10p18,g11p18,g10m20,g11p23,g25p66,g19m66,g29m66,g26p66,g32m66,g27m66,g30m66,g28p66,g19m31,g29p31,g26p31,g28m31,g19m28,g24p28,g26m28,g27m28,g25p30,g19p30,g24m30,g26m30,g27p30,g19p27,g26p27,g19p32,g26p32,g25m26,g19p26,g24m26,g24p65,g19p29,g34m44,g35m44,g36m44,g37p44,g33p44,g39p44,g41m44,g43p44,g35m43,g38p43,g33p43,g39p43,g40p43,g42m43,g41p43,g36m60,g38p60,g39m41,g40p41,g34p42,g35p42,g34m40,g35p40,g36m40,g38m40,g34m39,g38m39,g33m39,g35m67,g37p67,g38p67,g36p38,g35p37,g36m37,g34p36,g35p36,g34p35,g47m56,g48p56,g49p56,g50m56,g52p56,g54m56,g45m57,g47p57,g48m57,g50m57,g51m57,g52m57,g55p57,g54p57,g45m63,g46p63,g49p63,g45m54,g47m54,g49m54,g50m54,g51p54,g53m54,g47p53,g46m53,g48m53,g49m53,g51m53,g52m53,g45p55,g47m55,g46p55,g49p55,g50m55,g51m55,g52p55,g47p52,g46p52,g48p52,g49p52,g50p52,g51p52,g47p51,g48m51,g49p51,g50m51,g45p50,g47m50,g46m50,g48m50,g49m50,g45p49,g46m49,g45m47|LAYERS=k3[g1@0v1+6v2,g0@3v1+9v2];k4[g15@0v1+12v2,g13@6v1+18v2];k5[g3@0v1+20v2,g2@1v1+2v2+11v1+12v2+20v2+21v1+22v2+30v1+31v1+32v2,g58@10v1+30v2];k6[g4@0v1,g5@1v1+17v1+32v2+46v1+47v1,g59@2v1+16v2+17v2+32v2+46v1+47v1,g6@15v1,g7@30v1,g9@31v1+32v2+46v1+47v2,g61@45v1];k7[g16@0v1,g8@1v1+23v1+44v2+64v1+65v1,g62@2v1+22v2+23v2+44v2+64v1+65v1,g14@21v1,g12@42v1,g17@43v1+44v2+64v1+65v2,g64@63v1];k8[g10@0v1,g11@1v1+30v1+58v2+85v1+86v1,g23@2v1+29v2+30v2+58v2+85v1+86v1,g20@28v1,g18@56v1,g22@57v1+58v2+85v1+86v2,g21@84v1];k9[g25@0v1,g19@1v1,g29@2v1+37v2,g24@4v1+37v1+39v1+76v2+109v2+111v2,g65@5v1+37v1+40v1+77v2+109v2+112v2,g26@36v1,g32@38v1,g27@72v1,g30@73v1,g28@74v1+109v2,g31@108v1,g66@110v1];k10[g34@0v1,g35@1v1,g36@2v1+46v2,g37@3v1+50v1+93v2+140v2,g38@4v1+46v1+48v1+95v2+136v2+139v2,g67@5v1+46v1+49v1+95v2+136v2+139v2,g33@45v1,g39@47v1,g40@90v1,g42@91v1,g41@92v1+136v2,g60@94v1+95v2+138v1+139v2,g43@135v1,g44@137v1];k11[g45@0v1,g47@1v1,g46@2v1+56v2,g48@3v1+60v1+113v2+170v2,g49@4v1+56v1+58v1+115v2+166v2+169v2,g50@5v1+56v1+59v1+115v2+166v2+169v2,g51@55v1,g52@57v1,g55@110v1,g53@111v1,g54@112v1+166v2,g63@114v1+115v2+168v1+169v2,g57@165v1,g56@167v1]'
ok = {"certificate": len(CORE) == 6155 and hashlib.sha256(CORE.encode()).hexdigest()[:16] == "77f5dc85b6d8199f"}
def orbit(N):
    def L(c): x, y, z = c // (N * N), (c // N) % N, c % N; return x * N * N + z * N + (x * z - y) % N
    def R(c): x, y, z = c // (N * N), (c // N) % N, c % N; return z * N * N + y * N + (y * z - x) % N
    seen = np.array([3 * N * N + 3 * N + 3], dtype=np.int64); fr = seen
    while len(fr):
        nx = np.unique(np.concatenate([L(fr), R(fr)]))
        nx = nx[~np.isin(nx, seen)]
        seen = np.union1d(seen, nx); fr = nx
    O = seen
    Lp = np.searchsorted(O, L(O)).astype(np.int32); Rp = np.searchsorted(O, R(O)).astype(np.int32)
    return O, Lp, Rp
def inv(p): q = np.empty_like(p); q[p] = np.arange(len(p), dtype=p.dtype); return q
def comp(a, b): return a[b]            # a o b : apply b then a
def parse(core):
    cos = core[len("COSETS="):core.index("|")].split(",")
    gens = core[core.index("GENS=") + 5:core.index("|RREF=")].split(";")
    rref = core[core.index("RREF=") + 5:core.index("|LAYERS=")].split(",")
    layers = core[core.index("LAYERS=") + 7:]
    return cos, gens, rref, layers
def build(core, Lp, Rp, word_perm9):
    n = len(Lp); idn = np.arange(n, dtype=np.int32)
    W = {"L": Lp, "R": Rp, "l": inv(Lp), "r": inv(Rp)}
    cos, gens, rref, layers = parse(core)
    def word(w):
        p = idn
        for ch in reversed(w if w != "e" else ""): p = comp(W[ch], p)   # right-to-left: last letter acts first
        return p
    U = [word(w) for w in cos]
    # w(c) on O_9 via word_perm9
    P9 = [word_perm9(w) for w in cos]
    def wc(c, ch):
        target = word_perm9(ch + (cos[c] if cos[c] != "e" else ""))
        return next(i for i, q in enumerate(P9) if np.array_equal(q, target))
    G = []; Gi = []
    for spec in gens:
        name, rhs = spec.split("=")
        assert name == "g%d" % len(G)
        seed, _, steps = rhs.partition(":")
        neg = seed[0] == "n"
        s = seed[1:] if neg else seed
        m = re.fullmatch(r"u(\d+)([LRlr])|cb(\d+)|cj([LRlr])(\d+)|cm(\d+)_(\d+)", s)
        if m.group(1):
            c, ch = int(m.group(1)), m.group(2)
            cur = comp(inv(U[wc(c, ch)]), comp(W[ch], U[c]))
        elif m.group(3):
            i = int(m.group(3)); cur = comp(G[i], comp(G[i], G[i]))
        elif m.group(4):
            ch, i = m.group(4), int(m.group(5)); chi = {"L": "l", "l": "L", "R": "r", "r": "R"}[ch]
            cur = comp(W[ch], comp(G[i], W[chi]))
        else:
            i, j = int(m.group(6)), int(m.group(7))
            cur = comp(G[i], comp(G[j], comp(Gi[i], Gi[j])))
        for st in (steps.split(",") if steps else []):
            k = int(st[1:])
            cur = comp(G[k], cur) if st[0] == "p" else comp(Gi[k], cur)
        if neg: cur = inv(cur)
        G.append(cur); Gi.append(inv(cur))
    for st in rref:
        m = re.fullmatch(r"g(\d+)([pm])(\d+)", st); a, op, b = int(m.group(1)), m.group(2), int(m.group(3))
        G[a] = comp(G[b] if op == "p" else Gi[b], G[a]); Gi[a] = inv(G[a])
    lay = {}
    for m in re.finditer(r"k(\d+)\[([^\]]*)\]", layers):
        lay[int(m.group(1))] = [int(x.split("@")[0][1:]) for x in m.group(2).split(",")]
    return G, Gi, lay

def section(k):
    """S_k: V_4-representatives a = x/3 mod 3^(k-1) with a_1 = a_2 = 1 mod 3; L, R act with the card's sign normalization."""
    M = 3 ** (k - 1); T = 3 ** (k - 2)
    t = np.arange(T, dtype=np.int64)
    a1 = np.repeat(1 + 3 * t, T) % M; a2 = np.tile(1 + 3 * t, T) % M
    pts = []
    for eps in (1, 2):
        A = np.full(a1.shape, eps, dtype=np.int64)
        for j in range(1, k - 1):                      # lift A digit by digit: A^2 - 3 a1 a2 A + a1^2 + a2^2 = 0 mod 3^(j+1)
            mod = 3 ** (j + 1); best = None
            for d in range(3):
                Ad = (A + d * 3 ** j) % mod
                f = (Ad * Ad - 3 * a1 * a2 % mod * Ad + a1 * a1 + a2 * a2) % mod
                best = np.where(f == 0, Ad, A if best is None else best) if best is not None else np.where(f == 0, Ad, A)
            A = best
        f = (A * A - 3 * a1 * a2 % M * A + a1 * a1 + a2 * a2) % M
        assert np.all(f == 0)
        pts.append(np.stack([a1, a2, A % M], axis=1))
    P = np.concatenate(pts)
    code = lambda Q: (Q[:, 0] * M + Q[:, 1]) * M + Q[:, 2]
    order = np.argsort(code(P)); P = P[order]; C = code(P)
    def norm(Q):
        s1 = np.where(Q[:, 0] % 3 == 1, 1, -1); s2 = np.where(Q[:, 1] % 3 == 1, 1, -1); s3 = s1 * s2
        return np.stack([(s1 * Q[:, 0]) % M, (s2 * Q[:, 1]) % M, (s3 * Q[:, 2]) % M], axis=1)
    def act(Q, which):
        x, y, z = Q[:, 0], Q[:, 1], Q[:, 2]
        if which == "L": return np.stack([x, z, (3 * x * z - y) % M], axis=1)
        return np.stack([z, y, (3 * y * z - x) % M], axis=1)
    perms = {}
    for w in ("L", "R"):
        Q = norm(act(P, w)); idx = np.searchsorted(C, code(Q)); assert np.all(C[idx] == code(Q)); perms[w] = idx.astype(np.int32)
    return P, perms["L"], perms["R"]

t0 = time.time()
O9, L9, R9 = orbit(9); W9 = {"L": L9, "R": R9, "l": inv(L9), "r": inv(R9)}
def word_perm9(w):
    p = np.arange(len(L9), dtype=np.int32)
    for ch in reversed(w.replace("e", "")): p = comp(W9[ch], p)
    return p
# ---------------------------------------------------------------- the full orbit O_729
O6, L6, R6 = orbit(729)
G6, G6i, lay = build(CORE, L6, R6, word_perm9)
X6 = np.stack([O6 // (729 * 729), (O6 // 729) % 729, O6 % 729], axis=1).astype(np.int64)
def frank(rows):
    M = np.array(rows, dtype=np.int64) % 3; r = 0
    for c in range(M.shape[1]):
        if r == M.shape[0]: break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        p_ = r + nz[0]; M[[r, p_]] = M[[p_, r]]
        if M[r, c] == 2: M[r] = (2 * M[r]) % 3
        for i in np.nonzero(M[:, c])[0]:
            if i != r: M[i] = (M[i] - M[i, c] * M[r]) % 3
        r += 1
    return r
o729 = []
for k in (3, 4, 5, 6):
    lo, hi = 3 ** (k - 1), 3 ** k
    triv = all(np.all((X6[G6[g]] - X6) % lo == 0) for g in lay[k]); expo = all(np.all((X6[G6[g][G6[g][G6[g]]]] - X6) % hi == 0) for g in lay[k])
    vecs = [(((X6[G6[g]] - X6) % hi) // lo).reshape(-1) for g in lay[k]]; nzc = np.nonzero(np.any(np.array(vecs) != 0, axis=0))[0]
    o729.append((frank([v[nzc] for v in vecs]), triv, expo))
hi54 = [g for k in lay if k >= 7 for g in lay[k]]
id54 = len(hi54) == 54 and all(np.all(X6[G6[g]] == X6) for g in hi54)
print("O_729 (%d points): layers 3..6 (rank, trivial below, exponent 3) %s; the %d generators of layers 7..11 act as the identity: %s; layer sizes %s"
      % (len(O6), o729, len(hi54), id54, {k: len(v) for k, v in lay.items()}), flush=True)
ok["O_729"] = [x[0] for x in o729] == [2, 2, 3, 7] and all(x[1] and x[2] for x in o729) and id54
del G6, G6i, X6
# ---------------------------------------------------------------- the Hensel section S_K
P_, Lp, Rp = section(K)
G, Gi, lay = build(CORE, Lp, Rp, word_perm9)
if CONTROL:
    lay = {k: [g for g in v if g != 61] for k, v in lay.items()}
X = P_.astype(np.int32)
n = len(P_); idn = np.arange(n, dtype=np.int32)
levels = [k for k in sorted(lay) if k <= K]
basis = {k: lay[k] for k in levels}
print("S_%d: %d points  (%.0fs)" % (K, n, time.time() - t0), flush=True)
solver = {}
def trans(p, k):
    return ((((X[p] - X) % 3 ** (k - 1)) // 3 ** (k - 2)) % 3).astype(np.int8).reshape(-1)
# per level: the basis translation matrix, its pivot columns, for solving coefficients over F_3
def f3_rank(M):
    M = M.copy() % 3; r = 0
    for c in range(M.shape[1]):
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0: continue
        p_ = r + nz[0]; M[[r, p_]] = M[[p_, r]]
        if M[r, c] == 2: M[r] = (2 * M[r]) % 3
        for i in range(M.shape[0]):
            if i != r and M[i, c]: M[i] = (M[i] - M[i, c] * M[r]) % 3
        r += 1
        if r == M.shape[0]: break
    return r
def f3_inv(A):
    m = A.shape[0]; M = np.concatenate([A % 3, np.eye(m, dtype=np.int64)], axis=1)
    for c in range(m):
        p_ = c + np.nonzero(M[c:, c])[0][0]; M[[c, p_]] = M[[p_, c]]
        if M[c, c] == 2: M[c] = (2 * M[c]) % 3
        for i in range(m):
            if i != c and M[i, c]: M[i] = (M[i] - M[i, c] * M[c]) % 3
    return M[:, m:]
for k in levels:
    B = np.array([trans(G[g], k) for g in basis[k]], dtype=np.int8)
    m = B.shape[0]; cols = []
    for c in np.nonzero(np.any(B != 0, axis=0))[0]:
        if f3_rank(B[:, cols + [c]]) == len(cols) + 1: cols.append(int(c))
        if len(cols) == m: break
    if len(cols) < m: cols = cols + [cols[-1]] * (m - len(cols))     # (only under the control, a short basis)
    try:
        solver[k] = (cols, f3_inv(B[:, cols].astype(np.int64)))
    except IndexError:
        solver[k] = None
    del B
def sift(p):
    cur = p
    for k in levels:
        if not np.all((X[cur] - X) % 3 ** (k - 2) == 0): return False
        if solver[k] is None: return False
        cols, Binv = solver[k]; v = trans(cur, k)
        if np.any(v != 0):
            c = (v[cols] @ Binv) % 3          # c B_I = v_I
            for g, ci in zip(basis[k], c):
                for _ in range(int(ci)): cur = comp(Gi[g], cur)
        if not np.all((X[cur] - X) % 3 ** (k - 1) == 0): return False
    return bool(np.all(X[cur] == X))
W = {"L": Lp, "R": Rp, "l": inv(Lp), "r": inv(Rp)}; Wi = {"L": W["l"], "l": W["L"], "R": W["r"], "r": W["R"]}
cos, gens, rref, layers_txt = parse(CORE)
def word(w):
    p = idn
    for ch in reversed(w.replace("e", "")): p = comp(W[ch], p)
    return p
U = [word(w) for w in cos]; P9 = [word_perm9(w) for w in cos]
def wc(c, ch):
    target = word_perm9(ch + (cos[c] if cos[c] != "e" else ""))
    return next(i for i, q in enumerate(P9) if np.array_equal(q, target))
low = [g for k in levels for g in basis[k]]
ranks = {}
for k in levels:
    triv = all(np.all((X[G[g]] - X) % 3 ** (k - 2) == 0) for g in basis[k])
    expo = all(np.all((X[G[g][G[g][G[g]]]] - X) % 3 ** (k - 1) == 0) for g in basis[k])
    B = np.array([trans(G[g], k) for g in basis[k]], dtype=np.int8)
    cub = f3_rank(np.array([trans(G[g][G[g][G[g]]], k + 1) for g in basis[k]], dtype=np.int8)) if k + 1 <= K else None
    ranks[k] = (f3_rank(B), triv, expo, cub)
    print("S_%d, layer %d: %d generators, trivial mod 3^(k-2) %s, exponent 3 %s, F_3-rank %d, cubing rank into layer k + 1: %s  (%.0fs)" % (K, k, len(basis[k]), triv, expo, ranks[k][0], cub, time.time() - t0), flush=True)
fails = {"schreier": 0, "conj": 0, "cube": 0, "comm": 0}; counts = dict.fromkeys(fails, 0)
for c in range(24):
    for ch in "LRlr":
        counts["schreier"] += 1; fails["schreier"] += not sift(comp(inv(U[wc(c, ch)]), comp(W[ch], U[c])))
print("Schreier words: %d, unsifted %d  (%.0fs)" % (counts["schreier"], fails["schreier"], time.time() - t0), flush=True)
for g in low:
    for ch in "LRlr":
        counts["conj"] += 1; fails["conj"] += not sift(comp(W[ch], comp(G[g], Wi[ch])))
    counts["cube"] += 1; fails["cube"] += not sift(comp(G[g], comp(G[g], G[g])))
print("conjugates %d unsifted %d; cubes %d unsifted %d  (%.0fs)" % (counts["conj"], fails["conj"], counts["cube"], fails["cube"], time.time() - t0), flush=True)
for a, b in itertools.combinations(low, 2):
    counts["comm"] += 1; fails["comm"] += not sift(comp(G[a], comp(G[b], comp(Gi[a], Gi[b]))))
    if counts["comm"] % 100 == 0: print("  commutators %d, unsifted so far %d  (%.0fs)" % (counts["comm"], fails["comm"], time.time() - t0), flush=True)
print("commutators %d unsifted %d  (%.0fs)" % (counts["comm"], fails["comm"], time.time() - t0), flush=True)
dims = [ranks[k][0] for k in levels]; cubs = [ranks[k][3] for k in levels if ranks[k][3] is not None]
ok["layers"] = (dims == [2, 2, 3, 7, 7, 7, 12] and cubs == [2, 2, 3, 7, 7, 7] and all(ranks[k][1] and ranks[k][2] for k in levels))
ok["sift"] = sum(fails.values()) == 0 and counts == {"schreier": 96, "conj": 160, "cube": 40, "comm": 780}
print("S_%d: layer ranks %s, cubing ranks %s; sift %s, unsifted %s" % (K, dims, cubs, counts, fails))
print("DECISIVE: the card's inline certificate (6155 bytes, SHA-256 prefix 77f5dc85b6d8199f) replays: on O_729 the layer ranks are [2, 2, 3, 7] and the 54"
      " generators of layers 7..11 are the identity: %s" % (ok["certificate"] and ok["O_729"]))
print("DECISIVE: on the Hensel section S_9, d_3 .. d_9 = [2, 2, 3, 7, 7, 7, 12] with injective cubing ranks [2, 2, 3, 7, 7, 7], and all 96 Schreier"
      " words, 160 conjugates, 40 cubes and 780 commutators of layers 3..9 sift to the identity, so these d_k are exact: %s" % (ok["layers"] and ok["sift"]))
print("NOT COMPUTED: k = 10, 11 (d_10 = d_11 = 14, the cubing ranks into them, |G_11| = 24 * 3^68)")
good = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("RETURN: the certificate reproduces exactly through k = 9; d_10, d_11 and |G_11| are not reproduced" if good
                      else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v]))
sys.exit(0 if good else 1)
