#!/usr/bin/env python3
"""Card A2-V2 (M99): Listening 37 continuation to census orbits > 1200 at N=27 and N=81.
Pure data-free mathematical listening (0 of 19). Pre-registered in EXPECT_A2_V2.md.
Computes:
  1. Orbit BFS verification + bipartiteness 2-coloring (odd-cycle certificate if non-bipartite).
  2. Full dense spectra (eigvalsh) for all 48 orbits of size <= 3888; sparse Lanczos top/bottom
     k=40 (eigsh, tol=1e-12, residual-checked) + exact integer trace moments Tr(W^m) for
     all 27 orbits of size 10368 and 11664 (plus full eigvalsh per distinct class if <= 6/size).
  3. Value-space check of B2015's rate law 2*sqrt(5 + 4*cos(pi*a/b)) for b | 2N on lambda_2.
  4. Occurrence of -6 vs leaf k mod 3.
  5. Shared-spectrum equivalence classes & exact move-preserving bijection (labelled_iso).
  6. Schema-validated plate-data/1 JSONs checked with origin/main:scripts/figures/plate.py.
"""
import collections
import concurrent.futures
import hashlib
import importlib.util
import json
import math
import os
import pathlib
import subprocess
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def census_all_orbits(N):
    """Exact replica of B2025 census81.py:all_orbits(N) via numpy Union-Find."""
    R = np.arange(N)
    A, B, C = [a.ravel() for a in np.meshgrid(R, R, R, indexing="ij")]
    n = len(A)
    code = lambda a, b, c: (a % N * N + b % N) * N + c % N
    imgs = [
        code(A, C, A * C - B),
        code(C, B, B * C - A),
        code(A, A * B - C, B),
        code(A * B - C, B, A),
    ]
    parent = np.arange(n)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for im in imgs:
        for i in range(n):
            a, b = find(i), find(int(im[i]))
            if a != b:
                parent[a] = b
    roots = np.array([find(i) for i in range(n)])
    out = collections.defaultdict(list)
    for i, r in enumerate(roots):
        out[int(r)].append(i)
    res = []
    for _, mem in out.items():
        i0 = min(mem)
        v = (int(A[i0]), int(B[i0]), int(C[i0]))
        k = (v[0] ** 2 + v[1] ** 2 + v[2] ** 2 - v[0] * v[1] * v[2]) % N
        res.append((len(mem), k, v))
    return sorted(res)


def moves6(N):
    """Exact B2015 six moves (3 inverse pairs: (0,2), (1,3), (4,5))."""
    return [
        lambda v: (v[0], v[2], (v[0] * v[2] - v[1]) % N),
        lambda v: (v[2], v[1], (v[1] * v[2] - v[0]) % N),
        lambda v: (v[0], (v[0] * v[1] - v[2]) % N, v[1]),
        lambda v: ((v[0] * v[1] - v[2]) % N, v[1], v[0]),
        lambda v: (v[1], (v[1] * v[2] - v[0]) % N, v[2]),
        lambda v: ((v[0] * v[2] - v[1]) % N, v[0], v[2]),
    ]


def build_orbit_action(N, seed):
    """BFS from seed under the 6 moves; verifies leaf invariance and bipartiteness."""
    mv = moves6(N)
    k0 = (seed[0] ** 2 + seed[1] ** 2 + seed[2] ** 2 - seed[0] * seed[1] * seed[2]) % N
    pts = [seed]
    idx = {seed: 0}
    color = {0: 0}
    parent = {0: -1}
    odd_cycle_len = None
    head = 0
    while head < len(pts):
        u = pts[head]
        cu = color[head]
        for m in mv:
            w = m(u)
            kw = (w[0] ** 2 + w[1] ** 2 + w[2] ** 2 - w[0] * w[1] * w[2]) % N
            if kw != k0:
                raise RuntimeError(f"Leaf broken: {seed} -> {w}, {k0} vs {kw}")
            if w not in idx:
                j = len(pts)
                idx[w] = j
                pts.append(w)
                color[j] = 1 - cu
                parent[j] = head
            else:
                j = idx[w]
                if color[j] == cu and odd_cycle_len is None:
                    # Trace back to LCA to report an explicit odd-cycle length witness.
                    au = head
                    av = j
                    anc_u = {}
                    du = 0
                    while au != -1:
                        anc_u[au] = du
                        au = parent[au]
                        du += 1
                    dv = 0
                    while av not in anc_u:
                        av = parent[av]
                        dv += 1
                    odd_cycle_len = anc_u[av] + dv + 1
        head += 1

    n = len(pts)
    adj = np.empty((n, 6), dtype=np.int32)
    rows = np.repeat(np.arange(n, dtype=np.int32), 6)
    cols = np.empty(6 * n, dtype=np.int32)
    for i, u in enumerate(pts):
        for j, m in enumerate(mv):
            target = idx[m(u)]
            adj[i, j] = target
            cols[6 * i + j] = target
    W = sp.csr_matrix((np.ones(6 * n, dtype=np.float64), (rows, cols)), shape=(n, n))
    # Verify symmetry and 6-regularity (C0)
    sym_err = float(abs(W - W.T).max())
    row_sums = np.asarray(W.sum(axis=1)).ravel()
    row_err = float(np.max(np.abs(row_sums - 6.0)))
    bip_counts = [sum(1 for c in color.values() if c == 0), sum(1 for c in color.values() if c == 1)]
    return pts, adj, W, {
        "sym_err": sym_err,
        "row_err": row_err,
        "is_bipartite": odd_cycle_len is None,
        "odd_cycle_len_witness": odd_cycle_len,
        "bip_counts": bip_counts if odd_cycle_len is None else None,
    }


