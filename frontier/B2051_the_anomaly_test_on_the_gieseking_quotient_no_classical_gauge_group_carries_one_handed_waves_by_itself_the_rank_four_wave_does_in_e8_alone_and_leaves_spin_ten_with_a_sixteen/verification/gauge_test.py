"""Which simple gauge groups let a protected wave be charged consistently? Adjoint matter in seven dimensions, the wave's
holonomy as the flat background on the Gieseking quotient; rank <= 8. No data.

A component of ad G is (weight of the holonomy's SU(n)) x (weight mu of what commutes with it, H). The net hand of a
component is fixed by the wave: I(4) = -I(4bar) != 0 for the rank-4 wave 1 x 19, I(6) = I(15) = 0, I(10) given as input;
I(2) != 0 for the first wave 2 x 0, whose lift is i times an SU(2) matrix, so that the turn of orientation must carry a
compensating g in H with g^2 = the centre of SU(2): g is a grading p of the roots (mod 2) with the SU(2) root odd, and g = i
or -i turns the hand. Left-handed content L = a multiset of weights of H' (what commutes with everything).
  chiral     <=> L is not the same multiset as -L
  consistent <=> sum over L of mu (x) mu (x) mu = 0 (every gauge anomaly) and sum of mu = 0 (gauge-gravity)
Two of H's perturbative anomalies vanish or not on its Cartan torus, so these sums decide them.
"""
import itertools, sys
import numpy as np

def roots(t, r):
    I = np.eye(max(r + 1, 8)); R = []
    if t == 'A':
        R = [I[i] - I[j] for i in range(r + 1) for j in range(r + 1) if i != j]
    elif t in 'BCD':
        R = [s * I[i] + u * I[j] for i in range(r) for j in range(i + 1, r) for s in (1, -1) for u in (1, -1)]
        if t == 'B': R += [s * I[i] for i in range(r) for s in (1, -1)]
        if t == 'C': R += [2 * s * I[i] for i in range(r) for s in (1, -1)]
    elif t == 'E':
        E8 = [s * I[i, :8] + u * I[j, :8] for i in range(8) for j in range(i + 1, 8) for s in (1, -1) for u in (1, -1)]
        E8 += [np.array(v) / 2 for v in itertools.product((1, -1), repeat=8) if np.prod(v) == 1]
        if r == 8: R = E8
        else:
            kill = [E8[-1]] if r == 7 else None
            if r == 6:
                a = E8[-1]; b = next(x for x in E8 if abs(x @ a + 1) < 1e-9); kill = [a, b]
            R = [x for x in E8 if all(abs(x @ k) < 1e-9 for k in kill)]
    elif t == 'F':
        R = [s * I[i, :8] for i in range(4) for s in (1, -1)]
        R += [s * I[i, :8] + u * I[j, :8] for i in range(4) for j in range(i + 1, 4) for s in (1, -1) for u in (1, -1)]
        R += [np.array(v + (0,) * 4) / 2 for v in itertools.product((1, -1), repeat=4)]
    elif t == 'G':
        a, b = np.array([1., -1, 0] + [0] * 5), np.array([-1., 2, -1] + [0] * 5)
        R = [s * x for s in (1, -1) for x in (a, b, a + b, 2 * a + b, 3 * a + b, 3 * a + 2 * b)]
    return np.array([np.asarray(x, float) for x in R])

DIM = {('E', 6): 78, ('E', 7): 133, ('E', 8): 248, ('F', 4): 52, ('G', 2): 14}
def simple(R):
    rng = np.random.default_rng(3); v = rng.normal(size=R.shape[1]); P = [x for x in R if x @ v > 0]
    key = {tuple(np.round(x, 6)) for x in P}
    dec = {tuple(np.round(x + y, 6)) for x in P for y in P}
    return np.array([x for x in P if tuple(np.round(x, 6)) not in dec])
