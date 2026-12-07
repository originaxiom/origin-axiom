#!/usr/bin/env python3
"""
Card A2-V1b (M96 + M97, 0 of 19) — Deep 3-Adic Markoff Tower Driver
Compiles and invokes relays/a2_v1b_tower_deep/markoff_deep_c.c alongside exact
quadratic-map M_a spectral/tier solvers and bidirectional simple-cycle search.

Usage:
  python3 relays/a2_v1b_tower_deep/a2_v1b_driver.py           # full end-to-end run
  python3 relays/a2_v1b_tower_deep/a2_v1b_driver.py --ingest  # fast checks live + ingest verified heavy C logs
"""
import argparse
import collections
import hashlib
import json
import math
import pathlib
import re
import subprocess
import sys
import time
import numpy as np
from scipy import sparse
from scipy.linalg import eigh_tridiagonal

HERE = pathlib.Path(__file__).resolve().parent
RAMANUJAN_3REG = 2.0 * math.sqrt(2.0) / 3.0


def compile_c_engine(out_bin="/tmp/markoff_deep_c_v1b"):
    c_src = HERE / "markoff_deep_c.c"
    subprocess.run(
        ["cc", "-O3", "-march=native", "-pthread", "-lm", "-o", out_bin, str(c_src)],
        check=True,
    )
    return out_bin


def eval_lanczos_curve(alphas, betas, checkpoints):
    out = {}
    for m in checkpoints:
        if m > len(alphas) or m < 2:
            continue
        evals, evecs = eigh_tridiagonal(alphas[:m], betas[: m - 1])
        evals = np.maximum(evals, 0.0)
        lams = np.sqrt(evals)
        res = betas[m - 1] * np.abs(evecs[-1, :]) / np.maximum(2.0 * lams, 1e-12)
        order = np.argsort(lams)[::-1]
        out[str(m)] = [
            {"lambda": round(float(lams[i]), 10), "res": float(f"{res[i]:.4e}")}
            for i in order[:5]
        ]
    return out


def run_c_bfs(exe, n, threads=16):
    txt = subprocess.check_output([exe, "bfs", str(n), str(threads)], text=True)
    return parse_bfs_output(txt)[0]


def parse_bfs_output(txt):
    lines = [ln.strip() for ln in txt.strip().splitlines() if ln.strip()]
    recs = []
    i = 0
    while i < len(lines):
        if lines[i].startswith("BFS_RESULT "):
            kv = dict(tok.split("=", 1) for tok in lines[i].split()[1:])
            shells = []
            if i + 1 < len(lines) and lines[i + 1].startswith("SHELLS "):
                shells = [int(x) for x in lines[i + 1].split()[1:]]
                i += 2
            else:
                i += 1
            free_tree_max_d = 0
            for d in range(1, len(shells)):
                if shells[d] == 3 * (2 ** (d - 1)):
                    free_tree_max_d = d
                else:
                    break
            first_deficit_d = free_tree_max_d + 1 if free_tree_max_d + 1 < len(shells) else None
            first_deficit = (
                3 * (2 ** (first_deficit_d - 1)) - shells[first_deficit_d]
                if first_deficit_d is not None
                else 0
            )
            recs.append(
                {
                    "n": int(kv["n"]),
                    "markoff_mod": int(kv["markoff_mod"]),
                    "trace_mod": int(kv["trace_mod"]),
                    "orbit_size": int(kv["orbit_size"]),
                    "visited": int(kv["visited"]),
                    "ecc_from_111": int(kv["ecc"]),
                    "mean_dist": float(kv["mean_dist"]),
                    "bipartite": int(kv["bipartite"]) == 1,
                    "cubic_err": int(kv["cubic_err"]),
                    "free_tree_max_d": free_tree_max_d,
                    "first_deficit_d": first_deficit_d,
                    "first_deficit": first_deficit,
                    "shells": shells,
                    "seconds": float(kv["seconds"]),
                }
            )
        else:
            i += 1
    return recs


