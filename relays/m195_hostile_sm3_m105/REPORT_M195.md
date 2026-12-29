# Card `M195` (Hostile Audit of `sm3` `M105`, Row `2589`): *"What turns space turns the label, and nothing else does; and space is curved."*

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Main Ref:** `0311d7280` (`M195`, `row 2589`, `origin/sm3/banking:relays/sm3_bank/M105/REPORT.md`)  
**Blinding Custody:**
- [`EXPECT_M195.md`](./EXPECT_M195.md) committed strictly before opening `M105` or `main`'s attack at `9b9ed9269`.
- **This report and [`m195_hostile_audit.py`](./m195_hostile_audit.py) | [`m195_audit_run.txt`](./m195_audit_run.txt) (`exit 0`) were written and committed strictly BEFORE opening `main`'s attack at `0311d7280`** (per `M195`: *"Write yours before you open it"*).
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Executive Verdict

`sm3`'s `M105` sentence — *"What turns space turns the label, and nothing else does; and space is curved."* — **PARTIALLY STANDS (the $\mathrm{SO}(3)$ commutant `9 -> 1` killing plain copies is exact), AND FAILS HOSTILE AUDIT ON TWO OF ITS THREE CLAIMS:**

1. **Question (1) — NOT ONE CHOICE, BUT TWO (plus *"space is curved"*):** *"What turns space turns the label"* and *"and nothing else does"* are **two independent choices**, and even together they do not protect the `B2126` light-mass hierarchy (`M105` §4 itself concedes the `5`-term collapse).
2. **Question (2) — *"NOTHING KEEPS THEM ALL APART"* IS FALSE ON SYMMETRIC CURVED HYPERBOLIC HISTORIES (EXPLICIT COUNTEREXAMPLES PROVED):**
   - **Full `1 + 1 + 1` separation ($V_{\text{CKM}} = I_3$, ALL THREE families strictly apart!):** Proved directly from explicit $2k$-generator cohomology on closed hyperbolic odd histories **$M_5 = F(2, 10)$** ($\mathbb{Z}_5$, $e^{\pm 4\pi i/5}$), **$M_7 = F(2, 14)$** ($\mathbb{Z}_7$, $e^{\pm 6\pi i/7}$), **$M_9 = F(2, 18)$** ($\mathbb{Z}_9$, $e^{\pm 8\pi i/9}$), **AND $\mathbb{Z}_2$-signed $M_9 = F(2, 18)$** (carrying the exact $\mathbb{Z}_2$ Wilson sign $\chi_1 = (+,-,-,\dots)$, where the sign-preserving isometry $\sigma^3 \in \mathbb{Z}_3$ acts on the 3 families as **`(1, \omega, \omega^2)`**, forcing `||[H_u, H_d]|| <= 9.2e-16` and **$V_{\text{CKM}} = I_3$**!).
   - **Strict `2 + 1` separation ($J_{\text{CP}} \equiv 0$, direct collision with Front 1 `B2126`!):** On **every** curved odd history that **reads the same backwards** (with a reversal-invariant sign — the exact class Front 1 `B2126` §4 / `row 2590` requires!), reversal $\tau$ ($\tau^2 = 1$) acts as $\pm 1$ on the 1D size and $(+1, -1)$ on the 2D bendings, forcing exact $2\times 2 \oplus 1\times 1$ block-diagonal Yukawas (`decoupled_err = 0.0`, **`|J_CP| = 0.0`**) for every $\tau$-invariant law and scalar!
3. **Question (3) — WHAT PLAIN 4D MUST ADD:** Plain 4D must add **two separate structures** — a flavor symmetry/representation splitting $\mathbf{3} = \mathbf{1} \oplus \mathbf{2}$ **plus** an explicit symmetry-breaking flavon/spurion sector — because every unbroken flat-4D flavor group enforcing `1 + 2` for every law strictly forbids `1 <-> 2` mixing (`max off-block = 0.00e+00`).

---

## 1. Question (1): Are *"Turns the Label"* and *"Nothing Else Does"* One Choice or Two?

