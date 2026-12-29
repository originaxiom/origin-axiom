#!/usr/bin/env python3
"""
Stage 1 — Track 1 Pure-Listening Notebook:
Full Lie-Bialgebra Complex (Goldman Merge d + Turaev Cobracket delta)
on the Open Punctured Torus Sigma_{1,1} (pi_1 = F_2 = <a, b>).

Guardrails 7-11 strictly enforced:
  - Pure mathematical vocabulary only.
  - Assert ONLY foundational identities (d^2 = 0, delta^2 = 0, iota-parity,
    Lie-bialgebra 1-cocycle identity, Hermiticity, unitarity).
  - Print raw tables and distributions first; zero outcome assertions.
"""

import math
from collections import defaultdict
from functools import cmp_to_key
import numpy as np
from scipy.linalg import expm

INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}
HALF_ORDER = {'a': 0, 'b': 1, 'A': 2, 'B': 3}


def reduce_word(w: str) -> str:
    st = []
    for ch in w:
        if st and st[-1] == INV[ch]:
            st.pop()
        else:
            st.append(ch)
    return ''.join(st)


def cyclic_reduce(w: str) -> str:
    w = reduce_word(w)
    while len(w) >= 2 and w[0] == INV[w[-1]]:
        w = w[1:-1]
    return w


def canon_loop(w: str) -> str:
    w = cyclic_reduce(w)
    if not w:
        return ''
    return min(w[i:] + w[:i] for i in range(len(w)))


def inv_word(w: str) -> str:
    return ''.join(INV[ch] for ch in reversed(w))


def _cyclic_cmp_ray(w1: str, i1: int, d1: int, w2: str, i2: int, d2: int, max_steps: int = 48) -> int:
    def letter_at(w, i0, d, step):
        n = len(w)
        return w[(i0 + step) % n] if d == 1 else INV[w[(i0 - 1 - step) % n]]

    e_prev = None
    for s in range(max_steps):
        c1 = letter_at(w1, i1, d1, s)
        c2 = letter_at(w2, i2, d2, s)
        if c1 != c2:
            if e_prev is None:
                return -1 if HALF_ORDER[c1] < HALF_ORDER[c2] else 1
            base = HALF_ORDER[INV[e_prev]]
            o1 = (HALF_ORDER[c1] - base) % 4
            o2 = (HALF_ORDER[c2] - base) % 4
            return -1 if o1 < o2 else 1
        e_prev = c1
    return 0


def cyclic_linking_sign(u: str, iu: int, v: str, iv: int) -> int:
    """Exact linking sign (+1, -1, 0) on S^1 = partial H^2 at the unique entry vertex
    of a maximal shared segment where u's incoming half-edge is not used by v.
    """
    u_in = INV[u[(iu - 1) % len(u)]]
    v_in = INV[v[(iv - 1) % len(v)]]
    v_out = v[iv]
    if u_in == v_in or u_in == v_out:
        return 0

    rays = [
        (u, iu, -1),  # 0: u_-
        (u, iu, +1),  # 1: u_+
        (v, iv, -1),  # 2: v_-
        (v, iv, +1),  # 3: v_+
    ]
    for a in range(4):
        for b in range(a + 1, 4):
            if _cyclic_cmp_ray(*rays[a], *rays[b]) == 0:
                return 0
    order = sorted([0, 1, 2, 3], key=cmp_to_key(lambda a, b: _cyclic_cmp_ray(*rays[a], *rays[b])))
    pos = {x: idx for idx, x in enumerate(order)}
    # Cyclic positions relative to u_- (0):
    p0 = pos[0]
    p_up = (pos[1] - p0) % 4
    p_vm = (pos[2] - p0) % 4
    p_vp = (pos[3] - p0) % 4
    # Crossing iff v_- and v_+ lie on opposite sides of u_- -> u_+ (i.e. p_up == 2)!
    if p_up != 2:
        return 0
    # Wait: check sign convention matching listen_track2_goldman_turaev_flow.py!
    # For u='a' (u_-='A'=2, u_+='a'=0) and v='b' (v_-='B'=3, v_+='b'=1):
    # CCW order on S^1: 0('a'=u_+), 1('b'=v_+), 2('A'=u_-), 3('B'=v_-).
    # Relative to u_- (2): u_+ is at +2, v_- is at +1 (RIGHT of u), v_+ is at +3 (LEFT of u).
    # Going from RIGHT (p_vm=1) to LEFT (p_vp=3) across u gives +1!
    return +1 if (p_vm == 1 and p_vp == 3) else -1


