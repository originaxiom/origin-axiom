#!/usr/bin/env python3
"""Card A2-L32 — Blind Second Computation of B2009's Criterion Across Every Orbit at mod 27 and mod 81 (M89 + M90).

Run with: python3 relays/a2_l32_halving_criterion/a2_l32_blind.py
Standalone, zero-cheat blind computation from B2017's definitions and M89's statement ONLY:
  - Uses compiled libGAP (via local sage -python helper) for exact character factoring
    rho_2 (sigma not in N_2) and rho_3 (C not in N_3) plus Orbit(N_p, 1) stabilizer-image checks,
    cross-checked identically against direct Schreier-graph loop-weight subgroup K_O <= Z/6Z.
  - Uses standalone python-flint 61-bit GF(p) exact CRT over Z[x] for all orbits |O| <= 1200,
    and orthonormal-symmetrized float64 eigvalsh for 1200 < |O| <= 2400.
Zero imports from frontier/; zero reading of B2025 prior to sealing this script and its raw output.
Strictly 0 of 19.
"""

import collections
import hashlib
import json
import math
import pathlib
import subprocess
import sys
import time
from typing import Any, Dict, List, Tuple

import flint
import numpy as np
from sympy import nextprime

SCRIPT_PATH = pathlib.Path(__file__).resolve()
OUT_JSON_PATH = SCRIPT_PATH.with_name("a2_l32_out.json")
OUT_SHA_PATH = SCRIPT_PATH.with_name("OUTPUT_SHA256.txt")
SAGE_BIN = "/Users/dri/.local/bin/sage"


# ---------------------------------------------------------------------------
# Exact Orbits on (Z/NZ)^3 under <L, R, L^{-1}, R^{-1}> = <C, sigma>
# ---------------------------------------------------------------------------

def enumerate_all_orbits(N: int) -> List[Tuple[int, int, Tuple[int, int, int], List[Tuple[int, int, int]]]]:
    """Enumerate ALL <L, R>-orbits on (Z/NZ)^3 via flat-array BFS."""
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

            nz1 = (x * z - y) % N
            c1 = (x * N + z) * N + nz1
            if not visited[c1]:
                visited[c1] = 1
                q.append(c1)

            nz2 = (y * z - x) % N
            c2 = (z * N + y) * N + nz2
            if not visited[c2]:
                visited[c2] = 1
                q.append(c2)

            ny3 = (x * y - z) % N
            c3 = (x * N + ny3) * N + y
            if not visited[c3]:
                visited[c3] = 1
                q.append(c3)

            nx4 = (x * y - z) % N
            c4 = (nx4 * N + y) * N + x
            if not visited[c4]:
                visited[c4] = 1
                q.append(c4)

        x0 = min_code // N2
        rem0 = min_code - x0 * N2
        y0 = rem0 // N
        z0 = rem0 - y0 * N
        rep = (x0, y0, z0)
        leaf_k = (x0 * x0 + y0 * y0 + z0 * z0 - x0 * y0 * z0) % N
        pts = None
        if len(q) <= 2400:
            q.sort()
            pts = []
            for code in q:
                a = code // N2
                r = code - a * N2
                b = r // N
                c = r - b * N
                pts.append((a, b, c))
        orbits.append((len(q), leaf_k, rep, pts))

    orbits.sort(key=lambda item: (item[0], item[1], item[2]))
    return orbits


# ---------------------------------------------------------------------------
# Batch Exact libGAP Character Factoring & Stabilizer-Image Helper
# ---------------------------------------------------------------------------

