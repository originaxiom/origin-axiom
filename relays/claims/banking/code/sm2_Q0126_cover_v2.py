"""sm2 (fam1-v1-unset-05): recomputation of Q0126's C1, C2 (as far as the card defines it) and C3 from the card's definitions
(numpy and the standard library). Run: python3 relays/claims/banking/code/sm2_Q0126_cover_v2.py [--control]   (from the repository root)
tilde_G_k as in my Q0116 script; 2T = SL(2, F_3) as matrices mod 3; hat_G_k = <(tilde_sigma, T_S), (tilde_C, T_C)>. The 14 manifolds'
presentations are read from main's frozen census (data/census/census_le6_one_cusped.json, SHA-256 checked); surjection counts do
not depend on the presentation. Lifts through tilde_G_3, tilde_G_4, tilde_G_5 by fibres of the kernels (orders 9, 9, 27).
Control: T_C = [[0, 2], [1, 2]] in place of [[0, 2], [1, 1]] (another element of 2T), and the s447 relator with its last letter
dropped."""
import sys, math, json, hashlib, itertools
import numpy as np
CTRL = '--control' in sys.argv
ok = {}
s2 = 1 / math.sqrt(2)
def qmul(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return (a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2, a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2, a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2, a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2)
qkey = lambda q: tuple(round(x, 9) + 0.0 for x in q)
QS, QC, E = (0, s2, s2, 0), (0.5, 0.5, 0.5, 0.5), (1.0, 0, 0, 0)
grp = {qkey(E): E}; fr = [E]
while fr:
    nx = []
    for a in fr:
        for g in (QS, QC):
            b = qmul(g, a)
            if qkey(b) not in grp: grp[qkey(b)] = b; nx.append(b)
    fr = nx
Q = list(grp.values()); qi = {qkey(q): i for i, q in enumerate(Q)}; nQ = len(Q)
QMUL = np.array([[qi[qkey(qmul(a, b))] for b in Q] for a in Q]); QINV = np.array([qi[qkey((q[0], -q[1], -q[2], -q[3]))] for q in Q])
q1, qm1, iQS, iQC = qi[qkey(E)], qi[qkey((-1.0, 0, 0, 0))], qi[qkey(QS)], qi[qkey(QC)]
# 2T = SL(2, F_3)
T2 = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(3), repeat=4) if (a * d - b * c) % 3 == 1]
ti = {m: i for i, m in enumerate(T2)}; nT = len(T2)
def mm(A, B): return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) % 3 for j in range(2)) for i in range(2))
TMUL = np.array([[ti[mm(a, b)] for b in T2] for a in T2]); TINV = np.array([next(j for j, b in enumerate(T2) if mm(a, b) == ((1, 0), (0, 1))) for a in T2])
t1, tm1 = ti[((1, 0), (0, 1))], ti[((2, 0), (0, 2))]
TS, TC = ti[((0, 2), (1, 0))], ti[((0, 2), (1, 2) if CTRL else (1, 1))]
def tpow(t, n):
    r = t1
    for _ in range(n): r = TMUL[t, r]
    return r
def qpow(q, n):
    r = q1
    for _ in range(n): r = QMUL[q, r]
    return r
# ---------- C1: 2O x 2T ----------
def closure(gens, mul_, e):
    S = {e}; fr = [e]
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = mul_(g, a)
                if b not in S: S.add(b); nx.append(b)
        fr = nx
    return S
mOT = lambda a, b: (int(QMUL[a[0], b[0]]), int(TMUL[a[1], b[1]]))
OT = closure([(iQS, TS), (iQC, TC)], mOT, (q1, t1))
R = (int(QMUL[iQS, iQC]), int(TMUL[TS, TC]))
def ordq(q):
    n, r = 1, q
    while r != q1: r = QMUL[q, r]; n += 1
    return n
def ordt(t):
    n, r = 1, t
    while r != t1: r = TMUL[t, r]; n += 1
    return n
