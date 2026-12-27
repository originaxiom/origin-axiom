#!/usr/bin/env python3
"""
M182 Follow-Up & P-974 Plus/Minus Audit (0 of 19).
Answers all three items of M182 (B2124, P-974):
  1. Remark 1 (Track 2): Exact block-resolved scaling of <L(t)> with cutoff M = 2, 4, 6, 8
     in blocks (1, 1, 0) [('ab',), ('a','b')] and (0, 0, 0) [('ABab',), ('A','a')],
     testing whether non-kernel states run away linearly with M while ker(D_GT) stays pinned.
  2. Remark 2 (Track 3B): Independent verification of B2124 §3 — hard box cutoff vs soft
     word-length window on the completely unweighted (no e^{-ell/2}) primitive orbit sum up
     to word length m <= 18, checking Maass cusp-form peaks (9.53, 12.17, 13.78, ...).
  3. The P-974 Question (Track 1 Plus vs Minus): Exact classification of ALL Track 1A
     (PSL(2, F_p) & P^1(F_p)) and Track 1B (Metaplectic T^2_N) survivors under BOTH:
       (i) the l <-> r swap involution J (det J = -1, J L J = R, J R J = L; J = +1 vs -1), and
       (ii) the relative sign on l and r: PLUS (L + R)/2 vs MINUS (L - R)/2.
"""

import math
import itertools
from collections import defaultdict
import numpy as np


