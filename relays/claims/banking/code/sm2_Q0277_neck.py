#!/usr/bin/env python3
r"""sm2 (fam1-v1-unset-05): card Q0277, Bronze's curved chart and the volumes of long closed words. mpmath.

    python3 relays/claims/banking/code/sm2_Q0277_neck.py            # the checks
    python3 relays/claims/banking/code/sm2_Q0277_neck.py --control  # the curved term Phi_11 left out: the mixed derivatives stay, exit 1

  * D(w) = Im Li_2(w) + arg(1 - w) ln|w|: dD/dw = (i/2)(ln|w|/(1 - w) + ln|1 - w|/w), and from it D_ww and D_w wbar. Each shape is a holomorphic function of (xi, eta), carried
    with its first derivatives and its mixed second one through the six maps. Checked against finite differences of the volume itself.
  * Closed words: Newton on all points of the orbit at once, by elimination on the full cyclic block matrix (pivots by size).
  * Fits of Delta V_k in 1, a^k, k a^k, a^2k, k a^2k, a = 1/lambda, on the last five k but one; the residual at the last k.
"""
import sys
import mpmath as mp
CONTROL = "--control" in sys.argv; mp.mp.dps = 75; I = mp.mpc(0, 1); ok = {}
def step(c, u, v):                                          # value, Jacobian, second derivatives as [uu, uv, vv] for both components, and the shape with its derivatives
    if c == "L": d = v * v + 1; f = (u / d, u * v / d); a = 1 / d; b = -2 * v / d ** 2; c2 = (6 * v * v - 2) / d ** 3; J = ((a, u * b), (v * a, u * (1 - v * v) / d ** 2)); H = ((0, b, u * c2), (0, (1 - v * v) / d ** 2, u * 2 * v * (v * v - 3) / d ** 3)); w = v * v / d; dw = (0, 2 * v / d ** 2); hw = (0, 0, (2 - 6 * v * v) / d ** 3)
    else: d = u * u + 1; f = (u * v / d, v / d); b = -2 * u / d ** 2; c2 = (6 * u * u - 2) / d ** 3; J = ((v * (1 - u * u) / d ** 2, u / d), (v * b, 1 / d)); H = ((v * 2 * u * (u * u - 3) / d ** 3, (1 - u * u) / d ** 2, 0), (v * c2, b, 0)); w = 1 / d; dw = (b, 0); hw = (c2, 0, 0)
    return f, J, H, w, dw, hw
D = lambda w: mp.im(mp.polylog(2, w)) + mp.arg(1 - w) * mp.log(abs(w))
Dw = lambda w: I / 2 * (mp.log(abs(w)) / (1 - w) + mp.log(abs(1 - w)) / w)
Dww = lambda w: I / 2 * (1 / (2 * w * (1 - w)) + mp.log(abs(w)) / (1 - w) ** 2 - 1 / (2 * (1 - w) * w) - mp.log(abs(1 - w)) / w ** 2)
Dwb = lambda w: I / 2 * (1 / (2 * mp.conj(w) * (1 - w)) - 1 / (2 * (1 - mp.conj(w)) * w))
def run(word, p): sh = []; [(lambda r: (sh.append(r[3]), p.__setitem__(slice(None), r[0])))(step(c, *p)) for c in word]; return p, sh
def jac(word, p):
    M = mp.eye(2); p = list(p)
    for c in word: f, J, *_ = step(c, *p); M = mp.matrix(J) * M; p = list(f)
    return p, M
def newton(word, p):
    for _ in range(200):
        q, M = jac(word, p); r = mp.matrix([q[0] - p[0], q[1] - p[1]]); d = mp.lu_solve(M - mp.eye(2), r); n = mp.norm(d); s = min(1, mp.mpf("0.3") / n) if n > 0 else 1; p = [p[0] - s * d[0], p[1] - s * d[1]]
        if n < mp.mpf(10) ** -65: return p
    return None