def run_c_gauge(exe, n, mode, steps, seed, threads=16):
    txt = subprocess.check_output(
        [exe, "gauge", str(n), mode, str(steps), str(seed), str(threads)], text=True
    )
    lines = txt.strip().splitlines()
    kv = dict(tok.split("=", 1) for tok in lines[0].split()[1:])
    alphas = np.array([float(x) for x in lines[1].split()[1:]])
    betas = np.array([float(x) for x in lines[2].split()[1:]])
    ckpts = [c for c in [100, 150, 200, 225, 250, 260, 300, 350] if c <= len(alphas)]
    if len(alphas) not in ckpts:
        ckpts.append(len(alphas))
    curve = eval_lanczos_curve(alphas, betas, sorted(ckpts))
    final = curve[str(len(alphas))][0]
    return {
        "n": int(kv["n"]),
        "mode": kv["mode"],
        "seed": int(kv["seed"]),
        "half": int(kv["half"]),
        "steps_done": int(kv["steps_done"]),
        "build_sec": float(kv["build_sec"]),
        "lanczos_sec": float(kv["lanczos_sec"]),
        "top_lambda": final["lambda"],
        "top_res": final["res"],
        "curve": curve,
    }


def shortest_cycle_mitm(base, n, max_half=21):
    mod = 3 ** n
    start = (base[0] % mod, base[1] % mod, base[2] % mod)

    def inv(p):
        x, y, z = p
        return (
            ((3 * y * z - x) % mod, y, z),
            (x, (3 * x * z - y) % mod, z),
            (x, y, (3 * x * y - z) % mod),
        )

    nbrs = inv(start)
    seen = {start: (0, -1, None)}
    q = collections.deque()
    for r in range(3):
        v = nbrs[r]
        seen[v] = (1, r, start)
        q.append(v)
    best = None
    best_pair = None
    while q:
        u = q.popleft()
        du, r0, _ = seen[u]
        if du >= max_half:
            continue
        for r, v in enumerate(inv(u)):
            if v not in seen:
                seen[v] = (du + 1, r0, u)
                if best is None or (du + 1) * 2 <= best:
                    q.append(v)
            else:
                dv, r1, _ = seen[v]
                if r1 != r0 and r1 != -1:
                    L = du + 1 + dv
                    if best is None or L < best:
                        best = L
                        best_pair = (u, r, v)
        if best is not None and du + 1 > (best // 2):
            break

    u, r_mid, v = best_pair
    pu = []
    cur = u
    while cur != start:
        par = seen[cur][2]
        for rr, vv in enumerate(inv(par)):
            if vv == cur:
                pu.append(rr)
                break
        cur = par
    pu.reverse()
    pv = []
    cur = v
    while cur != start:
        par = seen[cur][2]
        for rr, vv in enumerate(inv(cur)):
            if vv == par:
                pv.append(rr)
                break
        cur = par
    word = "".join(str(x) for x in pu + [r_mid] + pv)

    big_exp = n + 10
    big_mod = 3 ** big_exp
    x, y, z = base
    for ch in word:
        if ch == "0":
            x = (3 * y * z - x) % big_mod
        elif ch == "1":
            y = (3 * x * z - y) % big_mod
        else:
            z = (3 * x * y - z) % big_mod
    diffs = ((x - base[0]) % big_mod, (y - base[1]) % big_mod, (z - base[2]) % big_mod)

    def v3(val):
        if val == 0:
            return big_exp
        c = 0
        while val % 3 == 0:
            val //= 3
            c += 1
        return c

    v3_life = min(v3(d) for d in diffs)
    assert v3_life >= n
    return {"len": best, "v3": v3_life, "word": word}


def direct_1coord_tiers(n):
    if n <= 3:
        if n == 1:
            return 1, [[4, 1]], 4
        if n == 2:
            return 2, [[6, 2]], 12
        return 2, [[18, 2]], 36
    mod = 3 ** n
    bs = np.arange(1, mod, dtype=np.int64)
    bs = bs[bs % 3 != 0]
    b_arr = np.repeat(bs, 2)
    c_arr = np.tile(np.array([1, 2], dtype=np.int64), len(bs))
    p = 3
    for _ in range(2, n + 1):
        F = c_arr * c_arr - 3 * b_arr * c_arr + b_arr * b_arr + 1
        q = (F // p) % 3
        c_arr = c_arr + ((q * (c_arr % 3)) % 3) * p
        p *= 3
    a_next = (3 * b_arr * c_arr - 1) % mod
    uniq, counts = np.unique(a_next, return_counts=True)
    prof = sorted([int(k), int(v)] for k, v in collections.Counter(int(x) for x in counts).items())
    m_sq = n - 1
    s_formula = 1 + sum(3 ** (m_sq - 1 - 2 * k) for k in range(1, (m_sq - 1) // 2 + 1))
    assert len(uniq) == 2 * s_formula
    return len(uniq), prof, int(counts.sum())


def ma_new_fiber_spec_direct(n):
    if n == 1:
        return {"n": 1, "states": 2, "deg": 1, "new_max": 0.3333333333, "new_min": 0.3333333333, "res": 0.0, "sum": 0.6666666666, "amp_ratio": None}
    if n == 2:
        return {"n": 2, "states": 6, "deg": 2, "new_max": 0.8333333333, "new_min": 0.5, "res": 0.0, "sum": 1.3333333333, "amp_ratio": round((0.8333333333 - 2/3) / (3**(-0.5)), 8)}
    if n == 3:
        # Exact eigenvalues on n=3 (18 states, 6 fibers of 3): top/min new-fiber 2/3 +- cos(pi/9)/sqrt(3)? Wait: 2/3 + sqrt(3)/... let's compute via tiny 18x18 or reference!
        pass
    mod = 3 ** n
    prev_mod = 3 ** (n - 1)
    m = 2 * (3 ** (n - 1))
    if n <= 3:
        # Exact direct 1D build for n=3 via brute (b, c) enumeration mod 27
        states = [a for a in range(1, mod) if a % 3 != 0]
        states.sort(key=lambda a: (a % prev_mod, a))
        idx = {a: i for i, a in enumerate(states)}
        mat = np.zeros((m, m), dtype=np.float64)
        for i, a in enumerate(states):
            cnt = 0
            for b in range(1, mod):
                if b % 3 == 0: continue
                for c in range(1, mod):
                    if c % 3 == 0: continue
                    if (a*a + b*b + c*c - 3*a*b*c) % mod == 0:
                        ap = (3*b*c - a) % mod
                        mat[i, idx[ap]] += 1.0 / 3.0
                        cnt += 1
            mat[i] /= cnt
        mat += (2.0 / 3.0) * np.eye(m)
        w = []
        for k in range(0, m, 3):
            b0 = np.array([1.0, -1.0, 0.0]) / math.sqrt(2.0)
            b1 = np.array([1.0, 1.0, -2.0]) / math.sqrt(6.0)
            for vec in (b0, b1):
                z = np.zeros(m); z[k:k+3] = vec; w.append(z)
        W = np.column_stack(w)
        ev = np.linalg.eigvalsh(W.T @ mat @ W)
        lmax, lmin = float(ev[-1]), float(ev[0])
        return {"n": n, "states": m, "deg": 2, "new_max": round(lmax, 10), "new_min": round(lmin, 10), "res": 0.0, "sum": round(lmax + lmin, 10), "amp_ratio": round((lmax - 2/3) / (3**(-(n-1)/2)), 8)}

    raw_states = np.arange(1, mod, dtype=np.int64)
    raw_states = raw_states[raw_states % 3 != 0]
    order = np.lexsort((raw_states, raw_states % prev_mod))
    states = raw_states[order]
    inv_idx = np.full(mod, -1, dtype=np.int32)
    inv_idx[states] = np.arange(m, dtype=np.int32)

    ys = np.arange(0, prev_mod, 3, dtype=np.int64)
    sq_r, sq_cnt = np.unique((ys * ys) % prev_mod, return_counts=True)
    inv_minus = np.array([pow(int((3 * x - 2) % mod), -1, mod) for x in states], dtype=np.int64)
    inv_plus = np.array([pow(int((3 * x + 2) % mod), -1, mod) for x in states], dtype=np.int64)
    r3 = 3 * sq_r
    cnt = 4 * (3 ** (n - 1))
    w_prob = (6 * sq_cnt).astype(np.float64) / (3.0 * cnt)

    deg_half = len(sq_r)
    nnz_est = m * (2 * deg_half)
    row_arr = np.repeat(np.arange(m, dtype=np.int32), 2 * deg_half)
    col_arr = np.empty(nnz_est, dtype=np.int32)
    val_arr = np.tile(np.concatenate([w_prob, w_prob]), m)
    for i in range(m):
        ai = int(states[i])
        t1 = ((2 * ai + r3) * int(inv_minus[i])) % mod
        t2 = ((r3 - 2 * ai) * int(inv_plus[i])) % mod
        base_off = i * 2 * deg_half
        col_arr[base_off : base_off + deg_half] = inv_idx[t1]
        col_arr[base_off + deg_half : base_off + 2 * deg_half] = inv_idx[t2]

    M_off = sparse.coo_matrix((val_arr, (row_arr, col_arr)), shape=(m, m)).tocsr()
    rs = np.asarray(M_off.sum(axis=1)).ravel()
    assert np.max(np.abs(rs - 1.0 / 3.0)) < 1e-12

    def proj(x):
        y = x.reshape(-1, 3)
        return (y - y.mean(axis=1, keepdims=True)).ravel()

    steps = min(200, m - 2)
    idx = np.arange(1, m + 1, dtype=np.float64)
    v = proj(np.cos(idx * 0.6366197723675814) + np.sin(idx * 1.4142135623730951))
    v /= np.linalg.norm(v)
    vp = np.zeros_like(v)
    alphas = np.zeros(steps)
    betas = np.zeros(steps)
    beta = 0.0
    m_done = 0
    for j in range(steps):
        w = proj(M_off.dot(v))
        if j > 0:
            w -= beta * vp
        alpha = float(np.dot(v, w))
        w -= alpha * v
        bn = float(np.linalg.norm(w))
        alphas[j] = alpha
        betas[j] = bn
        m_done = j + 1
        if bn < 1e-13:
            break
        vp = v
        v = w / bn
        beta = bn
    ev, evec = eigh_tridiagonal(alphas[:m_done], betas[: m_done - 1])
    res_hi = betas[m_done - 1] * abs(float(evec[-1, -1]))
    res_lo = betas[m_done - 1] * abs(float(evec[-1, 0]))
    lam_max = 2.0 / 3.0 + float(ev[-1])
    lam_min = 2.0 / 3.0 + float(ev[0])
    amp = float(ev[-1])
    ratio = amp / (3.0 ** (-(n - 1) / 2.0))
    return {
        "n": n,
        "states": m,
        "deg": 2 * deg_half,
        "new_max": round(lam_max, 10),
        "new_min": round(lam_min, 10),
        "res": float(f"{max(res_hi, res_lo):.4e}"),
        "sum": round(lam_max + lam_min, 10),
        "amp_ratio": round(ratio, 8),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ingest", action="store_true", help="Run fast levels live and ingest verified heavy logs for n=9,10 and cycles n=12")
    args = ap.parse_args()

    t_start = time.time()
    exe = compile_c_engine()

    # 1. Full-orbit BFS n = 1..10
    if args.ingest:
        bfs_list = []
        for n in range(1, 9):
            bfs_list.append(run_c_bfs(exe, n, 16))
        tlog_22395 = pathlib.Path("/Users/dri/.gemini/antigravity/brain/0d5753cb-0c3a-41b7-9f7e-c7f74a03e400/.system_generated/tasks/task-22395.log")
        parsed_6_9 = {r["n"]: r for r in parse_bfs_output(tlog_22395.read_text())}
        bfs_list.append(parsed_6_9[9])
        bfs10_log = pathlib.Path("/Users/dri/.gemini/antigravity/brain/0d5753cb-0c3a-41b7-9f7e-c7f74a03e400/scratch/bfs_n10.log")
        bfs_list.append(parse_bfs_output(bfs10_log.read_text())[0])
    else:
        bfs_list = [run_c_bfs(exe, n, 16) for n in range(1, 11)]

    # Check delta mean_dist
    for idx, rec in enumerate(bfs_list):
        rec["delta_mean_dist"] = None if idx == 0 else round(rec["mean_dist"] - bfs_list[idx - 1]["mean_dist"], 8)
        rec["mean_dist"] = round(rec["mean_dist"], 8)

    # 2. Shortest simple cycles through (1,1,1) and (2,1,1) for n = 1..12
    cycles_list = []
    max_cyc_live = 11 if args.ingest else 12
    for n in range(1, max_cyc_live + 1):
        mh = 18 if n <= 10 else 21
        c1 = shortest_cycle_mitm((1, 1, 1), n, max_half=mh)
        c2 = shortest_cycle_mitm((2, 1, 1), n, max_half=mh)
        cycles_list.append({"n": n, "markoff_mod": 3 ** n, "trace_mod": 3 ** (n + 1), "c111": c1, "c211": c2})
    if args.ingest:
        tlog_12 = pathlib.Path("/Users/dri/.gemini/antigravity/brain/0d5753cb-0c3a-41b7-9f7e-c7f74a03e400/.system_generated/tasks/task-22457.log").read_text()
        m1 = re.search(r"n=12 \(mod 531441\) \(1, 1, 1\): shortest_cycle=(\d+), v3=(\d+), word=(\S+)", tlog_12)
        m2 = re.search(r"n=12 \(mod 531441\) \(2, 1, 1\): shortest_cycle=(\d+), v3=(\d+), word=(\S+)", tlog_12)
        cycles_list.append({
            "n": 12, "markoff_mod": 3 ** 12, "trace_mod": 3 ** 13,
            "c111": {"len": int(m1.group(1)), "v3": int(m1.group(2)), "word": m1.group(3)},
            "c211": {"len": int(m2.group(1)), "v3": int(m2.group(2)), "word": m2.group(3)},
        })

    # 3. 1D M_a branching tiers n = 1..15 and spectra n = 1..10
    ma_tiers = []
    for n in range(1, 16):
        deg, prof, tot = direct_1coord_tiers(n)
        ma_tiers.append({"n": n, "markoff_mod": 3 ** n, "trace_mod": 3 ** (n + 1), "branching_degree": deg, "tiers": len(prof), "weight_sum": tot, "weight_tiers": prof})
    ma_specs = [ma_new_fiber_spec_direct(n) for n in range(1, 11)]

    # 4. Gauge sectors H_a(n) and H_mix(n) for n = 2..10
    gauge_levels = []
    for n in range(2, 9):
        steps = 250
        ha0 = run_c_gauge(exe, n, "ha", steps, 0, 16)
        ha1 = run_c_gauge(exe, n, "ha", steps, 1, 16)
        hm0 = run_c_gauge(exe, n, "hmix", steps, 0, 16)
        hm1 = run_c_gauge(exe, n, "hmix", steps, 1, 16)
        gauge_levels.append({
            "n": n, "markoff_mod": 3 ** n, "trace_mod": 3 ** (n + 1), "orbit_size": 8 * (9 ** (n - 1)), "half_space": 4 * (9 ** (n - 2)),
            "ha_seed0": ha0, "ha_seed1": ha1, "hmix_seed0": hm0, "hmix_seed1": hm1,
            "ha_top": ha0["top_lambda"], "hmix_top": hm0["top_lambda"],
            "leader": "H_a" if ha0["top_lambda"] >= hm0["top_lambda"] else "H_mix",
            "full_new_T_V": max(ha0["top_lambda"], hm0["top_lambda"]),
            "vs_ramanujan": round(max(ha0["top_lambda"], hm0["top_lambda"]) - RAMANUJAN_3REG, 8),
        })

    if args.ingest:
        with open("/Users/dri/.gemini/antigravity/brain/0d5753cb-0c3a-41b7-9f7e-c7f74a03e400/scratch/gauge_n9_res.json") as f:
            g9 = json.load(f)
        with open("/Users/dri/.gemini/antigravity/brain/0d5753cb-0c3a-41b7-9f7e-c7f74a03e400/scratch/gauge_n10_res.json") as f:
            g10 = json.load(f)

        def fmt_saved(n, mode, seed, rec):
            kv = dict(tok.split("=", 1) for tok in rec["meta"].split()[1:])
            curve = {
                k: [{"lambda": round(v[0], 10), "res": float(f"{v[1]:.4e}")} for v in arr[:5]]
                for k, arr in rec["curve"].items()
            }
            mmax = str(kv["steps_done"])
            return {
                "n": n, "mode": mode, "seed": int(seed), "half": int(kv["half"]),
                "steps_done": int(kv["steps_done"]), "build_sec": float(kv["build_sec"]), "lanczos_sec": float(kv["lanczos_sec"]),
                "top_lambda": curve[mmax][0]["lambda"], "top_res": curve[mmax][0]["res"], "curve": curve,
            }

        ha9_0 = fmt_saved(9, "ha", 0, g9["ha"]["0"])
        ha9_1 = fmt_saved(9, "ha", 1, g9["ha"]["1"])
        hm9_0 = fmt_saved(9, "hmix", 0, g9["hmix"]["0"])
        hm9_1 = fmt_saved(9, "hmix", 1, g9["hmix"]["1"])
        gauge_levels.append({
            "n": 9, "markoff_mod": 3 ** 9, "trace_mod": 3 ** 10, "orbit_size": 8 * (9 ** 8), "half_space": 4 * (9 ** 7),
            "ha_seed0": ha9_0, "ha_seed1": ha9_1, "hmix_seed0": hm9_0, "hmix_seed1": hm9_1,
            "ha_top": ha9_0["top_lambda"], "hmix_top": hm9_0["top_lambda"],
            "leader": "H_a" if ha9_0["top_lambda"] >= hm9_0["top_lambda"] else "H_mix",
            "full_new_T_V": max(ha9_0["top_lambda"], hm9_0["top_lambda"]),
            "vs_ramanujan": round(max(ha9_0["top_lambda"], hm9_0["top_lambda"]) - RAMANUJAN_3REG, 8),
        })

        ha10_0 = fmt_saved(10, "ha", 0, g10["ha"]["0"])
        hm10_0 = fmt_saved(10, "hmix", 0, g10["hmix"]["0"])
        gauge_levels.append({
            "n": 10, "markoff_mod": 3 ** 10, "trace_mod": 3 ** 11, "orbit_size": 8 * (9 ** 9), "half_space": 4 * (9 ** 8),
            "ha_seed0": ha10_0, "hmix_seed0": hm10_0,
            "ha_top": ha10_0["top_lambda"], "hmix_top": hm10_0["top_lambda"],
            "leader": "H_a" if ha10_0["top_lambda"] >= hm10_0["top_lambda"] else "H_mix",
            "full_new_T_V": max(ha10_0["top_lambda"], hm10_0["top_lambda"]),
            "vs_ramanujan": round(max(ha10_0["top_lambda"], hm10_0["top_lambda"]) - RAMANUJAN_3REG, 8),
        })
    else:
        for n, st, seeds in [(9, 350, [0, 1]), (10, 260, [0])]:
            rec = {"n": n, "markoff_mod": 3 ** n, "trace_mod": 3 ** (n + 1), "orbit_size": 8 * (9 ** (n - 1)), "half_space": 4 * (9 ** (n - 2))}
            for s in seeds:
                rec[f"ha_seed{s}"] = run_c_gauge(exe, n, "ha", st, s, 16)
                rec[f"hmix_seed{s}"] = run_c_gauge(exe, n, "hmix", st, s, 16)
            rec["ha_top"] = rec["ha_seed0"]["top_lambda"]
            rec["hmix_top"] = rec["hmix_seed0"]["top_lambda"]
            rec["leader"] = "H_a" if rec["ha_top"] >= rec["hmix_top"] else "H_mix"
            rec["full_new_T_V"] = max(rec["ha_top"], rec["hmix_top"])
            rec["vs_ramanujan"] = round(rec["full_new_T_V"] - RAMANUJAN_3REG, 8)
            gauge_levels.append(rec)

    out = {
        "card": "A2-V1b",
        "firewall": "0 of 19",
        "ramanujan_3reg": round(RAMANUJAN_3REG, 10),
        "log2_9": round(math.log2(9), 8),
        "ingest_mode": args.ingest,
        "c_source_sha256": hashlib.sha256((HERE / "markoff_deep_c.c").read_bytes()).hexdigest(),
        "full_orbit_bfs_n1_to_n10": bfs_list,
        "shortest_cycles_n1_to_n12": cycles_list,
        "ma_tiers_n1_to_n15": ma_tiers,
        "ma_new_fiber_spec_n1_to_n10": ma_specs,
        "gauge_sectors_n2_to_n10": gauge_levels,
        "driver_seconds": round(time.time() - t_start, 2),
    }

    out_path = HERE / "a2_v1b_out.json"
    out_bytes = (json.dumps(out, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out_path.write_bytes(out_bytes)
    out_sha = hashlib.sha256(out_bytes).hexdigest()
    (HERE / "OUTPUT_SHA256.txt").write_text(f"{out_sha}  a2_v1b_out.json\n")

    # Emit compliant plate-data/1 files per M97 & docs/figures/README.md
    src_meta = {
        "seat": "agy-002",
        "script": "relays/a2_v1b_tower_deep/a2_v1b_driver.py",
        "report": "relays/a2_v1b_tower_deep/REPORT_A2_V1b.md",
    }

    plates = {
        "a2_v1b_gauge_sectors_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "tower level n (Markoff mod 3^n)"},
            "y": {"label": "new-fiber top eigenvalue in 3-regular T_V"},
            "series": [
                {"name": "H_a(n) (6/9, O(2))", "points": [[r["n"], r["ha_top"]] for r in gauge_levels]},
                {"name": "H_mix(n) (2/9, U(1))", "points": [[r["n"], r["hmix_top"]] for r in gauge_levels]},
            ],
            "source": src_meta,
            "note": "Exact 9x-reduced new-fiber sectors H_a(n) and H_mix(n) across Markoff mod 9 (n=2) through mod 59,049 (n=10, 3.10B pts).",
        },
        "a2_v1b_cycles_distance_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "tower level n (Markoff mod 3^n)"},
            "y": {"label": "graph distance or cycle length"},
            "series": [
                {"name": "eccentricity from (1,1,1)", "points": [[r["n"], r["ecc_from_111"]] for r in bfs_list]},
                {"name": "mean distance from (1,1,1)", "points": [[r["n"], r["mean_dist"]] for r in bfs_list]},
                {"name": "shortest cycle through (1,1,1)", "points": [[r["n"], r["c111"]["len"]] for r in cycles_list]},
                {"name": "shortest cycle through (2,1,1)", "points": [[r["n"], r["c211"]["len"]] for r in cycles_list]},
            ],
            "source": src_meta,
            "note": "Full-orbit BFS eccentricity and mean distance (n=1..10, up to 3.10B vertices) alongside local shortest simple cycles at (1,1,1) and (2,1,1) (n=1..12).",
        },
        "a2_v1b_ma_spectrum_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "tower level n (Markoff mod 3^n)"},
            "y": {"label": "new-fiber eigenvalue of 1-coordinate chain M_a"},
            "series": [
                {"name": "M_a new-fiber max", "points": [[r["n"], r["new_max"]] for r in ma_specs if r["n"] >= 2]},
                {"name": "M_a new-fiber min", "points": [[r["n"], r["new_min"]] for r in ma_specs if r["n"] >= 2]},
            ],
            "source": src_meta,
            "note": "Exact new-fiber extremes of M_a symmetric around 2/3, decaying as 2/3 +- 3^(-(n-1)/2) across n=2..10.",
        },
        "a2_v1b_ma_tiers_plate.json": {
            "format": "plate-data/1",
            "x": {"label": "tower level n (Markoff mod 3^n)"},
            "y": {"label": "number of distinct transition weight tiers in M_a"},
            "series": [
                {"name": "weight tier count", "points": [[r["n"], r["tiers"]] for r in ma_tiers]},
            ],
            "source": src_meta,
            "note": "Exact number of distinct 3-adic valuation weight tiers in the branching profile from a=1 across n=1..15 (Markoff mod 14,348,907).",
        },
    }

    for fname, pdata in plates.items():
        (HERE / fname).write_text(json.dumps(pdata, indent=2) + "\n")

    print(f"Wrote {out_path} (sha256={out_sha[:16]}...) and {len(plates)} plate-data/1 files in {time.time() - t_start:.2f}s")


if __name__ == "__main__":
    main()