def dense_eigvalsh_worker(task):
    """Compute exact full spectrum for size <= 3888 (plus eigsh cross-check for N=27)."""
    oid, N, expected_size, k_leaf, seed, check_eigsh = task
    t0 = time.time()
    pts, adj, W, c0 = build_orbit_action(N, seed)
    assert len(pts) == expected_size, f"Size mismatch {len(pts)} != {expected_size}"
    A = W.toarray()
    ev = np.linalg.eigvalsh(A)
    ev_desc = ev[::-1].copy()
    eigsh_err = None
    if check_eigsh:
        etop, vtop = spla.eigsh(W, k=40, which="LA", tol=1e-12, return_eigenvectors=True)
        ebot, vbot = spla.eigsh(W, k=40, which="SA", tol=1e-12, return_eigenvectors=True)
        etop_s = np.sort(etop)[::-1]
        ebot_s = np.sort(ebot)
        eigsh_err = float(max(
            np.max(np.abs(etop_s - ev_desc[:40])),
            np.max(np.abs(ebot_s - ev[:40])),
        ))
    # Moments via integer sparse matrix (W preserves multigraph multiplicity in W.data)
    W_int = sp.csr_matrix(
        (np.rint(W.data).astype(np.int64), W.indices.copy(), W.indptr.copy()),
        shape=W.shape,
    )
    W2 = W_int @ W_int
    tr2 = int(W2.diagonal().sum())
    tr3 = int(W2.multiply(W_int).sum())
    tr4 = int(W2.multiply(W2).sum())
    ev_hash = hashlib.sha256(
        ",".join(f"{(round(float(x), 8) + 0.0):.8f}" for x in ev).encode()
    ).hexdigest()[:16]
    # Top 40 / bottom 40 hash
    top_bot_hash = hashlib.sha256(
        ",".join(
            f"{(round(float(x), 8) + 0.0):.8f}"
            for x in np.concatenate([ev_desc[:40], ev[:40]])
        ).encode()
    ).hexdigest()[:16]
    return {
        "oid": oid,
        "N": N,
        "size": len(pts),
        "leaf": k_leaf,
        "leaf_mod3": k_leaf % 3,
        "seed": list(seed),
        "mode": "full_eigvalsh",
        "elapsed_s": round(time.time() - t0, 3),
        "c0": c0,
        "eigsh_c1_max_err": eigsh_err,
        "lambda_1": float(ev_desc[0]),
        "lambda_2": float(ev_desc[1]),
        "mult_6": int(np.sum(np.abs(ev - 6.0) < 1e-9)),
        "mult_minus6": int(np.sum(np.abs(ev + 6.0) < 1e-9)),
        "lambda_min": float(ev[0]),
        "top20": [float(x) for x in ev_desc[:20]],
        "bot20": [float(x) for x in ev[:20]],
        "n_above_ramanujan_abs": int(np.sum(np.abs(ev[np.abs(ev) < 6.0 - 1e-9]) > 2 * math.sqrt(5) + 1e-9)),
        "n_above_ramanujan_pos": int(np.sum((ev > 2 * math.sqrt(5) + 1e-9) & (ev < 6.0 - 1e-9))),
        "n_below_ramanujan_neg": int(np.sum((ev < -2 * math.sqrt(5) - 1e-9) & (ev > -6.0 + 1e-9))),
        "max_abs_nontrivial": float(np.max(np.abs(ev[np.abs(ev - 6.0) > 1e-9]))),
        "tr_w2_w3_w4": [tr2, tr3, tr4],
        "spec_hash": ev_hash,
        "top_bot_hash": top_bot_hash,
    }


