# Pre-Registration Scope Card — Locked Roadmap Step 5B: Frame C Joint Audit of `C02`, `C03`, `C04`, `C07`, and `C08` (`P-887`, `0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Roadmap bearing (M82 Rule 4):** Locked Roadmap `docs/THE_ROADMAP_2026-12-01.md` (`P-887`), **Step 5** (joint audit on Frame C-on-the-whole), bearing directly on Frame C scoreboard joints **`C02`, `C03`, `C04`, `C07`, and `C08`** (alongside `P-721`, `P-847`, `P-531`, `P-705`, `P-555`). Follows `Q0158` (`C01`, `C09`, `B1945`).
- **Status:** Pre-registered before sealing and running `relays/a2_step5b_frame_c_joints_audit/a2_step5b_frame_c_joints_audit_decisive.py`. **Strictly `0 of 19`, zero physical identifications, zero comparisons with experimental data.**

## 1. Exact Mathematical Questions Decided

On live 25-digit branch-free `mpmath` Frame C (`B1928` / `B1932` 24-point order-5 average over the elliptic fibre with covariant end $L(\tau)$ satisfying $L(\tau+1)=L(\tau)$ and $L(-1/\tau)=L(\tau)+\ln|\tau|$), test whether Frame C's own defining symmetries — full $\mathrm{SL}(2,\mathbb{Z})$ modular invariance, mirror invariance $\tau \mapsto -\bar\tau$, inversion-mirror invariance $\tau \mapsto 1/\bar\tau$, and $\mathrm{GL}(2,\mathbb{F}_5)$ fibre automorphisms — remove any of the five joints `C02`, `C03`, `C04`, `C07`, `C08`, or whether explicit symmetry-preserving countermodels prove each joint irreducible:

1. **`C02` (order-5 line class / `SE3`, `B1943`):**
   - Independently verify `B1943`'s exact arithmetic lock: Smith normal forms $\mathrm{Smith}(A - I) = (1, 1)$ and $\mathrm{Smith}(A + I) = (1, 5)$ for all five unimodular forms of the figure-eight monodromy $LR = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, fixing up to sign a unique order-5 line across all torsion orders $N \in \{2, \dots, 60\}$ (with trace-4 control $LRR$ fixing orders $2, 3, 6$).
   - **Pre-stated test:** Evaluate live Frame C's $(N^2 - 1)$-point order-$N$ average across levels $N \in \{2, 3, 4, 5, 6, 7\}$ at $\tau_0 = \frac{23}{100} + \frac{137}{100} i$, $T\tau_0$, and $S\tau_0$. If multiple levels $N \ne 5$ are finite, strictly $\mathrm{SL}(2,\mathbb{Z})$-invariant (`< 1e-20`), and yield pairwise distinct 7-vectors, then Frame C's own symmetries do not force $N = 5$ and `C02` is **irreducible** within Frame C (resting on external postulate `SE3`).

2. **`C03` (covariant triplet section `DR`, `B1691`):**
   - Independently construct the exact weight-($-\frac{1}{2}$, $\frac{3}{2}$, $\frac{7}{2}$) theta-triplet Serre chain $R$, $DR$, and exact closed-form $D^2 R = (-\theta_2^{10}, -\theta_4^{10}, i\theta_3^{10}) / (96\eta^3)$ together with $E_4(\tau)$.
   - Verify the exact Serre-derivative identities $D_{-1/2} R = 2\, DR$ and $D_{3/2}(DR) = D^2 R$, non-vanishing Wronskian $\det[R, DR, D^2 R] \ne 0$, Jacobi null identity $R \cdot R = 0$, and identical 3D orthogonal representation $\rho_R$ across all three generators.
   - **Pre-stated test:** Compare non-covariant constant triplet $(1, 2, 3)$ (expected to fail $\mathrm{SL}(2,\mathbb{Z})$ invariance at $> 10^{-2}$) against covariant sections `R` (expected rank-2 collapse `r1 = 0`), `DR`, `D^2 R`, and continuous homogeneous weight-$7/2$ combinations $c_\alpha(\tau) = E_4(\tau) R(\tau) + \alpha D^2 R(\tau)$ ($\alpha \in \{1, 3\}$). If distinct full-rank covariant sections satisfy exact $\mathrm{SL}(2,\mathbb{Z})$ invariance (`< 1e-20`) while shifting Frame C's 7-vector by $> 0.05$, then `C03` is **irreducible**.

