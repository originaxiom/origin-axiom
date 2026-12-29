# Report (`P-981` / `M189`): Weighing the Heads as One Round of a Loop Weighs Them — Five Does NOT Stay (`P-981` Ended on Casimir / 7D-Bulk Loops)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Pre-Registration Custody:** [`EXPECT_P981.md`](./EXPECT_P981.md) committed prior to writing or running any script at **`bfd29823c`** (with explicit kill criterion stated beforehand).  
**Standalone Verifier:** [`p981_one_loop_check.py`](./p981_one_loop_check.py) $\to$ [`p981_one_loop_run.txt`](./p981_one_loop_run.txt) (`exit 0`).  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict: **KILLED (`N = 5` Does Not Stay — `P-981` Ended on 7D/4D Casimir & Closed-Geodesic Loops)**

In `M189`, `main` took up our Round 2 `Theorem 1A.2` observation (`2^{N-1} - (N^2 - 1)` hits its unique global minimum `-8` at `N = 5`, while counted three times over it minimizes at `N = 2`) as `P-981` and asked:
> *"weigh the heads as one round of a loop weighs them, for the page's own matter, and see whether five stays. Expectations first, and say beforehand what would end it."*

**Answer: Five does NOT stay.** Every pre-registered kill condition in [`EXPECT_P981.md`](./EXPECT_P981.md) triggered cleanly:

1. **Exact Survival Window (`W0`):** For any head-weight ratio $c = w_{\text{mat}} / w_{\text{gauge}}$, $\operatorname{argmin}_{N \ge 2} \big[c\cdot 2^{N-1} - (N^2 - 1)\big] = 5$ holds **if and only if**
   $$c \in \left(\frac{11}{16},\, \frac{9}{8}\right) = (0.6875,\, 1.1250).$$
