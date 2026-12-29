# Card `M192` (Strict): Count of the Nineteen on `docs/THE_ARGUMENT.md` As It Stands (With a Doublet Put In) vs. Plain One-Force `SU(5)`

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Main Ref:** `6735da673` (`M192`, `docs/THE_ARGUMENT.md`, `B2086`, `B2087`, `B2126`, `sm3` `M101` row `2566`)  
**Blinding Custody:** [`EXPECT_M192.md`](./EXPECT_M192.md) committed strictly before reading any `6735da673` file at `338ed53f4`.  
**Verifier & Log:** [`m192_count_verify.py`](./m192_count_verify.py) | [`m192_verify_run.txt`](./m192_verify_run.txt) (`exit 0`, random synthetic matrices only, Haar $U(3)^5$ check `1.62e-15`).  
**Policy:** Strictly **`0 of 19`** (*"a count, and nothing laid beside anything"*), **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. The Count (Same Two Rules, Same Words)

Premises taken from `docs/THE_ARGUMENT.md` as it stands (with a doublet put in — embedded in a bulk $\mathbf{5}_H$ whose triplet is projected by the Wilson sign so `SU(5)` stays unbroken at every point, `B2087` §4):
- The $\mathbb{Z}_2$ sign on the two records is **put in** (lines 13–14).
- The loop round both records does nothing to the letters (**derived**, `sm3` `M101`, row `2566`).
- The two special points $p_1, p_2$ are alike (**derived**), so **neither point hears the sign** (`B2087` Theorems 1–3): every local term at the bulk AND at the two alike points must be invariant under the full `SU(5)`.

Comparing `docs/THE_ARGUMENT.md` (7D, non-renormalizable, sign on the records + doublet put in) and the **plain 4D theory with one force** (`SU(5)` + `24_H` + `5_H`, renormalizable) under the **exact same two rules**:

| Theory | (a) Every local term nothing forbids (at the two points too) | (b) `sm3`'s rule: every term the law's own loops ask for | Is `B2126`'s Long Relation among them? |
| :--- | :--- | :--- | :--- |
| **`docs/THE_ARGUMENT.md` as it stands** (7D + sign on records + doublet $\mathbf{5}_H$ put in) | **Before $\langle H \rangle \neq 0$:** **`2`** before running (**`1`** with running, gauge only; **`0`** if non-local Wilson-line operators $\operatorname{Tr}(W F^2), (\operatorname{Tr} W F)^2$ are also allowed).<br>**After $\langle H \rangle = v \neq 0$ (full `19`):** **`0 of 19`** (`1` before running / **`0`** with running from dim-6 $H_5^\dagger F^2 H_5$ alone; **`0`** even before running once dim-8 $(H_5^\dagger F H_5)^2$ enters). | **Before $\langle H \rangle \neq 0$:** **`2`** before running (**`1`** with running; at both alike points 1-loop bosons weigh `(5, 5, 5)` identically).<br>**After $\langle H \rangle = v \neq 0$ (full `19`, strictly — 7D law is not closed!):** **`0 of 19`** (`1` before running / **`0`** with running once 7D 1-loop divergent $H_5^\dagger F^2 H_5$ is included; **`0`** even before running with 2-loop $(H_5^\dagger F H_5)^2$). *(If $v^2/\Lambda^2$ is neglected as an estimate rather than a law: **`2`** before running / **`1`** with running, matching `B2087` §5.)* | **NO** (lost under **both** Rule (a) and Rule (b); exact premises listed in §3 below). |
| **Plain 4D theory with one force** (`SU(5)` + `24_H` + `5_H`, 3 copies) | **`0 of 19`** (higher-dim $\Sigma_{24}$ operators split all 3 gauge couplings to `rank = 3` and split $Y_d$ from $Y_e^T$). | **`5 of 19`** before running (**`4 of 19`** with running, unknown $M_X$): `2` (`1` with running) gauge relations + `3` down/lepton Yukawa relations (`10 / 13` free Yukawa invariants). Law is renormalizable (closed), so loops never ask for dim-$>4$ $\Sigma_{24}$ or $H_5^\dagger F^2 H_5$ terms! | **Rule (a): NO** (lost to $\frac{1}{\Lambda}\mathbf{10}\,\Sigma_{24}\,\overline{\mathbf{5}}\,\overline{\mathbf{5}}_H$).<br>**Rule (b): YES** (automatically implied by $Y_e(M_X) = Y_d(M_X)^T$ at 1-loop for rank-1 $Y_u$, `rel_diff = 2.87e-15`; mild $O(y_c^2/y_t^2)$ blur from $y_c \neq 0$). |

---

## 2. Sector-by-Sector Breakdown of the `19` (Verified in `m192_count_verify.py`)