# ---- Bronze: F = F_L^3 o F_R^3, R first
WB = "RRRLLL"; found = run(WB, [mp.mpc(349975519057, -695930555716) / 10 ** 12, mp.mpc(614137267646, -504843837449) / 10 ** 12])[0]      # one period along the printed seed's orbit, then Newton
ps = newton(WB, found); _, sh = run(WB, list(ps)); z = (ps[0] ** 2 + ps[1] ** 2 + 1) / (ps[0] * ps[1]); f8 = mp.polyval([1, -1, 6, -5, 21, 15, 7, -3, 3], z); _, Jb = jac(WB, ps); tr = Jb[0, 0] + Jb[1, 1]
qr = [mp.re(r) for r in mp.polyroots([1, -114, 4264, -58910, 192359], extraprec=200) if abs(mp.im(r)) < 1e-40]; um = max(qr); lamB = (um + mp.sqrt(um * um - 4)) / 2
ok["Bronze point"] = abs(f8) < 1e-60 and 54 < um < 55 and abs(tr - um) < 1e-55 and min(mp.im(w) for w in sh) > 0
print("Bronze: p_* = (%s, %s), six shapes in the upper half-plane; fac_8(z) = 0, tr J = %s, the quartic's largest root: %s" % (mp.nstr(ps[0], 12), mp.nstr(ps[1], 12), mp.nstr(um, 12), ok["Bronze point"]))
def mixed(curved):
    e = []
    for lam in ((tr + mp.sqrt(tr * tr - 4)) / 2, (tr - mp.sqrt(tr * tr - 4)) / 2): v = [Jb[0, 1], lam - Jb[0, 0]]; n = mp.sqrt(sum(abs(x) ** 2 for x in v)); e.append([x / n for x in v])
    def second(a, b):                                       # the maps' second derivative along (a, b), composed
        p, x, y, m = list(ps), list(a), list(b), [mp.mpc(0)] * 2
        for c in WB: f, J, H, *_ = step(c, *p); m = [sum(J[i][j] * m[j] for j in (0, 1)) + H[i][0] * x[0] * y[0] + H[i][1] * (x[0] * y[1] + x[1] * y[0]) + H[i][2] * x[1] * y[1] for i in (0, 1)]; x, y = ([sum(J[i][j] * t[j] for j in (0, 1)) for i in (0, 1)] for t in (x, y)); p = list(f)
        return m
    ph = mp.lu_solve(mp.eye(2) - Jb, mp.matrix(second(*e))) if curved else mp.matrix([0, 0])
    p, x, y, m, h1, h2 = list(ps), e[0], e[1], [ph[0], ph[1]], mp.mpc(0), mp.mpc(0)
    for c in WB:
        f, J, H, w, dw, hw = step(c, *p); wx, wy = (dw[0] * t[0] + dw[1] * t[1] for t in (x, y)); wxy = dw[0] * m[0] + dw[1] * m[1] + hw[0] * x[0] * y[0] + hw[1] * (x[0] * y[1] + x[1] * y[0]) + hw[2] * x[1] * y[1]
        h1 += Dww(w) * wx * wy + Dw(w) * wxy; h2 += Dwb(w) * wx * mp.conj(wy)
        m = [sum(J[i][j] * m[j] for j in (0, 1)) + H[i][0] * x[0] * y[0] + H[i][1] * (x[0] * y[1] + x[1] * y[0]) + H[i][2] * x[1] * y[1] for i in (0, 1)]; x, y = ([sum(J[i][j] * t[j] for j in (0, 1)) for i in (0, 1)] for t in (x, y)); p = list(f)
    V = lambda xi, et: sum(D(w) for w in run(WB, [ps[i] + xi * e[0][i] + et * e[1][i] + ph[i] * xi * et for i in (0, 1)])[1]); t = mp.mpf(10) ** -18
    dd = lambda a, b: (V(a * t, b * t) - V(a * t, -b * t) - V(-a * t, b * t) + V(-a * t, -b * t)) / (4 * t * t)
    rr, ri, ir, ii = dd(1, 1), dd(1, I), dd(I, 1), dd(I, I); return h1, h2, max(abs((rr - ii - I * (ri + ir)) / 4 - h1), abs((rr + ii + I * (ri - ir)) / 4 - h2))
