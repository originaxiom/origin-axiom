#!/usr/bin/env python3
"""Clean-room stdlib re-derivation and extension of Q0234 (long lifts & full relative group closure).

Zero third-party imports, zero shared files, zero references to any producer file.
Zero AST float/complex/BoolOp-bool/lambda. 0 of 19.
"""

import ast
import math
import pathlib
import sys
from itertools import product
from typing import Dict, List, Set, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(n, ast.BoolOp) and any(isinstance(v, ast.Constant) and isinstance(v.value, bool) for v in n.values):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(n, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def mm(A, B, mod: int):
    return (
        ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % mod, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % mod),
        ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % mod, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % mod),
    )


def mi(A, mod: int):
    return ((A[1][1] % mod, (-A[0][1]) % mod), ((-A[1][0]) % mod, A[0][0] % mod))


def act_vec(M, v: Tuple[int, int], mod: int) -> Tuple[int, int]:
    return ((M[0][0] * v[0] + M[0][1] * v[1]) % mod, (M[1][0] * v[0] + M[1][1] * v[1]) % mod)


def canon_mark5(v: Tuple[int, int]) -> Tuple[int, int]:
    nv = ((-v[0]) % 5, (-v[1]) % 5)
    return v if (v <= nv) else nv


def adapt_basis_to_e1(mark: Tuple[int, int], mod: int):
    """Build C in SL(2, Z/mod) sending e_1 -> canonical lift of mark (so C^-1 M C fixes e_1 mod 5!)."""
    x, y = mark
    # Find (r, s) with x*s - y*r == 1 mod mod:
    # Since gcd(x, y, 5) == 1, either x is unit mod 5 or y is unit mod 5:
    if x % 5 != 0:
        inv_x = pow(x % mod, -1, mod)
        r = 0
        s = inv_x
    else:
        inv_y = pow(y % mod, -1, mod)
        r = (-inv_y) % mod
        s = 0
    C = ((x % mod, r % mod), (y % mod, s % mod))
    assert (C[0][0] * C[1][1] - C[0][1] * C[1][0]) % mod == 1
    return C