def lab(R, a): return np.rint(2 * R @ a / (a @ a)).astype(int)
def ms(L): return sorted(map(tuple, np.round(L, 5) + 0.0))
def verdict(L):
    if len(L) == 0: return False, True, 0.0
    L = np.array(L); chiral = ms(L) != ms(-L)
    t3 = np.abs(np.einsum('ni,nj,nk->ijk', L, L, L)).max(); t1 = np.abs(L.sum(0)).max()
    return chiral, max(t3, t1) < 1e-6, max(t3, t1)
def proj(x, span):
    Q, _ = np.linalg.qr(np.array(span).T); return x - (x @ Q) @ Q.T
def name(R0, rank):
    """the Lie algebra with root set R0 inside a torus of the given rank"""
    if len(R0) == 0: return 'U(1)^%d' % rank if rank else '1'
    S = simple(R0); left, parts = set(range(len(S))), []
    while left:
        comp, new = set(), {left.pop()}
        while new:
            i = new.pop(); comp.add(i); nb = {j for j in left if abs(S[i] @ S[j]) > 1e-9}; left -= nb; new |= nb
        Rc = [x for x in R0 if any(abs(x @ S[i]) > 1e-9 for i in comp)]; parts.append((len(comp), len(Rc), len({round(x @ x, 4) for x in Rc})))
    out = []
    for r, n, lens in sorted(parts, reverse=True):
        t = [k for k, m in (('A%d' % r, r * (r + 1)), ('D%d' % r, 2 * r * (r - 1) if r > 3 else -1), ('E%d' % r, {6: 72, 7: 126, 8: 240}.get(r, -1))) if m == n and lens == 1]
        out.append(t[0] if t else 'BC%d' % r if n == 2 * r * r else 'F4' if n == 48 else 'G2' if n == 12 else '?%d,%d' % (r, n))
    k = rank - len(S)
    return '+'.join(out) + ('+U(1)^%d' % k if k else '')

GROUPS = [('A', r) for r in range(1, 9)] + [('B', r) for r in range(2, 9)] + [('C', r) for r in range(3, 9)] + [('D', r) for r in range(4, 9)] + [('E', 6), ('E', 7), ('E', 8), ('F', 4), ('G', 2)]

def rank4(I10):
    print("THE RANK-4 WAVE 1 x 19, holonomy and lift in SU(4); I(4) = 1, I(10) = %d" % I10); passed = []
    for t, r in GROUPS:
        R = roots(t, r); seen = {}
        for ln in sorted({round(x @ x, 4) for x in R}):
            Rl = [x for x in R if abs(x @ x - ln) < 1e-6]; a1 = Rl[0]
            for a2 in [x for x in Rl if abs(2 * x @ a1 / ln + 1) < 1e-9][:1] if t not in 'BCDF' else [x for x in Rl if abs(2 * x @ a1 / ln + 1) < 1e-9]:
                for a3 in (x for x in Rl if abs(2 * x @ a2 / ln + 1) < 1e-9 and abs(x @ a1) < 1e-9):
                    l = np.stack([lab(R, a) for a in (a1, a2, a3)], 1); Pj = proj(R, [a1, a2, a3])
                    four, ten = Pj[(l == (1, 0, 0)).all(1)], Pj[(l == (2, 0, 0)).all(1)]
                    L = list(four) + [np.sign(I10) * x for x in ten for _ in range(abs(I10))]
                    H = name(Pj[(l == 0).all(1)], r - 3); sig = (H, len(four), len(ten))
                    seen.setdefault(sig, set()).add(verdict(L)[:2])
        for (H, n4, n10), (ch, ok) in [(k, v) for k, vs in seen.items() for v in sorted(vs)]:
            if ch and ok: passed.append((t + str(r), H, n4))
            if t in 'EFG' or (ch and ok): print("  %s%d: leaves %-14s the 4 comes with a %2d%s  chiral %-3s consistent %s" % (t, r, H, n4, ', the 10 with a %d' % n10 if n10 else '', 'yes' if ch else 'no', 'yes' if ok else 'NO'))
    print("  every other group of rank <= 8 (A, B, C, D): chiral and consistent in none" if all(p[0][0] in 'EFG' for p in passed) else "  see above"); print("  PASSED:", passed); return passed

