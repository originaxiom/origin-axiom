# Pre-Run Hand Analysis and Committed Expectations for Card M74 (P-961)

- **Lane:** `agy` (`agy/cusp-action-2026-11-20`)
- **Target Card:** `M74` (`P-961`, open card from `origin/main` at `0bb8228b3`)
- **Custody Label (§ 12):** `expectations committed first` (this file is committed alone prior to authoring or running any solver script for `M74`)
- **Data / Scope Rule:** Pure mathematical predictions only; zero measured numbers; zero comparison with nature; `0 of 19`.

---

## 1. Exact Setup and Convention Fixed From B2107

A closed primitive history is a cyclic word in `l` and `r`, written in run-length (syllable) form as
$$H = l^{a_1} r^{a_2} l^{a_3} r^{a_4} \cdots l^{a_{2k-1}} r^{a_{2k}}, \qquad a_j \in \mathbb{Z}_{\ge 1},$$
acting on pairs of records via
$$L = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}, \qquad R = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix},$$
so that each syllable pair matches the continued-fraction transfer matrix identity
$$L^{a} R^{b} = \begin{pmatrix} a & 1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} b & 1 \\ 1 & 0 \end{pmatrix} = \begin{pmatrix} 1 + ab & a \\ b & 1 \end{pmatrix}.$$

Let:
- $m(H) = 2k$ be the number of **exchanges** (transitions `l <-> r` around the closed ring, equal to the number of runs / partial quotients; the number of `l r` pairs is $k = m/2$).
- $W(H) = \sum_{j=1}^{2k} a_j$ be the number of **letters**.
- $\lambda_{\max}(H) = \frac{1}{2}\bigl(\operatorname{tr}(H) + \sqrt{\operatorname{tr}(H)^2 - 4}\bigr)$ be the per-round growth factor.
- $L(H) = 2\ln\lambda_{\max}(H) = 2\operatorname{arccosh}\bigl(\operatorname{tr}(H)/2\bigr)$ be the **size** (hyperbolic geodesic length on the modular surface $\mathcal{M} = \mathrm{PSL}(2,\mathbb{Z})\backslash\mathbb{H}^2$, matching `B2107`: $L(lr) = 4\ln\phi = 1.9248473002...$).
- $M_H = T^2_\circ \times [0,1] / ((x,1) \sim (H(x),0))$ be the associated closed-history hyperbolic 3-manifold (the punctured-torus bundle with monodromy $H$; for $H = lr$, $M_{lr}$ is the figure-eight knot complement `m004` of volume $2 v_3 \approx 2.0298832128$, where $v_3 = \operatorname{Im}\operatorname{Li}_2(e^{i\pi/3}) \approx 1.0149416064$).

Under `B2107`'s measure — weighting primitive closed rings by $e^{-L(H)}$ on large-size shells $L(H) \in [R - \Delta, R]$ (or taking the $s \to 1^+$ Gibbs limit $\sum_\gamma f(\gamma) e^{-s L(\gamma)} / \sum_\gamma e^{-s L(\gamma)}$) — the Prime Geodesic Theorem ($\#\{\gamma: L(\gamma) \le R\} \sim e^R / R$) cancels the weight $e^{-L}$ on every shell and concentrates all mass on arbitrarily long histories distributed by the **Bowen–Margulis / Liouville measure** on $T^1\mathcal{M}$. By Series (1985) and Adler–Flatto (1991), the Poincaré first-return map to the cross-section of `l <-> r` exchanges is the natural extension of the **Gauss map** $T(x) = \{1/x\}$ with invariant probability density
$$d\mu_{\text{G}}(x) = \frac{1}{\ln 2}\frac{dx}{1+x}, \qquad x \in (0, 1).$$

*(Finite-cutoff note committed in advance: because $\sum_{L(\gamma) \le R} e^{-L(\gamma)} \sim \ln R$ diverges only logarithmically, an unweighted cutoff over all rings $L \le R$ retains an $O(1/\ln R)$ transient from short rings like `lr` and `llr`; large-size shells $L \in [R_1, R_2]$ and long Gauss-Markov trajectories remove this transient and isolate the asymptotic law directly. Our run will measure both.)*

---

## 2. Which Questions Can Be Done by Hand vs. Computed Numerically