GAP_WORKER_CODE = r"""
import json, sys
from sage.all import libgap

payload = json.loads(sys.stdin.read())
out = []
for item in payload:
    pC1 = item["pC1"]
    pS1 = item["pS1"]
    n = len(pC1)
    if n == 1:
        out.append({"r2": False, "r3": False, "stab_gap": None, "g_ord": "1"})
        continue
    gC = libgap.PermList(pC1)
    gS = libgap.PermList(pS1)
    N2 = libgap.Group([gC, gS * gC * gS])
    N3 = libgap.Group([gS, gC * gS * (gC ** -1), (gC ** -1) * gS * gC])
    r2 = not (gS in N2)
    r3 = not (gC in N3)
    stab_gap = None
    if r2 and r3:
        o2 = len(libgap.Orbit(N2, 1))
        o3 = len(libgap.Orbit(N3, 1))
        assert o2 in (n, n // 2) and o3 in (n, n // 3)
        img2 = 1 if (2 * o2 == n) else 2
        img3 = 1 if (3 * o3 == n) else 3
        stab_gap = img2 * img3
    out.append({"r2": bool(r2), "r3": bool(r3), "stab_gap": stab_gap})
sys.stdout.write(json.dumps(out))
"""


def batch_analyze_character_and_stabilizer(N: int, checked_orbs: List[Tuple[int, int, Tuple[int, int, int], List[Tuple[int, int, int]]]]) -> List[Dict[str, Any]]:
    """Run exact Schreier-graph loop-weight analysis in Python AND exact compiled-libGAP
    character-factoring + Orbit(N_p, 1) stabilizer-image verification in one fast batch call."""
    schreier_info = []
    gap_in = []
    for size, leaf_k, rep, pts in checked_orbs:
        n = len(pts)
        idx = {v: i for i, v in enumerate(pts)}
        pC0 = [idx[(y, z, x)] for (x, y, z) in pts]
        pS0 = [idx[(y, x, (x * y - z) % N)] for (x, y, z) in pts]
        assert all(pC0[pC0[pC0[i]]] == i for i in range(n))
        assert all(pS0[pS0[i]] == i for i in range(n))
        fix_C = sum(1 for i in range(n) if pC0[i] == i)

        # Exact Schreier-graph loop-weight subgroup K_O <= Z/6Z (weaker form)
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
        assert all(t != -1 for t in tag)
        k_gen = 6
        for u in range(n):
            tu = tag[u]
            for nxt, delta in ((pC0[u], 2), (pS0[u], 3)):
                diff = (tu + delta - tag[nxt]) % 6
                if diff != 0:
                    k_gen = math.gcd(k_gen, diff)
        k_order = 6 // k_gen
        schreier_info.append((fix_C, k_order))
        gap_in.append({"pC1": [i + 1 for i in pC0], "pS1": [i + 1 for i in pS0]})

    proc = subprocess.run(
        [SAGE_BIN, "-python", "-c", GAP_WORKER_CODE],
        input=json.dumps(gap_in),
        capture_output=True,
        text=True,
        check=True,
    )
    gap_out = json.loads(proc.stdout)
    assert len(gap_out) == len(checked_orbs)

    results = []
    for (fix_C, k_order), gres in zip(schreier_info, gap_out):
        r2 = gres["r2"]
        r3 = gres["r3"]
        factors = bool(r2 and r3)
        stab_gap = gres["stab_gap"]
        if factors:
            # Exact cross-check: when rho factors, GAP's |rho(Stab)| MUST equal Schreier |K_O|!
            assert stab_gap == k_order, f"Mismatch GAP={stab_gap} vs Schreier={k_order}"

        # Full criterion (M89 / B2009):
        if factors and k_order == 1:
            pred_full = "a'"
        elif factors and k_order == 3 and fix_C > 0:
            pred_full = "a"
        else:
            pred_full = "no_halving"

        # Weaker form (without 'factors'):
        if k_order == 1:
            pred_weak = "a'"
        elif k_order == 3 and fix_C > 0:
            pred_weak = "a"
        else:
            pred_weak = "no_halving"

        results.append({
            "fix_C": fix_C,
            "rho2_factors": r2,
            "rho3_factors": r3,
            "factors": factors,
            "stab_img_order": k_order,
            "stab_img_gap": stab_gap,
            "pred_full": pred_full,
            "pred_weak": pred_weak,
        })
    return results


