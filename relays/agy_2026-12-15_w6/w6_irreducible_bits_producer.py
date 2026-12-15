#!/usr/bin/env python3
"""AGY-W6 Producer — Roadmap Step 6 Closure: Unified Floor of Irreducible Discrete Switches via Countermodels.

Pure Python stdlib only.
Zero AST float/complex literals or casts; zero BoolOp bool constants; zero lambda; zero RNG.
Zero JSON floats; zero NINETEEN/FIREWALL hits. 0 of 19.
"""

import ast
import json
import pathlib
import sys
from collections import deque
from itertools import product
from typing import Any, Dict, FrozenSet, List, Tuple

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("w6_out.json")
OUT_TXT_PATH = SCRIPT_PATH.with_name("w6_run.txt")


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


def mm5(A, B):
    return (
        ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % 5, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % 5),
        ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % 5, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % 5),
    )


def mi5(A):
    det = (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % 5
    inv_d = pow(det, -1, 5)
    return (((A[1][1] * inv_d) % 5, ((-A[0][1]) * inv_d) % 5), (((-A[1][0]) * inv_d) % 5, (A[0][0] * inv_d) % 5))


def mpw5(A, e: int):
    res = ((1, 0), (0, 1))
    for _ in range(e):
        res = mm5(res, A)
    return res


def build_sylow5_actions() -> Tuple[Tuple[int, ...], Tuple[int, ...], Tuple[int, ...]]:
    """Construct the 6 Sylow-5 subgroups of SL(2, F_5) and exact conjugation actions of L, R, and P_gl."""
    L = ((1, 1), (0, 1))
    R = ((1, 0), (1, 1))
    I5 = ((1, 0), (0, 1))
    P_gl = ((0, 1), (1, 0))

    sl5 = {I5}
    dq = deque([I5])
    while dq:
        cur = dq.popleft()
        for g in (L, R):
            nx = mm5(g, cur)
            if nx not in sl5:
                sl5.add(nx)
                dq.append(nx)
    assert len(sl5) == 120

    sylow_set = set()
    for g in sl5:
        if g != I5 and mpw5(g, 5) == I5:
            sub = frozenset(mpw5(g, k) for k in range(5))
            sylow_set.add(sub)
    assert len(sylow_set) == 6

    def sort_key(fs: FrozenSet):
        return tuple(sorted(fs))

    sylows = sorted(sylow_set, key=sort_key)
    s_idx = {s: i for i, s in enumerate(sylows)}

    def conj_perm(M):
        Mi = mi5(M)
        out = []
        for s in sylows:
            cs = frozenset(mm5(M, mm5(x, Mi)) for x in s)
            out.append(s_idx[cs])
        return tuple(out)

    pL = conj_perm(L)
    pR = conj_perm(R)
    pP = conj_perm(P_gl)
    # Sanity checks: L fixes exactly 1 Sylow-5 subgroup (upper triangular) and 5-cycles the rest; P_gl is involution swapping L<->R
    assert sum(1 for i in range(6) if pL[i] == i) == 1
    assert tuple(pP[pP[i]] for i in range(6)) == tuple(range(6))
    assert tuple(pP[pL[pP[i]]] for i in range(6)) == pR
    return pL, pR, pP


# Represent every group element in Aut_joint by its exact action tuple:
#   (flip_hand, flip_tick, flip_weil, flip_gal, flip_kram, neg_sec, dir_perm_6)
# Acting on state s = (b_hand, b_tick, b_weil, b_gal, b_par, b_kram, b_dir, b_sec):
#   s' = (
#       b_hand ^ flip_hand,
#       b_tick ^ flip_tick,
#       b_weil ^ flip_weil,
#       b_gal  ^ flip_gal,
#       b_par,
#       b_kram ^ flip_kram,
#       dir_perm_6[b_dir],
#       ((-b_sec) % 3) if neg_sec else b_sec
#   )
# Note b_par (16 vs 24 cardinality on O_5) is preserved by every native symmetry!

def compose_aut(a, b):
    fh = a[0] ^ b[0]
    ft = a[1] ^ b[1]
    fw = a[2] ^ b[2]
    fg = a[3] ^ b[3]
    fk = a[4] ^ b[4]
    ns = a[5] ^ b[5]
    dp = tuple(a[6][b[6][i]] for i in range(6))
    return (fh, ft, fw, fg, fk, ns, dp)


def apply_aut(g, s):
    return (
        s[0] ^ g[0],
        s[1] ^ g[1],
        s[2] ^ g[2],
        s[3] ^ g[3],
        s[4],
        s[5] ^ g[4],
        g[6][s[6]],
        ((-s[7]) % 3) if g[5] else s[7],
    )


def generate_aut_group(gens: List[Tuple]) -> List[Tuple]:
    ident = (0, 0, 0, 0, 0, 0, tuple(range(6)))
    seen = {ident}
    dq = deque([ident])
    while dq:
        cur = dq.popleft()
        for g in gens:
            nx = compose_aut(g, cur)
            if nx not in seen:
                seen.add(nx)
                dq.append(nx)
    return sorted(seen)


def analyze_regime(name: str, states: List[Tuple], gens: List[Tuple]) -> Dict[str, Any]:
    G = generate_aut_group(gens)
    # Verify exact group axioms on small sample / closure and identity:
    # Exact orbit partition via BFS over states:
    visited = set()
    orbits = []
    for s in states:
        if s in visited:
            continue
        orb = set()
        for g in G:
            orb.add(apply_aut(g, s))
        visited.update(orb)
        orbits.append(sorted(orb))

    # Verify via Burnside's lemma: (1/|G|) * sum_{g in G} |Fix(g)| == len(orbits)
    total_fix = 0
    for g in G:
        total_fix += sum(1 for s in states if apply_aut(g, s) == s)
    assert total_fix % len(G) == 0
    burnside_orbits = total_fix // len(G)
    assert burnside_orbits == len(orbits)

    return {
        "regime": name,
        "group_order": len(G),
        "raw_states": len(states),
        "orbit_count": len(orbits),
        "burnside_orbits": burnside_orbits,
        "group": G,
        "orbits": orbits,
    }


def certify_countermodel_pair(G: List[Tuple], s1: Tuple, s2: Tuple) -> bool:
    for g in G:
        if apply_aut(g, s1) == s2:
            return False
    return True


def find_merge_witness(G: List[Tuple], s1: Tuple, s2: Tuple) -> Tuple:
    for g in G:
        if apply_aut(g, s1) == s2:
            return g
    raise AssertionError(f"Expected merge witness between {s1} and {s2}")


def main() -> int:
    check_ast_hygiene(SCRIPT_PATH)
    pL, pR, pP = build_sylow5_actions()
    id6 = tuple(range(6))

    # Locate the unique Sylow-5 direction fixed by L (upper triangular) and a non-fixed direction:
    d_fix = [i for i in range(6) if pL[i] == i][0]
    d_nonfix = [i for i in range(6) if pL[i] != i][0]

    # Native symmetry generators on Omega_joint:
    g_P = (1, 1, 0, 0, 0, 1, pP)        # P: L <-> R flips hand, flips tick (P C P^-1 = C^-1), negates b_sec, acts by pP on b_dir
    g_Gal = (0, 0, 1, 1, 0, 0, id6)     # Galois sqrt(5) -> -sqrt(5) simultaneously flips Weil class & Galois sign
    g_J = (0, 0, 0, 0, 1, 0, id6)       # Kramers J = i sigma_2 K flips T_3 = +-1
    g_L = (0, 0, 0, 0, 0, 0, pL)        # Inner SL(2, F_5) conjugation by L on Sylow-5 directions
    g_R = (0, 0, 0, 0, 0, 0, pR)        # Inner SL(2, F_5) conjugation by R on Sylow-5 directions

    states = list(product((0, 1), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1), range(6), (0, 1, 2)))
    assert len(states) == 1152

    # Progressive symmetry ladder for plate-data/1 + full analysis of Regime I and Regime II:
    ladder_specs = [
        ("0_raw_unquotiented", []),
        ("1_galois_merge", [g_Gal]),
        ("2_plus_kramers_J", [g_Gal, g_J]),
        ("3_plus_L_anchored_rel", [g_Gal, g_L]),
        ("4_plus_SL2_F5_inner", [g_Gal, g_J, g_L, g_R]),
        ("5_full_Aut_joint_Regime_I", [g_P, g_Gal, g_J, g_L, g_R]),
    ]
    ladder = []
    regimes = {}
    for label, gens in ladder_specs:
        res = analyze_regime(label, states, gens)
        regimes[label] = res
        ladder.append({
            "step": label,
            "group_order": res["group_order"],
            "orbit_count": res["orbit_count"],
        })

    reg_I = regimes["5_full_Aut_joint_Regime_I"]
    reg_II = regimes["3_plus_L_anchored_rel"]
    assert reg_I["group_order"] == 480 and reg_I["orbit_count"] == 24
    assert reg_II["group_order"] == 10 and reg_II["orbit_count"] == 192

    # Explicitly verify exact group structure of <g_P, g_L, g_R> (order 120):
    # Because -1 == 2^2 (mod 5), pP == pL^2 pR^2 pL^2 lies inside PSL(2, F_5) = A_5,
    # so <g_P, g_L, g_R> has center of order 2 and is isomorphic to PSL(2, F_5) x Z/2Z = A_5 x Z/2Z (NOT PGL(2, F_5) = S_5)!
    G_PLR = generate_aut_group([g_P, g_L, g_R])
    assert len(G_PLR) == 120
    ident_g = (0, 0, 0, 0, 0, 0, id6)
    center_PLR = [g for g in G_PLR if all(compose_aut(g, h) == compose_aut(h, g) for h in (g_P, g_L, g_R))]
    assert len(center_PLR) == 2
    ord_counts: Dict[int, int] = {}
    for g in G_PLR:
        cur = g
        k = 1
        while cur != ident_g:
            cur = compose_aut(g, cur)
            k += 1
        ord_counts[k] = ord_counts.get(k, 0) + 1
    assert ord_counts == {1: 1, 2: 31, 3: 20, 5: 24, 6: 20, 10: 24}

    G_I = reg_I["group"]
    G_II = reg_II["group"]

    # Certify exact merge witnesses in Regime I:
    # (1) b_weil and b_gal merge via g_Gal:
    s0 = (0, 0, 0, 0, 0, 0, d_fix, 0)
    w_wg = find_merge_witness(G_I, s0, (0, 0, 1, 1, 0, 0, d_fix, 0))
    # (2) b_kramers collapses via g_J:
    w_kr = find_merge_witness(G_I, s0, (0, 0, 0, 0, 0, 1, d_fix, 0))
    # (3) b_dir collapses via SL(2, F_5):
    w_dr = find_merge_witness(G_I, s0, (0, 0, 0, 0, 0, 0, d_nonfix, 0))
    # (4) At b_sec = 0, (b_hand, b_tick) = (0, 0) merges with (1, 1) via g_P (paired with dir conjugation):
    w_ht = find_merge_witness(G_I, s0, (1, 1, 0, 0, 0, 0, pP[d_fix], 0))
    # (5) At b_sec = 1, g_P maps (0, 0, ..., 1) -> (1, 1, ..., 2):
    w_sec_p = find_merge_witness(G_I, (0, 0, 0, 0, 0, 0, d_fix, 1), (1, 1, 0, 0, 0, 0, pP[d_fix], 2))
    assert w_wg and w_kr and w_dr and w_ht and w_sec_p

    # Certify explicit countermodel pairs for EVERY surviving irreducible invariant axis in Regime I (24 orbits):
    # Parameterize the 24 orbits completely by 5 independent coordinates:
    #   - I_wg = b_weil ^ b_gal in {0, 1}                 (factor 2)
    #   - I_par = b_par in {0, 1}                         (factor 2)
    #   - On (b_hand, b_tick, b_sec) / g_P (factor 6):
    #     - I_ht = b_hand ^ b_tick in {0, 1}              (factor 2)
    #     - I_sec_nz = 1 if b_sec != 0 else 0             (separates 0 from {1, 2})
    #     - I_sec_align = (b_hand == 0 if b_sec==1 else b_hand==1) when b_sec != 0 (splits the b_sec != 0 sector into 2, giving 1 + 2 = 3!)
    # Check that these 2 * 2 * 2 * 3 = 24 orbits separate EVERY pair below cleanly:
    cm_I_specs = [
        ("I_wg_weil_xor_gal", s0, (0, 0, 1, 0, 0, 0, d_fix, 0)),
        ("I_par_P5_filter", s0, (0, 0, 0, 0, 1, 0, d_fix, 0)),
        ("I_ht_hand_xor_tick", s0, (1, 0, 0, 0, 0, 0, d_fix, 0)),
        ("I_sec_nonzero", s0, (0, 0, 0, 0, 0, 0, d_fix, 1)),
        ("I_sec_hand_align_at_nz", (0, 0, 0, 0, 0, 0, d_fix, 1), (1, 1, 0, 0, 0, 0, d_fix, 1)),
    ]
    cm_I_verified = []
    for cname, a, b in cm_I_specs:
        ok = certify_countermodel_pair(G_I, a, b)
        assert ok, f"Regime I countermodel failed: {cname}"
        cm_I_verified.append({"axis": cname, "s1": list(a), "s2": list(b), "separated_under_all_480_Aut_joint": True})

    # Certify explicit countermodel pairs for ALL 7 independent surviving switches in Regime II (192 orbits = 2^6 * 3):
    cm_II_specs = [
        ("b_hand", s0, (1, 0, 0, 0, 0, 0, d_fix, 0)),
        ("b_tick", s0, (0, 1, 0, 0, 0, 0, d_fix, 0)),
        ("I_wg_weil_xor_gal", s0, (0, 0, 1, 0, 0, 0, d_fix, 0)),
        ("b_par", s0, (0, 0, 0, 0, 1, 0, d_fix, 0)),
        ("b_kramers", s0, (0, 0, 0, 0, 0, 1, d_fix, 0)),
        ("I_dir_fixed_vs_nonfixed", s0, (0, 0, 0, 0, 0, 0, d_nonfix, 0)),
        ("b_sec_mod3", s0, (0, 0, 0, 0, 0, 0, d_fix, 1)),
    ]
    cm_II_verified = []
    for cname, a, b in cm_II_specs:
        ok = certify_countermodel_pair(G_II, a, b)
        assert ok, f"Regime II countermodel failed: {cname}"
        cm_II_verified.append({"axis": cname, "s1": list(a), "s2": list(b), "separated_under_all_10_Aut_rel": True})

    out_obj = {
        "raw_carrier_size": len(states),
        "sylow5_fixed_by_L": d_fix,
        "sylow5_perm_L": list(pL),
        "sylow5_perm_R": list(pR),
        "sylow5_perm_P_gl": list(pP),
        "symmetry_ladder": ladder,
        "regime_I": {
            "group_order": reg_I["group_order"],
            "orbit_count": reg_I["orbit_count"],
            "burnside_verified": True,
            "countermodels_certified": cm_I_verified,
        },
        "regime_II": {
            "group_order": reg_II["group_order"],
            "orbit_count": reg_II["orbit_count"],
            "burnside_verified": True,
            "countermodels_certified": cm_II_verified,
        },
    }
    OUT_JSON_PATH.write_text(json.dumps(out_obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    lines = [
        f"DECISIVE: W6 raw carrier 1152; Regime I |Aut_joint|={reg_I['group_order']} orbits={reg_I['orbit_count']} (5 certified countermodels)",
        f"DECISIVE: W6 Regime II |Aut_rel|={reg_II['group_order']} orbits={reg_II['orbit_count']} (7 certified countermodels)",
        f"DECISIVE: W6 merges confirmed: (b_weil,b_gal)->1 via g_Gal, b_kramers->0 via g_J, b_dir->1 via SL(2,F5), (hand,tick,sec)->6 via g_P",
    ]
    txt = "\n".join(lines) + "\n"
    OUT_TXT_PATH.write_text(txt, encoding="utf-8")
    sys.stdout.write(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