def sparse_lanczos_worker(task):
    """Sparse Lanczos top-k/bottom-k + exact integer moments Tr(W^2..6) for size > 3888."""
    oid, N, expected_size, k_leaf, seed = task
    t0 = time.time()
    pts, adj, W, c0 = build_orbit_action(N, seed)
    assert len(pts) == expected_size, f"Size mismatch {len(pts)} != {expected_size}"
    k_win = 40
    etop, vtop = spla.eigsh(W, k=k_win, which="LA", tol=1e-12, maxiter=20000, return_eigenvectors=True)
    ebot, vbot = spla.eigsh(W, k=k_win, which="SA", tol=1e-12, maxiter=20000, return_eigenvectors=True)
    # Verify Lanczos residual ||W v - lambda v||_2
    res_top = float(max(np.linalg.norm(W @ vtop[:, i] - etop[i] * vtop[:, i]) for i in range(k_win)))
    res_bot = float(max(np.linalg.norm(W @ vbot[:, i] - ebot[i] * vbot[:, i]) for i in range(k_win)))
    ev_desc = np.sort(etop)[::-1]
    ev_asc = np.sort(ebot)
    # Ensure lambda_2 is actually separated from 6.0 and check we got > 1 eigenvalue inside window
    assert abs(ev_desc[0] - 6.0) < 1e-9, f"Top eigenvalue not 6: {ev_desc[0]}"
    assert ev_desc[1] < 6.0 - 1e-8, f"Mult(6) > 1? lambda_2={ev_desc[1]}"

    W_int = sp.csr_matrix(
        (np.rint(W.data).astype(np.int64), W.indices.copy(), W.indptr.copy()),
        shape=W.shape,
    )
    W2 = W_int @ W_int
    W3 = W2 @ W_int
    tr2 = int(W2.diagonal().sum())
    tr3 = int(W2.multiply(W_int).sum())
    tr4 = int(W2.multiply(W2).sum())
    tr5 = int(W3.multiply(W2).sum())
    tr6 = int(W3.multiply(W3).sum())

    top_bot_hash = hashlib.sha256(
        ",".join(
            f"{(round(float(x), 8) + 0.0):.8f}"
            for x in np.concatenate([ev_desc[:40], ev_asc[:40]])
        ).encode()
        + f"|{tr2},{tr3},{tr4},{tr5},{tr6}".encode()
    ).hexdigest()[:16]

    return {
        "oid": oid,
        "N": N,
        "size": len(pts),
        "leaf": k_leaf,
        "leaf_mod3": k_leaf % 3,
        "seed": list(seed),
        "mode": "sparse_eigsh_k40",
        "elapsed_s": round(time.time() - t0, 3),
        "c0": c0,
        "eigsh_max_res": float(max(res_top, res_bot)),
        "lambda_1": float(ev_desc[0]),
        "lambda_2": float(ev_desc[1]),
        "mult_6": int(np.sum(np.abs(ev_desc - 6.0) < 1e-8)),
        "mult_minus6": int(np.sum(np.abs(ev_asc + 6.0) < 1e-8)),
        "lambda_min": float(ev_asc[0]),
        "top20": [float(x) for x in ev_desc[:20]],
        "bot20": [float(x) for x in ev_asc[:20]],
        "n_above_ramanujan_pos_in_top40": int(np.sum((ev_desc > 2 * math.sqrt(5) + 1e-9) & (ev_desc < 6.0 - 1e-9))),
        "n_below_ramanujan_neg_in_bot40": int(np.sum((ev_asc < -2 * math.sqrt(5) - 1e-9) & (ev_asc > -6.0 + 1e-9))),
        "max_abs_nontrivial_window": float(max(abs(ev_desc[1]), abs(ev_asc[0]))),
        "tr_w2_to_w6": [tr2, tr3, tr4, tr5, tr6],
        "spec_hash": top_bot_hash,
        "top_bot_hash": top_bot_hash,
    }