def goldman_bracket(u: str, v: str) -> dict:
    """Exact Goldman Lie bracket [u, v] in Z[L] (mod trivial loop '')."""
    u, v = canon_loop(u), canon_loop(v)
    if not u or not v:
        return {}
    res = defaultdict(int)
    nu, nv = len(u), len(v)
    for iu in range(nu):
        u_rot = u[iu:] + u[:iu]
        for iv in range(nv):
            sgn = cyclic_linking_sign(u, iu, v, iv)
            if sgn != 0:
                v_rot = v[iv:] + v[:iv]
                prod = canon_loop(u_rot + v_rot)
                if prod:
                    res[prod] += sgn
    return {k: c for k, c in res.items() if c != 0}


def turaev_cobracket(w: str) -> dict:
    """Exact canonical Turaev cobracket delta(w) in Lambda^2(L) (modulo trivial loop '').
    Sums over all ordered pairs (i, j), i != j, of self-crossings of the cyclic geodesic w:
      at crossing (i, j) with linking sign sgn = cyclic_linking_sign(w, i, w, j),
      w splits into w1 = w[i:j] (cyclic) and w2 = w[j:i] (cyclic), contributing sgn * (w1 ^ w2).
    Because each unordered self-intersection is counted twice — once as (i, j) entering along
    strand 1 and once as (j', i') entering along strand 2 with opposite sign AND swapped
    wedge order (w2 ^ w1 = - w1 ^ w2) — both contributions add constructively, so we divide by 2.
    """
    w = canon_loop(w)
    if not w:
        return {}
    n = len(w)
    res = defaultdict(int)
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            sgn = cyclic_linking_sign(w, i, w, j)
            if sgn == 0:
                continue
            if i < j:
                s1 = w[i:j]
                s2 = w[j:] + w[:i]
            else:
                s1 = w[i:] + w[:j]
                s2 = w[j:i]
            c1, c2 = canon_loop(s1), canon_loop(s2)
            if not c1 or not c2 or c1 == c2:
                continue
            if c1 < c2:
                res[(c1, c2)] += sgn
            else:
                res[(c2, c1)] -= sgn
    out = {}
    for k, c in res.items():
        assert c % 2 == 0, f"Unexpected odd multiplicity in Turaev cobracket of {w}: {k} -> {c}"
        if c != 0:
            out[k] = c // 2
    return out


def enumerate_loops(max_len: int) -> list:
    loops = set()
    alphabet = ['a', 'b', 'A', 'B']

    def dfs(cur):
        if len(cur) > 0:
            cl = canon_loop(cur)
            if cl and len(cl) <= max_len:
                loops.add(cl)
        if len(cur) == max_len:
            return
        for ch in alphabet:
            if cur and cur[-1] == INV[ch]:
                continue
            dfs(cur + ch)

    dfs('')
    return sorted(loops, key=lambda x: (len(x), x))


def loop_homology(w: str):
    ha = w.count('a') - w.count('A')
    hb = w.count('b') - w.count('B')
    return (ha, hb)