l1, l2, le = mixed(False); c1, c2, ce = mixed(not CONTROL); ok["curved chart"] = max(abs(l1), abs(l2)) > 1 and max(abs(c1), abs(c2)) < mp.mpf(10) ** -45 and max(le, ce) < 1e-15
print("mixed second derivatives of the volume at 0: linear chart |%s|, |%s|; curved chart below 1e-45: %s; both agree with finite differences: %s" % (mp.nstr(abs(l1), 8), mp.nstr(abs(l2), 8), max(abs(c1), abs(c2)) < mp.mpf(10) ** -45, max(le, ce) < 1e-15))
# ---- closed words
def close(word, pts, tol=mp.mpf(10) ** -65, most=12):       # Newton on the whole orbit; returns points, first residual, steps to 1e-38
    n = len(word); first = steps = None
    for it in range(most):
        rs = [step(c, *p) for c, p in zip(word, pts)]; r = [[rs[j][0][i] - pts[(j + 1) % n][i] for i in (0, 1)] for j in range(n)]; res = max(abs(x) for t in r for x in t); first = res if first is None else first
        if steps is None and res < mp.mpf(10) ** -38: steps = it
        if res < tol: return pts, first, steps
        # d_{j+1} = J_j d_j + r_j: split the loop in the expanding and contracting directions by a banded elimination
        N = 2 * n; A = [dict() for _ in range(N)]; b = [mp.mpc(0)] * N
        for j in range(n):
            for i in (0, 1):
                k = 2 * j + i; A[k][2 * j] = rs[j][1][i][0]; A[k][2 * j + 1] = rs[j][1][i][1]; q = 2 * ((j + 1) % n) + i; A[k][q] = A[k].get(q, 0) - 1; b[k] = -r[j][i]
        rows = list(range(N)); piv = []
        for c in range(N):
            cand = [k for k in rows if A[k].get(c, 0) != 0]; k = max(cand, key=lambda k: abs(A[k][c])); rows.remove(k); piv.append(k)
            for l in cand:
                if l != k:
                    f = A[l].pop(c) / A[k][c]
                    for q, x in A[k].items():
                        if q != c: A[l][q] = A[l].get(q, 0) - f * x
                    b[l] -= f * b[k]
        x = [mp.mpc(0)] * N
        for c in range(N - 1, -1, -1): k = piv[c]; x[c] = (b[k] - sum(v * x[q] for q, v in A[k].items() if q > c)) / A[k][c]
        pts = [[pts[j][i] + x[2 * j + i] for i in (0, 1)] for j in range(n)]
    raise RuntimeError("no convergence")
def orbit(word, p):
    out = [list(p)]
    for c in word[:-1]: out.append(list(step(c, *out[-1])[0]))
    return out
vol = lambda word, pts: sum(D(step(c, *p)[3]) for c, p in zip(word, pts)); T12 = mp.mpf(10) ** 12
z2 = mp.sqrt(2) * (1 + I); y2 = mp.sqrt(2 + 2 * I); x2 = -y2 * z2 ** 3 / 8
FAM = {"Golden": ("LLR", "LR", 6, 14, (490534293383, -939999756981, 952985224324, -174745960605), (5 + mp.sqrt(21)) / 2, [(1 - I * mp.sqrt(3)) / 2, mp.mpc(1)], 390147065),
       "Silver": ("LLLR", "LLRR", 2, 11, (356251674185, -805532277159, 745889731504, -443392924755), 9 + 4 * mp.sqrt(5), [x2 / z2, y2 / z2], 3840331693),
       "Bronze": ("LLLLRR", "LLLRRR", 2, 9, (349975519057, -695930555716, 614137267646, -504843837449), lamB, list(ps), 557577467)}
def fit(ks, vals, lam, cols, at):
    row = lambda k: [(lam ** (-k * e)) * k ** t for e, t in cols]; s = mp.lu_solve(mp.matrix([row(k) for k in ks]), mp.matrix([vals[k] for k in ks])); return s, abs(sum(a * b for a, b in zip(row(at), s)) - vals[at])