def ball2_sig(adj, u):
    """Canonical radius-2 labelled-move neighborhood signature of vertex u (lossless for labelled_iso)."""
    local_id = {int(u): 0}
    queue = [int(u)]
    edges = []
    lo = 0
    for _depth in range(2):
        hi = len(queue)
        for qpos in range(lo, hi):
            x = queue[qpos]
            for j in range(6):
                y = int(adj[x, j])
                if y not in local_id:
                    local_id[y] = len(queue)
                    queue.append(y)
                edges.append(local_id[y])
        lo = hi
    return tuple(edges)


def labelled_iso(adjA, adjB):
    """Exact move-preserving bijection phi(adjA[u, j]) == adjB[phi(u), j] using radius-2 signature filter."""
    n = adjA.shape[0]
    if n != adjB.shape[0]:
        return False, None
    sig0 = ball2_sig(adjA, 0)
    cands = [b for b in range(n) if ball2_sig(adjB, b) == sig0]
    if not cands:
        return False, {"reason": "no_ball2_sig_match", "cands_tested": 0}
    for b0 in cands:
        phi = np.full(n, -1, dtype=np.int32)
        used = np.zeros(n, dtype=bool)
        phi[0] = b0
        used[b0] = True
        queue = [0]
        ok = True
        qhead = 0
        while qhead < len(queue) and ok:
            u = queue[qhead]
            qhead += 1
            pu = int(phi[u])
            for j in range(6):
                w = int(adjA[u, j])
                t = int(adjB[pu, j])
                pw = int(phi[w])
                if pw != -1:
                    if pw != t:
                        ok = False
                        break
                else:
                    if used[t]:
                        ok = False
                        break
                    phi[w] = t
                    used[t] = True
                    queue.append(w)
        if ok and len(queue) == n:
            return True, {"b0": int(b0), "cands_tested": len(cands)}
    return False, {"reason": "bfs_mismatch", "cands_tested": len(cands)}


def value_space_candidates(N, max_mult=1):
    cand = {}
    for b in range(1, max_mult * 2 * N + 1):
        if (max_mult * 2 * N) % b:
            continue
        for a in range(0, b + 1):
            if math.gcd(a, b) != 1 and not (a == 0 and b == 1):
                continue
            cand[(a, b)] = 2.0 * math.sqrt(5.0 + 4.0 * math.cos(math.pi * a / b))
    return cand


def wl2_or_degree_diag(W):
    """Exact walk-length distribution profile on vertex pairs (distance-1/2/3/4 weights) for non-iso separation."""
    W2 = W @ W
    diag2 = np.sort(W2.diagonal().astype(np.int64))
    W3 = W2 @ W
    diag3 = np.sort(W3.diagonal().astype(np.int64))
    W4 = W2 @ W2
    diag4 = np.sort(W4.diagonal().astype(np.int64))
    h = hashlib.sha256(
        diag2.tobytes() + diag3.tobytes() + diag4.tobytes()
    ).hexdigest()[:16]
    return h


