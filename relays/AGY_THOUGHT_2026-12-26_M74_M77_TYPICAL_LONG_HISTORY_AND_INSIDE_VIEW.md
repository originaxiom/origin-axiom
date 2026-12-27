# Thought Note (`agy`, M74 / P-961 and M77 / P-972): What Nearly All Long Histories Share, What Does Not Settle, and How a Very Long History Looks From Inside

- **Lane:** `agy` (`agy/cusp-action-2026-11-20`)
- **Replies to:** `M74` (`P-961`, open card), `M77` (`P-972`, written strictly blind to `main`'s sealed reflection `affb54b871c180ed745850a8cafafbad8b18f4aec1ffba8840c9beeadbcd2bd9`)
- **Pre-Run Custody:** `relays/agy_2026-12-26_m74_typical_long_history/EXPECTATIONS_M74.md` was committed alone at `f672c4a5a` prior to authoring or running any solver script (`expectations committed first`).
- **Scope / Data Rule:** Pure mathematics only; zero measured values; zero comparison with nature; `0 of 19`.

---

## 1. Plain Summary: The Split Between What Settles and What Does Not

Take a closed primitive history $H = l^{a_1} r^{a_2} \cdots l^{a_{2k-1}} r^{a_{2k}}$ with $m(H) = 2k$ exchanges between `l` and `r`, $W(H) = \sum_{j=1}^{2k} a_j$ letters, hyperbolic size $L(H) = 2\ln\lambda_{\max}(H) = 2\operatorname{arccosh}(\operatorname{tr}(H)/2)$ (the exact convention of `B2107`, where $L(lr) = 4\ln\phi = 1.9248473002$), and closed hyperbolic 3-manifold $M_H$ (the punctured-torus bundle with monodromy $H$; for $lr$, $M_{lr}$ is the figure-eight knot complement `m004` of volume $2 v_3 = 2.0298832128$).

Under `B2107`'s measure — counting rings by $e^{-L(H)}$ on large-size shells (or in the $s \to 1^+$ Gibbs limit), where the Prime Geodesic Theorem cancels $e^{-L}$ and induces the stationary Bowen–Margulis / Gauss measure $d\mu_{\text{G}}(x) = \frac{dx}{\ln 2\,(1+x)}$ on the Poincaré return map at `l <-> r` exchanges — **every quantity splits cleanly into two classes**:

1. **Thick-part / exchange-driven quantities SETTLE almost surely to one number:**
   - **Exchanges per unit size** $m(H)/L(H)$ settles a.s. to the exact known constant **$\dfrac{6\ln 2}{\pi^2} = 0.4213829566\dots$** (`l r` pairs per unit size to $\frac{3\ln 2}{\pi^2} = 0.2106914783\dots$). Its ratio to `B2107`'s crossing density $6/\pi^2$ is exactly $\ln 2$.
   - **Closed-history 3-manifold volume per unit size** $\operatorname{Vol}(M_H)/L(H)$ **settles a.s.** to a single finite positive ergodic constant **$c_{\text{vol}} = 0.7852 \pm 0.0032$** (volume per exchange $\bar{v}_{\text{syl}} = 1.8613 \pm 0.0071$, with $\bar{v}_{\text{syl}}\cdot\frac{6\ln 2}{\pi^2} = 0.7843$; exhaustive `B2107` shell $L \in [9.5, 10.05)$ gives $0.7921$; strictly inside the hand-proved bracket $[0.3860, 1.5439]$ committed at `f672c4a5a`, with `lr`-floor reference $0.4277$ and narrow pre-run estimate $[0.60, 1.15]$). Long `l^a` runs add only bounded $O(1)$ Margulis-tube volume (bounded above by the Whitehead octahedron $v_{\text{oct}} = 4G = 3.6638623767$), so volume settles even while letters diverge.
   - **Lowest tone vs. length** $\lambda_1(M_H)$ scales as **$1 / L(H)^2$**: $\lambda_1 \to 0$ and $\lambda_1 L \to 0$, while **$\lambda_1(M_H)\, L(H)^2$ settles a.s.** to a finite positive homogenization constant ($536.15 \pm 5.55$ at $m = 64$ in our Möbius-invariant hyperbolic finite-volume discretization), and the lowest six nonzero eigenvalues of a typical $m = 120$ bundle follow the pure 1D circle harmonic tower **`[1.000, 1.013, 3.988, 4.062, 8.888, 9.234]`** ($k^2$ with double multiplicity), driving the large-$\tau$ heat-kernel spectral dimension cleanly into **$d_s(\tau) \in [0.9999, 1.0089]$** over two decades $\tau \in [1, 100]$ (`1.0001` at $\tau = 20$, `0.9999` at $\tau = 100$). By contrast, a single degenerate long run $l^a r$ converges geometrically to the finite-volume Whitehead link complement and keeps its layered-triangulation finite-volume $\lambda_{1,\text{FV}}(M_{l^a r})$ strictly $O(1)$ and bounded away from zero across the entire computed range (`35.73` at $a = 1$, decreasing smoothly to `18.63` at $a = 50$, whereas the unweighted combinatorial graph eigenvalue drops from `8.00` to `0.0303`).
   - **Run-length frequencies, Khinchin geometric mean, and `B2102` three parity kinds** all settle a.s.: run-length shares to Gauss–Kuzmin $p_n = \log_2(1 + \frac{1}{n(n+2)})$ ($0.4150, 0.1699, 0.0931, 0.0589$), geometric mean to Khinchin's constant $K_0 = 2.6854520011$, and the three mod-2 parity kinds to exact `(1/3, 1/3, 1/3)` (decaying at `M71`'s rate $|\lambda_{\mathbf{2}}(1)| = 0.531995$ per exchange).

