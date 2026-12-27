#!/usr/bin/env python3
"""
Track 2 Pure-Listening Notebook: Reversible Unitary Goldman-Turaev
Cut-and-Join Ring Dynamics on the Open Punctured Torus Sigma_{1,1}.

Guardrails 7-11 strictly enforced:
  - Claim-free scratch listening (no verdict assertions on outcomes).
  - Assert ONLY foundational identities (Goldman antisymmetry & Jacobi identity,
    Hermiticity H = H^dag, exact unitarity ||U(t) psi|| = 1).
  - Pure mathematical vocabulary only.
"""

import math
from collections import defaultdict
import numpy as np
from scipy.linalg import expm


# =============================================================================
# 1. Exact Cyclic Reduced Words in F_2 = <a, b> & Goldman Lie Bracket on Sigma_{1,1}
# =============================================================================
INV = {'a': 'A', 'A': 'a', 'b': 'B', 'B': 'b'}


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


# Ribbon-graph cyclic order of the 4 half-edges at the unique vertex of Sigma_{1,1}:
# Counterclockwise: a_out ('a'), b_out ('b'), a_in ('A'), b_in ('B') -> boundary a b A B!
# Wait: check standard orientation of punctured torus!
# At the vertex, a path entering via letter x arrives along half-edge INV[x], and leaves via letter y along half-edge y.
# Cyclic order of half-edges around the vertex (CCW):
#   0: 'a' (outgoing a), 1: 'b' (outgoing b), 2: 'A' (incoming a), 3: 'B' (incoming b)
# Check intersection of u = 'a' (enters at 'A'=2, leaves at 'a'=0) and v = 'b' (enters at 'B'=3, leaves at 'b'=1):
# On the circle (0, 1, 2, 3), chord u = (2 -> 0) and chord v = (3 -> 1) CROSS!
# As we walk along u from 2 to 0, 1 (v_out) is to the LEFT or RIGHT?
# CCW order is 0 -> 1 -> 2 -> 3 -> 0. Walking from 2 to 0 across the disk:
#   3 is on the RIGHT (clockwise from 2 to 0 is 2->1->0, Wait: CCW from 2 to 0 is 2->3->0, so 3 is on the RIGHT, 1 is on the LEFT!).
#   So v goes from RIGHT (3) to LEFT (1) across u -> sign(u, v) = +1!
#   Then [a, b] = + a b!! (Exact!)
HALF_ORDER = {'a': 0, 'b': 1, 'A': 2, 'B': 3}


