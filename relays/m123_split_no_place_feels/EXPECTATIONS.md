# Pre-Registered Expectations — Card M123: A Split That No Place Feels (Blind, P-926, P-928, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M123` (blind, `P-926`, `P-928`, strictly data-free, `0 of 19`; only `B2086/FINDINGS.md` was read as permitted by `M123`; `B2086/a_sign_no_place_feels.py` and main's sealed answer `5aa2ae81...` were NOT read)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M123`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Commuting flat $\mathrm{SU}(5)$ fields on $X_1(H)$, what $p_0, p_1$ feel, and which subgroup is felt there):**
  - On $X_1(H)$ (closed odd history with no axis, $\pi_1^{\text{orb}}(X_1) = \langle A, B, T \mid T A T^{-1} = \phi_H(A),\; T B T^{-1} = \phi_H(B),\; T^2 = 1 \rangle$), a commuting flat $\mathrm{SU}(5)$ field $\rho : \pi_1^{\text{orb}}(X_1) \to T_{\mathrm{SU}(5)}$ is a pair of independent choices:
    1. **Along the run ($\tau = \rho(T)$):** $\tau^2 = I_5$, $\det \tau = 1$ $\implies$ exactly **3** conjugacy classes: `5 + 0` ($\tau = I_5$), `3 + 2` ($\tau = \operatorname{diag}(+,+,+,-,-)$), and `1 + 4` ($\tau = \operatorname{diag}(+,-,-,-,-)$).
    2. **On the two records ($(a, b) = (\rho(A), \rho(B))$):** Since $a, b, \tau$ commute, $(a, b)$ is any homomorphism from the finite abelian group $G_H := \operatorname{coker}(M_H - I_2)$ (of order $|\det(M_H - I_2)| = |t| = |\operatorname{tr}(M_H)|$) into $T_{\mathrm{SU}(5)}$ — i.e., five characters $\chi_1, \dots, \chi_5 \in \widehat{G}_H$ with $\prod_{j=1}^5 \chi_j = 1$.
  - **What the two special points $p_0, p_1$ feel & which subgroup is felt there:** Because the field is abelian, $\rho([A, B]) = a b a^{-1} b^{-1} = I_5$, so **both** special points $p_0$ (stabilizer $\langle T \rangle$) and $p_1$ (stabilizer $\langle [A, B] T \rangle$) feel the **exact same element $\tau$**, and feel **nothing of $(a, b)$** (every smooth point feels $I_5$). Thus the subgroup felt at $p_0, p_1$ is $Z_{\mathrm{SU}(5)}(\tau)$: **full $\mathrm{SU}(5)$** for $\tau = I_5$, **$S(\mathrm{U}(3) \times \mathrm{U}(2))$** for `3 + 2`, and **$S(\mathrm{U}(1) \times \mathrm{U}(4))$** for `1 + 4`.
  - **Pass / Fail for E1:** PASS if direct group-relation and stabilizer verification across all closed odd histories $N \le 9$ confirms $|G_H| = |t|$ and $\rho(m T) = \rho(T) = \tau$.

- **E2 (Question 2 — Placeless `3 + 2` split: existence and exact classification of histories):**
  - **YES:** Take $\tau = I_5$ (felt at **no place at all** — full $\mathrm{SU}(5)$ at every smooth point AND at both special points $p_0, p_1$!) and $(a, b)$ defined by five characters $(\alpha, \alpha, \alpha, \beta, \beta)$ in $\widehat{G}_H$ with $\alpha \neq \beta$ and $\alpha^3 \beta^2 = 1$.
  - **Exact bijection:** Setting $\eta := (\alpha\beta)^{-1} \in \widehat{G}_H$ gives $\alpha = \eta^2$, $\beta = \eta^{-3}$, with $\alpha \neq \beta \iff \eta^5 \neq 1$.
  - **Exact history criterion:** A placeless `3 + 2` split exists on $X_1(H)$ **if and only if**
    $$\exp\bigl(\operatorname{coker}(M_H - I_2)\bigr) \;\nmid\; 5,$$
    with $|G_H| - |G_H[5]|$ ordered splits per fixed `3 + 2` partition. This fails on `LP` ($t = 1$), on $t = 5$ histories (`L^5 P`), and on any $t = 25$ history with $G_H = \mathbb{Z}_5^2$, and **succeeds on every other closed odd history** (including `L^2 P`, `L^3 P`, `(LP)^3`, `L^2 P L P L P`, `(LP)^5` [$t = 11$, smallest hyperbolic], `(L^2 P)^3` [$t = 18$], etc.).
  - **Pass / Fail for E2:** PASS if exact Smith-normal-form census across all `72` cyclic closed odd histories for $N \le 9$ (and all `218` for $N \le 11$) verifies the bijection and exact counts.