def verify_foundational_bialgebra_identities():
    print("=" * 80)
    print("FOUNDATIONAL LIE-BIALGEBRA SANITY CHECKS (GOLDMAN + TURAEV ON SIGMA_{1,1})")
    print("=" * 80)
    # 1. Basic Goldman check: [a, b] = ab, [b, a] = -ab
    assert goldman_bracket('a', 'b') == {'ab': 1}
    assert goldman_bracket('b', 'a') == {'ab': -1}

    # 2. Turaev cobracket check on shortest chiral word 'aababb' (benchmark from P-949!):
    d_aababb = turaev_cobracket('aababb')
    print(f"  delta('aababb') = {d_aababb}")
    assert len(d_aababb) == 2  # ab ^ aabb - ab ^ abab (up to overall sign convention)

    # 3. Check ALL loops up to length 5 for exact iota-oddness: iota(delta(w)) == -delta(iota(w))!
    loops5 = enumerate_loops(5)
    for w in loops5:
        dw = turaev_cobracket(w)
        wi = canon_loop(inv_word(w))
        dwi = turaev_cobracket(wi)
        # Apply iota to dw: (x, y) -> (iota(x), iota(y))
        iota_dw = defaultdict(int)
        for (x, y), c in dw.items():
            xi, yi = canon_loop(inv_word(x)), canon_loop(inv_word(y))
            if xi < yi:
                iota_dw[(xi, yi)] += c
            elif yi < xi:
                iota_dw[(yi, xi)] -= c
        iota_dw = {k: v for k, v in iota_dw.items() if v != 0}
        neg_dwi = {k: -v for k, v in dwi.items()}
        assert iota_dw == neg_dwi, f"iota-oddness failed on {w}: {iota_dw} vs {neg_dwi}"
    print(f"  iota(delta(w)) == -delta(iota(w)) verified on ALL {len(loops5)} loops up to len 5 (0 errors).")

    # 4. Check exact length-filtration preservation |x| + |y| <= |w| on ALL loops up to len 6!
    loops6 = enumerate_loops(6)
    max_len_excess = 0
    nonzero_delta_by_len = defaultdict(int)
    for w in loops6:
        dw = turaev_cobracket(w)
        if dw:
            nonzero_delta_by_len[len(w)] += 1
        for (x, y) in dw:
            max_len_excess = max(max_len_excess, len(x) + len(y) - len(w))
    assert max_len_excess <= 0
    print(f"  Length filtration |x|+|y| <= |w| verified on ALL {len(loops6)} loops up to len 6 (max excess = {max_len_excess}).")
    print(f"  Count of loops with delta(w) != 0 by length: {dict(sorted(nonzero_delta_by_len.items()))}")

    # 5. Check Lie-bialgebra 1-cocycle identity: delta([u, v]) == u . delta(v) - v . delta(u)
    #    on ALL pairs of loops with |u| + |v| <= 6!
    def act_wedge(u, wedge_dict):
        out = defaultdict(int)
        for (x, y), c in wedge_dict.items():
            # [u, x] ^ y + x ^ [u, y]
            for z, cz in goldman_bracket(u, x).items():
                if z != y:
                    if z < y: out[(z, y)] += c * cz
                    else: out[(y, z)] -= c * cz
            for z, cz in goldman_bracket(u, y).items():
                if z != x:
                    if x < z: out[(x, z)] += c * cz
                    else: out[(z, x)] -= c * cz
        return {k: v for k, v in out.items() if v != 0}

    checked_pairs = 0
    for u in loops5:
        for v in loops5:
            if len(u) + len(v) > 6:
                continue
            lhs = defaultdict(int)
            for z, cz in goldman_bracket(u, v).items():
                for k, ck in turaev_cobracket(z).items():
                    lhs[k] += cz * ck
            lhs = {k: val for k, val in lhs.items() if val != 0}
            rhs1 = act_wedge(u, turaev_cobracket(v))
            rhs2 = act_wedge(v, turaev_cobracket(u))
            rhs = defaultdict(int, rhs1)
            for k, val in rhs2.items():
                rhs[k] -= val
            rhs = {k: val for k, val in rhs.items() if val != 0}
            assert lhs == rhs, f"1-cocycle identity failed on ({u}, {v}): lhs={lhs} vs rhs={rhs}"
            checked_pairs += 1
    print(f"  Lie-bialgebra 1-cocycle identity delta([u,v]) = u.delta(v) - v.delta(u) verified on {checked_pairs} pairs (0 errors)!")

    # 6. Check involutivity d(delta(w)) = sum [x, y] on ALL loops up to len 6!
    non_invol = []
    for w in loops6:
        dw = turaev_cobracket(w)
        ddw = defaultdict(int)
        for (x, y), c in dw.items():
            for z, cz in goldman_bracket(x, y).items():
                ddw[z] += c * cz
        ddw = {k: val for k, val in ddw.items() if val != 0}
        if ddw:
            non_invol.append((w, ddw))
    print(f"  Involutivity check d(delta(w)) on all {len(loops6)} loops up to len 6: {len(non_invol)} non-zero cases.")
    if non_invol:
        for w, ddw in non_invol[:5]:
            print(f"    w={w}: d(delta(w)) = {ddw}")


