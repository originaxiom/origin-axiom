# Pre-Registered Expectations — Card M124: All That Can Stand, If All That Can Stand Does (Blind, P-931, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02` (`agy-exp`), `agy/self-consistent-loop-2026-11-11`
- **Card:** `M124` (blind, `P-931`, strictly data-free, `0 of 19`; main's sealed answer `91039678...` NOT inspected)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M124`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — Complete census of forces, half-spin matter, and scalars from `B2085`'s closed list at $N = 5, D = 4$):**
  - `B2085`'s closed standing list (`225` components):
    - Quotient even ($X$-deg `0`, Left): $\mathbf{24} \oplus \overline{\mathbf{40}}$ (`64`);
    - Quotient odd ($X$-deg `0`, Left): $\overline{\mathbf{5}} \oplus \mathbf{45} \oplus \overline{\mathbf{15}}$ (`65`);
    - Ideal even ($X$-deg odd, Right): $3 \times (\mathbf{5} \oplus \overline{\mathbf{10}} \oplus \mathbf{1})$ (`48`);
    - Ideal odd ($X$-deg odd, Right): $3 \times (\mathbf{1} \oplus \mathbf{10} \oplus \overline{\mathbf{5}})$ (`48`).
  - **Forces (spin-1):** Exact Killing-form / Levi-radical check on $\mathfrak{g}_{\text{even}} = (\mathbb{C}^3 \otimes \Lambda^{\text{odd}}(\mathbf{5})) \rtimes (\mathbf{24} \oplus \overline{\mathbf{40}})$:
    - Maximal reductive subalgebra = $\mathbf{24} \oplus (3 \times \mathbf{1}) = \mathfrak{su}(5) \oplus \mathfrak{u}(1)^3$, where $3 \times \mathbf{1}$ is the exact center $Z(\mathfrak{g}_{\text{even}})$ (zero charge on all matter $\mathcal{I}_{\text{odd}}$; moreover, living at $X$-degree $p = 1$, geometrically internal scalars rather than 4D vectors $A_\mu$).
    - Nilradical $\overline{\mathbf{40}} \oplus 3\times(\mathbf{5} \oplus \overline{\mathbf{10}})$ has identically zero Killing form and cannot be Yang–Mills forces.
    - Thus **`1 × 24` ($\mathrm{SU}(5)$)** is the sole active 4D force (at most `3` uncoupled dark $\mathrm{U}(1)$'s if $p = 1$ vectors were allowed).
  - **Half-spin matter (spin-1/2):**
    - With `M122`'s $\mathfrak{g}_{\text{even}}$-closure + 4D anomaly cancellation: **unique maximal** anomaly-free set = **`3 × (1_R ⊕ 10_R ⊕ 5bar_R)`** (`48` Right-handed Weyl fermions; all of $S(0|5)_{\text{odd}}$ killed).
    - Without `M122` closure ($\mathrm{SU}(5)$ anomaly alone): **two incompatible maximal** sets — `3 × (1_R ⊕ 10_R ⊕ 5bar_R)` (`48`) vs `3×1_R ⊕ 2×10_R ⊕ 3×5bar_R ⊕ 1×5bar_L` (`43`, trading 1 chiral generation for 1 vector-like $\overline{\mathbf{5}}$ pair).
  - **Scalars (spin-0):** All even changes are anomaly-free and can stand as 4D scalars: **`1 × 24`** (if scalar copy allowed beside force), **`1 × 40bar`**, **`3 × 5`**, **`3 × 10bar`**, **`3 × 1`** (`112` total, or `88` excluding $\mathbf{24}$).
  - **Pass / Fail for E1:** PASS if exact matrix Killing-form, center, and Levi-decomposition computation of $\mathfrak{g}_{\text{even}}$ (dim `112`) confirms $\operatorname{rank}(B_{\text{Killing}}) = 24$, $\dim Z(\mathfrak{g}_{\text{even}}) = 3$, and exact matter/scalar counts.

- **E2 (Question 2 — Splitting strong from weak by itself, giving mass, and couplings by the volume vs in general):**
  - **Parting strong from weak ($\mathrm{SU}(5) \to S(\mathrm{U}(3) \times \mathrm{U}(2))$):** Explicit branching of all five even irreps (`24, 40bar, 5, 10bar, 1`) shows **ONLY `1 × 24`** contains a $(\mathbf{1}, \mathbf{1})_0$ singlet (none in $\overline{\mathbf{40}}, \mathbf{5}, \overline{\mathbf{10}}, \mathbf{1}$). *(Note: $\overline{\mathbf{40}}$ does not even contain a $(\mathbf{1}, \mathbf{2})_{\pm 1/2}$ Higgs doublet — only $(\mathbf{1}, \mathbf{2})_{-3/2}$!)*
  - **Giving mass & couplings:**
    - *By the Berezin–de Rham volume ($\int_{X_1}\int d^5\theta$, letter degree sum $= 5$, form degree sum $= 3$, without $\Phi^\dagger$):*
      - `3 × 5` ($k = 1$) couples to $\mathbf{10}_R \mathbf{10}_R$ ($u$-masses) and $\overline{\mathbf{5}}_R \mathbf{1}_R$ ($\nu$-Dirac), and has **ZERO** coupling to $\mathbf{10}_R \overline{\mathbf{5}}_R$ ($2 + 4 = 6 > 5$, so **$d$ and $e$ get ZERO mass by the volume alone!**);
      - `3 × 10bar` ($k = 3$) couples to $\mathbf{10}_R \mathbf{1}_R$;
      - `3 × 1` ($k = 5$) couples to $\mathbf{1}_R \mathbf{1}_R$ ($\nu^c$ Majorana);
      - `24` and `40bar` ($p = 0$) have **ZERO** volume couplings to matter $\otimes$ matter.
      - Moreover, if the $X_1$-volume coupling uses the raw wedge product $K_i \wedge K_j \wedge K_k \propto \varepsilon_{ijk}$ on flat `(LP)^3`, it is antisymmetric in $(i, j)$ and **kills** the symmetric $\mathbf{10}_{(i}\mathbf{10}_{j)}\mathbf{5}_k$ and $\mathbf{1}_{(i}\mathbf{1}_{j)}\mathbf{1}_k$ couplings unless a metric contraction on $TX_1$ is used!
    - *In general (allowing $\Phi^\dagger$ and all $\mathrm{SU}(5)$-invariant renormalizable Yukawas):* `3 × (5, 5^†)` gives all SM Dirac masses ($u, d, e, \nu$); `3 × 1` gives $\nu^c$ Majorana masses; `3 × (10bar, 10bar^†)` couples to $\mathbf{10}_R \mathbf{1}_R$ and $\overline{\mathbf{5}}_{[i}\overline{\mathbf{5}}_{j]}$ ($B/L$-violating, no SM-neutral VEV); **`24` and `40bar` STILL have ZERO renormalizable Yukawa couplings to standing matter** (`24, 40, 40bar` do not appear in $\Lambda^{\text{even}} \otimes \Lambda^{\text{even}}$), while $\mathbf{24}$ couples to scalars/forces and via higher-dim operators splits $\alpha_1, \alpha_2, \alpha_3$ and $d \neq e$ (`B2086` §3).
  - **Pass / Fail for E2:** PASS if exact $\mathrm{SU}(5) \to \mathrm{SU}(3)\times\mathrm{SU}(2)\times\mathrm{U}(1)_Y$ weight branching and exact $\mathrm{SU}(5)$ tensor-product / character inner products confirm every coupling and zero.

- **E3 (Question 3 — Unseen spectrum and mass protection):**
  - Unseen: `12` $X, Y$ bosons (+ `3` dark $\mathrm{U}(1)$'s if gauged), `3` $\nu^c$, and the scalar zoo (`1 × 24`, `1 × 40bar`, `3 × 10bar`, `3` color triplets + `2` extra Higgs doublets in `3 × 5`, `3 × 1` — `110` of `112` complex/real scalar slots unseen!).
  - **Mass protection:** **Nothing** keeps any scalar light (bare $\Phi^\dagger \Phi$ mass allowed for all) and nothing forces them heavy (full gauge hierarchy & doublet–triplet splitting fine-tuning required); `3 × 1_R` ($\nu^c$) has allowed Majorana masses (`B2083`) so nothing keeps it light; $M_{X,Y} \propto \langle \mathbf{24} \rangle$ is free; **ONLY** the chiral charged fermions `3 × (10_R ⊕ 5bar_R)` are protected and kept light until EWSB.
  - **Pass / Fail for E3:** PASS if explicit invariant-mass bilinear count confirms bare mass terms exist for every scalar irrep and for $\mathbf{1}_R$ and for none of `3 × (10_R ⊕ 5bar_R)`.

- **E4 (Question 4 — Principle on open lists, plain theory, and non-change fields):**
  - **Unusable (diverges to $\infty$) whenever the candidate list is not closed:** In the plain 4D $\mathrm{SU}(5)$ theory it forces infinitely many forces, infinitely many anomaly-free fermion sets, and infinitely many scalars; on $X_1$ for general non-change fields (`B2076` blocks $B_\ell^\pm$ for all $\ell \ge 0$, arbitrary bundles and irreps) it likewise forces infinitely many spins and representations. Hence the principle *depends* on `B2085`'s closed list and cannot replace it.
  - **Pass / Fail for E4:** PASS if explicit infinite families are exhibited for both plain $\mathrm{SU}(5)$ and non-change fields on $X_1$.

- **E5 (Question 5 — Do other even $D$ or other $N$ come back when nothing is shut out by hand?):**
  - **YES — BOTH!**
    - **Other $N$:** Every even $N \ge 2$ stands with real/vector-like charged matter in all $D = 4m$; **every odd $N \ge 5$** ($N = 5, 7, 9, \dots$) stands with chiral charged matter in all $D \in \{4, 8, \dots, 2N - 6\}$ ($N = 5$ is only the *smallest* chiral charged $N$).
    - **Other $D$ even at $N = 5$:** (i) Without demanding chiral charged matter, every $D = 8, 12, 16, \dots$ stands (with $\mathrm{SU}(5)$ force + scalars + `3 × 1_R` neutral fermions, plus optional $\overline{\mathbf{5}}_L \oplus \overline{\mathbf{5}}_R$ without `M122` closure) and every $D = 2, 6, 10, \dots$ stands (bosons + optional vector-like $\overline{\mathbf{5}}$ pair); (ii) without shutting out Green–Schwarz $p$-forms by hand, **every $D = 12, 16, 20, \dots$** comes back even WITH chiral charged `3 × (10_R ⊕ 5bar_R)` (and $D = 8$ as well if $h$ is used).
  - **Pass / Fail for E5:** PASS if explicit $(N, D)$ survival census confirms every regime cleanly.

- **E6 (Strict scope — `0 of 19`):** Blind, strictly data-free, no empirical numbers touched.