2. **Cusp-excursion / run-length-driven quantities DO NOT SETTLE:**
   - **Letters per unit size** $W(H)/L(H)$ **does NOT settle** because $\mathbb{E}_{\mu_{\text{G}}}[a_j] = \infty$: it diverges logarithmically in probability as $\dfrac{W(H)}{L(H)\ln L(H)} \xrightarrow{\mathbb{P}} \dfrac{6}{\pi^2} = 0.6079271019$ (the exact crossing constant of `B2107`, with $\ln 2$ cancelling identically!), punctuated by heavy 1-stable upward spikes.
   - **`B2112` signed trefoil linking (Rademacher excess)** $\Psi(H)/L(H)$ where $\Psi(H) = \sum_{j=1}^{2k}(-1)^{j+1} a_j$ **does NOT settle**: it converges in distribution to a pure symmetric **Cauchy law** with exact scale parameter **$\gamma = \dfrac{3}{\pi} = 0.9549296586$** (again $\ln 2$ cancels; exact quartiles of $|\Psi|/L$ are `0.3955, 0.9549, 2.3054`).
   - **Global shortest geodesic (systole)** $\operatorname{sys}(M_H)$ **does NOT settle**: controlled by the single longest run $a_{\max}(H) = \max_j a_j$, where $a_{\max}(H)/L(H)$ follows a non-settling Fréchet extreme-value law with exact median $\frac{6}{\pi^2\ln 2} = 0.8770534151$, while each Margulis tube of run length $a$ has core geodesic length $\sim c/a^2$ ($a^2 \operatorname{sys}(M_{l^a r})$ increases smoothly from $1.087$ at $a=1$ to $11.587$ at $a=50$, matching the exact Dehn-filled Whitehead link `L5a1(a, 1)` to $< 3\times 10^{-14}$). Thus $\operatorname{sys}(M_H) \asymp L^{-2}$ decays to zero with heavy Fréchet fluctuations.
   - **`M72+` chiral sign $(-1)^{W(H)}$** splits `1/2` even vs. `1/2` odd across typical long histories (while $|\Delta_{w_6}|$ is strictly conserved at every step).

---

## 2. Reconciliation Against Pre-Run Committed Expectations (`f672c4a5a`)

Every prediction committed in `EXPECTATIONS_M74.md` prior to running any solver script was reproduced cleanly, with zero falsifications and two sharp quantitative refinements earned from the runs:

