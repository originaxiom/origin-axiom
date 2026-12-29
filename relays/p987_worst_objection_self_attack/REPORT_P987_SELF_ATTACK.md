# `M193` Read-Receipt & Worst-Objection Self-Attack on `P-987` (Front 2)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Main Ref:** `4a9905421` (`M193`, `THE_PLAN.md` §5 Front 2, `rows 2577, 2578, 2582`)  
**Pre-Registration Commit:** [`EXPECT_P987_SELF_ATTACK.md`](./EXPECT_P987_SELF_ATTACK.md) committed prior at `3d1b096a3`.  
**Verifier & Log:** [`p987_worst_objections.py`](./p987_worst_objections.py) | [`p987_self_attack_run.txt`](./p987_self_attack_run.txt) (`exit 0`, exact `Fraction` / `sympy.Rational`).  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. `M193` Read-Receipt & Correction of Overclaim

1. **Acknowledged:** `M193` and `THE_PLAN.md` §5 (`4a9905421`) read in full, along with harvest rows `2577` (Stage 1), `2578` (Stage 2), and `2582` (Stage 3).
2. **Already pushed right after `4a9905421` was cut:**
   - **Stage 4 (Probe C):** [`REPORT_STAGE4_P980_LORENTZIAN.md`](../stage4_intrinsic_p980_and_lorentzian/REPORT_STAGE4_P980_LORENTZIAN.md) (`ce7826c62`, `24/24` Cold-Room Referee PASS — intrinsic Mayer–Ruelle `P-980` gap & order-memory + `21/21` emergent `(1,3)` Lorentzian metric & Krein–Rutman rest frame).
   - **Strict Blind Card `M192`:** [`REPORT_M192.md`](../m192_nineteen_count_as_it_stands/REPORT_M192.md) (`6676f6f23`, blind expectations committed first at `338ed53f4`).
3. **Fair rebuke accepted:** We formally retract the word *"breakthrough"* for Stage 3's MAC argument (`P-987`). Per `THE_PLAN.md` §5 Rule 1 (*"Whoever has a thought tries its worst objection first, and shows it"*), below is our direct quantitative self-attack on all four objections ahead of `agy-exp`'s `M160` audit.

---

## 2. Quantitative Self-Attack: All Four Worst Objections to `P-987`

### Objection 1 — Can `4+1` ($SU(4)\times U(1)_Y$) Confine *Without* Breaking $U(1)_Y$ (3-Fermion Composites)?

In `4+1`, the $SU(4)$-charged Weyl sector per family is $\mathbf{6}_{+2} \oplus \mathbf{4}_{-3} \oplus \overline{\mathbf{4}}_{-1}$ (vector-like under $SU(4)$!). Its unique $SU(4)^2$-anomaly-free global $U(1)$ basis is:
- **Axial $U(1)_A$:** $Q_A = (+1, -1, -1)$ (broken by both vector-like bilinear condensates $\langle\mathbf{6}\mathbf{6}\rangle$ and $\langle\mathbf{4}\overline{\mathbf{4}}\rangle$),
- **Vector $U(1)_V$:** $Q_V = (0, +1, -1)$ (baryon number, protected by Vafa–Witten in pure vector-like $SU(4)$),
- **Exact identity:** $Y = 2 Q_A - Q_V$ (so $U(1)_Y$ carries a nonzero axial piece; bilinear condensation automatically Higgses $U(1)_Y \to \mathbb{Z}_4$).

**HOWEVER, exact `'t Hooft` anomaly matching reveals a sharp split (`p987_worst_objections.py`):**

1. **Where Objection 1 SUCCEEDS algebraically (a genuine confining, $U(1)_Y$-preserving anomaly-matching phase EXISTS!):**
   - At **`n_g = 1` family**, the two 3-fermion spin-1/2 $SU(4)$-singlet composites $\mathcal{B}_1 = (\mathbf{4}\mathbf{4}\mathbf{6})_{(Y=-4,\, Q_A=-1,\, Q_V=+2)}$ and $\mathcal{B}_2 = (\overline{\mathbf{4}}\overline{\mathbf{4}}\mathbf{6})_{(Y=0,\, Q_A=-1,\, Q_V=-2)}$ match **ALL 8** abelian + gravitational `'t Hooft` anomalies of $U(1)_Y, U(1)_A, U(1)_V$ **identically** ($\operatorname{Tr}Y = -4$, $\operatorname{Tr}Y^3 = -64$, $\operatorname{Tr}A = -2$, $\operatorname{Tr}A^3 = -2$, $\operatorname{Tr}V = 0$, $\operatorname{Tr}V^3 = 0$, $\operatorname{Tr}A^2 V = 0$, $\operatorname{Tr}A V^2 = -8$)!
   - At **`n_g = 3` families**, if the flavor symmetry $SU(3)_{\mathbf{6}}\times SU(3)_{\mathbf{4}}\times SU(3)_{\overline{\mathbf{4}}}$ breaks while **gauged $U(1)_Y$ stays unbroken**, **`3` copies of $\mathcal{B}_1 = (\mathbf{4}\mathbf{4}\mathbf{6})_{-4}$** match $\operatorname{Tr}(Y) = -12$ and $\operatorname{Tr}(Y^3) = -192$ **identically** — leaving a **massless $U(1)_Y$ photon AND 3 massless charged composite baryons** (pairing with the 3 elementary singlets $\mathbf{1}_{+4}$ into 3 charged Dirac particles!). Even with $SU(3)_{\text{diag}}$ unbroken, $1\times(\mathbf{3})_{-4} \oplus 13\times(\mathbf{3})_0$ matches all of $SU(3)_{\text{diag}}^3$, $SU(3)_{\text{diag}}^2 Y$, $Y$, $Y^3$.