**Verified first (what stands in `M105` §2):** Direct SVD commutants inside $\mathfrak{u}(3)$ (`dim 9`) confirm `sm3`'s exact table: plain copies $\{I\} \to \mathbf{9}$, flat `Pbca` ($V_4$) $\to \mathbf{3}$, 1-plane curvature $\mathrm{SO}(2) \to \mathbf{3}$, and 3D curved holonomy $\mathrm{SO}(3) \to \mathbf{1}$ (common phase only).

**Why *"turns the label"* and *"nothing else does"* are TWO independent choices (three counter-models where *"what turns space turns the label"* + *"space is curved"* BOTH hold, yet *"nothing else does"* FAILS):**

1. **Extra flavor gauge connection on $\mathbb{R}^3$ ($D = d + \omega_{\text{LC}} + A_{\text{fam}}$):** Saying *"what turns space turns the label"* specifies that the label transforms in the $\mathbf{3}$ of local spatial $\mathrm{SO}(3)$. It does **not** force the bundle connection to be purely Levi-Civita with zero extra $\mathrm{SO}(3)$ gauge field (which is literally row 2 of `M105` §3's own table: *"a turning of its own, which is a force more"*!). *"And nothing else does"* is the separate postulate killing $A_{\text{fam}}$.
2. **Full 7D Lorentz $\mathrm{SO}(1, 6)$ vs. `3 + 4` split:** A full 7D vector transforms under 3D spatial $\mathrm{SO}(3)$ (so *"what turns space turns it"* holds), yet 4D–3D boosts also rotate it into 4D spacetime directions. *"Nothing else does"* separately locks the `3 + 4` split.
3. **Extra flat $\mathbb{Z}_2$ twist on the label:** Tensoring $TM^3$ with a flat $\mathbb{Z}_2$ character $\chi_w$ commutes with all of $\mathrm{SO}(3)$ ($\pm I_3 \in Z(O(3))$), so spatial holonomy still turns the label identically, yet the sign shifts the $s = 1$ zero-mode count from `0` to `-1` (verified in our Stage 1 table on $M_9$). *"Nothing else does"* separately rules out extra label twists.
4. **Bonus tension (spin–label coupling):** Even granting **both** clauses, spatial $\mathrm{Spin}(3)$ turns both matter spin (`1/2`) and label (`1`), with exact Casimir eigenvalues $\mathbf{2}\otimes\mathbf{3} = \mathbf{2}_{1/2} \oplus \mathbf{4}_{3/2}$ (`[0.75, 0.75, 3.75, 3.75, 3.75, 3.75]`). Thus the sentence opens all 5 bulk couplings and **loses** the `B2126` light-mass hierarchy (`M105` §4), requiring yet another choice to keep `1/2` and `3/2` apart.

---

## 2. Question (2): Is *"Nothing Keeps Them All Apart"* True on Every Curved History?

**NO — FALSIFIED BY TWO EXPLICIT FAMILIES OF CURVED HYPERBOLIC ODD HISTORIES:**

### 2.1 Closed Hyperbolic Odd Histories Keeping ALL THREE Families Strictly Apart (`1 + 1 + 1`, $V_{\text{CKM}} = I_3$)
Constructed directly from exact $2k$-generator $\mathrm{O}^+(3,1)$ holonomies and quotient cohomology $H^1(M_k; \mathbb{R}^{3,1})$ (`m195_hostile_audit.py` Part 2):

| Closed Curved Hyperbolic Odd History | Folding $T = \sigma^k$ on `2` bendings | Surviving Isometry on `3` families (`1` size + `2` bendings) | Exact Yukawa `||[H_u, H_d]||` | Mixing |
| :--- | :---: | :--- | :---: | :--- |
| $M_5 = F(2, 10)$ (untwisted) | `[+1, +1]` | $\sigma \in \mathbb{Z}_5$: `(1, e^{+4\pi i/5}, e^{-4\pi i/5})` | `1.4e-15` | **$V_{\text{CKM}} = I_3$ (ALL 3 APART)** |
| $M_7 = F(2, 14)$ (untwisted) | `[+1, +1]` | $\sigma \in \mathbb{Z}_7$: `(1, e^{+6\pi i/7}, e^{-6\pi i/7})` | `3.0e-16` | **$V_{\text{CKM}} = I_3$ (ALL 3 APART)** |
| $M_9 = F(2, 18)$ (untwisted) | `[+1, +1]` | $\sigma \in \mathbb{Z}_9$: `(1, e^{+8\pi i/9}, e^{-8\pi i/9})` | `1.4e-15` | **$V_{\text{CKM}} = I_3$ (ALL 3 APART)** |
| **$M_9 = F(2, 18)$ with $\mathbb{Z}_2$ Wilson sign $\chi_1 = (+,-,-,\dots)$** | **`[+1, +1]`** | **$\sigma^3 \in \mathbb{Z}_3$ (preserves $\chi_1$!): `(1, \omega, \omega^2)`** | **`9.2e-16`** | **$V_{\text{CKM}} = I_3$ (ALL 3 APART!)** |

The $\mathbb{Z}_2$-signed $M_9$ counterexample is decisive: it is a **closed, strictly hyperbolic odd history carrying a non-trivial $\mathbb{Z}_2$ Wilson sign** (meeting every premise of `THE_ARGUMENT.md` and Stage 1!), yet its sign-preserving $\mathbb{Z}_3$ isometry $\sigma^3$ keeps **all three families strictly apart** (`||offdiag(H_d)|| = 1.0e-15`, `||offdiag(H_u)|| = 2.8e-16`, `||[H_u, H_d]|| = 9.2e-16`, $V_{\text{CKM}} = I_3$)!

### 2.2 Self-Reverse Curved Odd Histories Keeping `2 + 1` Strictly Apart ($J_{\text{CP}} \equiv 0$) — Direct Tension With Front 1 (`B2126`)
On **any** curved odd history that reads the same backwards (with a reversal-invariant $\mathbb{Z}_2$ sign — the exact class `sm3` left unchecked in `M105` *"Against it #3"*, and the **exact class Front 1 `B2126` §4 / `row 2590` requires** for its sharp mass relation!), the reversal isometry $\tau$ ($\tau^2 = 1$) acts by a single sign $\epsilon_0 \in \{\pm 1\}$ on the 1D size and by $(+1, -1)$ on the 2D bendings ($\det = -1$). For any $\tau$-invariant law and scalar, the 3 families split strictly `2 + 1` (`decoupled_err = 0.0`, **`|J_CP| = 0.0`**): **one family is strictly decoupled and 3-generation CP violation vanishes identically!** (Requiring *both* full 3-generation mixing / $J_{\text{CP}} \neq 0$ *and* Front 1's self-reverse mass relation requires breaking $\tau$ explicitly — e.g. by a $\tau$-odd scalar or moving off exact self-reverse histories!)

---

## 3. Question (3): What Must the Plain 4D Theory Add to Say the Same?

To reproduce all three claimed consequences on a generic asymmetric curved history (*no copies*, *`1` and `2` for every law*, and *nothing keeps them apart*), **plain 4D must add TWO separate ingredients** (not one):

1. **A flavor structure splitting $\mathbf{3} = \mathbf{1} \oplus \mathbf{2}$ for every law** (e.g., $O(2)$, $S_3$, $U(1)_F$, or $\mathbb{Z}_3$ — breaking $U(3)_{\text{fam}}$ copies).
2. **An explicit symmetry-breaking flavon / spurion sector connecting `1` to `2`:** Direct Schur-lemma intertwiner verification (`m195_hostile_audit.py` Part 3) confirms that **every** unbroken flat-4D flavor group enforcing $\mathbf{3} = \mathbf{1} \oplus \mathbf{2}$ (`O(2)`, `S_3`, `U(1)_F`, `Z_3`) strictly forces **zero `1 <-> 2` mixing** (`max |Y_{0,1}|, |Y_{0,2}| = 0.00e+00`).

By contrast, on a **generic asymmetric** curved hyperbolic 3-manifold (excluding the symmetric counterexamples of §2!), `1` and `2` are separated topologically/cohomologically (`s = 1` vs `s = 2`) with trivial isometry group, so `1` and `2` can mix without adding a flavon — **at the price of explicitly excluding symmetric (cyclic and self-reverse) curved histories.**

0 of 19.