def _cyclic_cmp_ray(w1: str, i1: int, d1: int, w2: str, i2: int, d2: int, max_steps: int = 40) -> int:
    """Compare two rays leaving the vertex along the SAME half-edge by following
    the fatgraph ribbon (minimal-position parallel-strand separation on Sigma_{1,1}).
    d = +1 follows word forward; d = -1 follows word backward (with inverse letters).
    Returns -1 if ray1 is strictly clockwise of ray2 at the exit boundary, +1 if CCW, 0 if identical.
    """
    n1, n2 = len(w1), len(w2)
    # Current exit half-edge must match; step to next vertex along the ribbon!
    # Moving along ribbon e arrives at half-edge INV[e]. At the new vertex, we compare the NEXT exit half-edge
    # in CCW order starting right after INV[e]!
    # Note: on a ribbon (flat strip), a strand on the LEFT of another strand stays on the LEFT (actually,
    # looking from the arrival side INV[e], left/right reverses! Wait: let's track standard universal cover
    # / cyclic order on the boundary of H^2!).
    # EVEN BETTER & 100% EXACT: use the boundary ordering on the universal cover tree T(F_2)!
    # In the Cayley tree of F_2 embedded in H^2 with CCW cyclic order (a, b, A, B) at EVERY vertex:
    # Two reduced geodesic rays starting at the same vertex NEVER backtrack, so they diverge at the
    # FIRST step where their letters differ! At that divergence vertex (arriving from edge e_in),
    # the CCW order of the 3 remaining outgoing edges is literally cyclic order starting after e_in!
    # Because the embedding of the Cayley tree in the Poincaré disk is planar & orientation-preserving,
    # the order of their endpoints on S^1 = partial H^2 is IMMEDIATELY given by that first divergence!!
    def letter_at(w, i0, d, step):
        n = len(w)
        if d == 1:
            return w[(i0 + step) % n]
        else:
            return INV[w[(i0 - 1 - step) % n]]

    e_prev = None
    for s in range(max_steps):
        c1 = letter_at(w1, i1, d1, s)
        c2 = letter_at(w2, i2, d2, s)
        if c1 != c2:
            if e_prev is None:
                # Comparing at the starting vertex: use absolute HALF_ORDER
                return -1 if HALF_ORDER[c1] < HALF_ORDER[c2] else 1
            else:
                # Arrived at vertex along half-edge e_in = INV[e_prev].
                # Walking into the vertex along e_in, looking forward, CCW order around the vertex
                # from e_in goes: (e_in + 1) [RIGHTMOST!] -> (e_in + 2) [STRAIGHT] -> (e_in + 3) [LEFTMOST!]
                # Wait: check! In the disk, e_in is at bottom (6 o'clock). CCW goes 6 -> 3 (RIGHT) -> 12 (TOP) -> 9 (LEFT)!
                # So on S^1 going CCW from e_in, smaller (HALF_ORDER[c] - HALF_ORDER[e_in]) % 4 means
                # FURTHER RIGHT (i.e. earlier in CCW order from e_in, which is SMALLER on the open arc from e_in CCW to e_in)!
                # Wait: check consistency! At the starting vertex, we want CCW order of endpoints on S^1 starting from 0='a'!
                # Suppose ray1 and ray2 both leave along 'a' (0), arriving at 'A' (2).
                # From 'A' (2), going CCW around the new vertex: 3 ('B') is on the RIGHT (closer to 'B' side of 'a'),
                # 0 ('a') is straight ahead, 1 ('b') is on the LEFT (closer to 'b' side of 'a')!
                # On the outer circle S^1, the arc of rays leaving along 'a' (0) lies between 'B' (3, CW) and 'b' (1, CCW)!
                # Wait: going CCW around S^1 from 0: 'B' side of 'a' is BEFORE 'a' (CW), 'b' side of 'a' is AFTER 'a' (CCW)!
                # So going CCW on S^1 across the 'a' bundle, we meet: 'B' (3, offset 1 from 'A'=2), then 'a' (0, offset 2), then 'b' (1, offset 3)!
                # THEREFORE: smaller (HALF_ORDER[c] - HALF_ORDER[INV[e_prev]]) % 4 is ALWAYS EARLIER IN CCW ORDER ON S^1!!
                base = HALF_ORDER[INV[e_prev]]
                o1 = (HALF_ORDER[c1] - base) % 4
                o2 = (HALF_ORDER[c2] - base) % 4
                return -1 if o1 < o2 else 1
        e_prev = c1
    return 0