- **E3 (Question 3 — Standing matter as forms & forms with a direction, plus 0-form and 1-form scalar five):**
  - **Key algebraic theorem (Fox Jacobian determinant):** For every closed odd history $H$ (odd number of $P$'s) and every abelian character $\chi \in \widehat{G}_H$, $\det(J_H(\chi)) = (-1)^k = -1$, so $J_H(\chi) \neq I_2$ ALWAYS. Hence for every $\chi \neq 1$ (with $\tau = +1$), the twisted Betti numbers are **universally**
    $$b_0(X_1; L_\chi) = 0, \qquad b_1(X_1; L_\chi) = 0, \qquad b_2(X_1; L_\chi) = 1, \qquad b_3(X_1; L_\chi) = 0!$$
  - **Matter as forms ($\Omega^\bullet(X_1; \Lambda^{\text{even}}(\mathbf{5})_\rho)$):** On **both** sides of the split ($\nu^c, Q, u^c, e^c, d^c, L$), **exact `1` pure Left-handed mode (`0` Right, zero extra vector-like pairs!)** stands for every SM multiplet (one full generation per copy, no matter doubling!). States with $\chi = 1$ stand as constant **0-forms** ($b_0 = 1$), while states with $\chi \neq 1$ stand as non-constant harmonic **2-forms** ($b_2 = 1$).
  - **Matter as forms with a direction ($\Omega^\bullet(X_1; TX_1 \otimes \Lambda^{\text{even}}(\mathbf{5})_\rho)$):** Because $\rho(T) = \rho(m T) = I_5$, the ABSS index is **`-3`** (`3` net Right-handed modes) on every SM multiplet across both sides of the split (three net generations!). On flat `(LP)^3` at $\operatorname{ord}(\eta) = 2$, direct computation will check exact purity `(0 L, 3 R)` with degrees `(1, 1, 1)` for $\chi = 1$ vs `(1, 1, 3)` for $\chi \neq 1$.
  - **Scalar five as a 0-form function ($\Omega^0(X_1; \mathbf{5}_\rho)$):**
    - $\operatorname{ord}(\eta) = 3$ ($\alpha = \eta^2 \neq 1, \beta = 1$, exists iff $3 \mid |t|$): **`0` triplet, `1` doublet** (natural doublet–triplet splitting!).
    - $\operatorname{ord}(\eta) = 2$ ($\alpha = 1, \beta = -1$, exists iff $2 \mid |t|$): **`1` triplet, `0` doublet** (wrong way round!).
    - $\operatorname{ord}(\eta) \notin \{2, 3\}$: **`0` triplet, `0` doublet** (nothing stands!).
  - **Scalar five as a 1-form ($\Omega^1(X_1; \mathbf{5}_\rho)$):** **`0` triplet, `0` doublet on EVERY closed odd history** ($b_1(X_1; L_\chi) = 0$ identically for all $\chi \in \widehat{G}_H$!).
  - **Pass / Fail for E3:** PASS if explicit Fox-Jacobian verification across all `72` histories ($N \le 9$) and all characters $\chi \in \widehat{G}_H$ confirms $\det(J_H(\chi)) = -1$ and $b_1(X_1; L_\chi) = 0$ with zero exceptions, and flat `(LP)^3` check confirms `(0 L, 3 R)` for twisted $TX_1 \otimes \Omega^\bullet$.

- **E4 (Question 4 — Where anomaly cancellation is asked, and whether the placeless field changes it in $D = 4$ or other even $D$):**
  - **Where asked:** Locally at the **two special points $p_0, p_1$** (no bulk anomaly in odd dimension $D + 3$, no strands without $h$), AND globally on the $D$-dimensional effective unbroken group $G_{\text{unb}} = S(\mathrm{U}(3) \times \mathrm{U}(2))$.
  - **Does it change what is asked?**
    - **Perturbatively (no Green–Schwarz $p$-form):** **NO — neither in $D = 4$ nor in any other even $D$!** Because $\tau = I_5$, both $p_0$ and $p_1$ feel **full $\mathrm{SU}(5)$** (exact same localized polynomial $\frac{1}{2} I_{D+2}^{\mathrm{SU}(5)}(F, R)$ as unbroken $\mathrm{SU}(5)$), and all 16 states stand with the same hand, so **$D = 4$ remains strictly unique** for $\Lambda^{\text{even}}(\mathbf{5})$.
    - **With a Green–Schwarz $p$-form (`M109` Q3):** In **$D = 8$**, the placeless field is **stricter** than `B2074`'s half-turn $h$: although the global 8D SM anomaly factorizes, the localized anomaly at $p_0, p_1$ is the **irreducible** full $\mathrm{SU}(5)$ $c_5(F)$, **shutting the $D = 8$ Green–Schwarz loophole**! (While $D = 12, 16, \dots$ remain GS-factorizable.)
  - **Pass / Fail for E4:** PASS if explicit anomaly check confirms full $\mathrm{SU}(5)$ localization at $p_0, p_1$ and $D = 4$ uniqueness.

- **E5 (Question 5 — How many of the 19 can come out under both rules, and what is lost beside the half-turn):**
  - **By the rule of every term:**
    - **Every *local* term (bulk + $p_0, p_1$, before EWSB, no non-local Wilson loops):** **`2` of 19 (`1` with running)** — the two gauge-coupling relations ($\alpha_1 = \alpha_2 = \alpha_3$), because every local point feels full $\mathrm{SU}(5)$ and all unbroken gauge zero modes have constant profile $D_m A_\mu = 0$! Meanwhile all `3` $d = e$ mass relations are **lost** (since $\chi \neq 1$ states stand as non-constant 2-forms while $\chi = 1$ states stand as constant 0-forms — or in distinct 2-form bundles — so $\mathrm{SU}(5)$-invariant terms at $p_0, p_1$ and derivative bulk terms split $Y_d \neq Y_e^T$), and $\theta$ is lost at $p_0, p_1$.
    - **If *every* gauge-invariant term includes non-local Wilson-loop operators $\operatorname{Tr}(W_A F_{\mu\nu})\operatorname{Tr}(W_A^\dagger F^{\mu\nu})$ (or EWSB-suppressed $H^\dagger F^2 H$ + $(H^\dagger F H)^2$):** **`0` of 19**!
  - **By the rule of the lowest terms alone:**
    - **Three free copies of forms (at $\operatorname{ord}(\eta) = 3$ where the 0-form Higgs doublet stands):** **`5` of 19 (`4` with running)** — `2` gauge relations + `3` $d = e$ mass relations (normalized bulk $L^2$ overlaps $\int |\psi_Q|^2 = \int |\psi_L|^2 = 1$ match, and `B2074`'s matter doubling is gone!), matching plain $\mathrm{SU}(5)$ without a $\mathbf{24}$ scalar. *(At $\operatorname{ord}(\eta) \neq 3$, no 0-form or 1-form Higgs doublet stands at all!)*
    - **Three waves with a direction (`B2084`'s 11 extra inputs):** **`13` of 19 (`12` with running)** (`+1` over `B2086`'s `12` because $d$ and $e$ share ONE bulk coupling $y_{de}$ instead of two!).
  - **What is lost beside the half-turn:** (1) The single tick `LP` ($t = 1$) and every $\exp(G_H) \mid 5$ history are lost (and for a standing 0-form Higgs doublet, all $3 \nmid |t|$ histories — including `(LP)^3` and `(LP)^5` — are lost too!); (2) uniqueness of `3 + 2` is lost (any partition `1+4`, `2+2+1`, `1^5`, etc., and any $\eta \in \widehat{G}_H$ with $\eta^5 \neq 1$ is equally allowed); (3) uniform 0-form standing matter is lost ($\chi \neq 1$ states stand as non-constant 2-forms); and (4) the $D = 8$ GS loophole is shut.
  - **Pass / Fail for E5:** PASS if explicit operator-rank matrix calculation (mirroring `B2086`!) confirms the exact rank / count under both rules and enumerates the first hyperbolic histories with $\exp(G_H) \nmid 5$ and with $3 \mid |t|$.

- **E6 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