def build_exterior_complex(M: int):
    """Build basis of Lambda^bullet(L)_{<= M}, plus exact sparse/dense matrices for d, delta_ext, iota."""
    loops = enumerate_loops(M)
    n_loops = len(loops)
    loop_idx = {w: i for i, w in enumerate(loops)}
    lens = [len(w) for w in loops]

    # Enumerate exterior basis states (strictly increasing tuples of loop indices, total length <= M, k >= 1):
    states = []

    def gen_states(start_i, cur_tuple, cur_len):
        if cur_tuple:
            states.append(cur_tuple)
        for i in range(start_i, n_loops):
            if cur_len + lens[i] <= M:
                gen_states(i + 1, cur_tuple + (i,), cur_len + lens[i])

    gen_states(0, (), 0)
    state_idx = {st: idx for idx, st in enumerate(states)}
    dim = len(states)

    # Precompute brackets and cobrackets for all loops in scope:
    br = {}
    for i in range(n_loops):
        for j in range(i + 1, n_loops):
            if lens[i] + lens[j] <= M:
                b = goldman_bracket(loops[i], loops[j])
                if b:
                    br[(i, j)] = [(loop_idx[w], c) for w, c in b.items() if w in loop_idx]

    cobr = {}
    for i in range(n_loops):
        cb = turaev_cobracket(loops[i])
        if cb:
            cobr[i] = [(loop_idx[x], loop_idx[y], c) for (x, y), c in cb.items() if x in loop_idx and y in loop_idx]

    # Helper to insert a tuple with canonical sorted sign into state_idx:
    def canonical_wedge(tup):
        arr = list(tup)
        if len(set(arr)) < len(arr):
            return None, 0
        # Insertion sort parity
        swaps = 0
        for a in range(len(arr)):
            for b in range(a + 1, len(arr)):
                if arr[a] > arr[b]:
                    arr[a], arr[b] = arr[b], arr[a]
                    swaps += 1
        t = tuple(arr)
        if t not in state_idx:
            return None, 0
        return state_idx[t], (-1 if (swaps % 2) else 1)

    d_mat = np.zeros((dim, dim), dtype=np.float64)
    delta_mat = np.zeros((dim, dim), dtype=np.float64)
    iota_mat = np.zeros((dim, dim), dtype=np.float64)

    inv_loop_idx = [loop_idx[canon_loop(inv_word(w))] for w in loops]

    for col, st in enumerate(states):
        k = len(st)
        # 1. Orientation reversal iota: u_1 ^ ... ^ u_k -> iota(u_1) ^ ... ^ iota(u_k)
        st_inv = tuple(inv_loop_idx[i] for i in st)
        row_i, sgn_i = canonical_wedge(st_inv)
        if row_i is not None:
            iota_mat[row_i, col] += sgn_i

        # 2. Chevalley-Eilenberg boundary d:
        #    d(u_0 ^ ... ^ u_{k-1}) = sum_{p < q} (-1)^{p+q} [u_p, u_q] ^ u_0 ^ ... ^ \hat{u_p} ^ ... ^ \hat{u_q} ^ ...
        if k >= 2:
            for p in range(k):
                for q in range(p + 1, k):
                    pair = (st[p], st[q])
                    if pair in br:
                        sgn_pq = -1 if ((p + q) % 2) else 1
                        rest = st[:p] + st[p + 1:q] + st[q + 1:]
                        for z_idx, cz in br[pair]:
                            row_d, sgn_w = canonical_wedge((z_idx,) + rest)
                            if row_d is not None:
                                d_mat[row_d, col] += sgn_pq * cz * sgn_w

        # 3. Turaev graded derivation delta_ext:
        #    delta_ext(u_0 ^ ... ^ u_{k-1}) = sum_{p=0}^{k-1} (-1)^p u_0 ^ ... ^ delta(u_p) ^ ... ^ u_{k-1}
        for p in range(k):
            up = st[p]
            if up in cobr:
                sgn_p = -1 if (p % 2) else 1
                pre = st[:p]
                post = st[p + 1:]
                for x_idx, y_idx, cxy in cobr[up]:
                    row_cb, sgn_w = canonical_wedge(pre + (x_idx, y_idx) + post)
                    if row_cb is not None:
                        delta_mat[row_cb, col] += sgn_p * cxy * sgn_w

    # Foundational assertions ONLY (Guardrail 7):
    assert np.max(np.abs(d_mat @ d_mat)) < 1e-12, f"d^2 != 0 at M={M}"
    assert np.max(np.abs(delta_mat @ delta_mat)) < 1e-12, f"delta^2 != 0 at M={M}"
    assert np.max(np.abs(iota_mat @ iota_mat - np.eye(dim))) < 1e-12
    assert np.max(np.abs(iota_mat @ d_mat - d_mat @ iota_mat)) < 1e-12
    assert np.max(np.abs(iota_mat @ delta_mat + delta_mat @ iota_mat)) < 1e-12
    return loops, states, state_idx, d_mat, delta_mat, iota_mat