# =============================================================================
# PART 1: Track 2 Cutoff Scaling M = 2, 4, 6, 8 in Blocks (1,1,0) and (0,0,0)
# =============================================================================
def part1_track2_scaling():
    print("=" * 80)
    print("PART 1 (M182 REMARK 1): TRACK 2 CUTOFF SCALING M = 2, 4, 6, 8")
    print("=" * 80)

    INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}
    HO = {'a': 0, 'b': 1, 'A': 2, 'B': 3}

    def red(w):
        s = []
        for c in w:
            if s and s[-1] == INV[c]:
                s.pop()
            else:
                s.append(c)
        return ''.join(s)

    def canon(w):
        w = red(w)
        while len(w) >= 2 and w[0] == INV[w[-1]]:
            w = w[1:-1]
        return min(w[i:] + w[:i] for i in range(len(w))) if w else ''

    def hom(w):
        return (w.count('a') - w.count('A'), w.count('b') - w.count('B'))

    def ray_coord(w, i0, d, depth=28):
        n = len(w)
        c0 = w[i0 % n] if d == 1 else INV[w[(i0 - 1) % n]]
        val = float(HO[c0])
        scale = 1.0
        prev = c0
        for step in range(1, depth):
            c = w[(i0 + step) % n] if d == 1 else INV[w[(i0 - 1 - step) % n]]
            off = (HO[c] - HO[INV[prev]]) % 4
            scale /= 3.0
            val += (off - 1) * scale
            prev = c
        return val

    br_cache = {}
    def br(u, v):
        if u == v:
            return {}
        key = (u, v) if u < v else (v, u)
        if key in br_cache:
            res = br_cache[key]
            return res if u < v else {k: -c for k, c in res.items()}
        # Compute bracket for (a, b) = key
        ua, vb = key
        res = defaultdict(int)
        for iu in range(len(ua)):
            u_in = INV[ua[(iu - 1) % len(ua)]]
            for iv in range(len(vb)):
                v_in = INV[vb[(iv - 1) % len(vb)]]
                if u_in == v_in or u_in == vb[iv]:
                    continue
                x = [ray_coord(ua, iu, -1), ray_coord(ua, iu, 1), ray_coord(vb, iv, -1), ray_coord(vb, iv, 1)]
                if any(abs(x[i] - x[j]) < 1e-13 for i in range(4) for j in range(i + 1, 4)):
                    continue
                ord4 = sorted(range(4), key=lambda k: x[k])
                p0 = ord4.index(0)
                cyc = ord4[p0:] + ord4[:p0]
                sgn = 1 if cyc == [0, 2, 1, 3] else (-1 if cyc == [0, 3, 1, 2] else 0)
                if sgn:
                    w = canon(ua[iu:] + ua[:iu] + vb[iv:] + vb[:iv])
                    if w:
                        res[w] += sgn
        out = {k: c for k, c in res.items() if c != 0}
        br_cache[key] = out
        return out if u < v else {k: -c for k, c in out.items()}

    # Pre-enumerate all loops up to length 8 once!
    all_loops_by_len = {}
    seen_loops = set()
    # Generate cyclically reduced words of length L = 1..8 cleanly (avoid immediate inverse)
    def gen_words(L):
        res = set()
        def rec(cur, prev):
            if len(cur) == L:
                if cur[0] != INV[cur[-1]]:
                    res.add(min(cur[i:] + cur[:i] for i in range(L)))
                return
            for ch in 'abAB':
                if prev is None or ch != INV[prev]:
                    rec(cur + ch, ch)
        rec('', None)
        return sorted(res)

    all_loops = []
    for L in range(1, 9):
        ws = gen_words(L)
        all_loops_by_len[L] = ws
        all_loops.extend(ws)
    loop_hom = {w: hom(w) for w in all_loops}
    loop_len = {w: len(w) for w in all_loops}
    lr = {w: i for i, w in enumerate(all_loops)}
    print(f"  Enumerated {len(all_loops)} distinct free homotopy loops of length <= 8.")

    def build_block(M, target_h, target_lp):
        # Build ONLY exterior multi-loop states in Lambda^*(L)_{<=M} with total homology target_h and len%2 == target_lp!
        loops_M = [w for w in all_loops if len(w) <= M]
        nL = len(loops_M)
        # Precompute suffix min/max homology or prune by |ha - th| + |hb - tb| <= remaining_len!
        # Since every loop w satisfies |hx| + |hy| <= len(w), any remaining sum of length <= rem_L
        # can change homology by at most rem_L in L1 norm!
        states = []
        thx, thy = target_h
        def rec(si, cur, cl, hx, hy):
            rem = M - cl
            if cur and hx == thx and hy == thy and (cl % 2 == target_lp):
                states.append(tuple(cur))
            if rem == 0:
                return
            for i in range(si, nL):
                w = loops_M[i]
                lw = loop_len[w]
                if lw > rem:
                    break
                nhx = hx + loop_hom[w][0]
                nhy = hy + loop_hom[w][1]
                nrem = rem - lw
                if abs(nhx - thx) + abs(nhy - thy) <= nrem:
                    rec(i + 1, cur + [w], cl + lw, nhx, nhy)
        rec(0, [], 0, 0, 0)
        si_map = {s: i for i, s in enumerate(states)}
        dim = len(states)
        d = np.zeros((dim, dim), dtype=np.float64)
        for col, st in enumerate(states):
            k = len(st)
            for p in range(k):
                for q in range(p + 1, k):
                    b = br(st[p], st[q])
                    rem = [st[r] for r in range(k) if r != p and r != q]
                    cs = -1 if ((p + q) % 2 == 0) else 1
                    for ow, c in b.items():
                        if len(ow) > M or ow in rem:
                            continue
                        pos = sum(1 for x in rem if lr[x] < lr[ow])
                        row = si_map.get(tuple(rem[:pos] + [ow] + rem[pos:]))
                        if row is not None:
                            d[row, col] += cs * (-1 if pos % 2 else 1) * c
        assert float(np.max(np.abs(d @ d))) < 1e-11, f"d^2 != 0 at M={M}!"
        H = d + d.T
        return states, si_map, H

    for bname, th, tlp, inits in [
        ("(1, 1, 0)", (1, 1), 0, [('ab',), ('a', 'b')]),
        ("(0, 0, 0)", (0, 0), 0, [('ABab',), ('A', 'a')]),
    ]:
        print(f"\n  Block {bname} scaling across M = 4, 6, 8:")
        for M in (4, 6, 8):
            states, si_map, H = build_block(M, th, tlp)
            dim = len(states)
            ev, vec = np.linalg.eigh(H)
            ker_dim = int(np.sum(np.abs(ev) < 1e-9))
            lvec = np.array([sum(len(w) for w in s) for s in states], dtype=float)
            block_mean_L = float(np.mean(lvec))
            # Time-averaged <L(t)> over t in [0, 100] (201 samples) AND exact infinite-time diagonal ensemble
            # (taking care of degenerate eigenspaces via projector average? Even simpler: direct t in [0, 200] 401 pts!)
            ts = np.linspace(0.0, 200.0, 401)
            print(f"    M={M} (dim={dim:4d}, ker={ker_dim:3d}, block_mean_L={block_mean_L:.3f}, max|E|={np.max(np.abs(ev)):.3f}):")
            for init in inits:
                if init not in si_map:
                    continue
                idx0 = si_map[init]
                c0 = vec[idx0, :]
                ker_wt = float(np.sum(c0[np.abs(ev) < 1e-9] ** 2))
                # Vectorized evolution: psi(t) = vec @ (exp(-i ev t) * c0)
                phases = np.exp(-1j * np.outer(ev, ts)) * c0[:, None]
                psi = vec @ phases  # (dim, T)
                prob = np.abs(psi) ** 2
                Ls = lvec @ prob  # (T,)
                rets = prob[idx0, :]
                print(f"      init={str(init):12s}: ker_wt={ker_wt:.4f}, <L> in [{np.min(Ls):.3f}, {np.max(Ls):.3f}], "
                      f"mean<L>={np.mean(Ls):.3f} (mean<L>/M={np.mean(Ls)/M:.3f}, /blk={np.mean(Ls)/block_mean_L:.3f}), "
                      f"mean_ret={np.mean(rets):.4f}")