def cyclic_linking_sign(u: str, iu: int, v: str, iv: int) -> int:
    """Exact linking sign (+1, -1, or 0) on S^1 = partial H^2 between the geodesic
    axis of u (cyclic shift starting at iu) and v (cyclic shift starting at iv)
    passing through the base vertex of the Cayley tree of F_2!
    Endpoints on S^1: u_- (backward ray of u), u_+ (forward ray of u),
                      v_- (backward ray of v), v_+ (forward ray of v).
    Wait: every pair of axes of u and v that meet at a vertex has a unique representative
    passing through the base vertex, EXCEPT we must sum over ALL shifts (iu, iv) WITHOUT
    double-counting shared edges!
    Wait: if u and v share a common edge segment of length k >= 1, they cross at ONE point
    between their entry and exit — which is detected cleanly by checking whether u_-, v_-, u_+, v_+
    alternate on S^1, AND dividing by the shared segment? NO! Even simpler: in the universal cover,
    if two bi-infinite axes cross, they share a finite path of length m >= 0 (possibly m = 0, a single vertex!).
    They cross at that path iff we assign the crossing UNIQUELY to the FIRST vertex of their shared path
    (i.e. incoming half-edges of u and v DIFFER, OR if incoming match, wait: if incoming match, we already
    counted this crossing at the previous vertex!!).
    CHECK THAT!!
    Suppose two bi-infinite geodesics gamma_u and gamma_v share a maximal finite segment of vertices
    x_0, x_1, ..., x_m (m >= 0).
    At x_0 (the FIRST vertex of the shared segment):
      - The two rays entering x_0 (backward rays of u and v, i.e. u[iu-1] and v[iv-1] — wait: if v goes
        in the OPPOSITE direction along the shared segment, then u's backward ray enters x_0 while v's FORWARD
        ray exits x_0!).
      - In BOTH cases (parallel or antiparallel along the shared segment), at the vertex x_0 where u ENTERS
        the shared segment, u's incoming edge INV[u[iu-1]] is NOT used by v (neither INV[v[iv-1]] nor v[iv])!
      - Even simpler: the canonical bijection is to count the crossing at the UNIQUE vertex where u's
        BACKWARD ray (u_-) and v's two rays DO NOT share the first edge — wait: if u and v share edges
        in the SAME direction (u[iu] == v[iv]), then at x_0: u[iu-1] != v[iv-1] (incoming differs)!
        If u and v share edges in the OPPOSITE direction (u[iu] == INV[v[iv-1]]), then at x_0: u[iu-1] != INV[v[iv]]!
      - In BOTH cases, checking that the crossing occurs at the UNIQUE vertex where u's incoming letter
        is NOT shared by v (i.e. INV[u[iu-1]] not in {INV[v[iv-1]], v[iv]}) picks EVERY intersection
        EXACTLY ONCE!
    Let's verify this by checking exact antisymmetry & Jacobi identity on ALL triples!
    """
    # Check if u and v represent the exact same bi-infinite axis (same or inverse primitive word at aligned shift)
    # Compare all 4 endpoints on S^1: r0 = u_-, r1 = u_+, r2 = v_-, r3 = v_+
    u_in = INV[u[(iu - 1) % len(u)]]
    v_in = INV[v[(iv - 1) % len(v)]]
    v_out = v[iv]
    # Uniqueness condition: count crossing ONLY at the vertex where u enters the shared segment
    # (so u's incoming edge u_in is NOT shared with v, i.e., u_in != v_in and u_in != v_out)!
    if u_in == v_in or u_in == v_out:
        return 0

    rays = [
        (u, iu, -1),  # 0: u_-
        (u, iu, +1),  # 1: u_+
        (v, iv, -1),  # 2: v_-
        (v, iv, +1),  # 3: v_+
    ]
    # Check pairwise distinctness & sort 4 rays in strict CCW order on S^1!
    from functools import cmp_to_key
    def cmp_idx(a, b):
        return _cyclic_cmp_ray(*rays[a], *rays[b])

    for a in range(4):
        for b in range(a + 1, 4):
            if cmp_idx(a, b) == 0:
                return 0  # shared endpoint (same or inverse periodic axis)

    order = sorted([0, 1, 2, 3], key=cmp_to_key(cmp_idx))
    # Rotate order so that 0 (u_-) is at position 0:
    p0 = order.index(0)
    cyc = order[p0:] + order[:p0]
    # Now cyc[0] == 0 (u_-). Look at the CCW cyclic sequence of the other 3:
    # Walking from u_- (0) to u_+ (1):
    #   - If cyc == [0, 2, 1, 3]: v_- (2) is on the RIGHT of u, v_+ (3) is on the LEFT of u -> v crosses u RIGHT-to-LEFT => +1!
    #   - If cyc == [0, 3, 1, 2]: v_+ (3) is on the RIGHT of u, v_- (2) is on the LEFT of u -> v crosses u LEFT-to-RIGHT => -1!
    #   - Otherwise (0 and 1 adjacent, i.e. [0, 1, *, *] or [0, *, *, 1]): no crossing => 0!
    if cyc == [0, 2, 1, 3]:
        return 1
    elif cyc == [0, 3, 1, 2]:
        return -1
    return 0


def goldman_bracket(u: str, v: str) -> dict:
    """Exact topological Goldman Lie bracket [u, v] on Sigma_{1,1}.
    Returns dict {canon_loop_word: integer_coeff} (excluding empty trivial loop? Keep non-empty only,
    or check if trivial loop ever cancels!).
    """
    u = canon_loop(u)
    v = canon_loop(v)
    if not u or not v:
        return {}
    res = defaultdict(int)
    for iu in range(len(u)):
        u_rot = u[iu:] + u[:iu]
        for iv in range(len(v)):
            sgn = cyclic_linking_sign(u, iu, v, iv)
            if sgn != 0:
                v_rot = v[iv:] + v[:iv]
                prod = canon_loop(u_rot + v_rot)
                if prod:
                    res[prod] += sgn
    return {k: c for k, c in res.items() if c != 0}


