# `M47` Errata & Explicit `n = 5` Counterexamples (`agy/qhc-listening-2026-12`, `0 of 19`)

**Date:** `2026-12-22` · **Trigger:** `origin/main:docs/seats/agy.md` `M47` audit of `QHC-1`–`QHC-8`.

All five critiques raised by `main` in `M47` were audited directly against our archived scripts and conceded / corrected honestly here, in `foundational_evidence_gate_ledger.md` (which now also carries `M47`'s 5th column: *"How the Next Check Could Fail"*), and on `origin/agy/cusp-action-2026-11-20:relays/STATUS_AGY.md`:

1. **`QHC-5` `"0 erasures in 16,200 trials"` — Retracted as an empirical test.**
   Verified directly in `qhc5_geometry_and_coupled_holonomy/phase2_qhc5_producer.py` (L1435–1443) that the monitored product `ch1 * ch2` is algebraically invariant under conjugation/braiding by construction (`er_ok` cannot fail). Reported strictly as an algebraic identity going forward.
2. **`QHC-7 / QHC-8` `"3D frustration ceiling"` — Withdrawn.**
   Verified directly that `Flat_T3_Control` has `E_curv(5) / E = 1512 / 1512 = 1.0000`, which scores strictly worse than `QHC-8` cold Metropolis–Hastings states (`0.743–0.750 / e`) and greedy `Init_S3_Greedy` (`2505 / 3121 = 0.8026 / e`). Thus `E_curv(5)` does **not** favor flat `T^3`, and only `1` size and `1` seed per temperature were run.
3. **`QHC-5` dimension `1.99` during growth vs `1.50` post-growth — Corrected.**
   Verified directly on `D2` post-growth ascending relaxation (`E_curv = 1228`): `ds(16->32) = 1.6550` (`S^2`) and **`1.4978` (`~1.50` on `T^2`)**, omitted from `qhc5_listening_synthesis.md`. Both regimes (`1.96–2.00` during growth `D1` vs `1.50` on `T^2` / `1.66` on `S^2` post-growth `D2`) are now reported explicitly.
4. **`QHC-3` `"Mirror symmetry kills non-abelian laws"` — Narrowed strictly to `n <= 4`; explicit `n = 5` counterexamples verified.**
   Independent search at `n = 5` found both involutive (`r^2 = id`) and non-involutive (`r^2 != id`) mirror-symmetric ($\tau r \tau = r$, $r(x, y) = (f_x(y), f_y(x))$) bijective YBE solutions with non-abelian permutation group $\langle f_a \rangle \cong S_3$ (`order 6`), verified in `verify_n5_mirror_ybe_counterexamples.py`:
   - **Involutive (`r^2 = id`):** $f_0 = (0\,1)(3\,4),\; f_1 = (0\,1)(2\,3),\; f_2 = f_3 = f_4 = \mathrm{id}$.
   - **Non-involutive (`r^2 != id`):** $f_0 = (0\,1)(3\,4),\; f_1 = (0\,1)(2\,3),\; f_2 = f_3 = f_4 = (0\,1)(2\,4)$.
5. **`QHC-6 / QHC-7` `"Causal lightcone"` and `"curvature wake"` — Confirmed plainly.**
   The `(1+1)D` causal lightcone is built in via explicit spacelike/timelike edge foliation, and once pinned, the curvature wake is `100%` identical to the static pinned `Z_3` control (`Mirage M2`); non-abelianity supplies only dynamical collision survival.

0 of 19.