# ---------------------------------------------------------------------------
# Exact (python-flint 61-bit CRT over Z[x]) & Numeric B2017 Sector Classification
# ---------------------------------------------------------------------------

def build_sector_matrices(N: int, pts: List[Tuple[int, int, int]]) -> Dict[str, Any]:
    n = len(pts)

    def mv_L(v):
        return (v[0], v[2], (v[0] * v[2] - v[1]) % N)

    def mv_R(v):
        return (v[2], v[1], (v[1] * v[2] - v[0]) % N)

    def mv_C(v):
        return (v[1], v[2], v[0])

    def mv_Ci(v):
        return (v[2], v[0], v[1])

    moves = (
        mv_L,
        mv_R,
        lambda v: mv_C(mv_L(mv_Ci(v))),
        lambda v: mv_C(mv_R(mv_Ci(v))),
        lambda v: mv_Ci(mv_L(mv_C(v))),
        lambda v: mv_Ci(mv_R(mv_C(v))),
    )

    orb_of: Dict[Tuple[int, int, int], Tuple[int, int]] = {}
    reps: List[Tuple[int, int, int]] = []
    orb_sizes: List[int] = []
    c3_orbs: List[Tuple[int, Tuple[int, int, int]]] = []

    for v in pts:
        if v in orb_of:
            continue
        o = len(reps)
        reps.append(v)
        if mv_C(v) == v:
            orb_of[v] = (o, 0)
            orb_sizes.append(1)
        else:
            u = v
            for j in range(3):
                orb_of[u] = (o, j)
                u = mv_C(u)
            orb_sizes.append(3)
            c3_orbs.append((o, v))

    d0 = len(reps)
    d1 = len(c3_orbs)
    fixed = d0 - d1
    Q = [[0] * d0 for _ in range(d0)]
    for o, v in enumerate(reps):
        for m in moves:
            o2, _ = orb_of[m(v)]
            Q[o2][o] += 1

    for o in range(d0):
        so = orb_sizes[o]
        for o2 in range(o + 1, d0):
            assert so * Q[o2][o] == orb_sizes[o2] * Q[o][o2]

    ch_idx = {o: ci for ci, (o, _) in enumerate(c3_orbs)}
    Ca: List[Dict[int, List[int]]] = [{} for _ in range(d1)]
    pw = ((1, 0), (0, 1), (-1, -1))
    for col, (o_src, v_rep) in enumerate(c3_orbs):
        u = v_rep
        for j in range(3):
            ph = pw[(3 - j) % 3]
            for m in moves:
                o2, jt = orb_of[m(u)]
                if o2 in ch_idx and jt == 0:
                    row = ch_idx[o2]
                    ent = Ca[row].get(col)
                    if ent is None:
                        Ca[row][col] = [ph[0], ph[1]]
                    else:
                        ent[0] += ph[0]
                        ent[1] += ph[1]
            u = mv_C(u)

    return {"n": n, "fixed": fixed, "d0": d0, "d1": d1, "Q": Q, "orb_sizes": orb_sizes, "Ca": Ca}


_PRIMES_61: List[Tuple[int, int]] = []