1. **Gauge couplings (`3` of `19`: $g_3, g_2, g_1$):**
   - Pure local `SU(5)` $\operatorname{Tr}(F^2)$ gives `(0.5, 0.5, 0.5)` (`rank = 1`), leaving **`2`** relations before running (**`1`** after running with unknown matching scale $M_X$).
   - Once the doublet gets its value $\langle H_5 \rangle = (0,0,0,0,v)^T$:
     - Local `SU(5)`-invariant dim-6 $H_5^\dagger F_{\mu\nu} F^{\mu\nu} H_5$ gives **`(0, 0.25, 0.15)`** (exact ratio `(0, 5, 3)` on $(g_3^{-2}, g_2^{-2}, g_1^{-2})$, uniform across all 3 $SU(2)$ generators to `< 1e-15`!), raising gauge rank from `1 -> 2`: leaving **`1`** relation before running and **`0`** with running!
     - Local `SU(5)`-invariant dim-8 $(H_5^\dagger F_{\mu\nu} H_5)^2$ gives `W^+- = 0, W3 = 0.25, B = 0.15, W3-B = -0.1936`, splitting neutral EW couplings and dropping even the pre-running count to **`0`**.
     - In 7D (`[g_7^2] = M^{-3}`, non-renormalizable), the 1-loop box $\int d^7 k / k^6 \sim \Lambda_{\text{UV}}$ **asks for** $H_5^\dagger F^2 H_5$ under `sm3`'s Rule (b) (unlike 4D Plain `SU(5)`, whose renormalizable loops never ask for dim-6 operators!).
   - In Plain `SU(5)` under Rule (a), $\operatorname{Tr}(F^2)$, $\operatorname{Tr}(\Sigma_{24} F^2) \to (1, -1.5, -0.5)$, and $(\operatorname{Tr}(\Sigma_{24} F))^2 \to (0, 0, 15)$ span **`rank = 3`** (`0` gauge relations). (Non-local Wilson-line operators $\operatorname{Tr}(W F^2) \to (0.5, -0.5, -0.1)$ and $(\operatorname{Tr}(W F))^2 \to (0, 0, 2.4)$ also span **`rank = 3`** if non-local terms are permitted in Rule (a).)
2. **Strong CP phase (`1` of `19`: $\bar{\theta}$):**
   - **`0` predictions** under both rules in both theories. Because the two alike fixed points $p_1, p_2$ are invariant under $T$ (and alike), $\theta \operatorname{Tr}(F\wedge F)|_{p_1} + \theta \operatorname{Tr}(F\wedge F)|_{p_2} = 2\theta \operatorname{Tr}(F\wedge F)$ is neither forbidden nor cancelled by $T$ (`B2086` §4).
3. **Higgs potential (`2` of `19`: $\mu^2, \lambda$):**
   - **`0` predictions** under both rules in both theories ($\mu^2 |H_5|^2$ and $\lambda |H_5|^4$ are both `SU(5)`-invariant and demanded by gauge/Yukawa loops).
4. **Yukawa / flavor parameters (`13` of `19`: `9` charged masses + `4` CKM):**
   - **Plain `SU(5)` Rule (b):** Exact parameter-space Jacobian rank of $(Y_u = Y_u^T, Y_d, Y_e = Y_d^T) \mapsto 13$ Haar-invariant SM observables is **`10 / 13`** (`sv[9] = 2.86e-2`, `sv[10..12] <= 1.73e-8`) $\implies$ **`3` exact Yukawa relations** (`Y_e(M_X) = Y_d(M_X)^T`; the 2 extra GUT phases live only in $X, Y$ couplings, not in the `19`).
   - **`docs/THE_ARGUMENT.md` Rule (a) AND Rule (b):** **`0` of `13`** (proved directly in §3 below).

---

## 3. Is the Long Relation of `B2126` Among Them — and By Which Premise Is It Lost?

**Verdict:**
- **In `docs/THE_ARGUMENT.md` as it stands (with a doublet put in): NO** — under **both** Rule (a) and Rule (b).
- **In Plain `SU(5)`: NO under Rule (a)** (lost to $\frac{1}{\Lambda}\mathbf{10}\,\Sigma_{24}\,\overline{\mathbf{5}}\,\overline{\mathbf{5}}_H$, `rel_diff = 0.909`), **YES under Rule (b)** (holds as a consequence of $Y_e(M_X) = Y_d(M_X)^T$ at 1-loop for rank-1 $Y_u$, `rel_diff = 2.87e-15`, blurred only by $O(y_c^2/y_t^2) = 8.89 \times 10^{-4}$ at $y_c/y_t = 0.05$).

**Exact Premises by Which the `B2126` Long Relation Is Lost on `docs/THE_ARGUMENT.md` As It Stands:**

