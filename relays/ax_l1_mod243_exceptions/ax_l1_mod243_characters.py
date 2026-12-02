#!/usr/bin/env python3
"""Card AX-L1 (M72, 2026-12-02; data-free, no claim card): B2009's character-table exceptions
across allmod-243 orbits in B2025's group '5832 leaf 0' where C fixes 3 points and the order-6
character's defect subgroup on a stabilizer has order 3.

Run with Sage's libgap:
    ~/.local/bin/sage -python -B -u relays/ax_l1_mod243_exceptions/ax_l1_mod243_characters.py
"""

from concurrent.futures import ProcessPoolExecutor
import collections
import hashlib
import json
import math
import pathlib
import subprocess
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
EXPECTATIONS_PATH = HERE / "EXPECTATIONS.md"
EXPECTED_PRE_REG_BYTES = 3553
EXPECTED_PRE_REG_SHA256 = "8e012659d0e646a6bab29c80455c0915ee92f1c98f44a21e81615e4784d34ed5"


def c_move(p: tuple[int, int, int]) -> tuple[int, int, int]:
    return (p[1], p[2], p[0])


def ci_move(p: tuple[int, int, int]) -> tuple[int, int, int]:
    return (p[2], p[0], p[1])


def s_move(p: tuple[int, int, int], n_mod: int) -> tuple[int, int, int]:
    return (p[1], p[0], (p[0] * p[1] - p[2]) % n_mod)


def enumerate_all_orbits_mod_243() -> list[tuple[int, int, tuple[int, int, int]]]:
    """Full (L, R, L^-1, R^-1) orbit census on (Z/243Z)^3 with lexicographically minimal seeds,
    matching B2025's all_orbits(243).
    """
    n_mod = 243
    total = n_mod * n_mod * n_mod
    visited = bytearray(total)
    orbits = []

    for x0 in range(n_mod):
        for y0 in range(n_mod):
            for z0 in range(n_mod):
                c0 = (x0 * n_mod + y0) * n_mod + z0
                if visited[c0]:
                    continue
                visited[c0] = 1
                stack = [(x0, y0, z0)]
                min_pt = (x0, y0, z0)
                cnt = 0
                while stack:
                    a, b, c = stack.pop()
                    cnt += 1
                    if (a, b, c) < min_pt:
                        min_pt = (a, b, c)
                    for nx, ny, nz in (
                        (a, c, (a * c - b) % n_mod),
                        (c, b, (b * c - a) % n_mod),
                        (a, (a * b - c) % n_mod, b),
                        ((a * b - c) % n_mod, b, a),
                    ):
                        nc = (nx * n_mod + ny) * n_mod + nz
                        if not visited[nc]:
                            visited[nc] = 1
                            stack.append((nx, ny, nz))
                leaf_k = (min_pt[0] ** 2 + min_pt[1] ** 2 + min_pt[2] ** 2 - min_pt[0] * min_pt[1] * min_pt[2]) % n_mod
                orbits.append((cnt, leaf_k, min_pt))
    orbits.sort()
    return orbits


def cheap_law_readout(n_mod: int, seed: tuple[int, int, int]):
    """Exact graph defect subgroup order ('image') and C-fixed-point count on <C, sigma>-orbit of seed."""
    phi = {seed: 0}
    stack = [seed]
    while stack:
        p = stack.pop()
        f = phi[p]
        for q, d in ((c_move(p), 2), (ci_move(p), -2), (s_move(p, n_mod), 3)):
            if q not in phi:
                phi[q] = (f + d) % 6
                stack.append(q)
    g = 6
    for p, f in phi.items():
        g = math.gcd(g, (f + 2 - phi[c_move(p)]) % 6)
        g = math.gcd(g, (f + 3 - phi[s_move(p, n_mod)]) % 6)
    cfix = sum(1 for p in phi if c_move(p) == p)
    sfix = sum(1 for p in phi if s_move(p, n_mod) == p)
    return phi, 6 // g, cfix, sfix