# =============================================================================
# PART 2: Track 3B Soft Window vs Hard Cutoff on Unweighted Orbits (m <= 18)
# =============================================================================
def part2_track3b_soft_window():
    print("\n" + "=" * 80)
    print("PART 2 (M182 REMARK 2): TRACK 3B UNWEIGHTED ALL-ORBIT SUM (HARD vs SOFT WINDOW)")
    print("=" * 80)
    # Enumerate all primitive cyclic words in {L, R} with both letters up to word length M_max = 18!
    # Using Duval / FKM binary Lyndon generation (generates ONLY primitive aperiodic necklaces, O(1) amortized!):
    M_max = 18
    L_mat = np.array([[1, 1], [0, 1]], dtype=np.int64)
    R_mat = np.array([[1, 0], [1, 1]], dtype=np.int64)

    # FKM algorithm for binary Lyndon words of length <= M_max:
    # We keep both letters (exclude '0' and '1' length 1), and compute exact trace & length!
    lens_by_m = defaultdict(list)
    a = [0] * (M_max + 1)
    def fkm(t, p):
        if t > M_max:
            return
        if t > 1 and t == p:
            # Lyndon word a[1..t] of length t (automatically primitive and contains both 0 and 1 since t >= 2!)
            m00, m01, m10, m11 = 1, 0, 0, 1
            for i in range(1, t + 1):
                if a[i] == 0:  # L = [[1,1],[0,1]]
                    m01 += m00
                    m11 += m10
                else:          # R = [[1,0],[1,1]]
                    m00 += m01
                    m10 += m11
            tr = m00 + m11
            ell = 2.0 * math.acosh(0.5 * tr)
            lens_by_m[t].append(ell)
        a[t] = a[t - p]
        fkm(t + 1, p)
        if a[t - p] == 0:
            a[t] = 1
            fkm(t + 1, t)
    # Wait: standard FKM generates length n; for ALL lengths <= M_max, run FKM per n = 2..M_max!
    lens_by_m.clear()
    for n in range(2, M_max + 1):
        arr = [0] * (n + 1)
        def gen(t, p):
            if t > n:
                if n % p == 0 and p == n:
                    # Primitive Lyndon word of length n!
                    m00, m01, m10, m11 = 1, 0, 0, 1
                    for i in range(1, n + 1):
                        if arr[i] == 0:
                            m01 += m00
                            m11 += m10
                        else:
                            m00 += m01
                            m10 += m11
                    lens_by_m[n].append(2.0 * math.acosh(0.5 * (m00 + m11)))
                return
            arr[t] = arr[t - p]
            gen(t + 1, p)
            if arr[t - p] == 0:
                arr[t] = 1
                gen(t + 1, t)
        gen(1, 1)

    total_14 = sum(len(lens_by_m[m]) for m in range(2, 15))
    total_18 = sum(len(lens_by_m[m]) for m in range(2, 19))
    assert total_14 == 2536, f"Expected 2536 primitive orbits m<=14, got {total_14}"
    print(f"  Enumerated {total_18} primitive hyperbolic orbits up to word length m <= 18 (m<=14: {total_14}, exact!).")

    # Known Maass cusp forms on PSL(2, Z)\H (odd & even):
    maass = [9.5337, 12.1730, 13.7798, 14.3585, 16.1381, 16.6443, 17.7386, 18.1809, 19.4235, 19.4847]

    # Evaluate completely UNWEIGHTED sum (NO e^{-ell/2}!) sum_{orbits} w(m) * cos(r * ell) (real part,
    # since ell is real and orbit + inverse have same ell -> real sum!) on r in [8.0, 20.5], dr = 0.02!
    rs = np.linspace(8.0, 20.5, 626)
    for label, M_cut, win_type in [
        ("Hard box cutoff m <= 14 (our original Track 3B)", 14, "hard"),
        ("Soft Gaussian/Hann taper m <= 14 (unweighted in ell!)", 14, "hann"),
        ("Soft Hann taper m <= 18 (unweighted in ell!)", 18, "hann"),
        ("Soft Gaussian taper (sigma=3.5) m <= 18 (unweighted in ell!)", 18, "gauss"),
    ]:
        # Compute sum_m w(m) * sum_{ell in m} cos(r * ell)
        # Note: also normalize each shell? NO! "nothing is weighed" = w(m) is purely a soft taper from 1 down to 0!
        S = np.zeros_like(rs)
        for m in range(2, M_cut + 1):
            if win_type == "hard":
                wm = 1.0
            elif win_type == "hann":
                # Smoothly 1 at small m, tapering smoothly to 0 at m = M_cut + 1 via 0.5*(1 + cos(pi * m / (M_cut + 1)))
                wm = 0.5 * (1.0 + math.cos(math.pi * m / (M_cut + 1.0)))
            else:
                wm = math.exp(-0.5 * ((m / (0.62 * M_cut)) ** 2))
            ells = np.array(lens_by_m[m], dtype=float)
            # Chunked matrix multiply for memory efficiency
            for start in range(0, len(ells), 2000):
                blk = ells[start:start + 2000]
                S += wm * np.sum(np.cos(np.outer(rs, blk)), axis=1)
        # Subtract local moving-average smooth trend (width ~ 1.5 in r) to isolate sharp peaks above constant wave!
        ker = np.ones(75) / 75.0
        smooth = np.convolve(np.pad(S, 37, mode='edge'), ker, mode='valid')
        D = S - smooth
        # Find top 10 local maxima of D (or -D? Note in Selberg trace formula with +cos(r*ell),
        # check both +peaks and -peaks — remember Selberg has -sum log N(P) ... so check both signs!)
        for sgn_name, arr in [("pos (+cos)", D), ("neg (-cos)", -D)]:
            peaks = []
            for i in range(2, len(rs) - 2):
                if arr[i] > arr[i - 1] and arr[i] > arr[i + 1] and arr[i] > arr[i - 2] and arr[i] > arr[i + 2]:
                    peaks.append((float(arr[i]), float(rs[i])))
            peaks.sort(reverse=True)
            top8 = peaks[:8]
            z_std = float(np.std(arr))
            hits = sum(1 for _, rp in top8 if min(abs(rp - tm) for tm in maass) < 0.15)
            p_str = ", ".join(f"{rp:.2f}({val/z_std:.1f}s)" for val, rp in top8)
            print(f"  [{label}] {sgn_name} ({hits}/8 hit Maass <0.15): {p_str}")


