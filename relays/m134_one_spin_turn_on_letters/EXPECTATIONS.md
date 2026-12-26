# Pre-Registered Expectations — Card M134: What Does a Turn Do to the Letters, If All Directions Have One Spin? (Blind, P-939, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M134` (blind, `P-939`, strictly data-free, `0 of 19`; main's sealed thought `b9de0706...` was **not** read, and **`B2091`'s section 3 has been kept strictly closed** as instructed!)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M134`, and before opening `B2091` section 3.

## Pre-Registered Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Q1 — One spin in $M = D + 3 + 2N$ directions; turn reverses the `3` history directions and leaves the $D$ further and `2N` letter directions alone):**
  - Representing the `2N` letter directions by orthonormal gammas $e_j, f_j$ with creation/annihilation $\theta_j = \frac{1}{2}(e_j + i f_j)$, $\partial_j = \frac{1}{2}(e_j - i f_j)$ acting on $\Lambda^\bullet(\mathbb{C}^N)$ (letter-chirality $\Gamma_{\text{letters}} = (-i)^N \prod_j (e_j f_j) = (-1)^{\hat{N}}$):
  - For **$D$ even** (including $D = 4$, total dimension $M = D + 3 + 2N$ odd): the single irreducible spinor $S_D \otimes S_3 \otimes \Lambda^\bullet(\mathbb{C}^N)$ ($\dim 2^{D/2 + 1 + N}$) has central volume element $\omega_M = \pm 1$, forcing the Pin lift of the 3D history reflection to satisfy:
    $$P_3 = \gamma_1 \gamma_2 \gamma_3 = (\text{const}) \cdot \tilde\Gamma_D \otimes I_2 \otimes (-1)^{\hat{N}}.$$
  - Therefore, **even though the turn leaves all `2N` letter directions alone**, on a fixed $D$-dimensional chirality it multiplies a product of $k$ letters by **$(-1)^k$** (up to overall sign $\pm 1$, i.e., **all $N$ letters are taken to their opposites**, $\theta_j \mapsto -\theta_j$)!
  - **Is there another way for it to act?**
    - For **$D$ even** ($M$ odd) on ONE irreducible spinor: **NO** other linear lift exists (unique up to overall scalar $\pm 1$ / $\pm i$ by Schur's lemma; the two inequivalent irreps of $\operatorname{Cl}(M)$ only flip the overall sign, not $(-1)^k$).
    - For **$D$ odd** ($M$ even): **YES**, there are **two** lifts ($\gamma_1 \gamma_2 \gamma_3$ acting as `+1` on $k$ letters, and $\Gamma_* \gamma_1 \gamma_2 \gamma_3$ acting as `(-1)^k`).
  - **Pass / Fail for E1:** PASS if explicit $2^{D/2+1+N} \times 2^{D/2+1+N}$ Clifford matrices confirm $P_3 \propto \tilde\Gamma_D \otimes I_2 \otimes (-1)^{\hat{N}}$ (`err < 1e-12`) and uniqueness of the commutant up to scalar for $D$ even.

- **E2 (Q2 — Field is its own opposite [Majorana] AND turn done twice is nothing [$T^2 = +1$]):**
  - In **Lorentzian** signature $(1, D + 2 + 2N)$ (or $(D + 2 + 2N, 1)$, physical `1` time + `D - 1 + 3 + 2N` space; Majorana exists when $D + 2N \equiv 6 \pmod 8$, which holds for **$D = 4, N = 5$** since $14 \equiv 6 \pmod 8$!):
    - A Majorana reality structure $J = C K$ ($J^2 = +1$) fixes the phase $\alpha$ of any real Pin lift $U_T = \alpha P_{3+r}$ (forbidding multiplying by $i$).
    - For an involution reversing `r` real letter directions (`3 + r` reversed spatial directions total), the real Pin lift satisfies:
      $$U_T^2 = (-1)^{(3+r)(4+r)/2} = +1 \quad \Longleftrightarrow \quad r \equiv 0, 1 \pmod 4.$$
    - **If letters go to letters** ($R \in \mathrm{U}(N)$, reversing $m$ complex letters $\implies r = 2m$): $U_T^2 = (-1)^m = +1 \iff$ **$m$ MUST BE EVEN** ($m \in \{0, 2, 4\}$ for $N = 5$), turning **$q = N - m \in \{5, 3, 1\}$** letters to their opposites (`q = 5` is Q1; besides Q1, **`q = 3`** and **`q = 1`** are allowed!).
    - **Does the measure stand on the history itself then?** **YES!** For all odd $q = 5 - m \in \{5, 3, 1\}$, the Berezin measure $d\theta_1 \cdots d\theta_5$ transforms by $(-1)^q = -1$, cancelling $T(\mathrm{vol}_3) = -1$ so **$T(\text{measure}) = +1$ ALWAYS**! (Whereas for even $N$, $q = N - m$ is even and the measure flips sign!)
    - **If letter-conjugations ($\theta_j \leftrightarrow \partial_j$, $f_j \mapsto -f_j$) are also considered:** $r \equiv 1 \pmod 4$ (e.g. $r = 1, 5, 9$) also gives $U_T^2 = +1$, swapping $\Lambda^{\text{even}} \leftrightarrow \Lambda^{\text{odd}}$ (not preserving the Grassmann algebra of letters).
    - **Signature check (Euclidean vs Lorentzian):** We will ALSO explicitly compute Euclidean $(17, 0)$ / $(0, 17)$ (where $U_T^2 = (-1)^{m+1}$ flips to **odd $m \in \{1, 3, 5\} \iff$ even $q \in \{4, 2, 0\}$**, with $T(\text{measure}) = -1$ and Q1 failing $T^2 = +1$!) and check indefinite letter signatures so there is zero signature ambiguity!
  - **Pass / Fail for E2:** PASS if explicit $256 \times 256$ real Majorana matrices in $\operatorname{Cl}(1, 16)$ and $\operatorname{Cl}(16, 1)$ confirm $U_T^2 = +I$ iff $r \equiv 0, 1 \pmod 4$ ($m$ even $\implies q \in \{5, 3, 1\}$ for $N = 5$), and measure sign $= +1$ for all allowed letter-preserving $T$.

- **E3 (Q3 — Which of the three ways of `B2091` is that, for `5` letters in `4` further dimensions without an anomaly; and what do the other two say about what letters are?):**
  - Computing 4D anomaly cancellation across all $q \in \{0, 1, 2, 3, 4, 5\}$ letters turned: **only `q = 0`, `q = 2`, and `q = 5` are anomaly-free** (`q = 1, 3, 4` are anomalous — e.g. `q = 3` has a cubic $\mathrm{SU}(3)^3$ anomaly and zero weak doublets!).
  - Therefore, Q1 (`m = 0`, all `5` letters turned, $T_\theta = (-1)^k$) IS the **`q = 5` ("all five letters turned")** way — and **even with Q2's extra turns (`q = 3, 1`), `q = 5` is the UNIQUE anomaly-free way** under one Lorentzian Majorana spin with $T^2 = +1$!
  - **What the other two (`q = 0` and `q = 2`) say about what letters are:** Neither `q = 0` (none turned) nor `q = 2` (two turned = `B2095` / $G_{\text{SM}}$) can come from one Lorentzian Majorana spin with $T^2 = +1$ and Euclidean letter directions (both require odd $m \in \{5, 3\} \implies U_T^2 = -1$!). Thus `q = 0` and `q = 2` say that the letters either do **not** share one real Lorentzian spin with $4 + 3$ (separate/factored internal space), or the field is **complex / not Majorana** (or $T^2 = -1$), or the letter directions carry **indefinite / Euclidean** signature!
  - **Pass / Fail for E3:** PASS if after answering Q1 & Q2 and then opening `B2091` section 3, our `q = 5` identification matches one of `B2091`'s three ways and the other two are `q = 0` and `q = 2` (or exact equivalent).

- **E4 (Q4 — What does it not give?):**
  - `q = 5` (all `5` letters turned) leaves **$\mathrm{SU}(5)$ unbroken** — it does **NOT** give the `3 + 2` Standard Model split $G_{\text{SM}}$, does **NOT** uniquely select $D = 4$ (unlike `B2095`), eliminates the constant Lie-algebra brackets $S_2$, and does **NOT** give the light Higgs or `19` numbers.
  - **Pass / Fail for E4:** PASS if exact unbroken-group and spectrum verification confirms unbroken $\mathrm{SU}(5)$ (`24`), no `3 + 2` split, and no scalar mass protection.

- **E5 (Strict blindness & scope — `0 of 19`):** Strictly data-free, zero empirical inputs, sealed `b9de0706...` untouched, and `B2091` section 3 opened ONLY after Q1 & Q2 are fully computed and verified.