1. **Lost directly under `sm3`'s Rule (b) (and Rule (a)) to 1-loop brane kinetic counterterms at the two alike points (`sm3` `M89`, `B2126` §4):**
   - Because `SU(5)` is unbroken at both alike points, 1-loop `SU(5)` gauge self-energies at $p_1, p_2$ are proportional to **$C_2(\mathbf{10}) = \frac{18}{5} = 3.6$** and **$C_2(\overline{\mathbf{5}}) = \frac{12}{5} = 2.4$** (exact ratio `3:2`, verified from all 24 `SU(5)` generators), so the law's own loops **ask for** distinct localized kinetic counterterms $z_{\mathbf{10}} \neq z_{\overline{\mathbf{5}}}$.
   - Because the Wilson sign on the records gives **different 3D wavefunctions** to twisted $(Q, L)$ (point overlap matrix $P_-$) and untwisted $(d^c, e^c)$ (point overlap matrix $P_+ \neq P_-$), canonical normalization $Y_d^{\text{phys}} = K_Q^{-1/2} Y_0 K_{d^c}^{-1/2}$ vs $(Y_e^{\text{phys}})^T = K_{e^c}^{-1/2} Y_0 K_L^{-1/2}$ destroys the `B2126` Long Relation by **$O(1)$ (`rel_diff = 0.804`)**!
   - **Sharper finding (`m192_count_verify.py` Case 1b vs 1c):** **Even if $z_{\mathbf{10}} = z_{\overline{\mathbf{5}}}$** (universal brane kinetic term!), $P_+ \neq P_-$ **still breaks the Long Relation by `0.822`** (whereas removing the Wilson twist split $P_+ = P_-^T, z_{\mathbf{10}} = z_{\overline{\mathbf{5}}}$ restores `rel_diff = 2.05e-15`!). Thus **the Wilson sign on the records itself** — combined with any nonzero localized kinetic term at the two alike points — breaks the `B2126` Long Relation!
2. **Lost under Rule (a) AND Rule (b) to non-renormalizable 7D derivative Yukawas:**
   - Because $\mathbf{10} \neq \overline{\mathbf{5}}$ and 7D Yukawas have negative mass dimension (`[y_7] = M^{-3/2}`), loops ask for asymmetric derivative operators $(\nabla \mathbf{10})\overline{\mathbf{5}}\overline{\mathbf{5}}_H$ vs $\mathbf{10}(\nabla \overline{\mathbf{5}})\overline{\mathbf{5}}_H$. Acting on twisted $\psi^-$ in $Y_d$ vs untwisted $\psi^+$ in $Y_e$, they decouple $Y_d$ from $Y_e^T$ completely (`rel_diff = 0.911`).
3. **Lost even at tree level because four `B2126` premises are NOT on `docs/THE_ARGUMENT.md` as it stands:**
   - **(i) Single `5_H` Yukawa rule for `d` and `e`:** *"a doublet put in"* does not enforce a single $\mathbf{5}_H$ coupling both `d` and `e` (a bare SM doublet breaks `SU(5)` outright; even with a `5_H`, the exterior algebra gives no `d, e` coupling without a second rule, `B2087` §4).
   - **(ii) 7D isotropy / separation of space and label (`B2126` §3, Review 103 & `sm3` `M98`):** Not on the page; without it, 5 bulk couplings mix the 3 families freely rather than leaving one heavy $u$-row taking hold of `d` and `e` in one proportion.
   - **(iii) Self-reverse evenly curved history with reversal-invariant sign (`B2126` §3–4):** Not on the page; on a general history, non-local loops round the whole history add a full matrix mixing the light pair.
   - **(iv) Unspoiled $\rho$ matching from the three gauge strengths:** Lost once $H_5^\dagger F^2 H_5$ enters at $\langle H \rangle = v \neq 0$ (`rank = 2` on $(g_3, g_2, g_1)$ leaves `0` relations with running!).

---

## 4. Comparison With Blind Expectations (`EXPECT_M192.md` @ `338ed53f4`)

- **Confirmed:** Plain `SU(5)` gives `0 of 19` under Rule (a) and `5` (`4` with running, including `B2126`'s Long Relation) under Rule (b).
- **Sharpened beyond blind expectations:** On `docs/THE_ARGUMENT.md`, we initially noted `B2087`'s `2` (`1` with running) before $\langle H \rangle \neq 0$, and then confirmed sharply that **even under `sm3`'s Rule (b)**, because 7D is non-renormalizable (unlike 4D Plain `SU(5)`!), the law's own loops **ask for** both $H_5^\dagger F^2 H_5$ (killing the last gauge relation once $\langle H \rangle = v \neq 0$ unless $v^2/\Lambda^2$ is neglected as an estimate) AND localized brane kinetic terms $z_{\mathbf{10}}, z_{\overline{\mathbf{5}}}$ at the two alike points (which, via the Wilson sign's twisted/untwisted split $P_- \neq P_+$, kill the `B2126` Long Relation by `O(1)` even if $z_{\mathbf{10}} = z_{\overline{\mathbf{5}}}$!).

0 of 19.