# =============================================================================
# PART 3: P-974 Question — Plus vs Minus Split of ALL Track 1 Survivors
# =============================================================================
def part3_p974_plus_minus():
    print("\n" + "=" * 80)
    print("PART 3 (M182 / P-974 QUESTION): PLUS vs MINUS SPLIT OF TRACK 1 SURVIVORS")
    print("=" * 80)

    # 3A: PSL(2, F_p) (p = 2, 3, 5, 7, 11) under BOTH:
    #   (i) J-conjugation g -> J g J (det J = -1, J L J = R, J R J = L), which commutes with T_0 = (L+R)/2!
    #   (ii) Relative sign on L, R: T_0 = (L + R)/2 (PLUS) vs T_pi = (L - R)/2 (MINUS)!
    print("\n  [3A] Track 1A on PSL(2, F_p): J-parity (l <-> r swap) of T_0=(L+R)/2 & spectrum of T_pi=(L-R)/2")
    for p in (2, 3, 5, 7, 11):
        def norm(M):
            t = (M[0] % p, M[1] % p, M[2] % p, M[3] % p)
            if p == 2:
                return t
            for x in t:
                if x != 0:
                    return t if x <= (p - 1) // 2 else tuple((-y) % p for y in t)
            return t

        def mul(A, B):
            return norm((
                A[0] * B[0] + A[1] * B[2],
                A[0] * B[1] + A[1] * B[3],
                A[2] * B[0] + A[3] * B[2],
                A[2] * B[1] + A[3] * B[3],
            ))

        def conj_J(M):
            # J = [[0,1],[1,0]]: J [[a,b],[c,d]] J = [[d,c],[b,a]]
            return norm((M[3], M[2], M[1], M[0]))

        I_g = norm((1, 0, 0, 1))
        L_g = norm((1, 1, 0, 1))
        R_g = norm((1, 0, 1, 1))
        assert conj_J(L_g) == R_g and conj_J(R_g) == L_g

        elems = [I_g]
        idx = {I_g: 0}
        q = [I_g]
        while q:
            cur = q.pop()
            for gen in (L_g, R_g):
                nxt = mul(gen, cur)
                if nxt not in idx:
                    idx[nxt] = len(elems)
                    elems.append(nxt)
                    q.append(nxt)
        n = len(elems)

        def rep(g):
            M = np.zeros((n, n), dtype=np.complex128)
            for j, h in enumerate(elems):
                M[idx[mul(g, h)], j] = 1.0
            return M

        ML, MR = rep(L_g), rep(R_g)
        # Conjugation involution PJ: |h> -> |J h J>, satisfies PJ ML PJ = MR!
        PJ = np.zeros((n, n), dtype=np.complex128)
        for j, h in enumerate(elems):
            PJ[idx[conj_J(h)], j] = 1.0
        assert np.allclose(PJ @ PJ, np.eye(n)) and np.allclose(PJ @ ML @ PJ, MR)

        # Build orthonormal bases for J = +1 (even) and J = -1 (odd) subspaces!
        evJ, vecJ = np.linalg.eigh(PJ)
        V_plus = vecJ[:, evJ > 0.5]
        V_minus = vecJ[:, evJ < -0.5]
        T0 = 0.5 * (ML + MR)
        Tpi = 0.5 * (ML - MR)
        assert np.allclose(V_plus.conj().T @ T0 @ V_minus, 0.0, atol=1e-12)
        assert np.allclose(V_plus.conj().T @ Tpi @ V_plus, 0.0, atol=1e-12)
        assert np.allclose(V_minus.conj().T @ Tpi @ V_minus, 0.0, atol=1e-12)

        ev0_p = np.linalg.eigvals(V_plus.conj().T @ T0 @ V_plus)
        ev0_m = np.linalg.eigvals(V_minus.conj().T @ T0 @ V_minus)

        def cnt(ev, target):
            return int(np.sum(np.abs(np.abs(ev) - target) < 1e-4))

        c1_p, c1_m = cnt(ev0_p, 1.0), cnt(ev0_m, 1.0)
        cc_p, cc_m = cnt(ev0_p, 1.0 / math.sqrt(2.0)), cnt(ev0_m, 1.0 / math.sqrt(2.0))
        ch_p, ch_m = cnt(ev0_p, 0.5), cnt(ev0_m, 0.5)

        # Also check T_pi = (L - R)/2 eigenvalues & kernel J-split!
        # Since T_pi maps V_plus -> V_minus and V_minus -> V_plus:
        #   T_pi = [[0, B], [C, 0]] => ker(T_pi) splits into ker(C) in V_plus and ker(B) in V_minus!
        B_blk = V_plus.conj().T @ Tpi @ V_minus
        C_blk = V_minus.conj().T @ Tpi @ V_plus
        ker_p = int(np.sum(np.linalg.svd(C_blk, compute_uv=False) < 1e-10)) + max(0, V_plus.shape[1] - V_minus.shape[1])
        # Actually svd gives min(m,n) singular values; exact kernel dim = n_cols - rank!
        rk_C = int(np.sum(np.linalg.svd(C_blk, compute_uv=False) > 1e-10))
        rk_B = int(np.sum(np.linalg.svd(B_blk, compute_uv=False) > 1e-10))
        ker_p = V_plus.shape[1] - rk_C
        ker_m = V_minus.shape[1] - rk_B
        ev_pi = np.linalg.eigvals(Tpi)
        rho_pi = float(np.max(np.abs(ev_pi)))
        n_nz_pi = int(np.sum(np.abs(ev_pi) > 1e-6))
        # Also check |lam| = sqrt(3)/2 (the upper singular value!) in T_pi:
        n_s3 = cnt(ev_pi, math.sqrt(3.0) / 2.0)

        print(f"    p={p:2d} (|G|={n:3d}, J+={V_plus.shape[1]:3d}, J-={V_minus.shape[1]:3d}):")
        print(f"      T0=(L+R)/2  : |l|=1 -> ({c1_p}+, {c1_m}-) | |l|=1/sqrt2 -> ({cc_p:3d}+, {cc_m:3d}-) | |l|=1/2 -> ({ch_p:3d}+, {ch_m:3d}-)")
        print(f"      Tpi=(L-R)/2 : rho={rho_pi:.4f}, #(|l|=sqrt3/2)={n_s3}, #nz={n_nz_pi}, ker=({ker_p}+, {ker_m}-) [tot={ker_p+ker_m}]")

    # 3B: Track 1B Metaplectic / Weil on T^2_N (all odd N = 3..25, plus 49)
    print("\n  [3B] Track 1B on T^2_N (odd N): PLUS A(0)=(U_L+U_R)/2 vs MINUS A_minus=(U_L-U_R)/2, J-swap & Parity P")
    for N in (3, 5, 7, 9, 11, 13, 15, 17, 19, 25, 49):
        w = np.exp(2j * math.pi / N)
        inv2 = (N + 1) // 2
        idx_arr = np.arange(N)
        US = (w ** np.outer(idx_arr, idx_arr)) / math.sqrt(N)
        UL = np.diag(w ** ((inv2 * (idx_arr ** 2)) % N))
        UR = US.conj().T @ UL.conj().T @ US
        # Parity P |q> = |-q mod N>
        P = np.zeros((N, N), dtype=np.complex128)
        for q in range(N):
            P[(-q) % N, q] = 1.0
        # Check [P, UL] = [P, UR] = 0!
        assert np.allclose(P @ UL, UL @ P) and np.allclose(P @ UR, UR @ P)
        # Check anti-unitary swap J_op(psi) = US @ conj(psi): J_op UL J_op^-1 = US UL* US^dag = US UL^dag US^dag = UR?
        # Wait: US^dag = conj(US), and US is symmetric (US^T = US), so US^dag = US*!
        # Let's check US @ UL.conj() @ US.conj().T vs UR!
        # Note UR = US^dag UL^dag US = US* UL* US! Wait: US^2 = P, so US^dag = P US = US P!
        # Thus (US K) UL (US K)^-1 = US UL* US^dag = P (US^dag UL* US) P = P UR P = UR! EXACT!!
        assert np.allclose(US @ UL.conj() @ US.conj().T, UR, atol=1e-12)

        A_plus = 0.5 * (UL + UR)
        A_minus = 0.5 * (UL - UR)
        evP, vecP = np.linalg.eigh(P)
        Vp = vecP[:, evP > 0.5]
        Vm = vecP[:, evP < -0.5]

        ev_pp = np.linalg.eigvals(Vp.conj().T @ A_plus @ Vp)
        ev_pm = np.linalg.eigvals(Vm.conj().T @ A_plus @ Vm)
        ev_mp = np.linalg.eigvals(Vp.conj().T @ A_minus @ Vp)
        ev_mm = np.linalg.eigvals(Vm.conj().T @ A_minus @ Vm)

        rho_pp, rho_pm = float(np.max(np.abs(ev_pp))), float(np.max(np.abs(ev_pm)))
        rho_mp, rho_mm = float(np.max(np.abs(ev_mp))), float(np.max(np.abs(ev_mm)))

        # Verify spectral disjointness of UL and -UR!
        ev_L = np.linalg.eigvals(UL)
        ev_negR = np.linalg.eigvals(-UR)
        min_sep = float(np.min(np.abs(ev_L[:, None] - ev_negR[None, :])))
        assert min_sep > 1e-4 and max(rho_mp, rho_mm) < 1.0 - 1e-6

        extra = ""
        m = int(round(math.sqrt(N)))
        if m * m == N:
            psi = np.zeros(N, dtype=np.complex128)
            psi[::m] = 1.0 / math.sqrt(m)
            j_sgn = float(np.vdot(psi, US @ psi.conj()).real)
            p_sgn = float(np.vdot(psi, P @ psi).real)
            ap_norm = float(np.linalg.norm(A_plus @ psi - psi))
            am_norm = float(np.linalg.norm(A_minus @ psi))
            extra = f" | DIRAC COMB: A+={1.0 if ap_norm<1e-12 else -1}, A-={am_norm:.1e} (KILLED!), J={j_sgn:+.0f}, P={p_sgn:+.0f}"

        print(f"    N={N:2d}: PLUS(P+,P-)=({rho_pp:.4f},{rho_pm:.4f}) | MINUS(P+,P-)=({rho_mp:.4f},{rho_mm:.4f}) | sep(UL,-UR)={min_sep:.4f}{extra}")


def main():
    part1_track2_scaling()
    part2_track3b_soft_window()
    part3_p974_plus_minus()
    print("\nALL M182 FOLLOW-UP & P-974 CHECKS COMPLETE.")


if __name__ == '__main__':
    main()