def rank4_twisted():
    print("\nTHE RANK-4 WAVE WITH A SIGN TWIST g (g^2 = 1) ON THE TURN OF ORIENTATION, exceptional groups, every g"); passed = []
    for t, r in [g for g in GROUPS if g[0] in 'EFG']:
        R = roots(t, r); S = simple(R); C = np.rint(np.linalg.lstsq(S.T, R.T, rcond=None)[0].T).astype(int); seen = {}
        idx = {tuple(np.round(x, 5)): k for k, x in enumerate(R)}
        for ln in sorted({round(x @ x, 4) for x in R}):
            Rl = [x for x in R if abs(x @ x - ln) < 1e-6]; a1 = Rl[0]; done = set()
            for a2 in (x for x in Rl if abs(2 * x @ a1 / ln + 1) < 1e-9):
                for a3 in (x for x in Rl if abs(2 * x @ a2 / ln + 1) < 1e-9 and abs(x @ a1) < 1e-9):
                    l = np.stack([lab(R, a) for a in (a1, a2, a3)], 1); H0 = name(proj(R, [a1, a2, a3])[(l == 0).all(1)], r - 3)
                    if H0 in done: continue
                    done.add(H0); Pj = proj(R, [a1, a2, a3]); ks = [idx[tuple(np.round(a, 5))] for a in (a1, a2, a3)]; m = (l == (1, 0, 0)).all(1)
                    for p in itertools.product((0, 1), repeat=len(S)):
                        par = C @ np.array(p) % 2
                        if any(par[k] for k in ks): continue
                        L = [x if q == 0 else -x for x, q in zip(Pj[m], par[m])]
                        sig = (H0, name(Pj[(l == 0).all(1) & (par == 0)], r - 3)); seen.setdefault(sig, set()).add(verdict(L)[:2])
        ok = sorted({s for s, vs in seen.items() if (True, True) in vs}); passed += [(t + str(r),) + o for o in ok]
        print("  %s%d: %2d types of twist; chiral and consistent: %s" % (t, r, len(seen), ok if ok else 'none'))
    print("  PASSED:", passed); return passed

def first():
    print("\nTHE FIRST WAVE 2 x 0, holonomy in SU(2), every compensating twist g"); passed = []
    for t, r in GROUPS:
        R = roots(t, r); S = simple(R); C = np.linalg.lstsq(S.T, R.T, rcond=None)[0].T; C = np.rint(C).astype(int); seen = {}
        for ln in sorted({round(x @ x, 4) for x in R}):
            k = next(i for i, x in enumerate(R) if abs(x @ x - ln) < 1e-6); a = R[k]; l = lab(R, a); Pj = proj(R, [a])
            higher = int((l == 3).sum())
            for p in itertools.product((0, 1), repeat=len(S)):
                par = C @ np.array(p) % 2
                if par[k] != 1: continue
                two = l == 1
                L = [x for x, q in zip(Pj[two], par[two]) if q == 0] + [-x for x, q in zip(Pj[two], par[two]) if q == 1]
                H = name(Pj[(l == 0) & (par == 0)], r - 1); sig = (H, int(two.sum()), higher)
                seen.setdefault(sig, set()).add(verdict(L)[:2])
        n = sum(1 for vs in seen.values() if any(v[0] for v in vs)); ok = [(s[0], s[1]) for s, vs in seen.items() if (True, True) in vs]
        passed += [(t + str(r),) + o for o in ok]
        print("  %s%d: %2d backgrounds, %2d chiral, of these consistent: %s" % (t, r, len(seen), n, ok if ok else 'none') + ("  [an SU(2) quartet occurs, not counted]" if any(s[2] for s in seen) else ''))
    print("  PASSED:", passed); return passed

if __name__ == '__main__':
    for (t, r), d in DIM.items(): assert len(roots(t, r)) + r == d, (t, r)
    rank4(int(sys.argv[1]) if len(sys.argv) > 1 else 0); rank4_twisted(); first()