R12 = (int(qpow(R[0], 12)), int(tpow(R[1], 12)))
rel2T = tpow(TS, 2) == tpow(TC, 3) == tpow(TMUL[TS, TC], 3) == tm1
print('DECISIVE: C1: |2O| = %d, |2T| = %d, T_S^2 = T_C^3 = (T_S T_C)^3 = -I: %s; |Im(SL(2, Z) -> 2O x 2T)| = %d; R = S C has order %d in 2O and %d in 2T; R^12 -> (-1, +I): %s'
      % (nQ, nT, rel2T, len(OT), ordq(R[0]), ordt(R[1]), R12 == (qm1, t1)))
ok['C1 2O x 2T'] = nQ == 48 and nT == 24 and rel2T and len(OT) == 1152 and ordq(R[0]) == 8 and ordt(R[1]) == 6 and R12 == (qm1, t1)
# ---------- the Markoff orbits and tilde_G_k, hat_G_k ----------
def setup(N):
    Cf = lambda v: (v[1], v[2], v[0]); sf = lambda v: (v[1], v[0], (v[0] * v[1] - v[2]) % N)
    O = {(3, 3, 3)}; st = [(3, 3, 3)]
    while st:
        v = st.pop()
        for f in (Cf, sf):
            u = f(v)
            if u not in O: O.add(u); st.append(u)
    O = sorted(O); ix = {v: i for i, v in enumerate(O)}
    return O, ix, np.array([ix[Cf(v)] for v in O], dtype=np.int32), np.array([ix[sf(v)] for v in O], dtype=np.int32)
inv = lambda p: np.argsort(p).astype(np.int32)
def mulH(a, b): return (a[0][b[0]], int(QMUL[a[1], b[1]]), int(TMUL[a[2], b[2]]))      # elements (perm, 2O, 2T), right to left
def invH(a): return (inv(a[0]), int(QINV[a[1]]), int(TINV[a[2]]))
def stab(n, gens, b0, probe):
    ident = (np.arange(n, dtype=np.int32), q1, t1)
    T = {b0: ident}; order = [b0]; j = 0
    while j < len(order):
        v = order[j]; j += 1
        for g in gens:
            u = int(g[0][v])
            if u not in T: T[u] = mulH(g, T[v]); order.append(u)
    key = lambda h: (tuple(h[0][probe]), h[1], h[2])
    Hs = {key(ident): ident}
    for v in order:
        for g in gens:
            u = int(g[0][v]); h = mulH(invH(T[u]), mulH(g, T[v])); Hs.setdefault(key(h), h)
    fr = list(Hs.values())
    while fr:
        nx = []
        for a in fr:
            for c in list(Hs.values()):
                d = mulH(a, c)
                if key(d) not in Hs: Hs[key(d)] = d; nx.append(d)
        fr = nx
    return T, Hs, key, len(order)