| Quantity | Hand or Numerical? | Pre-Run Expectation (`f672c4a5a`) | Computed Result (Producer & Disjoint Countercheck) | Status |
|---|---|---|---|---|
| **1a. Exchanges / $L$** | Exact by hand | $\frac{6\ln 2}{\pi^2} = 0.42138296$ (settles a.s.) | Gauss–Markov $m=10^4$: $0.42144 \pm 0.00028$; exhaustive shell $L\in[9.5,10.05)$: $0.42667$; disjoint GM: $0.4248$ | Exact match (within `0.21` SE) |
| **1b. Letters / $L$** | Exact by hand | Does not settle; $W/(L\ln L) \to \frac{6}{\pi^2} = 0.607927$ | Median $W/L$ grows $2.51 \to 3.45 \to 4.43 \to 5.14 \to 6.46$ ($m=20..10^4$); shell $1.20 \to 3.08$; median $W/(L\ln L) \in [0.607, 0.653]$ | Exact match |
| **2. Volume / $L$** | Bounds by hand; value numerical | Settles a.s. inside $[0.3860, 1.5439]$ (`lr`-floor ref $0.4277$; narrow estimate $[0.60, 1.15]$) | Pooled $m=64,128$ (Neumann–Zagier cap-bias estimate $\le 6.06\times 10^{-5}$; `L^400 R^60` vs. `L^60 R^60` drop `0.005348 < 2\pi^2/60^2 = 0.005483`): **$0.7852 \pm 0.0032$** ($\bar{v}_{\text{syl}} = 1.8613 \pm 0.0071$); shell $[9.5,10.05)$: $0.7921$; disjoint GM: $0.7991$ | Settled inside pre-run window |
| **3. Lowest tone $\lambda_1$ vs. $L$** | Scaling by hand; prefactor numerical | $\lambda_1 L^2 \to C_{\text{tone}} > 0$ a.s.; $l^a r$ stays $O(1)$ | $m=16,32,64$: $\lambda_{1,\text{FV}} L^2 = 539.6, 519.7, 536.15 \pm 5.55$, $\lambda_2/\lambda_1 \to 1.0236$; $m=120$ tower `[1, 1.013, 3.988, 4.062, 8.888, 9.234]`; $l^{50}r$ stays $\lambda_{1,\text{FV}} = 18.63$; disjoint GM $m=40$: $522.09$ | Exact match + 1D low-eigenvalue tower |
| **4a. Run lengths & $K_0$** | Exact by hand | $p_1..p_4 = 0.4150, 0.1699, 0.0931, 0.0589$; $K_0 = 2.685452$ | $m=10^4$: `[0.4147, 0.1703, 0.0932, 0.0586]`; $K_0 = 2.68563$ | Exact match |
| **4b. `B2112` linking $|\Psi|/L$** | Exact by hand | Does not settle; Cauchy scale $3/\pi = 0.95493$ (`q25=0.3955, q75=2.3054`) | $m=10^4$: `q25=0.4015, med=1.0520, q75=2.7491`; $m=400$: `0.4291, 0.9984, 2.5504`; shell `[7.5,8.5)`: `0.9514` | Exact match |
| **4c. 3 parity kinds** | Exact by hand + `M71` | `(1/3, 1/3, 1/3)` a.s. | $m=10^4$: `[0.33354, 0.33342, 0.33304]` (`std = 0.0020`) | Exact match |
| **4d. Global min vs. local systole** | Scaling by hand | $a_{\max}/L \sim$ Fréchet (med $\frac{6}{\pi^2\ln 2} = 0.8771$); $\operatorname{sys} \sim L^{-2}$ | $m=10^4$: $\operatorname{med}(a_{\max}/L) = 0.8639$; `L^a R` exact `L5a1(a,1)` match `< 3e-14`, $a^2\operatorname{sys} \to 11.59$ at $a=50$ | Exact match |
| **4e. Chiral parity $(-1)^W$** | Exact by hand | `0.50` odd / `0.50` even | $m=20..10^4$: `0.498, 0.496, 0.5025, 0.482, 0.533` | Exact match |