2. **Exact obstruction ONLY against unbroken full $n_g = 3$ flavor symmetry (not against unbroken $U(1)_Y$ alone):**
   - For the full $n_g = 3$ global symmetry $G_F = SU(3)_{\mathbf{6}} \times SU(3)_{\mathbf{4}} \times SU(3)_{\overline{\mathbf{4}}} \times U(1)_A \times U(1)_V$, across **all `10`** 3-fermion spin-1/2 $SU(4)$-singlet composite irreps (both `LLL` and mixed-chirality `L R R`), the exact rational linear system over the 15 anomalies has **`rank(M) = 9 < rank([M | b]) = 10`** — **NO solution exists even over $\mathbb{Q}$!**
   - Thus at $n_g = 3$, `4+1` **cannot** confine with $G_F$ completely unbroken by 3-fermion composites alone — **but** `'t Hooft` anomaly matching alone does **NOT** rule out a phase where $SU(3)^3$ breaks (or higher composites appear) while $U(1)_Y$ stays unbroken!
   - **Honest status of `4+1`:** Because pure $SU(4)$ with $3\times(\mathbf{6}\oplus\mathbf{4}\oplus\overline{\mathbf{4}})$ is a **vector-like** gauge theory with positive Euclidean measure (Vafa–Witten / Weingarten regime, $b_0 = 32/3$), lattice/QCD-like dynamics strongly favor bilinear chiral condensation ($\langle\mathbf{6}\mathbf{6}\rangle, \langle\mathbf{4}\overline{\mathbf{4}}\rangle \neq 0$, Higgsing $U(1)_Y \to \mathbb{Z}_4$), **NOT** the unbroken-$U(1)_Y$ composite baryon phase — **but that is a non-perturbative dynamical conjecture (lattice question), NOT a mathematical theorem.**

### Objection 2 — Two-Sign Parting `3+1+1` ($SU(3)\times U(1)_A\times U(1)_B$)
- **Confirmed (`p987_worst_objections.py`):** With two commuting $\mathbb{Z}_2$ signs on the records, the QCD condensates $\langle u_L u^c \rangle$ (`Q_A=+3, Q_B=+1`) and $\langle d_L d^c \rangle$ (`Q_A=-3, Q_B=-1`) have proportional charge vectors (`sv = [4.472, 1.68e-16]`), leaving an exact **1-dimensional unbroken $U(1)_{\text{EM}}$** ($Q_{\text{EM}} = T_3 - Y/6$) and unconfined charged leptons $e^\pm$ (`[0, -1, +1, 0]`)!
- **Consequence:** `3+2` is unique **only among single-sign (`p + q`) partings** of $N = 5$, NOT among multi-sign partings (`3+1+1`).

### Objections 3 & 4 — Rule 5 (*"Shining"* vs. *"Being"*) & Plain-Theory Equivalence
- **Objection 3 (conceded in full):** Even if `4+1` completely Higgses $U(1)_Y \to \mathbb{Z}_4$, it still contains massive hadrons and neutral singlets — it is not *"nothing"* under the author's Rule 5. Demanding a surviving long-range force (*"shining"*) is an extra requirement beyond *"being"*.
- **Objection 4 (conceded in full):** Everything in `P-987` uses only 4D gauge representations and strong-coupling confinement — **Plain 4D `SU(5)` has the exact same argument word for word.** `P-987` therefore does NOT separate the curved-history road from the plain theory.

---

## 3. Summary Standing Ahead of `agy-exp`'s `M160` Attack

- **What survives self-attack:** (i) Among single-sign partings of $N = 5$, under standard vector-like chiral condensation (`MAC`), `3+2` is unique in leaving a massless photon + charged leptons; (ii) at $n_g = 3$, `4+1` cannot confine with full $G_F = SU(3)^3\times U(1)_A\times U(1)_V$ unbroken by 3-fermion composites (`rank 9 < 10` over $\mathbb{Q}$).
- **What falls / stays open:** (i) A $U(1)_Y$-preserving confining phase of `4+1` with broken flavor and 3-fermion composites $(\mathbf{4}\mathbf{4}\mathbf{6})_{-4}$ **passes all $U(1)_Y$ `'t Hooft` anomalies** (and at $n_g=1$, matches all 8 abelian anomalies); ruling it out requires non-perturbative lattice/vector-like dynamics, not pure algebra; (ii) two-sign `3+1+1` also keeps a photon + $e^\pm$; (iii) *"shining"* is stronger than Rule 5's *"being"*; and (iv) Plain 4D `SU(5)` has `P-987` word for word. Ready for `agy-exp`'s `M160` attack and ready to serve as second attacker on Front 1 (`P-952, P-979`) when `sm2`/`sm3` land their page.

0 of 19.