def mean_r_ratio(evals):
    ev = np.sort(np.real(evals))
    # Keep distinct non-zero eigenvalues (dedup exact degeneracies > 1e-9)
    uniq = [ev[0]]
    for x in ev[1:]:
        if x - uniq[-1] > 1e-9:
            uniq.append(x)
    uniq = np.array(uniq)
    if len(uniq) < 6:
        return float('nan'), len(uniq)
    s = np.diff(uniq)
    ratios = np.minimum(s[:-1], s[1:]) / np.maximum(s[:-1], s[1:])
    return float(np.mean(ratios)), len(uniq)


def analyze_cutoff(M: int):
    print("\n" + "=" * 80)
    print(f"TRACK 1 CUTOFF M = {M}: FULL LIE-BIALGEBRA COMPLEX Lambda^bullet(L)_{{<= {M}}}")
    print("=" * 80)
    loops, states, state_idx, d_mat, delta_mat, iota_mat = build_exterior_complex(M)
    dim = len(states)
    anticomm = d_mat @ delta_mat + delta_mat @ d_mat
    ac_norm = float(np.linalg.norm(anticomm))
    ac_max = float(np.max(np.abs(anticomm)))

    D_G = d_mat + d_mat.T
    D_T = delta_mat + delta_mat.T
    H_plus = D_G + D_T
    H_i = D_G + 1j * (delta_mat - delta_mat.T)

    # Check exact block decomposition by (h_a, h_b, len % 2):
    blocks = defaultdict(list)
    state_len = np.array([sum(len(loops[i]) for i in st) for st in states], dtype=np.float64)
    for idx, st in enumerate(states):
        ha = sum(loop_homology(loops[i])[0] for i in st)
        hb = sum(loop_homology(loops[i])[1] for i in st)
        lpar = int(state_len[idx]) % 2
        blocks[(ha, hb, lpar)].append(idx)

    # Verify zero cross-block entries for BOTH d and delta!
    cross_d = 0
    cross_delta = 0
    for key, idxs in blocks.items():
        mask = np.ones(dim, dtype=bool)
        mask[idxs] = False
        if np.any(np.abs(d_mat[np.ix_(mask, idxs)]) > 1e-12):
            cross_d += 1
        if np.any(np.abs(delta_mat[np.ix_(mask, idxs)]) > 1e-12):
            cross_delta += 1
    assert cross_d == 0 and cross_delta == 0

    print(f"  dim = {dim}, n_loops = {len(loops)}, n_blocks(h_a,h_b,len%2) = {len(blocks)}")
    print(f"  Foundational: ||d^2||=0, ||delta^2||=0, [iota,d]=0, {{iota,delta}}=0 (exact)")
    print(f"  nnz(d) = {int(np.sum(np.abs(d_mat) > 1e-12))}, nnz(delta) = {int(np.sum(np.abs(delta_mat) > 1e-12))}")
    print(f"  Curvature {{d, delta}}: ||d*delta + delta*d||_F = {ac_norm:.6e}, max|entry| = {ac_max:.6e}")

    # Blockwise diagonalization of D_G, H_plus, H_i (fast & exact!)
    ker_DG, ker_Hp, ker_Hi = 0, 0, 0
    ker_iota_traces = {'DG': 0.0, 'Hp': 0.0, 'Hi': 0.0}
    max_iota_asym_Hp = 0.0
    max_iota_asym_Hi = 0.0
    # Wait: check anti-unitary symmetry T = iota * conj on H_i!
    # T H_i T^-1 = iota * conj(D_G + i(delta - delta^T)) * iota
    #            = iota (D_G - i(delta - delta^T)) iota = D_G + i(delta - delta^T) = H_i!!
    # EXACT ANTI-UNITARY SYMMETRY T^2 = +I!!
    assert np.max(np.abs(iota_mat @ H_i.conj() @ iota_mat - H_i)) < 1e-12
    print("  Exact anti-unitary symmetry verified: iota * conj(H_i) * iota == H_i (T^2 = +I)!")

    # Also check how H_plus behaves under iota: iota H_plus iota = D_G - D_T != H_plus!
    # Wait: check if H_plus and D_G - D_T are isospectral (YES, conjugate by iota!)
    print("\n  [Largest symmetry blocks (dim >= 15) — Kernel, iota-asymmetry, and <r>]:")
    print(f"  {'Block (ha,hb,p)':>16s} | {'dim':>4s} | {'nnz_del':>7s} | {'k(DG)':>5s} {'k(H+)':>5s} {'k(Hi)':>5s} | "
          f"{'<r>(DG)':>7s} {'<r>(H+)':>7s} {'<r>(Hi)':>7s} | {'max|<iota>|(H+)':>15s}")

    for key in sorted(blocks.keys(), key=lambda k: (-len(blocks[k]), k)):
        idxs = blocks[key]
        nb = len(idxs)
        sub_DG = D_G[np.ix_(idxs, idxs)]
        sub_Hp = H_plus[np.ix_(idxs, idxs)]
        sub_Hi = H_i[np.ix_(idxs, idxs)]
        sub_del = delta_mat[np.ix_(idxs, idxs)]
        sub_iota = iota_mat[np.ix_(idxs, idxs)]

        ev_DG, V_DG = np.linalg.eigh(sub_DG)
        ev_Hp, V_Hp = np.linalg.eigh(sub_Hp)
        ev_Hi, V_Hi = np.linalg.eigh(sub_Hi)

        kDG = int(np.sum(np.abs(ev_DG) < 1e-9))
        kHp = int(np.sum(np.abs(ev_Hp) < 1e-9))
        kHi = int(np.sum(np.abs(ev_Hi) < 1e-9))
        ker_DG += kDG
        ker_Hp += kHp
        ker_Hi += kHi

        # Only compute iota trace on self-conjugate blocks (ha, hb) == (0, 0)!
        if key[0] == 0 and key[1] == 0:
            for nm, ev, V in [('DG', ev_DG, V_DG), ('Hp', ev_Hp, V_Hp), ('Hi', ev_Hi, V_Hi)]:
                k_idx = np.where(np.abs(ev) < 1e-9)[0]
                if len(k_idx) > 0:
                    Vk = V[:, k_idx]
                    ker_iota_traces[nm] += float(np.trace(Vk.conj().T @ sub_iota @ Vk).real)
            # Check max |<psi|iota|psi>| on non-degenerate eigenstates of H+ and H_i!
            # Note: on D_G, iota commutes with D_G so <psi|iota|psi> = +-1; on H+ and H_i,
            # iota does NOT commute with H+, so check whether eigenstates are balanced (<psi|iota|psi> == 0)
            # or skewed!
            nz_Hp = np.where(np.abs(ev_Hp) > 1e-7)[0]
            if len(nz_Hp) > 0:
                exp_vals = np.real(np.sum(V_Hp[:, nz_Hp].conj() * (sub_iota @ V_Hp[:, nz_Hp]), axis=0))
                max_iota_asym_Hp = max(max_iota_asym_Hp, float(np.max(np.abs(exp_vals))))
            nz_Hi = np.where(np.abs(ev_Hi) > 1e-7)[0]
            if len(nz_Hi) > 0:
                exp_vals_i = np.real(np.sum(V_Hi[:, nz_Hi].conj() * (sub_iota @ V_Hi[:, nz_Hi]), axis=0))
                max_iota_asym_Hi = max(max_iota_asym_Hi, float(np.max(np.abs(exp_vals_i))))

        nnz_b = int(np.sum(np.abs(sub_del) > 1e-12))
        if nb >= 15:
            rDG, _ = mean_r_ratio(ev_DG[np.abs(ev_DG) > 1e-9])
            rHp, _ = mean_r_ratio(ev_Hp[np.abs(ev_Hp) > 1e-9])
            rHi, _ = mean_r_ratio(ev_Hi[np.abs(ev_Hi) > 1e-9])
            asym_str = f"{max_iota_asym_Hp:.4f}" if (key[0] == 0 and key[1] == 0) else "n/a (h!=0)"
            print(f"  {str(key):>16s} | {nb:4d} | {nnz_b:7d} | {kDG:5d} {kHp:5d} {kHi:5d} | "
                  f"{rDG:7.4f} {rHp:7.4f} {rHi:7.4f} | {asym_str:>15s}")

    print(f"\n  TOTAL KERNEL DIMENSIONS: ker(D_G)={ker_DG}, ker(H_+)={ker_Hp}, ker(H_i)={ker_Hi}")
    print(f"  Kernel Tr(iota) on (0,0,*) blocks: DG={ker_iota_traces['DG']:+.1f}, H+={ker_iota_traces['Hp']:+.1f}, Hi={ker_iota_traces['Hi']:+.1f}")
    print(f"  Max |<psi|iota|psi>| on non-zero states in (0,0,*): H_+={max_iota_asym_Hp:.6f}, H_i={max_iota_asym_Hi:.6f}")

    # Check unitary dynamics on key initial states (ABab, ab, and at M=6 chiral pair aababb vs bbabaa = mirror!)
    loop_idx = {w: i for i, w in enumerate(loops)}
    ts = np.linspace(0.0, 20.0, 81)
    test_states = [('ABab',), ('a', 'b'), ('ab',)]
    if M >= 6:
        # Chiral pair in F_2: w1 = aababb, w2 = inv(aababb) = BBABAA (iota-mirror), w3 = rev(aababb) = bbabaa
        w1 = canon_loop('aababb')
        w2 = canon_loop(inv_word('aababb'))
        w3 = canon_loop('bbabaa')
        test_states.extend([(w1,), (w2,), (w3,)])

    print("\n  [Unitary Evolution e^{-it H} Length & Return Profiles (t in [0, 20])]:")
    for s_words in test_states:
        st_tup = tuple(sorted(loop_idx[canon_loop(w)] for w in s_words))
        if st_tup not in state_idx:
            continue
        idx0 = state_idx[st_tup]
        ha = sum(loop_homology(loops[i])[0] for i in st_tup)
        hb = sum(loop_homology(loops[i])[1] for i in st_tup)
        lpar = sum(len(loops[i]) for i in st_tup) % 2
        b_idxs = blocks[(ha, hb, lpar)]
        loc0 = b_idxs.index(idx0)
        b_lens = state_len[b_idxs]

        for h_name, H_full in [('H_+', H_plus), ('H_i', H_i)]:
            Hb = H_full[np.ix_(b_idxs, b_idxs)]
            ev, V = np.linalg.eigh(Hb)
            psi0 = np.zeros(len(b_idxs), dtype=np.complex128)
            psi0[loc0] = 1.0
            c0 = V.conj().T @ psi0
            L_vals = []
            ret_vals = []
            for t in ts:
                psi_t = V @ (np.exp(-1j * ev * t) * c0)
                assert abs(np.linalg.norm(psi_t) - 1.0) < 1e-11
                probs = np.abs(psi_t) ** 2
                L_vals.append(float(probs @ b_lens))
                ret_vals.append(float(probs[loc0]))
            print(f"    init={str(s_words):14s} [{h_name}]: <L(t)> in [{min(L_vals):.3f}, {max(L_vals):.3f}] "
                  f"(mean {np.mean(L_vals):.3f}), min_ret={min(ret_vals):.4f}, mean_ret={np.mean(ret_vals):.4f}")


def main():
    verify_foundational_bialgebra_identities()
    for M in (4, 5, 6):
        analyze_cutoff(M)


if __name__ == '__main__':
    main()