def run_single_orbit_gap(seed: tuple[int, int, int], leaf_k: int) -> dict:
    """Compute B2009's character-table exceptions on one mod-243 orbit via libgap."""
    from sage.all import libgap

    t0 = time.time()
    n_mod = 243
    phi, image, cfix, sfix = cheap_law_readout(n_mod, seed)
    pts = sorted(phi)
    idx = {p: i for i, p in enumerate(pts)}
    c_perm = [idx[c_move(p)] + 1 for p in pts]
    s_perm = [idx[s_move(p, n_mod)] + 1 for p in pts]
    # Pick both seed and a C-fixed point to verify stabilizer structure explicitly
    cfix_pts = [p for p in pts if c_move(p) == p]
    p0_one_based = idx[seed] + 1
    p_cfix_one_based = idx[cfix_pts[0]] + 1

    gap_fn = libgap.eval(
        """function(gens, p0, p_cf)
      local G, S, Scf, tbl, irr, rho, r3, triv, psi, Kpsi, out, chi;
      G := Group(gens);
      S := Stabilizer(G, p0);
      Scf := Stabilizer(G, p_cf);
      tbl := CharacterTable(G);
      irr := Irr(tbl);
      rho := First(irr, x -> Degree(x) = 1 and gens[1]^x = E(3) and gens[2]^x = -1);
      if rho = fail then
        return [Size(G), Size(S), Exponent(S), IsAbelian(S), gens[1] in Scf, 0, false, []];
      fi;
      r3 := rho^3;
      triv := TrivialCharacter(S);
      psi := RestrictedClassFunction(rho, S);
      Kpsi := Filtered(Elements(Scf), g -> g^rho = 1);
      out := [];
      for chi in irr do
        Add(out, [Degree(chi),
                  ScalarProduct(RestrictedClassFunction(chi, S), triv),
                  ScalarProduct(RestrictedClassFunction(chi, S), psi),
                  (Degree(chi) + gens[1]^chi + (gens[1]^2)^chi) / 3,
                  chi = TrivialCharacter(G),
                  chi = r3,
                  chi = rho]);
      od;
      return [Size(G), Size(S), Exponent(S), IsAbelian(S), gens[1] in Scf, Length(Kpsi), true, out];
    end"""
    )

    res = gap_fn(libgap([libgap.PermList(c_perm), libgap.PermList(s_perm)]), p0_one_based, p_cfix_one_based)
    g_size = int(res[0])
    s_size = int(res[1])
    s_exp = int(res[2])
    s_abelian = bool(res[3])
    c_in_scf = bool(res[4])
    ker_psi_size = int(res[5])
    rho_ok = bool(res[6])
    rows = [
        [int(r[0]), int(r[1]), int(r[2]), int(r[3]), bool(r[4]), bool(r[5]), bool(r[6])]
        for r in res[7]
    ]
    exc = sorted(
        [r for r in rows if r[1] != r[2]],
        key=lambda r: (r[0], -r[1], -r[3]),
    )
    return {
        "seed": list(seed),
        "base_mod27_seed": [x % 27 for x in seed],
        "base_mod81_leaf": leaf_k % 81,
        "leaf_mod243": leaf_k,
        "orbit_size": len(pts),
        "stabilizer_image_order": image,
        "c_fixed_points": cfix,
        "s_fixed_points": sfix,
        "cfix_points_list": [list(p) for p in cfix_pts],
        "G_order": g_size,
        "S_order": s_size,
        "S_exponent": s_exp,
        "S_is_abelian": s_abelian,
        "C_in_Stab_cfix": c_in_scf,
        "ker_psi_in_Stab_cfix_order": ker_psi_size,
        "rho_factors": rho_ok,
        "num_irreducibles": len(rows),
        "exceptions": [
            {
                "degree": r[0],
                "m": r[1],
                "m_prime": r[2],
                "c_neutral_dim": r[3],
                "tag": "trivial" if r[4] else ("rho^3" if r[5] else ("rho" if r[6] else "")),
            }
            for r in exc
        ],
        "num_exceptions": len(exc),
        "num_exceptions_with_neutral": sum(1 for r in exc if r[3] > 0),
        "sum_deg_times_diff": sum(r[0] * (r[1] - r[2]) for r in rows),
        "weighted_neutral_count": sum((r[1] - r[2]) * r[3] for r in rows),
        "elapsed_s": round(time.time() - t0, 2),
    }


def _worker_cli_call(args_tup: tuple[int, tuple[int, int, int], int]) -> tuple[int, dict]:
    idx, seed, leaf_k = args_tup
    cmd = [
        str(pathlib.Path.home() / ".local" / "bin" / "sage"),
        "-python",
        "-B",
        str( pathlib.Path(__file__).resolve() ),
        "--single-json",
        f"{seed[0]},{seed[1]},{seed[2]}",
        str(leaf_k),
    ]
    proc = subprocess.run(cmd, check=True, capture_output=True, text=True)
    lines = [ln for ln in proc.stdout.splitlines() if ln.startswith("SINGLE_JSON:")]
    return idx, json.loads(lines[-1][len("SINGLE_JSON:") :])