3. **`C04` (global conjugate reading bit `W_-` vs `W_+`, `P-847`):**
   - Verify algebraically from explicit quaternion matrices that $\varepsilon Q_a^* \varepsilon^T = +Q_a$ for $a \in \{i, j, k\}$, so $\tilde{S}(\tau)$ is exact componentwise complex conjugation of $c(\tau)$.
   - **Pre-stated test:** Verify $\bar{F}_{W_-}(\tau)$ is invariant to `< 1e-20` under all generators of $\mathrm{PGL}(2,\mathbb{Z})$ ($T, S$, mirror $-\bar\tau$, swap $1/\bar\tau$) and under generators of the 480-element group $\mathrm{GL}(2,\mathbb{F}_5)$ acting on the 24 order-5 points, while $\max|\bar{F}_{W_-}(\tau) - \bar{F}_{W_+}(\tau)| > 0.05$ both at generic $\tau_0$ and on the mirror axis $\tau_{\text{mir}} = \frac{3}{2} i$. That proves `C04` **irreducible** modulo $\mathrm{PGL}(2,\mathbb{Z}) \times \mathrm{GL}(2,\mathbb{F}_5)$.

4. **`C07` (generations' metric $H = I$, `P-531`, `P-705`):**
   - **Constant-metric half (Schur's lemma):** Generate the exact $3 \times 3$ representation $\rho_{\text{gen}}(\mathrm{SL}(2,\mathbb{Z}))$ on `BLOCKS = [Q_j, Q_i, Q_k]`, prove by exact group closure that it has order $48$ ($O_h \subset O(3)$), solve the exact rational commutant system $g H - H g = 0$ proving $\dim_{\mathbb{C}} \mathrm{Comm}(\rho_{\text{gen}}) = 1$ (uniquely $H = c I_3$), and verify live that constant $H = \mathrm{diag}(1, 2, 5)$ violates $\mathrm{SL}(2,\mathbb{Z})$ invariance at $> 0.05$.
   - **Covariant non-minimal Kähler half:** Construct explicit positive-definite Hermitian bundle metrics $H_\epsilon^{(R)}(\tau) = I_3 + \epsilon \frac{u_R u_R^\dagger}{\|u_R\|^2}$ and $H_\epsilon^{(DR)}(\tau) = I_3 + \epsilon \frac{u_{DR} u_{DR}^\dagger}{\|u_{DR}\|^2}$ ($\epsilon = 1$), verify exact covariance $H(\gamma\tau) = \rho_{\text{gen}}(\gamma) H(\tau) \rho_{\text{gen}}(\gamma)^\dagger$ (`< 1e-22`) and exact $\mathrm{SL}(2,\mathbb{Z})$ invariance of the 7-vector (`< 1e-20`), while shifting all 7 outputs by $> 0.03$. That proves `C07` **irreducible** under modular covariance alone (forced only inside constant/flat metrics).

5. **`C08` (one address pairing for all sectors, `B1928`, `P-555`):**
   - Verify exact invariance (`< 1e-20`) of all 7 outputs under arbitrary distinct sector- and point-dependent complex scalar normalizations $Y_s(\tau, p) \mapsto g_s(p) Y_s(\tau, p)$.
   - **Pre-stated countermodels:** Pair sector 1 at $(a, b)$ with sector 2 at the central $\mathrm{SL}(2,\mathbb{Z})$-equivariant partner $2(a, b)$ on the same order-5 line ($k = 2 \in \mathbb{F}_5^\times / \{\pm 1\}$), and also evaluate the $\mathrm{SL}(2,\mathbb{Z})$-invariant decoupled $12 \times 12$ cross-pair average. If both preserve exact $\mathrm{SL}(2,\mathbb{Z})$ invariance (`< 1e-20`) and all 4 within-sector singular-value ratios (`< 1e-20`) while shifting the $3 \times 3$ left-overlap matrix $|U_1^\dagger U_2|$ by $> 0.30$, then `C08` is **irreducible**.

## 2. Guardrails & Falsification Criteria

- Pure stdlib + 25-dps branch-free `mpmath`; zero RNG, zero external files, zero AST float literals.
- Mandatory deterministic Cayley unitary basis-scrambling check (`Y_1 -> U_L Y_1 U_{R1}^H`, `Y_2 -> U_L Y_2 U_{R2}^H`) holding to `< 1e-20` on all 7 outputs.
- Planted-fault failing control (`--control`) injects non-covariant constant metric $H = \mathrm{diag}(1, 2, 5)$ under the modular-invariance gate and exits `1` with zero stderr under `python3 -I`.
- Independent cold-room zero-trust referee script written from scratch without importing the producer.