| M74 Question | Can be done by hand? | Settles to one number? | Committed Pre-Run Prediction |
|---|---|---|---|
| **1a. Exchanges per unit size** $m(H)/L(H)$ | **Yes — exact by hand** (Lévy–Gauss / Abramov) | **Yes (almost surely)** | Converges a.s. to exact constant $\dfrac{6\ln 2}{\pi^2} \approx \mathbf{0.4213829577}$ (and `l r` pairs per unit size to $\dfrac{3\ln 2}{\pi^2} \approx \mathbf{0.2106914789}$). Ratio to `B2107`'s crossing density $6/\pi^2$ is exactly $\ln 2$. |
| **1b. Letters per unit size** $W(H)/L(H)$ | **Yes — exact by hand** (Khinchin 1935; Diamond–Vaaler 1986) | **NO — does not settle** | Diverges logarithmically in probability: $\dfrac{W(H)}{L(H)\ln L(H)} \xrightarrow{\mathbb{P}} \dfrac{6}{\pi^2} \approx \mathbf{0.6079271019}$ (exact same constant as `B2107`'s crossing density, with $\ln 2$ cancelling!), while $W(H)/L(H)$ suffers unbounded heavy 1-stable upward excursions and never settles a.s. |
| **2. Closed-history volume per unit size** $\operatorname{Vol}(M_H)/L(H)$ | **Existence & sharp bounds by hand; exact constant numerical** (Kingman subadditive ergodic theorem + Guéritaud–Futer / Brock) | **Yes (almost surely)** | **Settles a.s.** to a single finite positive ergodic constant $c_{\text{vol}} = \bar{v}_{\text{syl}} \cdot \frac{6\ln 2}{\pi^2}$, strictly inside the hand-proved bracket $[0.3860,\, 1.5439]$ (upper bound $v_{\text{oct}}\cdot\frac{6\ln 2}{\pi^2} = \frac{24 G \ln 2}{\pi^2} \approx 1.54389$, where $v_{\text{oct}} = 4G \approx 3.66386$; `lr`-floor reference $v_3\cdot\frac{6\ln 2}{\pi^2} \approx 0.42768$). Pre-run narrow estimate: $c_{\text{vol}} \in [0.60,\, 1.15]$ (i.e. $\bar{v}_{\text{syl}} \in [1.42,\, 2.73]$). Long $l^a$ runs add only $O(1)$ bounded Margulis-tube volume, so volume settles even though letters diverge. |
| **3. Lowest tone vs. length** $\lambda_1(M_H)$ vs. $L(H)$ | **Exact scaling exponent by hand; homogenization prefactor numerical** (Cheeger–Buser + 1D mapping-torus homogenization) | **Exponent settles (`-2`); scaled product $\lambda_1 L^2$ settles a.s.** | $\lambda_1(M_H) \asymp C_{\text{tone}} / L(H)^2$. Thus $\lambda_1 \to 0$ and $\lambda_1 L \to 0$, while $\lambda_1(M_H)\, L(H)^2 \to C_{\text{tone}} \in (0, \infty)$ a.s. on typical histories. By contrast, a single degenerate long run $l^a r$ has $\lambda_1(M_{l^a r}) \to \lambda_1(\text{Whitehead}) > 0$ (does NOT vanish as $a \to \infty$!). The fiber-transverse / twisted spectral gap remains $O(1)$ bounded away from $0$. |
| **4a. Run-length distribution & Khinchin geometric mean** | **Yes — exact by hand** (Gauss–Kuzmin) | **Yes (almost surely)** | Fraction of runs of length $n$ settles a.s. to $p_n = \log_2\!\bigl(1 + \frac{1}{n(n+2)}\bigr)$: $p_1 \approx 0.4150375$, $p_2 \approx 0.1699250$, $p_3 \approx 0.0931094$, $p_4 \approx 0.0588937$. Geometric mean of run lengths settles a.s. to Khinchin's constant $K_0 \approx 2.6854520011$. |
| **4b. `B2112` signed linking / Rademacher excess** $\Psi(H)/L(H)$ | **Yes — exact by hand** (Guivarc'h–Le Jan 1993) | **NO — does not settle** | $\Psi(H) = \sum_{j=1}^{2k} (-1)^{j+1} a_j$ divided by $L(H)$ does **not** converge to any number; it converges **in distribution** to a pure symmetric **Cauchy law** with exact scale parameter $\gamma = \dfrac{3}{\pi} \approx \mathbf{0.9549296586}$ (so $\operatorname{median}(|\Psi(H)|/L(H)) \to 3/\pi$). Again $\ln 2$ cancels completely. |
| **4c. `B2102` 3 parity kinds & `M71` mixing** | **Yes — exact by hand + `M71`** | **Yes (almost surely)** | All three mod-2 parity kinds carry exact ergodic share $1/3$ along typical long histories, with deviations decaying at `M71`'s critical $S_3$ transfer-operator rate $|\lambda_{\mathbf{2}}(1)| \approx 0.531995$ per exchange. |
| **4d. Global minimum systole vs. typical local systole** | **Scaling by hand; constants numerical** (Extreme-value Fréchet + Thurston Dehn surgery) | **Global min does NOT settle (decays $\sim L^{-2}$ with Fréchet noise); local systole distribution settles** | The single longest run $a_{\max}(H) = \max_j a_j$ grows linearly as $a_{\max}(H)/L(H) \sim \text{Fréchet}$ on scale $6/\pi^2$, driving the global shortest core geodesic $\operatorname{sys}(M_H) \sim c / a_{\max}^2 \asymp L^{-2}$ to zero with heavy fluctuations, while the local injectivity radius around a random inside observer settles to a universal $O(1)$ distribution. |
| **4e. `M72+` chiral layer sign along a long history** | **Yes — exact by hand** (`M72+` Front A) | **Modulus exact invariant; sign 50/50** | $|\Delta_{w_6}|$ is invariant along every history; the sign flips per letter, so even/odd total letter parity splits $1/2$ vs. $1/2$ across typical long histories. |

---

## 3. Pre-Run Hand Derivations of the Exact Constants

1. **Exchanges per unit size:** Since $L^{a_1}R^{a_2}\cdots L^{a_{2k-1}}R^{a_{2k}} = \prod_{j=1}^{2k} \begin{pmatrix} a_j & 1 \\ 1 & 0 \end{pmatrix}$, Lévy's theorem (1936) gives $\frac{1}{m}\ln\lambda_{\max}(H) \to \frac{\pi^2}{12\ln 2}$ for $\mu_{\text{G}}$-almost every trajectory. Because `B2107` uses $L(H) = 2\ln\lambda_{\max}(H)$, the average hyperbolic length per exchange is $\bar{r} = \frac{2}{\ln 2}\int_0^1 \frac{-\ln x}{1+x}\,dx = \frac{\pi^2}{6\ln 2} \approx 2.3731382208$. Inverting gives
   $$\lim \frac{m(H)}{L(H)} = \frac{6\ln 2}{\pi^2} \approx 0.4213829577.$$
2. **Letters per unit size:** Because $P_{\mu_{\text{G}}}(a_j \ge N) = \log_2(1 + 1/N) \sim \frac{1}{N\ln 2}$, $\mathbb{E}[a_j] = \infty$. Khinchin's weak law gives $\frac{W(H)}{m \ln m} \xrightarrow{\mathbb{P}} \frac{1}{\ln 2}$. Substituting $m \sim \frac{6\ln 2}{\pi^2} L(H)$ cancels $\ln 2$ identically:
   $$\frac{W(H)}{L(H)\ln L(H)} \xrightarrow{\mathbb{P}} \frac{1}{\ln 2}\cdot\frac{6\ln 2}{\pi^2} = \frac{6}{\pi^2} \approx 0.6079271019.$$
3. **`B2112` signed linking Cauchy scale:** For $m$ alternating signed partial quotients $\Psi(H) = \sum_{j=1}^m (-1)^{j+1} a_j$, the symmetric 1-stable characteristic exponent per exchange is $\frac{\pi}{2\ln 2}|t|$. Dividing by $\bar{r} = \frac{\pi^2}{6\ln 2}$ cancels $\ln 2$ again and yields characteristic function $\exp\!\bigl(-\frac{3}{\pi}|t|\bigr)$, i.e. symmetric Cauchy with scale $\gamma = \frac{3}{\pi} \approx 0.9549296586$.
4. **Volume per unit size:** Each syllable $a_j \ge 1$ in the Floyd–Hatcher / Guéritaud–Futer layered ideal triangulation contributes strictly less than one regular ideal octahedron $v_{\text{oct}} = 4G \approx 3.6638623767$ (attained in the drilled Borromean-like cusp limit $a_j \to \infty$), while the all-ones periodic orbit `(lr)^k` contributes exactly $v_3 \approx 1.0149416064$ per syllable. By subadditivity up to an $O(1)$ fiber-gluing constant and ergodicity of the Gauss shift (Kingman's theorem), $\operatorname{Vol}(M_H)/m \to \bar{v}_{\text{syl}} \in (0, v_{\text{oct}}]$ almost surely, hence $\operatorname{Vol}(M_H)/L(H) \to c_{\text{vol}} = \bar{v}_{\text{syl}}\cdot\frac{6\ln 2}{\pi^2}$ almost surely.
5. **Lowest tone $\lambda_1(M_H)$ vs. $L(H)$:** Cutting $M_H$ along two antipodal pleated punctured-torus fibers (each of exact Gauss–Bonnet area $2\pi$) gives Cheeger upper bound $h(M_H) \le \frac{8\pi}{\operatorname{Vol}(M_H)} \sim \frac{8\pi}{c_{\text{vol}} L(H)}$. Along the $m$-syllable base circle, a smooth phase wave $\sin(2\pi s / D)$ has Rayleigh quotient bounded above by $O(1/m^2) = O(1/L^2)$, while Cheeger's inequality $\lambda_1 \ge h^2/4$ and bounded thick-part conductance around every Margulis cusp force the matching lower bound $\Omega(1/L^2)$. Thus $\lambda_1(M_H)\cdot L(H)^2$ settles to a positive finite homogenization constant on typical long histories.

---

## 4. Pre-Run Picture of a Very Long History From Inside (and Relation to M77 / P-972)

Standing at a random syllable inside a typical very long closed history $H$ ($L(H) \gg 1$) and looking out to any fixed hyperbolic radius $R$, the neighborhood converges in distribution (Benjamini–Schramm local limit) to a **single universal stationary infinite hyperbolic corridor** — the bi-infinite Gauss-measure punctured-torus bundle — with:
- universal local run-length law ($41.5\%$ single steps, $17.0\%$ doubles, $9.3\%$ triples),
- universal local tetrahedron shape, cusp-area, and local systole distributions,
- rare, scale-free deep Margulis thin tubes scattered with density $P(a_j \ge N) \sim \frac{1}{N\ln 2}$ (producing heavy-tailed excursions in global letter count, global linking, and global minimum systole, while leaving local geometry and volume per unit size completely stable).

This gives an independent mathematical angle on `M77` (`P-972`, written strictly blind to `main`'s sealed reflection): **the failure of closing, sums, crowds, and one-loop cost to select a single finite history is harmless for any local inside observer**, because almost every very long history is locally indistinguishable in its Benjamini–Schramm limit.

---

## 5. Falsification / Failure Criteria Committed Before Running

Our upcoming Room-1 probes and Room-2 recomputation suite will falsify these expectations if any of the following occurs:
1. Typical long Gauss-measure trajectories ($m = 10^4$) or large-length $e^{-L}$-weighted shells deviate systematically from $m/L \to 6\ln 2/\pi^2 \approx 0.421383$ beyond Monte Carlo / finite-size error.
2. Trimmed or median $W(H)/(L(H)\ln L(H))$ fails to track $6/\pi^2 \approx 0.607927$, or untrimmed $W(H)/L(H)$ converges to a finite constant instead of growing logarithmically.
3. SnapPy hyperbolic volumes $\operatorname{Vol}(M_H)/L(H)$ fail to concentrate around a single finite constant inside $[0.386, 1.544]$ as $m$ grows from $4$ to $200+$, or diverge with $W(H)/L(H)$.
4. Metric-weighted lowest nonzero Laplacian eigenvalue $\lambda_1(M_H)$ scales with an exponent substantially different from $-2$ in $L(H)$ on typical long histories (or vanishes along the single-run family $M_{l^a r}$ as $a \to \infty$).
5. Empirical median of $|\Psi(H)|/L(H)$ deviates systematically from $3/\pi \approx 0.95493$ across large $m$ ensembles.