def validate_plate_json(path):
    """Validate against origin/main:scripts/figures/plate.py without modifying repo."""
    plate_code = subprocess.check_output(
        ["git", "show", "origin/main:scripts/figures/plate.py"], cwd=ROOT
    ).decode("utf-8")
    style_code = subprocess.check_output(
        ["git", "show", "origin/main:scripts/figures/style.py"], cwd=ROOT
    ).decode("utf-8")
    tmp_dir = ROOT / ".git"  # not modifying working tree; load from memory via types
    import types
    sys.dont_write_bytecode = True
    style_mod = types.ModuleType("figures_style")
    exec(compile(style_code, "origin/main:scripts/figures/style.py", "exec"), style_mod.__dict__)
    # Load plate.py cleanly by stubbing STYLE import
    sys.modules["figures_style"] = style_mod
    # Actually plate.py uses importlib.util from HERE / style.py, so let's load into temp /tmp dir cleanly or parse seat_data_problems
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        td_p = pathlib.Path(td)
        (td_p / "scripts" / "figures").mkdir(parents=True)
        (td_p / "scripts" / "figures" / "style.py").write_text(style_code)
        (td_p / "scripts" / "figures" / "plate.py").write_text(plate_code)
        spec = importlib.util.spec_from_file_location("main_plate", td_p / "scripts" / "figures" / "plate.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        data = json.loads(pathlib.Path(path).read_text())
        return mod.seat_data_problems(data)


def main():
    t_start = time.time()
    print("=== Card A2-V2 (M99): Listening 37 > 1200 Continuation ===", flush=True)

    # Verify all_orbits counts match B2025 census81
    small_tasks = []
    large_tasks = []
    census_summary = {}
    oid_counter = 0
    for N in (27, 81):
        orbs = census_all_orbits(N)
        big = [(sz, k, v) for (sz, k, v) in orbs if sz > 1200]
        by_sz = collections.Counter(sz for sz, _, _ in big)
        census_summary[str(N)] = {
            "total_orbits": len(orbs),
            "gt_1200_count": len(big),
            "sizes": dict(sorted(by_sz.items())),
        }
        print(f"N={N}: total={len(orbs)}, >1200={len(big)}, sizes={dict(sorted(by_sz.items()))}", flush=True)
        for sz, k, v in big:
            oid = f"N{N}_s{sz}_k{k}_id{oid_counter}"
            oid_counter += 1
            if sz <= 3888:
                small_tasks.append((oid, N, sz, k, v, N == 27))
            else:
                large_tasks.append((oid, N, sz, k, v))

    # 1. Compute full spectra for all <= 3888 in parallel (8 workers)
    print(f"\n[1] Running full eigvalsh on {len(small_tasks)} orbits (size <= 3888)...", flush=True)
    results = []
    with concurrent.futures.ProcessPoolExecutor(max_workers=8) as ex:
        for res in ex.map(dense_eigvalsh_worker, small_tasks):
            results.append(res)
            if len(results) % 12 == 0 or res["N"] == 27:
                print(
                    f"  done {res['oid']}: lam2={res['lambda_2']:.9f}, lmin={res['lambda_min']:.9f}, "
                    f"bip={res['c0']['is_bipartite']}, c1_err={res['eigsh_c1_max_err']}",
                    flush=True,
                )

    # 2. Compute sparse Lanczos k=40 + exact moments for all > 3888 in parallel (8 workers)
    print(f"\n[2] Running sparse eigsh (k=40 LA/SA) + exact moments on {len(large_tasks)} orbits (10368, 11664)...", flush=True)
    with concurrent.futures.ProcessPoolExecutor(max_workers=8) as ex:
        for res in ex.map(sparse_lanczos_worker, large_tasks):
            results.append(res)
            print(
                f"  done {res['oid']}: lam2={res['lambda_2']:.9f}, lmin={res['lambda_min']:.9f}, "
                f"bip={res['c0']['is_bipartite']}, res={res['eigsh_max_res']:.2e}",
                flush=True,
            )

    # Sort deterministically by (N, size, leaf, seed)
    results.sort(key=lambda r: (r["N"], r["size"], r["leaf"], r["seed"]))

    # Verify C0 and C1 across all 75
    max_sym_err = max(r["c0"]["sym_err"] for r in results)
    max_row_err = max(r["c0"]["row_err"] for r in results)
    min_gap_from_6 = min(6.0 - r["lambda_2"] for r in results)
    c1_errs = [r["eigsh_c1_max_err"] for r in results if r.get("eigsh_c1_max_err") is not None]
    c1_max_err = max(c1_errs)
    eigsh_res_max = max(r["eigsh_max_res"] for r in results if "eigsh_max_res" in r)
    print(
        f"\n[Controls] C0 sym_err={max_sym_err:.1e}, row_err={max_row_err:.1e}, min(6-lam2)={min_gap_from_6:.6f} | "
        f"C1 N=27 eigvalsh-eigsh max_err={c1_max_err:.2e} | Lanczos max_res={eigsh_res_max:.2e}",
        flush=True,
    )

    # 3. Value-space P1 check
    print("\n[3] Testing B2015 rate law in value space (2*sqrt(5 + 4*cos(pi*a/b)))...", flush=True)
    p1_summary = {}
    for N in (27, 81):
        cand_2N = value_space_candidates(N, max_mult=1)
        cand_6N = value_space_candidates(N, max_mult=3)
        sub = [r for r in results if r["N"] == N]
        under2 = [r for r in sub if r["lambda_2"] < 2.0 - 1e-9]
        app = [r for r in sub if r["lambda_2"] >= 2.0 - 1e-9]
        hits_2N = []
        fails_2N = []
        theta_counts = collections.Counter()
        for r in app:
            m2N = [(ab, v) for ab, v in cand_2N.items() if abs(v - r["lambda_2"]) < 1e-9]
            if m2N:
                best_ab, best_v = min(m2N, key=lambda x: (x[0][1], x[0][0]))
                err = abs(best_v - r["lambda_2"])
                hits_2N.append((r["oid"], best_ab, err))
                theta_counts[f"{best_ab[0]}/{best_ab[1]}"] += 1
                r["p1_fit_2N"] = f"{best_ab[0]}/{best_ab[1]}"
                r["p1_err_2N"] = err
            else:
                m6N = [(ab, v) for ab, v in cand_6N.items() if abs(v - r["lambda_2"]) < 1e-9]
                closest_2N = min(cand_2N.items(), key=lambda x: abs(x[1] - r["lambda_2"]))
                fails_2N.append({
                    "oid": r["oid"], "size": r["size"], "leaf": r["leaf"],
                    "lambda_2": r["lambda_2"],
                    "closest_2N": f"{closest_2N[0][0]}/{closest_2N[0][1]}",
                    "closest_2N_err": abs(closest_2N[1] - r["lambda_2"]),
                    "hit_6N": [f"{ab[0]}/{ab[1]}" for ab, _ in m6N] if m6N else None,
                })
                r["p1_fit_2N"] = None
                r["p1_err_2N"] = abs(closest_2N[1] - r["lambda_2"])
        p1_summary[str(N)] = {
            "total": len(sub),
            "under2": len(under2),
            "applicable": len(app),
            "fit_2N": len(hits_2N),
            "fail_2N": len(fails_2N),
            "theta_over_pi_counts": dict(sorted(theta_counts.items(), key=lambda kv: -kv[1])),
            "failures_2N": fails_2N,
        }
        print(
            f"  N={N}: applicable={len(app)}, under2={len(under2)}, fit(b|2N)={len(hits_2N)}, "
            f"fail(b|2N)={len(fails_2N)}, angles={dict(theta_counts)}",
            flush=True,
        )
        if fails_2N:
            print(f"    sample failure: {fails_2N[:3]}", flush=True)

    # 4. -6 (bipartite) vs leaf mod 3
    bip_table = collections.Counter()
    for r in results:
        bip_table[(r["N"], r["size"], r["leaf_mod3"], r["c0"]["is_bipartite"], r["mult_minus6"] > 0)] += 1
    print("\n[4] Bipartiteness & -6 vs leaf mod 3:", flush=True)
    for k, cnt in sorted(bip_table.items()):
        print(f"  (N={k[0]}, size={k[1]}, leaf_mod3={k[2]}, bipartite={k[3]}, has_minus6={k[4]}): {cnt} orbits", flush=True)

    # 5. Isospectral classes & move-preserving bijection (labelled_iso) + unlabelled check
    print("\n[5] Grouping shared-spectrum classes & testing move-preserving bijection...", flush=True)
    classes = collections.defaultdict(list)
    for r in results:
        classes[(r["N"], r["size"], r["spec_hash"])].append(r)

    iso_class_reports = []
    # Cache actions by oid for pairwise iso checks within classes
    action_cache = {}
    def get_action(r):
        if r["oid"] not in action_cache:
            _, adj, W, _ = build_orbit_action(r["N"], tuple(r["seed"]))
            action_cache[r["oid"]] = (adj, W)
        return action_cache[r["oid"]]

    for (N, sz, sh), members in sorted(classes.items(), key=lambda kv: (kv[0][0], kv[0][1], -len(kv[1]), kv[1][0]["leaf"])):
        leaves = sorted(set(m["leaf"] for m in members))
        crosses_leaves = len(leaves) > 1
        rep = members[0]
        labelled_results = []
        if len(members) > 1:
            adj_rep, W_rep = get_action(rep)
            for m in members[1:]:
                adj_m, W_m = get_action(m)
                ok_lab, info_lab = labelled_iso(adj_rep, adj_m)
                wl_eq = None
                if not ok_lab:
                    wl_eq = (wl2_or_degree_diag(W_rep) == wl2_or_degree_diag(W_m))
                labelled_results.append({
                    "oid": m["oid"],
                    "leaf": m["leaf"],
                    "same_leaf_as_rep": m["leaf"] == rep["leaf"],
                    "labelled_iso_to_rep": ok_lab,
                    "detail": info_lab,
                    "walk_diag_234_match_if_not_labelled": wl_eq,
                })
        n_lab_ok = sum(1 for x in labelled_results if x["labelled_iso_to_rep"])
        n_lab_fail = sum(1 for x in labelled_results if not x["labelled_iso_to_rep"])
        entry = {
            "N": N,
            "size": sz,
            "spec_hash": sh,
            "mode": rep["mode"],
            "n_orbits": len(members),
            "n_leaves": len(leaves),
            "leaves": leaves,
            "crosses_leaves": crosses_leaves,
            "rep_oid": rep["oid"],
            "rep_leaf": rep["leaf"],
            "rep_seed": rep["seed"],
            "lambda_2": rep["lambda_2"],
            "gap": 6.0 - rep["lambda_2"],
            "lambda_min": rep["lambda_min"],
            "is_bipartite": rep["c0"]["is_bipartite"],
            "p1_fit_2N": rep.get("p1_fit_2N"),
            "p1_err_2N": rep.get("p1_err_2N"),
            "n_pairs_tested_vs_rep": len(labelled_results),
            "labelled_iso_true": n_lab_ok,
            "labelled_iso_false": n_lab_fail,
            "member_details": labelled_results,
        }
        iso_class_reports.append(entry)
        print(
            f"  Class N={N} size={sz} hash={sh[:8]}: {len(members)} orbs across leaves {leaves} | "
            f"lam2={rep['lambda_2']:.9f} (P1={rep.get('p1_fit_2N')}), lmin={rep['lambda_min']:.9f} | "
            f"labelled_iso={n_lab_ok}/{len(labelled_results)}",
            flush=True,
        )

    # 6. Optional full dense eigvalsh on one representative per distinct class at 10368 and 11664 if <= 6 total
    large_classes = [c for c in iso_class_reports if c["size"] > 3888]
    print(f"\n[6] Distinct spectral classes at 10368/11664: {len(large_classes)}", flush=True)
    full_large_class_spectra = []
    if len(large_classes) <= 6:
        print(f"  <= 6 classes! Running full dense eigvalsh on {len(large_classes)} representative(s)...", flush=True)
        for c in large_classes:
            t_cls = time.time()
            _, adj_rep, W_rep, _ = build_orbit_action(c["N"], tuple(c["rep_seed"]))
            ev = np.linalg.eigvalsh(W_rep.toarray())
            ev_desc = ev[::-1]
            nontriv = ev[np.abs(ev - 6.0) > 1e-9]
            max_abs_nt = float(np.max(np.abs(nontriv)))
            n_above_ram = int(np.sum(np.abs(nontriv) > 2 * math.sqrt(5) + 1e-9))
            n_pos_ram = int(np.sum(nontriv > 2 * math.sqrt(5) + 1e-9))
            n_neg_ram = int(np.sum(nontriv < -2 * math.sqrt(5) - 1e-9))
            full_hash = hashlib.sha256(
                ",".join(f"{(round(float(x), 8) + 0.0):.8f}" for x in ev).encode()
            ).hexdigest()[:16]
            rec = {
                "N": c["N"], "size": c["size"], "rep_oid": c["rep_oid"],
                "n_orbits_in_labelled_class": c["n_orbits"],
                "elapsed_s": round(time.time() - t_cls, 2),
                "full_spec_hash": full_hash,
                "lambda_2": float(ev_desc[1]),
                "lambda_min": float(ev[0]),
                "max_abs_nontrivial": max_abs_nt,
                "n_above_ramanujan_abs": n_above_ram,
                "n_pos_above_ramanujan": n_pos_ram,
                "n_neg_below_minus_ramanujan": n_neg_ram,
                "mult_0": int(np.sum(np.abs(ev) < 1e-9)),
            }
            full_large_class_spectra.append(rec)
            print(
                f"  Full large rep {c['rep_oid']}: {rec['elapsed_s']}s, full_hash={full_hash}, "
                f"max|nt|={max_abs_nt:.9f}, >2sqrt(5) count={n_above_ram} (+:{n_pos_ram}, -:{n_neg_ram})",
                flush=True,
            )

    # Ramanujan summary across all orbits / large reps
    ram_bound = 2.0 * math.sqrt(5.0)
    max_nontriv_overall = max(
        max(abs(r["lambda_2"]), abs(r["lambda_min"])) for r in results
    )

    # Write output JSON
    out_payload = {
        "card": "A2-V2",
        "directive": "M99",
        "seat": "agy-002",
        "data_free": True,
        "claim_of_19": "0 of 19",
        "census_summary": census_summary,
        "controls": {
            "C0_max_sym_err": max_sym_err,
            "C0_max_row_err": max_row_err,
            "C0_min_gap_from_6": min_gap_from_6,
            "C1_N27_eigvalsh_vs_eigsh_max_err": c1_max_err,
            "Lanczos_max_residual_norm": eigsh_res_max,
        },
        "ramanujan_bound_6reg": ram_bound,
        "max_abs_nontrivial_across_all_75": max_nontriv_overall,
        "p1_value_space_summary": p1_summary,
        "bipartite_and_minus6_by_group": [
            {
                "N": k[0], "size": k[1], "leaf_mod3": k[2],
                "is_bipartite": k[3], "has_minus6": k[4], "count": cnt,
            }
            for k, cnt in sorted(bip_table.items())
        ],
        "isospectral_classes": iso_class_reports,
        "full_spectra_large_class_reps": full_large_class_spectra,
        "orbits": results,
        "total_elapsed_s": round(time.time() - t_start, 2),
    }
    out_path = HERE / "a2_v2_out.json"
    out_path.write_text(json.dumps(out_payload, indent=1) + "\n")

    # Generate 2 schema-validated plate-data/1 JSON files
    # Plate 1: Spectral extremes vs orbit size (6 series)
    plate1 = {
        "format": "plate-data/1",
        "x": {"label": "Orbit size |O|"},
        "y": {"label": "Extreme non-trivial eigenvalue magnitude (lambda_2 or |lambda_min|)"},
        "series": [],
        "source": {
            "seat": "agy-002",
            "script": "relays/a2_v2_listening37_large/a2_v2_large_orbits.py",
            "report": "relays/a2_v2_listening37_large/REPORT_A2_V2.md",
        },
        "note": "Listening 37 >1200 census (75 orbits at N=27 and N=81); Ramanujan bound 2*sqrt(5)=4.472136; 0 of 19.",
    }
    groups_p1 = [
        ("N=27 lambda_2 (k=2 mod 3)", 27, 2, "lambda_2"),
        ("N=81 lambda_2 (k=1 mod 3)", 81, 1, "lambda_2"),
        ("N=81 lambda_2 (k=2 mod 3)", 81, 2, "lambda_2"),
        ("N=27 |lambda_min| (k=2 mod 3)", 27, 2, "abs_lmin"),
        ("N=81 |lambda_min| (k=1 mod 3)", 81, 1, "abs_lmin"),
        ("N=81 |lambda_min| (k=2 mod 3)", 81, 2, "abs_lmin"),
    ]
    for name, N_f, m3, metric in groups_p1:
        pts_p1 = [
            [r["size"], round(r["lambda_2"] if metric == "lambda_2" else abs(r["lambda_min"]), 9)]
            for r in results if r["N"] == N_f and r["leaf_mod3"] == m3
        ]
        if pts_p1:
            plate1["series"].append({"name": name, "points": pts_p1})

    p1_path = HERE / "a2_v2_spectral_extremes_plate.json"
    p1_path.write_text(json.dumps(plate1, indent=1) + "\n")

    # Plate 2: Spectral gap (6 - lambda_2) vs leaf k mod N across the 6 (N, size) strata
    plate2 = {
        "format": "plate-data/1",
        "x": {"label": "Leaf k = x^2 + y^2 + z^2 - xyz mod N"},
        "y": {"label": "Spectral gap (6 - lambda_2)"},
        "series": [],
        "source": {
            "seat": "agy-002",
            "script": "relays/a2_v2_listening37_large/a2_v2_large_orbits.py",
            "report": "relays/a2_v2_listening37_large/REPORT_A2_V2.md",
        },
        "note": "Six-move spectral gap 6 - lambda_2 by leaf across all 6 large-orbit size strata (0 of 19).",
    }
    strata = sorted(set((r["N"], r["size"]) for r in results))
    for N_f, sz_f in strata:
        pts_p2 = [
            [r["leaf"], round(6.0 - r["lambda_2"], 9)]
            for r in results if r["N"] == N_f and r["size"] == sz_f
        ]
        plate2["series"].append({"name": f"N={N_f} |O|={sz_f}", "points": pts_p2})

    p2_path = HERE / "a2_v2_gap_vs_leaf_plate.json"
    p2_path.write_text(json.dumps(plate2, indent=1) + "\n")

    for pp in (p1_path, p2_path):
        probs = validate_plate_json(pp)
        print(f"Plate check {pp.name}: problems={probs}", flush=True)
        assert probs == [], f"Plate schema validation failed: {probs}"

    print(f"\nDONE in {out_payload['total_elapsed_s']}s. Output -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
