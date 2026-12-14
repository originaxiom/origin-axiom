#!/usr/bin/env python3
"""3-Fault Planted-Control for PEER_Q0234 (Exits 1, 0 stderr).

Fault 1: Requiring same phase as well as mark collapses long lifts of LR to single 10-step block (0 independent pairs).
Fault 2: Reading phase-gauged LR returns without pulling back endpoint frames h_i loses adapted upper-triangularity and rank-2 closure.
Fault 3: Shortening 5-circuit lift to 1-circuit on LR leaves 0 qualifying marks (cannot generate U_25).

0 of 19.
"""

import ast
import pathlib
import sys
from typing import List, Tuple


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
    x, y = mark
    if x % 5 != 0:
        r = 0
        s = pow(x % mod, -1, mod)
    else:
        r = (-pow(y % mod, -1, mod)) % mod
        s = 0
    return ((x % mod, r % mod), (y % mod, s % mod))


def q_coord(g, mod: int) -> Tuple[int, int]:
    return (g[0][1] % 5, (g[1][0] // 5) % 5)


def det2_5(p: Tuple[int, int], q: Tuple[int, int]) -> int:
    return (p[0] * q[1] - p[1] * q[0]) % 5


def return_blocks_for_mark(word: str, circuits: int, mark5: Tuple[int, int], mod: int, same_phase_only: bool) -> Tuple[List[int], List[Tuple[int, int]]]:
    L = ((1, 1), (0, 1))
    R = ((1, 0), (1, 1))
    C = adapt_basis_to_e1(mark5, mod)
    Ci = mi(C, mod)
    total_len = len(word) * circuits
    full_w = word * circuits
    hits = []
    cur = mark5
    for k in range(total_len):
        if canon_mark5(cur) == mark5:
            if (not same_phase_only) or (k % len(word) == 0):
                hits.append(k)
        mv = L if full_w[k] == "L" else R
        cur = act_vec(mv, cur, 5)
    if len(hits) < 2 or canon_mark5(cur) != mark5:
        return [], []
    blocks = []
    q_vecs = []
    for idx in range(len(hits)):
        st = hits[idx]
        en = hits[idx + 1] if (idx + 1 < len(hits)) else (hits[0] + total_len)
        blocks.append(en - st)
        M_blk = ((1, 0), (0, 1))
        for j in range(st, en):
            ch = full_w[j % total_len]
            M_blk = mm(L if ch == "L" else R, M_blk, mod)
        G = mm(Ci, mm(M_blk, C, mod), mod)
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


def main() -> int:
    check_ast_hygiene(pathlib.Path(__file__).resolve())
    marks = sorted({canon_mark5((a, b)) for a in range(5) for b in range(5) if (a, b) != (0, 0)})
    failures = []

    # Fault 1: Phase-locked requirement destroys both long-circuit return pairs on LR
    found_ph = False
    for mk in marks:
        _, qvs = return_blocks_for_mark("LR", 5, mk, 25, same_phase_only=True)
        if has_independent_returns(qvs):
            found_ph = True
    if not found_ph:
        failures.append("FAULT1_DETECTED: requiring equal phase collapses LR long lifts (0 independent pairs)")

    # Fault 2: Phase-gauged LR 5-circuit read WITHOUT gauge pullback loses U_25 upper-triangularity & rank-2 closure!
    L25 = ((1, 1), (0, 1))
    R25 = ((1, 0), (1, 1))
    I25 = ((1, 0), (0, 1))
    h_phases = [I25, ((1, 3), (4, 13))]
    h_invs = [mi(hp, 25) for hp in h_phases]
    full_lr = "LR" * 5
    indep_with_pullback = 0
    indep_without_pullback = 0
    for mk in marks:
        # Trace in common un-gauged trajectory to get hit indices of transported mark, then read gauged blocks
        hits = []
        cur = mk
        for k in range(10):
            if canon_mark5(cur) == mk:
                hits.append(k)
            cur = act_vec(L25 if full_lr[k] == "L" else R25, cur, 5)
        if len(hits) < 2 or canon_mark5(cur) != mk:
            continue
        C0 = adapt_basis_to_e1(mk, 25)
        Ci0 = mi(C0, 25)
        q_ok = []
        q_bad = []
        for idx in range(len(hits)):
            st = hits[idx]
            en = hits[idx + 1] if (idx + 1 < len(hits)) else (hits[0] + 10)
            Mg = I25
            for j in range(st, en):
                Tj = L25 if full_lr[j % 10] == "L" else R25
                Tj_g = mm(h_phases[(j + 1) % 2], mm(Tj, h_invs[j % 2], 25), 25)
                Mg = mm(Tj_g, Mg, 25)
            M_ok = mm(h_invs[en % 2], mm(Mg, h_phases[st % 2], 25), 25)
            G_ok = mm(Ci0, mm(M_ok, C0, 25), 25)
            if G_ok[0][0] % 5 == 4:
                G_ok = (((25 - G_ok[0][0]) % 25, (25 - G_ok[0][1]) % 25), ((25 - G_ok[1][0]) % 25, (25 - G_ok[1][1]) % 25))
            if G_ok[0][0] % 5 == 1 and G_ok[1][0] % 5 == 0:
                q_ok.append(q_coord(G_ok, 25))
            G_bad = mm(Ci0, mm(Mg, C0, 25), 25)
            if G_bad[0][0] % 5 == 4:
                G_bad = (((25 - G_bad[0][0]) % 25, (25 - G_bad[0][1]) % 25), ((25 - G_bad[1][0]) % 25, (25 - G_bad[1][1]) % 25))
            if G_bad[0][0] % 5 == 1 and G_bad[1][0] % 5 == 0:
                q_bad.append(q_coord(G_bad, 25))
        if has_independent_returns(q_ok):
            indep_with_pullback += 1
        if has_independent_returns(q_bad):
            indep_without_pullback += 1
    if indep_with_pullback == 4 and indep_without_pullback == 0:
        failures.append("FAULT2_DETECTED: omitting phase-gauge pullback destroys all 4 qualifying rank-2 return pairs on LR")

    # Fault 3: One-circuit lift of LR fails to generate independent returns
    found_1c = False
    for mk in marks:
        _, qvs1 = return_blocks_for_mark("LR", 1, mk, 25, same_phase_only=False)
        if has_independent_returns(qvs1):
            found_1c = True
    if not found_1c:
        failures.append("FAULT3_DETECTED: one-circuit lift of LR produces 0 independent return pairs")

    for msg in failures:
        print(msg)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
