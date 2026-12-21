#!/usr/bin/env python3
"""QHC-3 Phase-2 Standalone 3-Fault Active Negative Control (Exits 1, 0 stderr).

Every planted fault is computed directly from the underlying operators (Guardrail 2):
- Fault 1 (Explicitly oriented 1L rule breaks mirror equivariance): QHC-1's R_sg
  (aa->b, ab->a, ba->ab, bb->ab) violates F(rev(w)) == rev(F(w)) on cyclic words and breaks
  chi_4=0 synchronously from palindrome 'abba' -> 'aababb' (chi_4 = +1).
- Fault 2 (Coboundary cocycle destroys topological phase holonomy): replacing T_4's
  non-trivial Carter-Saito cocycle with coboundary (d1 f)(x, y) = f[x] ^ f[x*y] (f=[1,0,0,0])
  satisfies YBE identically yet collapses T_4^2 pure-phase flip holonomy from 12/16 to 0/16.
- Fault 3 (2-landmark Plump context shatters 1-edge-confluent loop rule): embedding
  M_fork -> directed 3-cycle ((0,1),(1,2),(2,0)) into {(0,1),(0,2),(3,1),(5,4),(4,0)} yields
  two immediate frozen normal forms (0 matches each) that are non-isomorphic under S_6.

Zero shared imports with producer. Zero AST float/complex/BoolOp-bool/lambda/Div.
"""

import ast
import itertools
import pathlib
import sys
from collections import deque
from typing import Dict, FrozenSet, List, Set, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()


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
            raise AssertionError("BoolOp constant bool forbidden")
        if isinstance(node, ast.Lambda):
            raise AssertionError("Lambda forbidden")
        if isinstance(node, ast.Div):
            raise AssertionError("Float division / forbidden")


def min_rot(w: str) -> str:
    best = w
    for i in range(1, len(w)):
        r = w[i:] + w[:i]
        if r < best:
            best = r
    return best


def chi4(w: str) -> int:
    s = w + w[:3]
    c = 0
    for i in range(len(w)):
        sub = s[i : i + 4]
        if sub == "aaba":
            c += 1
        elif sub == "abaa":
            c -= 1
    return c


def canon_graph_6(edges: FrozenSet[Tuple[int, int]]) -> Tuple[Tuple[int, int], ...]:
    best = None
    elist = list(edges)
    for p in itertools.permutations(range(6)):
        cand = tuple(sorted((p[u], p[v]) for u, v in elist))
        if best is None or cand < best:
            best = cand
    return best


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    faults = 0

    # Fault 1: QHC-1 R_sg fails strict reversal-equivariance and breaks chi_4 synchronously
    r_sg = {"aa": "b", "ab": "a", "ba": "ab", "bb": "ab"}

    def step_rsg(w: str) -> str:
        n = len(w)
        return "".join(r_sg[w[i] + w[(i + 1) % n]] for i in range(n))

    rev_viol = 0
    for bits in itertools.product("ab", repeat=5):
        w = "".join(bits)
        if min_rot(step_rsg(w[::-1])) != min_rot(step_rsg(w)[::-1]):
            rev_viol += 1
    img_abba = step_rsg("abba")
    c4_img = chi4(img_abba)
    if rev_viol > 0 and c4_img != 0:
        sys.stdout.write(
            f"FAULT1_DETECTED: R_sg violates reversal-equivariance on {rev_viol}/32 len-5 words and gives abba->{img_abba} (chi4={c4_img})\n"
        )
        faults += 1

    # Fault 2: Coboundary on T_4 satisfies YBE yet has 0/16 pure-phase flip holonomy on T_4^2
    t4 = [[0, 2, 3, 1], [3, 1, 0, 2], [1, 3, 2, 0], [2, 0, 1, 3]]
    f_vec = [1, 0, 0, 0]
    cob = [[f_vec[x] ^ f_vec[t4[x][y]] for y in range(4)] for x in range(4)]
    ybe_viol = 0
    for x in range(4):
        for y in range(4):
            for z in range(4):
                lhs_c = cob[x][y] ^ cob[t4[x][y]][z] ^ cob[y][z]
                rhs_c = cob[y][z] ^ cob[x][z] ^ cob[t4[x][z]][t4[y][z]]
                if lhs_c != rhs_c:
                    ybe_viol += 1

    # Check if any (x, y, 0) reaches (x, y, 1) under positive right-braiding on T_4^2 x F_2
    flips = 0
    for x in range(4):
        for y in range(4):
            vis = {(x, y, 0)}
            q = deque([(x, y, 0)])
            while q:
                a, b, c = q.popleft()
                nxt = (b, t4[a][b], c ^ cob[a][b])
                if nxt not in vis:
                    vis.add(nxt)
                    q.append(nxt)
            if (x, y, 1) in vis:
                flips += 1
    if ybe_viol == 0 and flips == 0:
        sys.stdout.write(
            f"FAULT2_DETECTED: coboundary on T_4 satisfies YBE (viol={ybe_viol}) yet yields {flips}/16 phase flips on T_4^2\n"
        )
        faults += 1

    # Fault 3: 2-landmark Plump context shatters M_fork -> directed 3-cycle ((0,1),(1,2),(2,0))
    g_lm = frozenset({(0, 1), (0, 2), (3, 1), (5, 4), (4, 0)})
    g1 = frozenset((g_lm - {(0, 1), (0, 2)}) | {(0, 1), (1, 2), (2, 0)})
    g2 = frozenset((g_lm - {(0, 1), (0, 2)}) | {(0, 2), (2, 1), (1, 0)})
    # Count outgoing M_fork matches (out_deg >= 2) on g1 and g2
    out1 = [sum(1 for u, _ in g1 if u == v) for v in range(6)]
    out2 = [sum(1 for u, _ in g2 if u == v) for v in range(6)]
    nf1 = all(d < 2 for d in out1)
    nf2 = all(d < 2 for d in out2)
    iso_same = (canon_graph_6(g1) == canon_graph_6(g2))
    if nf1 and nf2 and (not iso_same):
        sys.stdout.write(
            "FAULT3_DETECTED: M_fork->3-cycle shatters in 2-landmark Plump context into 2 non-isomorphic normal forms\n"
        )
        faults += 1

    return 1 if faults == 3 else 0


if __name__ == "__main__":
    sys.exit(main())