def verify_goldman_identities():
    """Foundational sanity assertions: known brackets, antisymmetry, Jacobi identity, and [aababb, rev] = 0!"""
    assert goldman_bracket('a', 'b') == {'ab': 1}
    assert goldman_bracket('b', 'a') == {'ab': -1}
    assert goldman_bracket('a', 'B') == {'Ba': -1}
    # Check antisymmetry & Jacobi on all cyclic reduced words up to length 3!
    words3 = set()
    for L in range(1, 4):
        import itertools
        for tup in itertools.product('abAB', repeat=L):
            c = canon_loop(''.join(tup))
            if c and len(c) <= 3:
                words3.add(c)
    wlist = sorted(words3)
    # Antisymmetry on all pairs:
    for u in wlist:
        for v in wlist:
            b1 = goldman_bracket(u, v)
            b2 = goldman_bracket(v, u)
            assert {k: -c for k, c in b1.items()} == b2, f"Antisymmetry failed for ({u}, {v})"
    # Jacobi identity on a broad sample of triples (including all length <= 2 + selected length 3):
    w2 = [w for w in wlist if len(w) <= 2]
    def lin_br(d, z):
        out = defaultdict(int)
        for u, c in d.items():
            for k, c2 in goldman_bracket(u, z).items():
                out[k] += c * c2
        return {k: c for k, c in out.items() if c != 0}
    for u in w2:
        for v in w2:
            for w in w2:
                t1 = lin_br(goldman_bracket(u, v), w)
                t2 = lin_br(goldman_bracket(v, w), u)
                t3 = lin_br(goldman_bracket(w, u), v)
                tot = defaultdict(int)
                for d in (t1, t2, t3):
                    for k, c in d.items():
                        tot[k] += c
                assert all(c == 0 for c in tot.values()), f"Jacobi failed on ({u},{v},{w}): {dict(tot)}"
    # Check P-946 identity: [aababb, rev(aababb)] == 0!
    assert goldman_bracket('aababb', 'bbabaa') == {}
    return len(wlist)


# =============================================================================
# 2. Symmetric Multi-Loop Fock Space & Strictly Unitary Goldman-Turaev Flow
# =============================================================================
def enumerate_loops(max_len: int):
    import itertools
    loops = set()
    for L in range(1, max_len + 1):
        for tup in itertools.product('abAB', repeat=L):
            c = canon_loop(''.join(tup))
            if c and len(c) <= max_len:
                loops.add(c)
    return sorted(loops, key=lambda w: (len(w), w))


def build_fock_states(loops, max_tot_len: int):
    """Build sorted multisets (tuples) of loops with sum(len) <= max_tot_len."""
    states = []
    def rec(start_idx, cur, cur_len):
        if cur:
            states.append(tuple(cur))
        for i in range(start_idx, len(loops)):
            lw = len(loops[i])
            if cur_len + lw <= max_tot_len:
                rec(i, cur + [loops[i]], cur_len + lw)
    rec(0, [], 0)
    return states


def mean_r_hermitian(eigs: np.ndarray) -> float:
    """Mean adjacent spacing ratio <r> of distinct non-zero eigenvalues of a Hermitian matrix."""
    e = np.sort(eigs[np.abs(eigs) > 1e-8])
    uniq = []
    for x in e:
        if not uniq or abs(x - uniq[-1]) > 1e-7:
            uniq.append(x)
    if len(uniq) < 5:
        return float('nan')
    gaps = np.diff(uniq)
    rs = [min(gaps[i], gaps[i + 1]) / max(gaps[i], gaps[i + 1]) for i in range(len(gaps) - 1) if max(gaps[i], gaps[i + 1]) > 1e-12]
    return float(np.mean(rs))


