#!/usr/bin/env python3
"""3-Fault Planted Control for QHC-2 Phase-2 Suite (Exits 1, 0 stderr).

Fault 1 (Probe 1): Replacing the 2->1 associative semigroup rule with a non-associative
        binary magma breaks asynchronous confluence on 3-letter overlapping peaks.
Fault 2 (Probe 2): Claiming id_{V_0} is realizable on the asymmetric chain 0->1->2->3 under
        R_G1 = ((0,1),(3,0),(3,2)) fails because Path 1 locks in_deg(1) == 1 while Path 2
        locks in_deg(1) >= 2 (0 identity isomorphisms across converging H_1 ~= H_2).
Fault 3 (Probe 3): Corrupting one entry of the unique n=3 connected non-abelian quandle R_3
        (dihedral quandle 2x - y mod 3) destroys left self-distributivity x*(y*z)=(x*y)*(x*z).

Zero third-party imports. Zero AST float/complex/BoolOp-bool/lambda.
"""

import ast
import pathlib
import sys
from collections import deque
from itertools import product
from typing import Dict, FrozenSet, List, Set, Tuple

Edge = Tuple[int, int]
Graph = Tuple[int, FrozenSet[Edge]]


def check_ast_hygiene(path: pathlib.Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex"):
            raise AssertionError("Float/complex cast forbidden")
        if isinstance(node, ast.BoolOp) and any(
            isinstance(val, ast.Constant) and isinstance(val.value, bool) for val in node.values
        ):
            raise AssertionError("BoolOp bool constant forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")


def find_matches_path(n: int, edges: FrozenSet[Edge]) -> List[Tuple[int, int, int]]:
    out_adj: Dict[int, List[int]] = {}
    for u, v in edges:
        out_adj.setdefault(u, []).append(v)
    matches = []
    for u, v in edges:
        for w in out_adj.get(v, ()):
            if w != u and w != v:
                matches.append((u, v, w))
    matches.sort()
    return matches


def apply_rg1(n: int, edges: FrozenSet[Edge], m: Tuple[int, int, int]) -> Graph:
    new_e = (set(edges) - {(m[0], m[1]), (m[1], m[2])}) | {(m[0], m[1]), (n, m[0]), (n, m[2])}
    return n + 1, frozenset(new_e)


def main() -> int:
    check_ast_hygiene(pathlib.Path(__file__).resolve())
    failures: List[str] = []

    # Fault 1: Non-associative binary 2->1 magma (NAND: aa->b, ab->a, ba->a, bb->a) breaks 3-letter confluence
    nand = {"aa": "b", "ab": "a", "ba": "a", "bb": "a"}
    divergent_peaks = 0
    for w in ("".join(t) for t in product(("a", "b"), repeat=3)):
        left_nf = nand[nand[w[0:2]] + w[2]]
        right_nf = nand[w[0] + nand[w[1:3]]]
        if left_nf != right_nf:
            divergent_peaks += 1
    if divergent_peaks > 0:
        failures.append(f"FAULT1_DETECTED: non-associative 2->1 magma diverges on {divergent_peaks}/8 overlapping peaks")

    # Fault 2: R_G1 on asymmetric 0->1->2->3 permanently separates in_deg(1)=1 (Path 1) vs in_deg(1)>=2 (Path 2)
    e0 = frozenset({(0, 1), (1, 2), (2, 3)})
    g1 = apply_rg1(4, e0, (0, 1, 2))
    g2 = apply_rg1(4, e0, (1, 2, 3))

    def bfs_rg1(start: Graph) -> Set[Graph]:
        vis = {start}
        q = deque([(start, 0)])
        while q:
            g, d = q.popleft()
            if d >= 4:
                continue
            for m in find_matches_path(g[0], g[1]):
                ng = apply_rg1(g[0], g[1], m)
                if ng not in vis and len(vis) < 300:
                    vis.add(ng)
                    q.append((ng, d + 1))
        return vis

    r1 = bfs_rg1(g1)
    r2 = bfs_rg1(g2)
    p1_in1 = {sum(1 for _, v in g[1] if v == 1) for g in r1}
    p2_in1 = {sum(1 for _, v in g[1] if v == 1) for g in r2}
    if p1_in1 == {1} and min(p2_in1) >= 2 and len(r1 & r2) == 0:
        failures.append("FAULT2_DETECTED: R_G1 forbids labeled convergence (Path1 in_deg(1)==1 vs Path2 in_deg(1)>=2)")

    # Fault 3: Corrupting one off-diagonal entry of dihedral quandle R_3 breaks left self-distributivity
    r3_bad = [[0, 1, 1], [2, 1, 0], [1, 0, 2]]  # (0, 1) corrupted from 2 -> 1
    ld_violations = 0
    for x in range(3):
        for y in range(3):
            for z in range(3):
                if r3_bad[x][r3_bad[y][z]] != r3_bad[r3_bad[x][y]][r3_bad[x][z]]:
                    ld_violations += 1
    if ld_violations > 0:
        failures.append(f"FAULT3_DETECTED: corrupted R_3 violates left self-distributivity on {ld_violations}/27 triples")

    for msg in failures:
        print(msg)
    return 1 if len(failures) == 3 else 2


if __name__ == "__main__":
    sys.exit(main())