ALL5 = [(0, 0), (1, 0), (1, 1), (2, 0), (2, 1)]; allok = True; seeds = True; worse = {}; floors = []
for nm, (Hw, Pw, k0, k1, sd, lam, base, fl) in FAM.items():
    rP, rH = Pw[::-1], Hw[::-1]; bc = orbit(rP, base); cyc = max(abs(a - b) for a, b in zip(step(rP[-1], *bc[-1])[0], bc[0])); VP = vol(rP, bc); trP = jac(rP, base)[1]; base_ok = cyc < 1e-60 and abs(trP[0, 0] + trP[1, 1] - lam - 1 / lam) < 1e-50 and min(mp.im(step(c, *p)[3]) for c, p in zip(rP, bc)) > 0
    s0 = [mp.mpc(sd[0], sd[1]) / T12, mp.mpc(sd[2], sd[3]) / T12]; vals = {}; pts = None
    for k in range(k0, k1 + 1):
        word = rP * k + rH; pts = orbit(word, s0) if pts is None else (lambda j: pts[:j] + bc + pts[j:])((k - 1) // 2 * len(Pw)); pts, r0, st = close(word, pts)
        if k == k0: near = max(abs(a - b) for a, b in zip(pts[0], s0)); seeds &= near < mp.mpf(10) ** -12 and st <= 4 and min(mp.im(step(c, *p)[3]) for c, p in zip(word, pts)) > 0
        vals[k] = vol(word, pts) - k * VP
    ks = list(range(k1 - 5, k1)); s, res = fit(ks, vals, lam, ALL5, k1); no3 = fit(ks[-3:], vals, lam, [(0, 0), (1, 0), (2, 0)], k1)[1]; no4 = fit(ks[-4:], vals, lam, ALL5[:4], k1)[1]; f = int(mp.floor(s[4] * T12)); floors.append(f)
    good = base_ok and abs(s[2]) < mp.mpf(10) ** -15 and abs(s[4]) > mp.mpf(10) ** -5 and res < mp.mpf(10) ** -22 and f == fl; allok &= good; worse[nm] = (no3 / res > 1000, no4 / res > 1000)
    print("%s: ground cycle closes, tr = lambda + 1/lambda, shapes positive: %s; seed within 1e-12 of the orbit; C_0 = %s; |D_1| below 1e-15: %s; 10^12 D_2 = %s; residual at k = %d below 1e-22: %s; without D_2 the residual grows by %s (three terms on three k), %s (four terms on four k)" % (nm, base_ok, mp.nstr(s[0], 12), abs(s[2]) < mp.mpf(10) ** -15, mp.nstr(s[4] * T12, 13), k1, res < mp.mpf(10) ** -22, mp.nstr(no3 / res, 3), mp.nstr(no4 / res, 3)))
ok["seeds"] = seeds; ok["fits"] = allok; ok["without D_2"] = all(a for a, _ in worse.values())
print("DECISIVE: Bronze's fixed point lies on fac_8 and the quartic; the mixed second derivatives of its volume exceed 1 in the linear chart and vanish below 1e-45 in the curved one: %s" % (ok["Bronze point"] and ok["curved chart"]))
print("DECISIVE: each printed seed lies within 1e-12 of a closed orbit with positive shapes, reached in at most four Newton steps: %s" % ok["seeds"])
print("DECISIVE: the five-term fits give |D_1| < 1e-15, |D_2| > 1e-5, residuals below 1e-22, and floor(10^12 D_2) = %s: %s" % (floors if ok["fits"] else "other values", ok["fits"]))
print("DECISIVE: without the twist term the last residual grows by more than 1000, for the three-term fit on three k: %s; for the four-term fit on four k: %s" % (ok["without D_2"], all(b for _, b in worse.values())))
g = all(ok.values()) and not CONTROL
print("RESULT: %s" % ("ACCEPT: the computation reproduces" if g else "the checks do not reproduce: %s" % [k for k, v in ok.items() if not v])); sys.exit(0 if g else 1)