def get_prime_61_1mod3(k: int) -> Tuple[int, int]:
    while len(_PRIMES_61) <= k:
        p = int(nextprime(1 << 61)) if not _PRIMES_61 else int(nextprime(_PRIMES_61[-1][0]))
        while p % 3 != 1:
            p = int(nextprime(p))
        g = 2
        while True:
            w = pow(g, (p - 1) // 3, p)
            if w != 1:
                break
            g += 1
        _PRIMES_61.append((p, w))
    return _PRIMES_61[k]


def exact_charpoly_crt(mat_kind: str, data: Dict[str, Any]) -> flint.fmpz_poly:
    d = data["d0"] if mat_kind == "neutral" else data["d1"]
    if d == 0:
        return flint.fmpz_poly([1])
    bound = 2 * (7 ** d) + 1
    M = 1
    res = None
    k = 0
    while True:
        p, w = get_prime_61_1mod3(k)
        k += 1
        if mat_kind == "neutral":
            A = flint.nmod_mat(data["Q"], p)
        else:
            rows = [[0] * d for _ in range(d)]
            for r, dct in enumerate(data["Ca"]):
                for c, (a, b) in dct.items():
                    rows[r][c] = (a + b * w) % p
            A = flint.nmod_mat(rows, p)
        cp = [int(c) for c in A.charpoly().coeffs()]
        if res is None:
            res = cp
            M = p
        else:
            inv = pow(M, -1, p)
            res = [r + M * (((c - r) * inv) % p) for r, c in zip(res, cp)]
            M *= p
        if M > bound:
            break
    half = M // 2
    coeffs = [r if r <= half else r - M for r in res]
    return flint.fmpz_poly(coeffs)


def halved_monic_poly(f: flint.fmpz_poly) -> Tuple[bool, flint.fmpz_poly]:
    cs = [int(c) for c in f.coeffs()]
    d = len(cs) - 1
    scale = 1 << d
    out = []
    for i, c in enumerate(cs):
        num = c << i
        if num % scale != 0:
            return False, flint.fmpz_poly([1])
        out.append(num // scale)
    return True, flint.fmpz_poly(out)


X_POLY = flint.fmpz_poly([0, 1])
Q9_POLY = flint.fmpz_poly([-9, 0, 1])


def classify_orbit_exact(N: int, pts: List[Tuple[int, int, int]]) -> Dict[str, Any]:
    data = build_sector_matrices(N, pts)
    d0, d1 = data["d0"], data["d1"]
    if d1 == 0:
        return {"category": "c", "mode": "exact", "d0": d0, "d1": 0, "fixed": data["fixed"]}

    # Fast 100%-exact 1-prime pre-filter (61-bit prime p_0 == 1 mod 3):
    # If S(x) divides p_neu(2x)/2^d0 in Z[x], it MUST divide mod p_0; failure mod p_0 proves 'c' exactly!
    p0, w0 = get_prime_61_1mod3(0)
    Qn_p0 = flint.nmod_mat(data["Q"], p0).charpoly()
    rows_p0 = [[0] * d1 for _ in range(d1)]
    for r, dct in enumerate(data["Ca"]):
        for c, (a, b) in dct.items():
            rows_p0[r][c] = (a + b * w0) % p0
    Pc_p0 = flint.nmod_mat(rows_p0, p0).charpoly()
    inv2 = pow(2, -1, p0)
    qcs = [int(c) for c in Qn_p0.coeffs()]
    hcs = [(qcs[i] * pow(inv2, d0 - i, p0)) % p0 for i in range(d0 + 1)]
    H_p0 = flint.nmod_poly(hcs, p0)
    if (H_p0 % Pc_p0) != flint.nmod_poly([], p0):
        return {"category": "c", "mode": "exact", "d0": d0, "d1": d1, "fixed": data["fixed"]}

    # Divisible mod p_0 -> full exact CRT over Z[x]
    pn = exact_charpoly_crt("neutral", data)
    pc = exact_charpoly_crt("charged", data)
    ok_h, h = halved_monic_poly(pn)
    if not ok_h:
        cat = "c"
    elif h == Q9_POLY * X_POLY * pc:
        cat = "a"
    elif h == pc:
        cat = "a'"
    elif h % pc == 0:
        cat = "b"
    else:
        cat = "c"
    return {"category": cat, "mode": "exact", "d0": d0, "d1": d1, "fixed": data["fixed"]}


def classify_orbit_num(N: int, pts: List[Tuple[int, int, int]]) -> Dict[str, Any]:
    data = build_sector_matrices(N, pts)
    d0, d1 = data["d0"], data["d1"]
    Q = np.array(data["Q"], dtype=np.float64)
    s = np.sqrt(np.array(data["orb_sizes"], dtype=np.float64))
    Q_sym = (Q / s[:, None]) * s[None, :]
    assert float(np.max(np.abs(Q_sym - Q_sym.T))) < 1e-12
    ev0 = np.sort(np.linalg.eigvalsh(Q_sym)) / 2.0

    w = np.exp(2j * np.pi / 3.0)
    H = np.zeros((d1, d1), dtype=np.complex128)
    for r, dct in enumerate(data["Ca"]):
        for c, (a, b) in dct.items():
            H[r, c] = a + b * w
    assert float(np.max(np.abs(H - H.conj().T))) < 1e-12
    ev1 = np.sort(np.linalg.eigvalsh((H + H.conj().T) / 2.0))

    def remove_once(arr, target):
        if arr is None or len(arr) == 0:
            return None
        j = int(np.argmin(np.abs(arr - target)))
        return np.delete(arr, j) if abs(arr[j] - target) < 1e-6 else None

    rest = ev0.copy()
    for t in (3.0, -3.0, 0.0):
        rest = remove_once(rest, t)
    if rest is not None and len(rest) == len(ev1) and float(np.max(np.abs(np.sort(rest) - ev1))) < 1e-7:
        cat = "a"
        max_diff = float(np.max(np.abs(np.sort(rest) - ev1)))
    elif len(ev0) == len(ev1) and float(np.max(np.abs(ev0 - ev1))) < 1e-7:
        cat = "a'"
        max_diff = float(np.max(np.abs(ev0 - ev1)))
    else:
        left = list(ev0)
        paired = 0
        max_diff = 0.0
        for val in ev1:
            j = int(np.argmin(np.abs(np.array(left) - val)))
            d_val = abs(left[j] - val)
            if d_val < 1e-7:
                left.pop(j)
                paired += 1
                if d_val > max_diff:
                    max_diff = d_val
        cat = "b" if (paired == len(ev1) and d1 > 0) else "c"
    return {"category": cat, "mode": "num", "d0": d0, "d1": d1, "fixed": data["fixed"], "max_eig_diff": f"{max_diff:.3e}"}


def main() -> int:
    t0 = time.time()
    report: Dict[str, Any] = {"card": "A2-L32", "firewall": "0 of 19", "levels": {}}

    for N in (27, 81):
        t_lvl = time.time()
        orbs = enumerate_all_orbits(N)
        checked_orbs = [o for o in orbs if o[0] <= 2400]
        left_out = [{"size": o[0], "leaf_k": o[1], "rep": list(o[2])} for o in orbs if o[0] > 2400]

        alg_list = batch_analyze_character_and_stabilizer(N, checked_orbs)

        rows = []
        cat_counts = collections.Counter()
        for item in left_out:
            cat_counts["left_out"] += 1
        full_fails = []
        weak_fails = []
        halving_rows = []

        for (size, leaf_k, rep, pts), alg in zip(checked_orbs, alg_list):
            spec = classify_orbit_exact(N, pts) if size <= 1200 else classify_orbit_num(N, pts)
            assert alg["fix_C"] == spec["fixed"]
            cat = spec["category"]
            cat_label = cat if spec["mode"] == "exact" else f"{cat} (num)"
            cat_counts[cat_label] += 1

            actual_halving = cat if cat in ("a", "a'") else "no_halving"
            full_ok = (alg["pred_full"] == actual_halving)
            weak_ok = (alg["pred_weak"] == actual_halving)

            row = {
                "size": size,
                "leaf_k": leaf_k,
                "rep": list(rep),
                "mode": spec["mode"],
                "category": cat,
                "fix_C": alg["fix_C"],
                "factors": alg["factors"],
                "rho2_factors": alg["rho2_factors"],
                "rho3_factors": alg["rho3_factors"],
                "stab_img_order": alg["stab_img_order"],
                "stab_img_gap": alg["stab_img_gap"],
                "pred_full": alg["pred_full"],
                "pred_weak": alg["pred_weak"],
                "full_ok": full_ok,
                "weak_ok": weak_ok,
            }
            rows.append(row)
            if not full_ok:
                full_fails.append(row)
            if not weak_ok:
                weak_fails.append(row)
            if cat in ("a", "a'"):
                halving_rows.append(row)

        grouped = collections.Counter(
            (r["size"], r["mode"], r["category"], r["factors"], r["stab_img_order"], r["fix_C"], r["full_ok"], r["weak_ok"])
            for r in rows
        )
        grouped_list = [
            {
                "count": cnt,
                "size": k[0],
                "mode": k[1],
                "category": k[2],
                "factors": k[3],
                "stab_img_order": k[4],
                "fix_C": k[5],
                "full_ok": k[6],
                "weak_ok": k[7],
            }
            for k, cnt in sorted(grouped.items())
        ]

        report["levels"][str(N)] = {
            "total_points": N ** 3,
            "total_orbits": len(orbs),
            "checked_orbits": len(rows),
            "left_out_gt_2400": left_out,
            "category_counts": dict(sorted(cat_counts.items())),
            "full_law_failures_count": len(full_fails),
            "full_law_failures": full_fails,
            "weak_law_failures_count": len(weak_fails),
            "weak_law_failures": weak_fails,
            "halving_orbits_count": len(halving_rows),
            "halving_orbits": halving_rows,
            "grouped_profile": grouped_list,
            "all_checked_orbits": rows,
        }
        dt = time.time() - t_lvl
        print(f"=== MOD {N} ({N**3} pts, {len(orbs)} orbits, {len(rows)} checked <=2400, {len(left_out)} left out >2400) [{dt:.1f}s] ===", flush=True)
        print(f"  Categories: {dict(sorted(cat_counts.items()))}", flush=True)
        print(f"  Full law failures: {len(full_fails)}  |  Weak law (no 'factors') failures: {len(weak_fails)}", flush=True)
        print("  Grouped profile (count x [size, mode, cat, factors, |rho(Stab)|, fixC, full_ok, weak_ok]):", flush=True)
        for g in grouped_list:
            print(f"    {g['count']:4d} x size={g['size']:4d} [{g['mode']:5s}] cat={g['category']:2s} factors={str(g['factors']):5s} |rho(Stab)|={g['stab_img_order']} fixC={g['fix_C']:2d} full_ok={g['full_ok']} weak_ok={g['weak_ok']}", flush=True)
        if full_fails:
            print("  FULL LAW FAILURES:", flush=True)
            for r in full_fails:
                print(f"    size={r['size']} k={r['leaf_k']} rep={tuple(r['rep'])} cat={r['category']} factors={r['factors']} |rho(Stab)|={r['stab_img_order']} fixC={r['fix_C']} pred={r['pred_full']}", flush=True)
        if weak_fails:
            print(f"  WEAK LAW FAILURES ({len(weak_fails)} orbits):", flush=True)
            for r in weak_fails:
                print(f"    size={r['size']} k={r['leaf_k']} rep={tuple(r['rep'])} cat={r['category']} factors={r['factors']} (r2={r['rho2_factors']},r3={r['rho3_factors']}) |K|={r['stab_img_order']} fixC={r['fix_C']} pred_weak={r['pred_weak']}", flush=True)

    payload = json.dumps(report, indent=2, sort_keys=True) + "\n"
    OUT_JSON_PATH.write_text(payload, encoding="utf-8")
    sha_out = hashlib.sha256(OUT_JSON_PATH.read_bytes()).hexdigest()
    OUT_SHA_PATH.write_text(f"{sha_out}  {OUT_JSON_PATH.name}\n", encoding="utf-8")
    print(f"WROTE {OUT_JSON_PATH.name} (SHA-256 {sha_out[:16]}) in {time.time() - t0:.1f}s", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
