#!/usr/bin/env python3
"""Card A2-L33 — Blind GAP Audit of B2009's Exceptions & Stabilizer Conjugacy on Mod 27 & Mod 81 Orbits (M91).

Run with: /Users/dri/.local/bin/sage -python relays/a2_l33_b2009_exceptions/a2_l33_blind.py
Standalone, zero-cheat blind computation from M91 and B2009's definitions ONLY.
Zero imports from frontier/; zero reading of B2025's dated note / exceptions.py prior to committing output.
Strictly 0 of 19.
"""

import collections
import hashlib
import json
import math
import pathlib
import sys
import time
from typing import Any, Dict, List, Tuple

from sage.all import libgap

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("a2_l33_out.json")
OUT_SHA_PATH = SCRIPT_PATH.with_name("OUTPUT_SHA256.txt")

B2009_SIX = sorted([
    (1, 1, 0, 1),
    (1, 1, 0, 1),
    (1, 0, 1, 0),
    (1, 0, 1, 0),
    (2, 0, 1, 0),
    (2, 1, 0, 1),
])


# ---------------------------------------------------------------------------
# Exact Orbit Enumeration on (Z/NZ)^3
# ---------------------------------------------------------------------------

def enumerate_all_orbits_full(N: int) -> List[Tuple[int, int, Tuple[int, int, int], List[Tuple[int, int, int]]]]:
    """Enumerate ALL <L, R>-orbits on (Z/NZ)^3 (including >2400 at mod 81 so nothing is missed)."""
    N2 = N * N
    total = N * N2
    visited = bytearray(total)
    orbits = []
    for start in range(total):
        if visited[start]:
            continue
        visited[start] = 1
        q = [start]
        head = 0
        min_code = start
        while head < len(q):
            code = q[head]
            head += 1
            if code < min_code:
                min_code = code
            x = code // N2
            rem = code - x * N2
            y = rem // N
            z = rem - y * N

            c1 = (x * N + z) * N + (x * z - y) % N
            if not visited[c1]:
                visited[c1] = 1
                q.append(c1)
            c2 = (z * N + y) * N + (y * z - x) % N
            if not visited[c2]:
                visited[c2] = 1
                q.append(c2)
            c3 = (x * N + (x * y - z) % N) * N + y
            if not visited[c3]:
                visited[c3] = 1
                q.append(c3)
            c4 = (((x * y - z) % N) * N + y) * N + x
            if not visited[c4]:
                visited[c4] = 1
                q.append(c4)

        q.sort()
        pts = [(c // N2, (c % N2) // N, c % N) for c in q]
        x0, y0, z0 = min_code // N2, (min_code % N2) // N, min_code % N
        leaf_k = (x0 * x0 + y0 * y0 + z0 * z0 - x0 * y0 * z0) % N
        orbits.append((len(q), leaf_k, (x0, y0, z0), pts))

    orbits.sort(key=lambda item: (item[0], item[1], item[2]))
    return orbits


# ---------------------------------------------------------------------------
# GAP Helper: Filter Target Orbits & Compute Exact B2009 Exceptions + S ~ <C>
# ---------------------------------------------------------------------------

GAP_ANALYZE_FN = libgap.eval(r"""
function(pC1, pS1)
    local n, gC, gS, gC2, G, N2, N3, r2, r3, o2, o3, img2, img3, psi_ord,
          ordG, S, ordS, Csub, s_conj_c,
          tbl, irrs, ccls, cl1, clC, clC2, clS, e3, rho_idx, rho,
          tblS, cclsS, fusS, trivS, rhoS, chi, chiS, m, mp, d_neu, deg,
          excs, n_neu_excs, weighted_sum, deg_sum, deg_sum_p;

    n := Length(pC1);
    if n = 1 then
        return rec(factors := false, psi_ord := 6, fix_C := 1);
    fi;

    gC := PermList(pC1);
    gS := PermList(pS1);
    gC2 := gC * gC;
    N2 := Group([gC, gS * gC * gS]);
    N3 := Group([gS, gC * gS * gC2, gC2 * gS * gC]);
    r2 := not (gS in N2);
    r3 := not (gC in N3);
    if not (r2 and r3) then
        return rec(factors := false, psi_ord := 0);
    fi;

    o2 := Length(Orbit(N2, 1));
    o3 := Length(Orbit(N3, 1));
    if 2 * o2 = n then img2 := 1; else img2 := 2; fi;
    if 3 * o3 = n then img3 := 1; else img3 := 3; fi;
    psi_ord := img2 * img3;
    if psi_ord <> 3 then
        return rec(factors := true, psi_ord := psi_ord);
    fi;

    if Order(gC) <> 3 or Order(gS) <> 2 then
        Error("Unexpected generator order");
    fi;

    G := Group([gC, gS]);
    ordG := Size(G);
    S := Stabilizer(G, 1);
    ordS := Size(S);
    Csub := Subgroup(G, [gC]);
    s_conj_c := IsConjugate(G, S, Csub);

    if ordG > 200000 then
        return rec(
            factors := true, psi_ord := 3, ordG := ordG, ordS := ordS,
            s_conj_c := s_conj_c, too_large_for_ctbl := true
        );
    fi;

    tbl := CharacterTable(G);
    irrs := Irr(tbl);
    ccls := ConjugacyClasses(tbl);
    cl1 := PositionProperty(ccls, c -> One(G) in c);
    clC := PositionProperty(ccls, c -> gC in c);
    clC2 := PositionProperty(ccls, c -> gC2 in c);
    clS := PositionProperty(ccls, c -> gS in c);
    e3 := E(3);

    rho_idx := PositionProperty(irrs, ch -> ch[cl1] = 1 and ch[clC] = e3 and ch[clS] = -1);
    if rho_idx = fail then
        Error("rho not found in Irr(G) despite factoring");
    fi;
    rho := irrs[rho_idx];

    tblS := CharacterTable(S);
    cclsS := ConjugacyClasses(tblS);
    fusS := List(cclsS, c -> PositionProperty(ccls, cg -> Representative(c) in cg));
    trivS := TrivialCharacter(tblS);
    rhoS := ClassFunction(tblS, rho{fusS});
    if ScalarProduct(tblS, rhoS, trivS) <> 0 or ScalarProduct(tblS, rhoS, rhoS) <> 1 then
        Error("rhoS is not a nontrivial linear character of S");
    fi;

    excs := [];
    n_neu_excs := 0;
    weighted_sum := 0;
    deg_sum := 0;
    deg_sum_p := 0;
    for chi in irrs do
        chiS := ClassFunction(tblS, chi{fusS});
        m := ScalarProduct(tblS, chiS, trivS);
        mp := ScalarProduct(tblS, chiS, rhoS);
        deg := chi[cl1];
        d_neu := (chi[cl1] + chi[clC] + chi[clC2]) / 3;
        if not IsInt(m) or not IsInt(mp) or not IsInt(d_neu) then
            Error("Non-integer multiplicity or neutral dimension");
        fi;
        deg_sum := deg_sum + m * deg;
        deg_sum_p := deg_sum_p + mp * deg;
        if m <> mp then
            Add(excs, [deg, m, mp, d_neu]);
            if d_neu > 0 then
                n_neu_excs := n_neu_excs + 1;
            fi;
            weighted_sum := weighted_sum + (m - mp) * d_neu;
        fi;
    od;
    if deg_sum <> n or deg_sum_p <> n then
        Error("Frobenius reciprocity degree sum mismatch");
    fi;

    return rec(
        factors := true,
        psi_ord := 3,
        ordG := ordG,
        ordS := ordS,
        n_irrs := Length(irrs),
        s_conj_c := s_conj_c,
        too_large_for_ctbl := false,
        excs := excs,
        n_excs := Length(excs),
        n_neu_excs := n_neu_excs,
        weighted_sum := weighted_sum
    );
end
""")


def main() -> int:
    t0 = time.time()
    out: Dict[str, Any] = {"card": "A2-L33", "firewall": "0 of 19", "levels": {}}

    for N in (27, 81):
        t_lvl = time.time()
        orbs = enumerate_all_orbits_full(N)
        rows = []
        divergences = []
        gt2400_hits = []

        for size, leaf_k, rep, pts in orbs:
            n = len(pts)
            # Quick Schreier pre-filter before calling GAP for giant >2400 orbits:
            # If 3 in K_O (i.e. N_2 transitive), could still have |psi|=3? No! If |psi|=3, then rho_2(Stab)=0,
            # so 3 NOT in K_O (O splits into 2 orbits under N_2)! That O(|O|) pre-filter skips >90% of >2400 orbits instantly!
            idx = {v: i for i, v in enumerate(pts)}
            pC0 = [idx[(y, z, x)] for (x, y, z) in pts]
            pS0 = [idx[(y, x, (x * y - z) % N)] for (x, y, z) in pts]
            fix_C = sum(1 for i in range(n) if pC0[i] == i)

            # Fast O(|O|) Schreier loop-weight K_O check: if |K_O| != 3, then even if rho factors, |psi| = |K_O| != 3!
            tag = [-1] * n
            tag[0] = 0
            dq = collections.deque([0])
            while dq:
                u = dq.popleft()
                tu = tag[u]
                for nxt, delta in ((pC0[u], 2), (pS0[u], 3)):
                    if tag[nxt] == -1:
                        tag[nxt] = (tu + delta) % 6
                        dq.append(nxt)
            k_gen = 6
            for u in range(n):
                tu = tag[u]
                for nxt, delta in ((pC0[u], 2), (pS0[u], 3)):
                    diff = (tu + delta - tag[nxt]) % 6
                    if diff != 0:
                        k_gen = math.gcd(k_gen, diff)
            k_order = 6 // k_gen
            if k_order != 3:
                continue

            # Candidate orbit with |K_O| == 3 -> run exact compiled libGAP character-table analysis!
            res = GAP_ANALYZE_FN([i + 1 for i in pC0], [i + 1 for i in pS0])
            if not bool(res["factors"]):
                continue
            assert int(res["psi_ord"]) == 3

            ordG = int(res["ordG"])
            ordS = int(res["ordS"])
            assert ordG == ordS * size
            s_conj_c = bool(res["s_conj_c"])
            too_large = bool(res["too_large_for_ctbl"])

            if too_large:
                row = {
                    "size": size,
                    "leaf_k": leaf_k,
                    "rep": list(rep),
                    "fix_C": fix_C,
                    "ordG": ordG,
                    "ordS": ordS,
                    "s_conj_c": s_conj_c,
                    "too_large_for_ctbl": True,
                }
            else:
                excs = sorted([tuple(int(x) for x in e) for e in res["excs"]])
                weighted_sum = int(res["weighted_sum"])
                assert weighted_sum == fix_C, f"Frobenius sum {weighted_sum} != fix_C {fix_C}"
                is_b2009_six = (excs == B2009_SIX)
                # Separate positive (m > m') and negative (m < m') neutral exception contributions
                neu_pos = sorted([(e[0], e[1], e[2], e[3]) for e in excs if e[3] > 0 and e[1] > e[2]])
                neu_neg = sorted([(e[0], e[1], e[2], e[3]) for e in excs if e[3] > 0 and e[1] < e[2]])
                row = {
                    "size": size,
                    "leaf_k": leaf_k,
                    "rep": list(rep),
                    "fix_C": fix_C,
                    "ordG": ordG,
                    "ordS": ordS,
                    "n_irrs": int(res["n_irrs"]),
                    "s_conj_c": s_conj_c,
                    "too_large_for_ctbl": False,
                    "n_excs": int(res["n_excs"]),
                    "n_neu_excs": int(res["n_neu_excs"]),
                    "weighted_sum": weighted_sum,
                    "is_b2009_six": is_b2009_six,
                    "s_conj_c_eq_b2009_six": (s_conj_c == is_b2009_six),
                    "excs": [list(e) for e in excs],
                    "neu_pos_excs": [list(e) for e in neu_pos],
                    "neu_neg_excs": [list(e) for e in neu_neg],
                }
                if s_conj_c != is_b2009_six:
                    divergences.append(row)

            if size > 2400:
                gt2400_hits.append(row)
            else:
                rows.append(row)

        # Group summary
        grouped = collections.Counter(
            (
                r["size"],
                r["leaf_k"],
                r["fix_C"],
                r["ordG"],
                r["ordS"],
                r["s_conj_c"],
                r.get("n_irrs"),
                r.get("n_excs"),
                r.get("n_neu_excs"),
                r.get("weighted_sum"),
                r.get("is_b2009_six"),
                tuple(tuple(e) for e in r.get("excs", [])),
            )
            for r in rows
        )
        grouped_list = [
            {
                "count": cnt,
                "size": k[0],
                "leaf_k": k[1],
                "fix_C": k[2],
                "ordG": k[3],
                "ordS": k[4],
                "s_conj_c": k[5],
                "n_irrs": k[6],
                "n_excs": k[7],
                "n_neu_excs": k[8],
                "weighted_sum": k[9],
                "is_b2009_six": k[10],
                "excs": [list(e) for e in k[11]],
            }
            for k, cnt in sorted(grouped.items())
        ]

        out["levels"][str(N)] = {
            "target_orbits_le_2400_count": len(rows),
            "gt2400_target_orbits_count": len(gt2400_hits),
            "gt2400_target_orbits": gt2400_hits,
            "divergences_s_conj_c_vs_b2009_six_count": len(divergences),
            "divergences": divergences,
            "grouped_summary": grouped_list,
            "orbits": rows,
        }
        dt = time.time() - t_lvl
        print(f"=== MOD {N}: {len(rows)} target orbits <=2400 (+ {len(gt2400_hits)} >2400) [{dt:.2f}s] ===", flush=True)
        print(f"  Divergences (S~<C> != B2009_six): {len(divergences)}", flush=True)
        for g in grouped_list:
            print(
                f"    {g['count']:2d} x size={g['size']:3d} k={g['leaf_k']:2d} fixC={g['fix_C']} |G|={g['ordG']:4d} |S|={g['ordS']} "
                f"irrs={g['n_irrs']:2d} S~<C>={str(g['s_conj_c']):5s} n_exc={g['n_excs']:2d} neu_exc={g['n_neu_excs']:2d} "
                f"wsum={g['weighted_sum']} B2009_6={g['is_b2009_six']}",
                flush=True,
            )
            if not g["is_b2009_six"]:
                print(f"       excs (deg,m,m',d_neu): {g['excs']}", flush=True)
        if gt2400_hits:
            print(f"  >2400 TARGET ORBITS ({len(gt2400_hits)}):", flush=True)
            for r in gt2400_hits:
                print(
                    f"    size={r['size']} k={r['leaf_k']} rep={tuple(r['rep'])} fixC={r['fix_C']} |G|={r['ordG']} |S|={r['ordS']} "
                    f"S~<C>={r['s_conj_c']} too_large={r.get('too_large_for_ctbl')} n_exc={r.get('n_excs')} neu_exc={r.get('n_neu_excs')} B2009_6={r.get('is_b2009_six')}",
                    flush=True,
                )

    payload = json.dumps(out, indent=2, sort_keys=True) + "\n"
    OUT_JSON_PATH.write_text(payload, encoding="utf-8")
    sha_out = hashlib.sha256(OUT_JSON_PATH.read_bytes()).hexdigest()
    OUT_SHA_PATH.write_text(f"{sha_out}  {OUT_JSON_PATH.name}\n", encoding="utf-8")
    print(f"WROTE {OUT_JSON_PATH.name} (SHA-256 {sha_out[:16]}) in {time.time() - t0:.2f}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