def main() -> int:
    if len(sys.argv) == 4 and sys.argv[1] == "--single-json":
        sx, sy, sz = (int(x) for x in sys.argv[2].split(","))
        lk = int(sys.argv[3])
        out = run_single_orbit_gap((sx, sy, sz), lk)
        print("SINGLE_JSON:" + json.dumps(out), flush=True)
        return 0

    raw_exp = EXPECTATIONS_PATH.read_bytes()
    exp_sha = hashlib.sha256(raw_exp).hexdigest()
    assert len(raw_exp) == EXPECTED_PRE_REG_BYTES, f"EXPECTATIONS byte length changed: {len(raw_exp)}"
    assert exp_sha == EXPECTED_PRE_REG_SHA256, f"EXPECTATIONS SHA-256 changed: {exp_sha}"

    t_start = time.time()
    lines_out = []

    def emit(s: str) -> None:
        print(s, flush=True)
        lines_out.append(s)

    emit(
        f"EXPECTATIONS.md pre-registered check: {len(raw_exp)} bytes, sha256={exp_sha} (matches committed e34e42c31)"
    )
    orbs = enumerate_all_orbits_mod_243()
    emit(f"mod 243 full (L, R)-orbit census: {len(orbs)} orbits [{time.time() - t_start:.1f} s]")

    group_5832_leaf0 = [(sz, k, v) for sz, k, v in orbs if sz == 5832 and k % 27 == 0]
    targets_18 = []
    other_5832_leaf0 = []
    for sz, k, v in group_5832_leaf0:
        phi, image, cfix, sfix = cheap_law_readout(243, v)
        assert len(phi) == sz
        if cfix == 3 and image == 3:
            targets_18.append((k, v))
        else:
            other_5832_leaf0.append((k, v, image, cfix))

    emit(
        f"group '5832 leaf 0' (size=5832, k==0 mod 27): {len(group_5832_leaf0)} total orbits -> "
        f"{len(targets_18)} with (C fixes 3, stabilizer image 3) and "
        f"{len(other_5832_leaf0)} with (C fixes 0, stabilizer image 1)"
    )

    tasks = [(idx, v, k) for idx, (k, v) in enumerate(targets_18)]
    results_by_idx = {}
    with ProcessPoolExecutor(max_workers=6) as pool:
        for idx, res in pool.map(_worker_cli_call, tasks):
            results_by_idx[idx] = res
            exc_tuples = [
                (e["degree"], e["m"], e["m_prime"], e["c_neutral_dim"])
                for e in res["exceptions"]
            ]
            mark_tag = " [Markoff (3,3,3) orbit]" if res["seed"] == [3, 3, 3] else ""
            emit(
                f"[{idx + 1:02d}/18] seed={tuple(res['seed'])}{mark_tag} (leaf {res['leaf_mod243']}, "
                f"k mod 81 = {res['base_mod81_leaf']}): |G| = {res['G_order']}, |S| = {res['S_order']} "
                f"(abelian={res['S_is_abelian']}, exp(S)={res['S_exponent']}, |ker(psi)|={res['ker_psi_in_Stab_cfix_order']}), "
                f"rho factors={res['rho_factors']}, #Irr={res['num_irreducibles']}, "
                f"exceptions (deg, m, m', dim_0)={exc_tuples}, "
                f"neutral_exc={res['num_exceptions_with_neutral']}, weighted_sum={res['weighted_neutral_count']} "
                f"[{res['elapsed_s']}s]"
            )

    ordered_results = [results_by_idx[i] for i in range(len(targets_18))]
    b2009_canonical_six = [
        (1, 1, 0, 1),
        (1, 1, 0, 1),
        (1, 0, 1, 0),
        (1, 0, 1, 0),
        (2, 1, 0, 1),
        (2, 0, 1, 0),
    ]
    match_b2009_count = sum(
        1
        for r in ordered_results
        if [(e["degree"], e["m"], e["m_prime"], e["c_neutral_dim"]) for e in r["exceptions"]] == b2009_canonical_six
    )
    exp_s_dist = collections.Counter(r["S_exponent"] for r in ordered_results)
    emit("")
    emit(
        f"SUMMARY AX-L1: {match_b2009_count}/{len(ordered_results)} orbits have exact B2009 six exceptions "
        f"{b2009_canonical_six}; |G|=52488 and |S|=9 on {sum(1 for r in ordered_results if r['G_order']==52488 and r['S_order']==9)}/18; "
        f"Exponent(S) distribution={dict(sorted(exp_s_dist.items()))}; total wall time={time.time() - t_start:.1f}s"
    )

    (HERE / "ax_l1_mod243_characters_run.txt").write_text("\n".join(lines_out) + "\n", encoding="utf-8")
    (HERE / "ax_l1_mod243_results.json").write_text(
        json.dumps(
            {
                "expectations_bytes": len(raw_exp),
                "expectations_sha256": exp_sha,
                "total_mod243_orbits": len(orbs),
                "group_5832_leaf0_total": len(group_5832_leaf0),
                "target_18_count": len(ordered_results),
                "all_18_match_b2009_six": match_b2009_count == 18,
                "exponent_S_distribution": dict(sorted(exp_s_dist.items())),
                "orbits": ordered_results,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