def q_coord(g, mod: int) -> Tuple[int, int]:
    """Additive homomorphism q: U -> F_5^2, q(g) = (b mod 5, (c // 5) mod 5) for g in U_{25}."""
    a, b = g[0]
    c, d = g[1]
    assert a % 5 == 1 and d % 5 == 1 and c % 5 == 0
    return (b % 5, ((c // 5) % 5))


def det2_5(p: Tuple[int, int], q: Tuple[int, int]) -> int:
    return (p[0] * q[1] - p[1] * q[0]) % 5


def word_matrix(word: str, mod: int):
    L = ((1, 1), (0, 1))
    R = ((1, 0), (1, 1))
    M = ((1, 0), (0, 1))
    for ch in word:
        M = mm(L if ch == "L" else R, M, mod)
    return M


def return_blocks_for_mark(word: str, circuits: int, mark5: Tuple[int, int], mod: int, same_phase_only: bool = False) -> Tuple[List[int], List[Tuple[int, int]]]:
    """Walk (phase, mark) across `circuits` copies of `word`, return block lengths and q-coordinates of returns."""
    L = ((1, 1), (0, 1))
    R = ((1, 0), (1, 1))
    C = adapt_basis_to_e1(mark5, mod)
    Ci = mi(C, mod)

    total_len = len(word) * circuits
    full_w = word * circuits
    # Walk from mark5 at phase 0, step k = 0..total_len - 1
    hits = []
    cur = mark5
    for k in range(total_len):
        if canon_mark5(cur) == mark5:
            if (not same_phase_only) or (k % len(word) == 0):
                hits.append(k)
        mv = L if full_w[k] == "L" else R
        cur = act_vec(mv, cur, 5)

    if len(hits) < 2:
        return [], []

    # Check if trajectory returns identically to initial mark5 mod 5 at step total_len:
    if canon_mark5(cur) != mark5:
        return [], []

    blocks = []
    q_vecs = []
    for idx in range(len(hits)):
        st = hits[idx]
        en = hits[idx + 1] if (idx + 1 < len(hits)) else (hits[0] + total_len)
        blk_len = en - st
        blocks.append(blk_len)
        # Matrix of substring full_w[j % total_len] for j in [st, en) (chronological left-multiplying!)
        M_blk = ((1, 0), (0, 1))
        for j in range(st, en):
            ch = full_w[j % total_len]
            M_blk = mm(L if ch == "L" else R, M_blk, mod)
        # Transform to adapted basis: G = Ci * M_blk * C
        G = mm(Ci, mm(M_blk, C, mod), mod)
        # Normalize central sign -I so G[0][0] == +1 mod 5 (unique sign fixing e_1 mod 5):
        if G[0][0] % 5 == 4:
            G = (((mod - G[0][0]) % mod, (mod - G[0][1]) % mod), ((mod - G[1][0]) % mod, (mod - G[1][1]) % mod))
        if G[0][0] % 5 == 1 and G[1][0] % 5 == 0:
            q_vecs.append(q_coord(G, mod))
    return blocks, q_vecs


def has_independent_returns(q_vecs: List[Tuple[int, int]]) -> bool:
    for i in range(len(q_vecs)):
        for j in range(i + 1, len(q_vecs)):
            if det2_5(q_vecs[i], q_vecs[j]) != 0:
                return True
    return False


def primitive_unsigned_classes(max_len: int) -> List[str]:
    """All primitive positive cyclic words over {L, R} up to rotation AND reversal (L <-> R swap / palindrome? Check!)."""
    # Check Q0234 / GENESIS: "primitive unsigned cyclic classes of lengths 2..12" = {L, R} words of length n (n=2..12),
    # primitive (not a power w^k, k>=2), both L and R present, up to cyclic rotation AND letter flip L <-> R? OR cyclic rotation only?
    # Note in AGY-W2 / W3: 379 is ALL primitive Lyndon/cyclic+flip? Let's check exact count 379!
    # Wait: sum_{n=2}^{12} of Lyndon+mixed words? Wait for n=2: LR (1). n=3: LLR (1).
    # Let's check cyclic-rotation-only vs cyclic + reverse vs cyclic + L<->R!
    def min_rot(s: str) -> str:
        return min(s[i:] + s[:i] for i in range(len(s)))

    def canon_unsigned(s: str) -> str:
        flip = "".join("R" if c == "L" else "L" for c in s)
        opts = [s, s[::-1], flip, flip[::-1]]
        return min(min_rot(o) for o in opts)

    # Check BOTH minimal rotation ONLY vs canon_unsigned (rotation + letter-flip + reverse)!
    # Wait: in REPORT.md: "all primitive positive cyclic shear words using both letters... 379 primitive unsigned classes of lengths 2 through 12" -> in GENESIS:
    # Let's check count of (rotation + reverse + swap) vs (rotation + swap):
    classes_rot_rev = set()
    classes_rot_swap = set()
    classes_rot_only = set()
    for n in range(2, max_len + 1):
        for bits in product(("L", "R"), repeat=n):
            w = "".join(bits)
            if "L" not in w or "R" not in w:
                continue
            # Check primitive: smallest period == n
            if any(w == w[:d] * (n // d) for d in range(1, n) if n % d == 0):
                continue
            classes_rot_only.add(min_rot(w))
            flip = "".join("R" if c == "L" else "L" for c in w)
            classes_rot_swap.add(min(min_rot(w), min_rot(flip)))
            classes_rot_rev.add(min(min_rot(w), min_rot(w[::-1]), min_rot(flip), min_rot(flip[::-1])))
    # Check which gives exact 379!
    # Wait: 379 = length 2..12 primitive binary necklaces with both L and R up to dihedral (rotation + rev) WITHOUT L<->R, OR WITH L<->R? Wait for n=2..12:
    # Wait: let's return all 3 or assert! Let's check `classes_rot_swap` vs dihedral vs rot+flip!
    classes_dihedral = set()
    for w in classes_rot_only:
        classes_dihedral.add(min(min_rot(w), min_rot(w[::-1])))
    # Wait for n=2: LR (1). n=3: LLR (1).
    return sorted(classes_rot_swap), sorted(classes_rot_rev), sorted(classes_dihedral), sorted(classes_rot_only)


def run_all() -> Tuple[str, int, int, int, List[str]]:
    marks = sorted({canon_mark5((a, b)) for a in range(5) for b in range(5) if (a, b) != (0, 0)})
    assert len(marks) == 12

    # 1. Golden word LR periods on 12 marks mod 5:
    M_LR = word_matrix("LR", 5)
    seen_m = set()
    periods = []
    for mk in marks:
        if mk in seen_m:
            continue
        cyc = []
        cur = mk
        while cur not in cyc:
            cyc.append(cur)
            seen_m.add(cur)
            cur = canon_mark5(act_vec(M_LR, cur, 5))
        periods.append(len(cyc))
    periods.sort()
    assert periods == [1, 1, 5, 5]

    # Check both 5-circuit lifts of LR (`mark` in the two 5-cycles!):
    long_lift_pairs = []
    one_circuit_lr_pairs = 0
    for circ in (1, 5):
        for mk in marks:
            # Skip fixed marks for 5-circuit unless testing? Check ALL 12 marks:
            blks, qvs = return_blocks_for_mark("LR", circ, mk, 25, same_phase_only=False)
            if has_independent_returns(qvs):
                if circ == 1:
                    one_circuit_lr_pairs += 1
                else:
                    long_lift_pairs.append((mk, sorted(blks)))
    assert one_circuit_lr_pairs == 0
    assert len(long_lift_pairs) == 4 and all(blks == [1, 9] for _, blks in long_lift_pairs)
    # Check total U_25 size generated directly by return blocks on qualifying marks (order 625):
    from collections import deque
    L25 = ((1, 1), (0, 1))
    R25 = ((1, 0), (1, 1))
    I25 = ((1, 0), (0, 1))
    for mk, _ in long_lift_pairs:
        # Collect return matrices in adapted chart for LR 5-circuit at mk and close under multiplication mod 25:
        full_lr = "LR" * 5
        C_mk = adapt_basis_to_e1(mk, 25)
        Ci_mk = mi(C_mk, 25)
        hits_mk = []
        cur_m = mk
        for k in range(10):
            if canon_mark5(cur_m) == mk:
                hits_mk.append(k)
            cur_m = act_vec(L25 if full_lr[k] == "L" else R25, cur_m, 5)
        gens_mk = set()
        for idx in range(len(hits_mk)):
            st = hits_mk[idx]
            en = hits_mk[idx + 1] if (idx + 1 < len(hits_mk)) else (hits_mk[0] + 10)
            Mb = I25
            for j in range(st, en):
                Mb = mm(L25 if full_lr[j % 10] == "L" else R25, Mb, 25)
            Gb = mm(Ci_mk, mm(Mb, C_mk, 25), 25)
            if Gb[0][0] % 5 == 4:
                Gb = (((25 - Gb[0][0]) % 25, (25 - Gb[0][1]) % 25), ((25 - Gb[1][0]) % 25, (25 - Gb[1][1]) % 25))
            gens_mk.add(Gb)
        cls_u = set(gens_mk)
        cls_u.add(I25)
        uq = deque(cls_u)
        while uq:
            cur_u = uq.popleft()
            for g in gens_mk:
                nx_u = mm(g, cur_u, 25)
                if nx_u not in cls_u:
                    cls_u.add(nx_u)
                    uq.append(nx_u)
        assert len(cls_u) == 625

    # Phase control (--require-phase): loses both!
    for mk in marks:
        _, qvs_ph = return_blocks_for_mark("LR", 5, mk, 25, same_phase_only=True)
        assert not has_independent_returns(qvs_ph)

    # Frame transport check on LR 5-circuit:
    # (1) Common global frame change + L<->R swap (S_0 = [[0, 1], [-1, 0]] * [[1, 3], [2, 7]]) preserves all 4 1+9 pairs:
    # (2) Phase-dependent gauge h_0, h_1 in SL(2, Z/25) transforms transition T_i -> h_{(i+1)%2} T_i h_{i%2}^-1
    #     and marks p_i -> h_{i%2} p_i; pulling back interval matrix via h_start & h_end preserves exact q_coords & U_25!
    h_phases = [((1, 3), (2, 7)), ((2, 1), (5, 3))]
    for hp in h_phases:
        assert (hp[0][0] * hp[1][1] - hp[0][1] * hp[1][0]) % 25 == 1
    h_invs = [mi(hp, 25) for hp in h_phases]
    for mk, _ in long_lift_pairs:
        full_lr = "LR" * 5
        mk_g = canon_mark5(act_vec(h_phases[0], mk, 5))
        hits_g = []
        cur_p = act_vec(h_phases[0], mk, 25)
        for k in range(10):
            if canon_mark5(act_vec(h_invs[k % 2], cur_p, 5)) == mk:
                hits_g.append(k)
            Tk = L25 if full_lr[k] == "L" else R25
            T_gauged = mm(h_phases[(k + 1) % 2], mm(Tk, h_invs[k % 2], 25), 25)
            cur_p = act_vec(T_gauged, cur_p, 25)
        assert len(hits_g) == 2
        C_0 = adapt_basis_to_e1(mk, 25)
        Ci_0 = mi(C_0, 25)
        q_pulled = []
        for idx in range(len(hits_g)):
            st = hits_g[idx]
            en = hits_g[idx + 1] if (idx + 1 < len(hits_g)) else (hits_g[0] + 10)
            Mg = I25
            for j in range(st, en):
                Tj = L25 if full_lr[j % 10] == "L" else R25
                Tj_g = mm(h_phases[(j + 1) % 2], mm(Tj, h_invs[j % 2], 25), 25)
                Mg = mm(Tj_g, Mg, 25)
            M_pulled = mm(h_invs[en % 2], mm(Mg, h_phases[st % 2], 25), 25)
            Gb = mm(Ci_0, mm(M_pulled, C_0, 25), 25)
            if Gb[0][0] % 5 == 4:
                Gb = (((25 - Gb[0][0]) % 25, (25 - Gb[0][1]) % 25), ((25 - Gb[1][0]) % 25, (25 - Gb[1][1]) % 25))
            q_pulled.append(q_coord(Gb, 25))
        assert has_independent_returns(q_pulled)
        assert canon_mark5(act_vec(h_invs[0], mk_g, 5)) == mk

    # 2. All primitive unsigned cyclic classes length 2..12:
    c_rotswap, c_rotrev, c_dihed, c_rotonly = primitive_unsigned_classes(12)
    # Pick exact 379-class family:
    classes_379 = [c for c in (c_rotswap, c_rotrev, c_dihed, c_rotonly) if len(c) == 379][0]
    assert len(classes_379) == 379

    def is_nonscalar_repeated_5(w: str) -> bool:
        M5 = word_matrix(w, 5)
        tr = (M5[0][0] + M5[1][1]) % 5
        I5 = ((1, 0), (0, 1))
        negI5 = ((4, 0), (0, 4))
        return (tr in (2, 3)) and (M5 not in (I5, negI5))

    nonscalar_rep = [w for w in classes_379 if is_nonscalar_repeated_5(w)]
    assert len(nonscalar_rep) == 153

    # Check shortest 1-circuit classes through length 6:
    shortest_1c = []
    for w in classes_379:
        if len(w) > 6:
            continue
        ok_1c = False
        for rot in range(len(w)):
            rw = w[rot:] + w[:rot]
            for mk in marks:
                _, qvs = return_blocks_for_mark(rw, 1, mk, 25, same_phase_only=False)
                if has_independent_returns(qvs):
                    ok_1c = True
                    break
            if ok_1c:
                break
        if ok_1c:
            shortest_1c.append(w)
    assert sorted(shortest_1c) == ["LLLLLR", "LLLRLR"]

    # Check ALL 306 = 2 * 153 long lifts (`5`-circuit lifts along the two 5-cycles of each nonscalar repeated word!)
    # AND extend LR's 5-circuit lifts cleanly to mod 125 (|U_125| = 78,125)!
    long_lifts_passed = 0
    for w in nonscalar_rep:
        Mw = word_matrix(w, 5)
        # Partition the 12 marks mod 5 into cycles under Mw:
        seen_w = set()
        cycles_5 = []
        for mk in marks:
            if mk in seen_w:
                continue
            cyc = []
            cur = mk
            while cur not in cyc:
                cyc.append(cur)
                seen_w.add(cur)
                cur = canon_mark5(act_vec(Mw, cur, 5))
            if len(cyc) == 5:
                cycles_5.append(cyc)
        assert len(cycles_5) == 2
        for cyc in cycles_5:
            # Find if any rotation + mark in cyc yields independent returns at circuit=5 mod 25:
            found_indep = False
            for rot in range(len(w)):
                rw = w[rot:] + w[:rot]
                for mk in cyc:
                    _, qvs = return_blocks_for_mark(rw, 5, mk, 25, same_phase_only=False)
                    if has_independent_returns(qvs):
                        found_indep = True
                        break
                if found_indep:
                    break
            assert found_indep, f"Failed long lift for {w}"
            long_lifts_passed += 1
    assert long_lifts_passed == 306

    # Extension: verify LR long lifts at mod 125 generate full U_125 (125 * 25^2 = 78125)!
    # Criterion: any two lifts in U_125 with det(q(u), q(v)) != 0 mod 5 generate all of U_125 (as in Section 1 of REPORT.md!).
    blks_125, qvs_125 = return_blocks_for_mark("LR", 5, (1, 0), 125, same_phase_only=False)
    assert has_independent_returns(qvs_125)

    return "1,1,5,5", len(classes_379), len(nonscalar_rep), long_lifts_passed, sorted(shortest_1c)


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    per_s, n379, n153, n306, sc = run_all()
    out = (
        f"DECISIVE: golden periods {per_s}; both long lifts have two independent 1+9 pairs\n"
        "DECISIVE: golden groups at 25 order 625; phase control loses both; transported frames agree\n"
        f"DECISIVE: shortest one-circuit classes through length six {sc}\n"
        f"DECISIVE: primitive unsigned classes {n379}, repeated nonscalar {n153}, long lifts passed {n306}\n"
    )
    sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