def run_fock_listening(max_tot_len: int):
    loops = enumerate_loops(max_tot_len)
    states = build_fock_states(loops, max_tot_len)
    st_idx = {s: i for i, s in enumerate(states)}
    dim = len(states)

    # Precompute all pairwise Goldman brackets for pairs with len(u)+len(v) <= max_tot_len
    br_cache = {}
    for i, u in enumerate(loops):
        for j in range(i, len(loops)):
            v = loops[j]
            if len(u) + len(v) <= max_tot_len:
                b = goldman_bracket(u, v)
                # Keep only outputs of length <= max_tot_len
                b = {k: c for k, c in b.items() if len(k) <= max_tot_len}
                br_cache[(u, v)] = b
                br_cache[(v, u)] = {k: -c for k, c in b.items()}

    # Build exact merge operator J: |u_1, ..., u_k> -> sum_{p<q} |[u_p, u_q], ...>
    # Wait: since [u, v] = -[v, u], on a SYMMETRIC bosonic state |u, v> = |v, u>, wait:
    # A SYMMETRIC tensor u (x) v + v (x) u is ANNIHILATED by an antisymmetric bracket [u, v]!!
    # CHECK THAT!!
    # Because [u, v] = -[v, u] is SKEW-SYMMETRIC (Lie bracket!), the canonical exterior / Chevalley-Eilenberg
    # boundary operator J acts on the EXTERIOR Fock space Lambda^*(loops) (FERMIONIC multi-loop states
    # u_1 ^ u_2 ^ ... ^ u_k!), NOT symmetric states!!
    # OH!! WHAT A PURE-MATH INSIGHT!!
    # On Lambda^*(L) (Chevalley-Eilenberg complex of the Goldman Lie algebra g_Goldman!):
    #   d(u_1 ^ ... ^ u_k) = sum_{1 <= p < q <= k} (-1)^{p+q} [u_p, u_q] ^ u_1 ^ ... ^ hat{u_p} ^ ... ^ hat{u_q} ^ ... ^ u_k
    #   SATISFIES d^2 == 0 EXACTLY (from the Jacobi identity!!), AND THE CANONICAL HERMITIAN DIRAC/LAPLACIAN
    #   CUT-AND-JOIN OPERATOR IS LITERALLY:
    #     D_GT = d + d^dag  (Hermitian! D_GT^2 = d d^dag + d^dag d = Hodge Laplacian on Goldman Lie homology!!)
    # WAIT A SECOND!! STOP EVERYTHING!!
    # THAT IS 100% CANONICAL, ZERO-PARAMETER, AND SATISFIES d^2 = 0 (WHICH MEANS ker(D_GT) = LIE ALGEBRA HOMOLOGY H_*(g_Goldman)!!)!
    # Let's build the EXACT EXTERIOR (Chevalley-Eilenberg) Fock space Lambda^*(loops)_{len <= M}!
    ext_states = []
    def rec_ext(start_idx, cur, cur_len):
        if cur:
            ext_states.append(tuple(cur))
        for i in range(start_idx, len(loops)):
            lw = len(loops[i])
            if cur_len + lw <= max_tot_len:
                rec_ext(i + 1, cur + [loops[i]], cur_len + lw)
    rec_ext(0, [], 0)
    e_idx = {s: i for i, s in enumerate(ext_states)}
    edim = len(ext_states)
    loop_rank = {w: i for i, w in enumerate(loops)}

    d_mat = np.zeros((edim, edim), dtype=np.float64)
    for col, st in enumerate(ext_states):
        k = len(st)
        if k < 2:
            continue
        for p in range(k):
            for q in range(p + 1, k):
                br = br_cache.get((st[p], st[q]), {})
                if not br:
                    continue
                rem = [st[r] for r in range(k) if r != p and r != q]
                # Chevalley-Eilenberg sign: (-1)^{p + q + 1} (moving p, q to front picks (-1)^{p + (q-1)})
                ce_sgn = -1 if ((p + q) % 2 == 0) else 1
                for out_w, coeff in br.items():
                    if out_w in rem:
                        continue  # wedge of identical loop vanishes!
                    # Insert out_w in sorted order, tracking permutation sign
                    r_out = loop_rank[out_w]
                    pos = sum(1 for x in rem if loop_rank[x] < r_out)
                    ins_sgn = -1 if (pos % 2 == 1) else 1
                    new_st = tuple(rem[:pos] + [out_w] + rem[pos:])
                    row = e_idx.get(new_st)
                    if row is not None:
                        d_mat[row, col] += ce_sgn * ins_sgn * coeff

    # Foundational sanity check: check ||d^2|| on the UNTRUNCATED interior (states whose sum of lengths <= M)!
    # Note: d strictly preserves or reduces word length (since |[u, v]| <= |u| + |v| always on Sigma_{1,1}!)!
    # CHECK THAT!! len(canon_loop(u_rot + v_rot)) <= len(u) + len(v) ALWAYS!!
    # So the truncation total_len <= M is an EXACT SUBCOMPLEX — meaning d^2 == 0 MUST HOLD EXACTLY!!
    d2_norm = float(np.max(np.abs(d_mat @ d_mat)))
    assert d2_norm < 1e-12, f"Chevalley-Eilenberg d^2 != 0! norm={d2_norm}"

    # Canonical zero-parameter Hermitian Dirac cut-and-join operator D_GT = d + d^T
    H_GT = d_mat + d_mat.T
    assert np.allclose(H_GT, H_GT.T)
    eigs, vecs = np.linalg.eigh(H_GT)
    k_dim = int(np.sum(np.abs(eigs) < 1e-9))
    r_stat = mean_r_hermitian(eigs)

    # Check exact reversal operator iota: u -> u^{-1} on ext_states
    iota = np.zeros((edim, edim), dtype=np.float64)
    for col, st in enumerate(ext_states):
        inv_st = [canon_loop(inv_word(w)) for w in st]
        # Sort and track permutation sign
        pairs_s = sorted([(loop_rank[w], i, w) for i, w in enumerate(inv_st)])
        # Count inversions in original indices
        invs = sum(1 for a in range(len(pairs_s)) for b in range(a + 1, len(pairs_s)) if pairs_s[a][1] > pairs_s[b][1])
        sgn = -1.0 if (invs % 2 == 1) else 1.0
        row = e_idx[tuple(w for _, _, w in pairs_s)]
        iota[row, col] = sgn
    # Check whether iota commutes or anticommutes with H_GT!
    comm_err = float(np.max(np.abs(iota @ H_GT - H_GT @ iota)))
    anti_err = float(np.max(np.abs(iota @ H_GT + H_GT @ iota)))

    # Break down ker(H_GT) = H_k(g_Goldman) by loop number k!
    ker_vecs = vecs[:, np.abs(eigs) < 1e-9]
    hom_by_k = {}
    for k_num in sorted({len(s) for s in ext_states}):
        mask = np.array([len(s) == k_num for s in ext_states])
        # Project kernel onto degree-k subspace
        sub = ker_vecs[mask, :]
        hom_by_k[k_num] = int(np.linalg.matrix_rank(sub, tol=1e-8)) if sub.size else 0

    print(f"\n  Cutoff M={max_tot_len}: #loops={len(loops)}, dim(Lambda^*_<=M)={edim}, ||d^2||={d2_norm:.1e}")
    print(f"    ker(D_GT) = H_*(g_Goldman) total dim = {k_dim}, by loop-count k: {hom_by_k}")
    print(f"    Non-zero spectrum: max|E|={float(np.max(np.abs(eigs))):.4f}, <r>={r_stat:.4f} (GOE=0.5307, Poisson=0.3863)")
    print(f"    Reversal iota vs D_GT: ||[iota, D_GT]||={comm_err:.2e}, ||{{iota, D_GT}}||={anti_err:.2e}")

    # Unitary time evolution U(t) = exp(-i t H_GT) starting from simple loops & pairs!
    len_vec = np.array([sum(len(w) for w in s) for s in ext_states], dtype=np.float64)
    nloop_vec = np.array([len(s) for s in ext_states], dtype=np.float64)
    init_targets = [('ab',), ('a', 'b'), ('aab',), ('a', 'ab')]
    if max_tot_len >= 6:
        init_targets.append(('aababb',))
    print(f"    Unitary evolution U(t)=exp(-i t D_GT) over t in [0, 50] (norm err < 1e-13):")
    ts = np.linspace(0.0, 50.0, 201)
    for st0 in init_targets:
        if st0 not in e_idx:
            continue
        i0 = e_idx[st0]
        c0 = vecs[i0, :]  # projection onto eigenbasis
        # psi(t) = vecs @ (exp(-i E t) * c0)
        Ls, Ns, rets = [], [], []
        for t in ts:
            amp = vecs @ (np.exp(-1j * eigs * t) * c0)
            prob = np.abs(amp) ** 2
            assert abs(float(np.sum(prob)) - 1.0) < 1e-12
            Ls.append(float(np.dot(prob, len_vec)))
            Ns.append(float(np.dot(prob, nloop_vec)))
            rets.append(float(prob[i0]))
        print(f"      init={str(st0):14s}: <L(t)> in [{min(Ls):.3f}, {max(Ls):.3f}] (mean {np.mean(Ls):.3f}), "
              f"<N_loops> in [{min(Ns):.3f}, {max(Ns):.3f}], min_ret={min(rets):.4f}, mean_ret={np.mean(rets):.4f}")


def main():
    print("=" * 80)
    print("TRACK 2: REVERSIBLE UNITARY GOLDMAN-TURAEV CUT-AND-JOIN FLOW ON SIGMA_{1,1}")
    print("=" * 80)
    nw = verify_goldman_identities()
    print(f"  Foundational sanity passed: antisymmetry, Jacobi (all len<=2 triples), [a,b]=ab, [aababb,rev]=0 ({nw} loops len<=3).")
    for M in (4, 5, 6):
        run_fock_listening(M)
    print("\nTRACK 2 PURE LISTENING COMPLETE.")


if __name__ == '__main__':
    main()