lv = {}
for k in (3, 4, 5):
    N = 3 ** k; O, ix, C, S = setup(N); n = len(O); b0 = ix[(3, 3, 3)]; probe = np.arange(0, n, max(1, n // 40))[:40]
    gS_t, gC_t = (S, iQS, t1), (C, iQC, t1)               # tilde_G_k (the 2T slot trivial)
    gS_h, gC_h = (S, iQS, TS), (C, iQC, TC)               # hat_G_k
    Tt, Ht, kt, nt = stab(n, [gS_t, gC_t], b0, probe)
    Th, Hh, kh, nh = stab(n, [gS_h, gC_h], b0, probe)
    lv[k] = dict(N=N, O=O, ix=ix, n=n, C=C, S=S, b0=b0, probe=probe, gt=(gS_t, gC_t), Tt=Tt, Ht=Ht, kt=kt, Hh=Hh, kh=kh, nh=nh)
ordT = [lv[k]['n'] * len(lv[k]['Ht']) for k in (3, 4, 5)]; ordH = [lv[k]['nh'] * len(lv[k]['Hh']) for k in (3, 4, 5)]
q8 = {k: [h for h in lv[k]['Hh'].values() if np.array_equal(h[0], np.arange(lv[k]['n'])) and h[1] == q1] for k in (3, 4, 5)}
q8ok = {k: len(q8[k]) == 8 and sorted(ordt(h[2]) for h in q8[k]) == [1, 2, 4, 4, 4, 4, 4, 4] for k in (3, 4, 5)}
# hat_H_3's structure
H3 = list(lv[3]['Hh'].values()); k3 = lv[3]['kh']; Hkey = {k3(h): i for i, h in enumerate(H3)}
M3 = np.array([[Hkey[k3(mulH(a, b))] for b in H3] for a in H3]); I3 = np.array([Hkey[k3(invH(a))] for a in H3]); e3 = Hkey[k3((np.arange(lv[3]['n'], dtype=np.int32), q1, t1))]
comm = {e3}
for a in range(len(H3)):
    for b in range(len(H3)): comm.add(int(M3[M3[I3[a], I3[b]], M3[a, b]]))
fr = list(comm)
while fr:
    nx = []
    for a in fr:
        for b in list(comm):
            c = int(M3[a, b])
            if c not in comm: comm.add(c); nx.append(c)
    fr = nx
centre = [a for a in range(len(H3)) if all(M3[a, b] == M3[b, a] for b in range(len(H3)))]
cls, seen = 0, set()
for a in range(len(H3)):
    if a in seen: continue
    cls += 1; seen |= {int(M3[M3[b, a], I3[b]]) for b in range(len(H3))}
z2T = Hkey.get(k3((np.arange(lv[3]['n'], dtype=np.int32), q1, tm1))); z2O = Hkey.get(k3((np.arange(lv[3]['n'], dtype=np.int32), qm1, t1)))
struct = (len(comm), len(H3) // len(comm), len(centre), cls, z2T in comm, z2O is not None and z2O not in comm)
print('DECISIVE: C1: |tilde_G_k| = %s, |hat_G_k| = %s, |hat_H_k| = %s; ker(hat_G_k -> tilde_G_k) is Q_8 inside hat_H_k: %s; hat_H_3: commutator %d, abelianisation %d, centre %d, %d classes, z_2T in the commutator %s, z_2O not %s'
      % (ordT, ordH, [len(lv[k]['Hh']) for k in (3, 4, 5)], [q8ok[k] for k in (3, 4, 5)], *struct))
ok['C1 hat_G'] = (ordT == [432, 3888, 104976] and ordH == [3456, 31104, 839808] and [len(lv[k]['Hh']) for k in (3, 4, 5)] == [48, 48, 144]
                  and all(q8ok.values()) and struct == (8, 6, 4, 14, True, True))
# ---------- C2 (as defined): the 1D characters of hat_H_3 and H_3^+ ----------
w = np.exp(2j * np.pi / 3)
def weil(sgn):
    Tw = np.diag([1, w ** (2 if sgn == 2 else 1), w ** (2 if sgn == 2 else 1)])
    Sw = np.array([[(1j if sgn == 2 else -1j) / math.sqrt(3) * w ** ((-a * c) if sgn == 2 else (a * c)) for c in range(3)] for a in range(3)])
    Bp = np.array([[1, 0], [0, s2], [0, s2]])
    return Bp.T @ Sw @ Bp, Bp.T @ (Sw @ Tw) @ Bp          # S and C = S T on H_3^+
def rep2T(sgn):
    Sp, Cp = weil(sgn); img = {t1: np.eye(2, dtype=complex)}; fr = [t1]; cons = True
    while fr:
        nx = []
        for a in fr:
            for g, Mg in ((TS, Sp), (TC, Cp)):
                b = int(TMUL[g, a]); Mb = Mg @ img[a]
                if b in img: cons &= np.allclose(img[b], Mb, atol=1e-9)
                else: img[b] = Mb; nx.append(b)
        fr = nx
    return img, cons and len(img) == 24
# the six characters of hat_H_3 / [hat_H_3, hat_H_3]
cos = {}; reps = []
for a in range(len(H3)):
    if a in cos: continue
    c_ = len(reps); reps.append(a)
    for c in comm: cos[int(M3[a, c])] = c_
Qg = np.array([[cos[int(M3[reps[i], reps[j]])] for j in range(len(reps))] for i in range(len(reps))])
def qorder(i):
    n_, x = 1, i
    while x != cos[e3]: x = int(Qg[i, x]); n_ += 1
    return n_
gen = next(i for i in range(len(reps)) if qorder(i) == len(reps))        # the quotient is cyclic of order 6
pw = {cos[e3]: 0}; x = cos[e3]
for p in range(1, len(reps)):
    x = int(Qg[gen, x]); pw[x] = p
chis = {c: (lambda c: (lambda h: np.exp(2j * np.pi * c * pw[cos[h]] / len(reps))))(c) for c in range(len(reps))}
homs = {}
for nm, sgn in (('L_15', 2), ("L'_15", 1)):
    img, cons = rep2T(sgn)
    homs[nm] = (cons, [int(round((sum(np.trace(img[H3[h][2]]) * np.conj(chis[c](h)) for h in range(len(H3))) / len(H3)).real)) for c in chis])
z_triv = all(abs(chis[c](z2T) - 1) < 1e-9 for c in chis)
# K_p's images and N = <<K_p^4>>
L5 = lv[5]; C5, S5 = L5['C'], L5['S']; Ci5 = inv(C5)
Rw = (S5[C5], int(QMUL[iQS, iQC]), int(TMUL[TS, TC])); Lw = (S5[Ci5], int(QMUL[iQS, QINV[iQC]]), int(TMUL[TS, TINV[TC]]))
K = (np.arange(L5['n'], dtype=np.int32), q1, t1)
for g, e in ((Rw, 27), (Lw, 2), (Rw, 3), (Lw, 2), (Rw, 4)):
    for _ in range(e): K = mulH(K, g)
def ordH_(h):
    n_, r = 1, h
    while not (np.array_equal(r[0], np.arange(len(h[0]))) and r[1] == q1 and r[2] == t1): r = mulH(h, r); n_ += 1
    return n_
K4 = mulH(K, mulH(K, mulH(K, K)))
gens5 = [(S5, iQS, TS), (C5, iQC, TC)]
kk = lambda h: (h[0].tobytes(), h[1], h[2])
Nset = {kk(K4): K4}; fr = [K4]
while fr:
    nx = []
    for a in fr:
        for g in gens5:
            for b in (mulH(g, mulH(a, invH(g))), mulH(a, a)):
                if kk(b) not in Nset: Nset[kk(b)] = b; nx.append(b)
            for c in list(Nset.values()):
                b = mulH(a, c)
                if kk(b) not in Nset: Nset[kk(b)] = b; nx.append(b)
    fr = nx
O81 = sorted({tuple(t % 81 for t in v) for v in L5['O']}); i81 = {v: i for i, v in enumerate(O81)}
red = np.array([i81[tuple(t % 81 for t in v)] for v in L5['O']])
N_in_kernel = all(np.array_equal(red[h[0]], red) for h in Nset.values()) and all(h[1] == q1 and h[2] == t1 for h in Nset.values())
kp_img = (Q[K[1]], T2[K[2]], ordt(K[2]), ordH_((K[0], K[1], t1)), ordH_(K))
print('DECISIVE: C2: the %d characters of hat_H_3 are trivial on z_2T: %s; dim Hom(H_3^+, Ind chi) for each chi (Frobenius reciprocity; H_3^+ a representation of 2T: consistent): %s; K_p -> %s in 2O and %s in 2T (order %d), order %d in tilde_G_5 and %d in hat_G_5; N = <<K_p^4>> has %d elements, all fixing O_81 and trivial in 2O x 2T: %s'
      % (len(chis), z_triv, homs, tuple(round(x, 6) for x in kp_img[0]), kp_img[1], kp_img[2], kp_img[3], kp_img[4], len(Nset), N_in_kernel))
ok['C2 defined'] = (len(chis) == 6 and z_triv and all(v[0] and v[1] == [0] * 6 for v in homs.values()) and kp_img[0] == E
                    and kp_img[2] == 4 and kp_img[3] == 3 and kp_img[4] == 12 and len(Nset) == 27 and N_in_kernel)
print('NOT COMPUTED: C2\'s rank-2 unlock ([1, 0, 0] and [0, 1, 0] on the s = 0 branch, [0, 0, 0] on s = 1): the card does not define the branches s, the bundles B_{j,0}^(s) or the push-pull it induces')
# ---------- C3: the 14 manifolds ----------
try:
    raw = open('data/census/census_le6_one_cusped.json', 'rb').read()
except OSError:
    raw = b''
if hashlib.sha256(raw).hexdigest() != '217e996cff6bbd29f45c4516088085e8ab0ddb2a68ec43a05e55990a6cfa932d':
    print('CANNOT COMPUTE: the census file with SHA-256 217e996c... is not in the working tree'); sys.exit(1)
cen = {r['name']: r for r in json.loads(raw)['manifolds']}
NAMES = ['m004', 'm247', 'm266', 's070', 's099', 's136', 's447', 's560', 's820', 's850', 'm207', 's556', 's754', 's882']
def surj_count(rec, elems, mul_, e, invf, size):
    g = rec['generators']; rels = list(rec['relators'])
    if CTRL and rec['name'] == 's447': rels = [r[:-1] for r in rels]
    cnt = 0; homs_ = []
    for img in itertools.product(range(len(elems)), repeat=len(g)):
        im = {gg: elems[i] for gg, i in zip(g, img)}; im.update({gg.upper(): invf(elems[i]) for gg, i in zip(g, img)})
        good = True
        for r in rels:
            x = e
            for ch in r: x = mul_(x, im[ch])
            if x != e: good = False; break
        if good and len(closure([elems[i] for i in img], mul_, e)) == size: cnt += 1; homs_.append(img)
    return cnt, homs_
els2T = list(range(nT)); els2O = list(range(nQ))
cnt = {}
for nm in NAMES:
    r = cen[nm]
    cT, _ = surj_count(r, els2T, lambda a, b: int(TMUL[a, b]), t1, lambda a: int(TINV[a]), 24)
    cO, hO = surj_count(r, els2O, lambda a, b: int(QMUL[a, b]), q1, lambda a: int(QINV[a]), 48)
    cnt[nm] = (cT, cO, hO, r['homology'])
print('DECISIVE: C3: (#2T, #2O surjections, H_1) from the census presentations: %s' % {nm: (v[0], v[1], v[3]) for nm, v in cnt.items()})
zero12 = all(cnt[nm][1] == 0 for nm in NAMES if nm not in ('s447', 's560'))
ok['C3 2O selection'] = zero12 and cnt['s447'][1] == 144 and cnt['s560'][1] == 48
# lifts of every 2O surjection of s447 and s560 through tilde_G_3 (fibres of K_3, order 9)
def full_group(L_, gens):
    n = L_['n']; e = (np.arange(n, dtype=np.int32), q1, t1); el = {kk(e): e}; fr = [e]
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = mulH(g, a)
                if kk(b) not in el: el[kk(b)] = b; nx.append(b)
        fr = nx
    return list(el.values())
G3 = full_group(lv[3], lv[3]['gt']); G3k = {kk(g): i for i, g in enumerate(G3)}
byq = {}
for i, g in enumerate(G3): byq.setdefault(g[1], []).append(i)
def word_eval(r, im, e):
    x = e
    for ch in r: x = mulH(x, im[ch])
    return x
def is_id(x): return np.array_equal(x[0], np.arange(len(x[0]))) and x[1] == q1 and x[2] == t1
def gen_order(L_, gens):
    T, Hs, key, norb = stab(L_['n'], gens, L_['b0'], L_['probe']); return norb * len(Hs)
lift3 = {}
for nm in ('s447', 's560'):
    rec = cen[nm]; g = rec['generators']; rels = rec['relators']
    if CTRL and nm == 's447': rels = [r[:-1] for r in rels]
    tot_valid = tot_surj = 0; per = []; surj3 = []
    for hom in cnt[nm][2]:
        v_ = s_ = 0
        for lift in itertools.product(*[byq[hom[t]] for t in range(len(g))]):
            im = {gg: G3[i] for gg, i in zip(g, lift)}; im.update({gg.upper(): invH(G3[i]) for gg, i in zip(g, lift)})
            if all(is_id(word_eval(r, im, (np.arange(72, dtype=np.int32), q1, t1))) for r in rels):
                v_ += 1
                if gen_order(lv[3], [G3[i] for i in lift]) == 432: s_ += 1; surj3.append(lift)
        per.append((v_, s_)); tot_valid += v_; tot_surj += s_
    lift3[nm] = (sorted(set(per)), tot_surj, surj3)
print('DECISIVE: C3: lifts of each 2O surjection through tilde_G_3 ((valid, surjective) of 81, as a set over the surjections) and total surjections onto tilde_G_3: %s'
      % {nm: (v[0], v[1]) for nm, v in lift3.items()})
ok['C3 tilde_G_3'] = lift3['s447'][:2] == ([(27, 18)], 2592) and lift3['s560'][:2] == ([(27, 18)], 864)
# one surjection onto tilde_G_3 lifted to tilde_G_4 and tilde_G_5, through the kernels of tilde_G_k -> tilde_G_3
e72 = (np.arange(72, dtype=np.int32), q1, t1)
tree = {kk(e72): ''}; fr = [e72]
while fr:
    nx = []
    for a_ in fr:
        for lt, gg in zip('sc', lv[3]['gt']):
            b_ = mulH(gg, a_)
            if kk(b_) not in tree: tree[kk(b_)] = lt + tree[kk(a_)]; nx.append(b_)
    fr = nx
def ev(L_, wd):
    x = (np.arange(L_['n'], dtype=np.int32), q1, t1)
    for ch in wd: x = mulH(x, L_['gt'][0] if ch == 's' else L_['gt'][1])
    return x
results45 = {}
for k in (4, 5):
    hi = lv[k]; lift_of = {kk(g): ev(hi, tree[kk(g)]) for g in G3}
    Ks = {}
    for g in G3:
        for lt, gg in zip('sc', lv[3]['gt']):
            x = mulH(ev(hi, lt), mulH(lift_of[kk(g)], invH(lift_of[kk(mulH(gg, g))])))
            Ks.setdefault(kk(x), x)
    fr = list(Ks.values())
    while fr:
        nx = []
        for a_ in fr:
            for c in list(Ks.values()):
                b_ = mulH(a_, c)
                if kk(b_) not in Ks: Ks[kk(b_)] = b_; nx.append(b_)
        fr = nx
    Kl = list(Ks.values())
    for nm in ('s447', 's560'):
        rec = cen[nm]; g = rec['generators']; rels = rec['relators']
        if not lift3[nm][2]: results45.setdefault(nm, []).append((3 ** k, 0, 0, 0, 0)); continue      # no surjection onto tilde_G_3 to start from (the control)
        base = lift3[nm][2][0]
        bimg = [lift_of[kk(G3[i])] for i in base]; e = (np.arange(hi['n'], dtype=np.int32), q1, t1)
        valid, first = 0, None
        for ks in itertools.product(range(len(Kl)), repeat=len(g)):
            imgs = [mulH(bimg[t], Kl[ks[t]]) for t in range(len(g))]
            im = {gg: x for gg, x in zip(g, imgs)}; im.update({gg.upper(): invH(x) for gg, x in zip(g, imgs)})
            if all(is_id(word_eval(r, im, e)) for r in rels):
                valid += 1
                if first is None: first = imgs
        results45.setdefault(nm, []).append((3 ** k, len(Kl), len(Kl) ** len(g), valid, gen_order(hi, first) if first is not None else 0))
print('DECISIVE: C3: from one surjection onto tilde_G_3, (N, |ker(tilde_G_k -> tilde_G_3)|, lifts, valid lifts, order of the group a valid lift generates): %s'
      % results45)
ok['C3 tower'] = all(c == [(81, 9, 81, 27, 3888), (243, 243, 59049, 6561, 104976)] for c in results45.values())
print('NOT COMPUTED: C4 (the cusp Jarlskog values at tau_FD(M)): the cusp shapes are not in the census record; hat_G_3 surjections from pi_1')
print('RESULT:', ', '.join('%s %s' % (k_, 'holds' if v else 'fails') for k_, v in ok.items()))
sys.exit(0 if all(ok.values()) else 1)