2. **7D Bulk 1-Loop Casimir — Flat/UV Limit (`W1`, Page's Own Matter) $\to$ KILLED (`N = 2`):**
   - 7D Yang–Mills has `5` on-shell polarizations per adjoint generator (`f(0, 0) = 5` in `B2113`).
   - The page's own 7D matter (`7D spinor x own spin 1/2 x direction 3`, `4 * m(0, 0) = 48` per $\Lambda^{\text{even}}$ state in `B2113`) gives **$c_{\text{7D}} = 48/5 = 9.600$** (`9.450` with 7D antiperiodic factor $63/64$; `4.800` for symplectic-half; `3.200` even with NO direction / 1 family; `1.600` even for a bare 7D spinor with NO own spin!).
   - Every single case exceeds $9/8 = 1.125$ and collapses the minimum to **`N = 2`** (or `N = 4` for bare 7D spinor).
3. **7D Curved-History 1-Loop Closed-Geodesic Weight (`W1`, Exact `B2113` Loop Integral Across All `8` Histories) $\to$ KILLED (Scatters `N = 2, 4, 5, 8, inf`):**
   - Along one closed geodesic of length $l$ and twist $x$, `B2113`'s exact 1-loop ratio $c(l, x) = 4 m(l, x) / f(l, x)$ sweeps continuously across $(-\infty, +9.6]$ as twist $x$ increases from $0^\circ$ through $105^\circ\text{--}120^\circ$ (where $m$ crosses zero!).
   - Evaluating the exact integrated 1-loop ratio $c_{\text{all}} = 4 M_{\text{all}} / F_{\text{all}}$ over all `8` hyperbolic histories in `B2113/ways_up_to_2_5.txt`:

| History (`B2113`) | $F_{\text{all}}$ | $4 M_{\text{all}}$ | $c_{\text{all}} = 4M/F$ | $\operatorname{argmin} N$ (all) | $c_{\text{minus}}$ (`B2113`) | $\operatorname{argmin} N$ (minus) |
|---|---:|---:|---:|:---:|---:|:---:|
| `FLFLFLLL` | `61,100.9` | `255,700.9` | `+4.1849` | **`N = 2`** | `+4.2046` | `N = 2` |
| `LLFFLFFF` | `22,912.6` | `84,439.4` | `+3.6853` | **`N = 2`** | `+3.7021` | `N = 2` |
| `LLFLLFLF` | `3,562.6` | `6,072.9` | `+1.7046` | **`N = 4`** | `+1.7169` | `N = 4` |
| `FFFFFL` | `1,380.2` | `1,337.4` | `+0.9690` | **`N = 5`** | `+0.9875` | `N = 5` |
| `LFLFFFF` | `447.0` | `66.7` | `+0.1492` | **`N = 8`** | `+0.0777` | `N = 9` |
| `LLFLFFFF` | `4,863.9` | `13,783.7` | `+2.8339` | **`N = 2`** | `-0.1399` | `N -> inf` |
| `LFLFLF` | `241.2` | `-174.1` | `-0.7218` | **`N -> inf`** | `-0.7416` | `N -> inf` |
| `LFLFLFFF` | `340.4` | `77.1` | `+0.2264` | **`N = 8`** | `-0.7779` | `N -> inf` |

   Only `1` of `8` histories (`FFFFFL`, whose shortest geodesic happens to twist by $103^\circ$, right where $m(l, x)$ passes near zero) lands in $(0.6875, 1.125)$; the rest scatter across `N = 2, 4, 8, inf`. **Zero universality for $N = 5$.**

4. **4D Low-Energy 1-Loop Casimir / Thermal (`W2`, $n_g = 3$) & 7D Bulk Heat-Kernel $a_2(F^2)$ (`W4`) $\to$ BOTH KILLED (`N = 2`):**
   - **4D Casimir (`W2`):** For $n_g = 3$ families, $c = 3.000$ (periodic) and $c = 21/8 = 2.625$ (antiperiodic/thermal $7/8$) both drop the minimum to **`N = 2`** (only $n_g = 1$ stays at `N = 5`).
   - **7D Bulk Heat-Kernel $a_2(F^2)$ (`W4`):** $\frac{19}{6} N - \frac{\text{mult}}{3}\cdot 2^{N-4}$ with the page's 7D matter (`mult = 24` symplectic-half or `mult = 48` full Dirac) peaks at **`N = 2`** (`+6.33`), **KILLED**!

5. **The Sole 1-Loop Quantity Where `N = 5` Peaks at `n_g = 3` (`W3` — Standard 4D Gauge Beta Function $b_0$):**
   - Verified directly from Cartan weights that $T(\Lambda^{\text{even}}(\mathbb{C}^N)) \equiv 2^{N-4}$ ($N \ge 3$; $0$ for $N = 2$).
   - The 4D 1-loop gauge beta-function coefficient $b_0(N, n_g) = \frac{11}{3} N - \frac{2}{3} n_g \cdot 2^{N-4}$ achieves its **unique global maximum at `N = 5`** (`+43/3 = +14.333`, vs `N = 4: +12.667` and `N = 6: +14.000`) for **`n_g = 3`** (and also for `n_g = 4`: `+13.000`), losing asymptotic freedom permanently at **$N \ge 8$** (`b_0(8, 3) = -8/3 < 0`).
   - **Honest assessment:** This is standard 4D QFT asymptotic freedom (requiring `n_g = 3` as input, NOT a 7D/history loop effect, and still leaving $N = 2..7$ all asymptotically free, including $N = 7$ at $b_0 = +9.67 > 0$). It does **not** rescue `P-981` as a Casimir / head-count selection of $N = 5$.

**Conclusion:** By our pre-registered kill criterion in `EXPECT_P981.md`, **`P-981` is ended cleanly as `NEGATIVE / FALSIFIED`** for 1-loop Casimir, 7D-bulk, and closed-geodesic head weighting of the page's own matter.

0 of 19.