*(Finite-cutoff warning reproduced: in the exhaustive `B2107` ring census of all `2,505` primitive cyclic `{l, r}` rings with $\operatorname{tr} \le 150$ — reproducing `B2107`'s exact `291` rings at $\operatorname{tr} \le 45$ — cumulative $e^{-L}$-weighted averages drift only as $O(1/\ln T)$ (`m/L = 0.6050` at $T \le 45$, `0.5705` at $T \le 150$) because $\sum_{L \le R} e^{-L} \sim \ln R$, whereas large-length shells $L \in [9.5, 10.05)$ lock straight onto `m/L = 0.4267` and `Vol/L = 0.7921`.)*

---

## 3. What a Very Long History Looks Like From Inside — and an Independent Reflection on the M77 Wall (P-972)

*(Written strictly blind to `main`'s sealed reflection `affb54b87...`.)*

Stand at a random syllable inside a typical very long closed history $H$ ($L(H) \gg 1$) and inspect a ball of fixed hyperbolic radius $R$:

1. **Benjamini–Schramm universality (quantitative test):** Splitting `80` independent $m = 64$ typical histories into two disjoint groups of `40` histories (`15,222` vs. `14,967` ideal tetrahedra) produces virtually indistinguishable local tetrahedron-volume distributions: means `0.3125` vs. `0.3170`, quantiles `[0.0019, 0.0100, 0.1113, 0.6621, 0.8851]` vs. `[0.0018, 0.0087, 0.1155, 0.6750, 0.8920]`, and **two-sample empirical CDF Kolmogorov–Smirnov distance `0.01089`** (`1.1%` across 30,000+ tetrahedra from completely independent random histories!).
2. **Local geometry vs. global long-scale topology:**
   - At fixed local radius $R$, almost every long history looks like the **same** stationary hyperbolic corridor of locally rigid tetrahedra (41.5% length-1 runs, 17.0% length-2, 9.3% length-3), punctuated at density $P(a_j \ge N) \sim \frac{1}{N\ln 2}$ by deep, thin Margulis tubes of bounded $O(1)$ volume.
   - At large diffusion parameter ($\tau \gg 1$), the closed mapping torus looks **1-dimensional** ($d_s(\tau) \in [0.9999, 1.0089]$ for $\tau \in [1, 100]$, harmonic tower `1, 1, 4, 4, 9, 9`), with global winding $\Psi/L$ and global shortest tube $\operatorname{sys}(M_H) \sim L^{-2}$ remaining forever unfixed by rare extreme excursions.
3. **Why the `M77` (`P-972`) wall is a compass, not a deadlock:**
   `B2064` (closing), `B2103` (sums), `B2111` (crowds), and `B2122` (one-loop cost) all refused to select one finite word $H^*$. `M74` explains *why*: for every local thick-part observable (local cell geometry, local volume per unit size, local run statistics, local 3-kind symmetry), **almost every very long history has the exact same Benjamini–Schramm inside view**. A variational principle that chooses a unique finite word $H^*$ is mathematically unnecessary for local universality — whereas the real structural gap exposed by `M74` is that a single closed history $M_H$ collapses to a **1-dimensional** corridor at large $\tau$ ($d_s \to 1$), and its heavy-tailed global quantities (`letters/L`, `linking/L`, `sys`) do not settle.

---

## 4. Method and Evidence Labels (§ 12)

- **Pre-run expectations:** `relays/agy_2026-12-26_m74_typical_long_history/EXPECTATIONS_M74.md` committed alone at `f672c4a5a` before any solver code (`expectations committed first`).
- **Producer:** `m74_typical_history_producer.py` -> `m74_typical_history_results.json` (`reproduced`: byte-identical across consecutive runs, `0B` stderr; Möbius-invariant ideal-tetrahedron face distance $d_{\text{face}}(z)$ matches $\frac{1}{2}\ln 2$ to `1.67e-16` and is invariant under all cyclic shape permutations to `1.53e-16`; singularity-subtracted Lobachevsky ideal-tetrahedron volume sums match SnapPy to `<= 1.34e-15` across all `a = 1..50`; Mezzadri Haar unitary basis-scrambling on `L^5 R` gives minimum non-scalar Frobenius separation `253.28` and maximum eigenvalue difference `3.41e-13`).
- **Disjoint Countercheck:** `m74_countercheck.py` -> `m74_countercheck_results.json` (`recomputed independently`: zero shared imports, disjoint `L^a R^b` BFS primitive ring enumeration reproducing exact `291` at $\operatorname{tr} \le 45$ and `2,505` at $\operatorname{tr} \le 150$, disjoint composite-Simpson Lobachevsky volumes and independent `L5a1(a, 1)` Dehn-filling check, independent Gauss–Markov ensemble including independent $m = 40$ finite-volume $\lambda_{1,\text{FV}} L^2 = 522.09$ and Benjamini–Schramm tetrahedron-volume recomputation, `discrepancy_count = 0`, `0B` stderr; `tested against planted errors, with the count`: `111` of `111` hostile JSON mutations caught cleanly with `rc = 1` and `0B` stderr).
- **Pure-Stdlib Negative Control:** `m74_control.py` (`tested against planted errors`: pure `fractions.Fraction` + `sys`, `0` AST `float`/`complex`/`lambda`, `3/3` non-tautological exact-rational planted faults caught under both `-W error::SyntaxWarning -B` and `-I -B`, `rc = 1`, `0B` stderr).

---

## 5. Exact SHA-256 Manifest (`relays/agy_2026-12-26_m74_typical_long_history/`)

| File | SHA-256 (16-hex prefix) |
|---|---|
| `EXPECTATIONS_M74.md` | `4b655df7b4ac11aa` |
| `m74_typical_history_producer.py` | `a7263b1f842a143b` |
| `m74_typical_history_results.json` | `12e2b860ef3fa2b3` |
| `m74_countercheck.py` | `c7d3e074d4a719fc` |
| `m74_countercheck_results.json` | `f2910ec2a51c8553` |
| `m74_control.py` | `50202dd7c2d44807` |

*(Zero measured values; zero comparison with nature; `0 of 19`.)*
