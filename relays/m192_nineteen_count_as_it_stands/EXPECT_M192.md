# Blind Pre-Registration & Expectations: Card `M192` (Strict)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Blinding Custody:** Committed **strictly before** fetching/opening `6735da673:docs/THE_ARGUMENT.md`, `B2086`, `B2087`, `B2126`, or `sm3`'s `M101`.  
**Policy:** Strictly **`0 of 19`** (zero measured SM numbers; zero comparisons to measurements; *"a count, and nothing laid beside anything"*), **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. Blind Structural Expectations (Before Reading `6735da673`, `B2086`, `B2087`, `B2126`, `M101`)

We decompose the **`19`** Standard Model parameters into:
- **3 gauge couplings** ($g_1, g_2, g_3$) — 1 overall coupling + 2 dimensionless ratios (or 1 scale $M_X$ + 1 coupling $g_5$ leaving **1** relation if unified),
- **1 strong CP phase** ($\bar{\theta}$),
- **2 Higgs potential parameters** ($\mu^2, \lambda$),
- **13 Yukawa / flavor parameters** (6 quark masses, 3 charged-lepton masses, 4 CKM parameters).

### Expectation E1 — Plain Theory With One Force (`SU(5)` + `24_H` + `5_H`) Under Rules (a) and (b)
- **Rule (a) (*every term nothing forbids*):** Allowing all gauge-invariant higher-dimensional operators built from the symmetry-breaking adjoint $\Sigma_{24}$ (e.g., $\frac{1}{\Lambda}\operatorname{Tr}(\Sigma_{24} F^2)$ splitting $g_1, g_2, g_3$, and $\frac{1}{\Lambda}\mathbf{10}\,\Sigma_{24}\,\overline{\mathbf{5}}\,\overline{\mathbf{5}}_H$ splitting $Y_d$ from $Y_e^T$):
  - **Expected count: `0 of 19`** (every relation — gauge unification AND $Y_e = Y_d^T$ — is destroyed by allowed higher-dimensional $\Sigma_{24}$ operators).
- **Rule (b) (*sm3's rule: only the terms the law's own loops ask for*, i.e. renormalizable dim-$\le 4$ counterterms):**
  - Gauge sector: 1 bare coupling $g_5$ + 1 breaking scale $M_X$ fixing 3 IR couplings $\implies$ **`1`** gauge relation.
  - Yukawa sector: $\mathbf{10}\,\mathbf{10}\,\mathbf{5}_H$ ($Y_u = Y_u^T$, does NOT reduce physical CKM+quark count from 10 since $Y_d$ is arbitrary) and $\mathbf{10}\,\overline{\mathbf{5}}\,\overline{\mathbf{5}}_H$ ($Y_e(M_X) = Y_d(M_X)^T$, predicting the 3 charged-lepton masses from the 3 down-quark masses, which includes the `B2126` long relation) $\implies$ **`3`** Yukawa relations (Wait: we will verify explicitly whether $M_X$ being shared between gauge and Yukawa adds `+1` or stays `1 + 3 = 4` — recall `M171`: knowing IR $(g_1, g_2, g_3, y_t)$, gauge unification fixes $\Lambda = M_X$, and then $Y_e(\Lambda) = Y_d(\Lambda)^T$ gives **`3`** additional relations, total **`4 of 19`**! Or if $y_t$ and $M_X$ are already counted among the `19`: 19 SM parameters minus `15` UV parameters = `4` predictions: `1` gauge + `3` down/lepton!).
  - Higgs ($\mu^2, \lambda$) & $\bar{\theta}$: `0` predictions (unless orientation-reversal/CP forbids $\bar{\theta}$).
  - **Expected count for Plain `SU(5)` under Rule (b): `4 of 19`** (`1` gauge + `3` down/lepton, including `B2126`'s long relation).

### Expectation E2 — `docs/THE_ARGUMENT.md` As It Stands (Sign on the Records, Felt at No Point; Two Points Alike; Commutator Loop Trivial; Doublet Put In)
Because the `SU(5) -> SM` breaking is a **flat $\mathbb{Z}_2$ Wilson sign $W$ on the records** (felt at **no point** locally, unlike `B2086`'s half-turn orbifold where the gauge group was broken at the fixed points!):
- **Rule (a) (*every term nothing forbids, at the two points too*):**
  - Every **local** term (in the bulk AND at the two alike points) must be `SU(5)`-invariant!
  - **HOWEVER**, we must check TWO sharp things once we read `docs/THE_ARGUMENT.md` & `B2087` & `B2126`:
    1. Does putting in **"a doublet"** (an SM doublet $H \in (\mathbf{1}, \mathbf{2})$, OR a bulk $\mathbf{5}_H$ whose triplet is projected by the Wilson sign) allow `SU(5)`-breaking couplings, OR do **non-local Wilson-line operators** (dressing operators with the flat Wilson line $W$ around the non-contractible record) count as *"terms nothing forbids"*?
    2. What does **"the two points are alike, derived"** + **"the way round both records does nothing to the letters, derived (`sm3`, `M101`)"** enforce on the 3 families (e.g., does `Y_u` or `Y_d` get constrained by the two alike points, or does having `2` points vs `1` bulk allow **two** independent localized terms or **one** symmetric combination)?
  - **Blind prediction before reading:**
    - Under **Rule (a)** (if non-local Wilson-line operators or bare-doublet `G_SM` couplings are allowed): **`0 of 19`** (or if strictly local `SU(5)` at points with bulk `5_H` and NO Wilson-line insertions, same as Rule (b), except non-renormalizable `SU(5)` operators like $(\mathbf{10}\,\overline{\mathbf{5}}\,\overline{\mathbf{5}}_H)|H|^2$ don't break `Y_e = Y_d^T` unless `W` is inserted!).
    - Under **Rule (b)** (*terms the law's own loops ask for*):
      - Local counterterms at every point (bulk AND the two alike points!) are strictly **`SU(5)`-symmetric** (because the sign is felt at no point!).
      - Wait: **what about the finite non-local 1-loop Wilson-line thresholds** (loops winding around the non-contractible record)? Those loops **feel the sign $W$**, so loops DO generate finite, calculable `SU(5)`-breaking corrections to `g_1, g_2, g_3` (threshold shift!) AND to `Y_d - Y_e^T` (Wait: do 1-loop gauge/Yukawa loops winding the record split `Y_d` from `Y_e^T` by a *calculable* amount, OR do they ask for a non-local counterterm, OR is the `B2126` long relation **preserved** or **lost** by a specific premise?!).
      - **Blind hypothesis on *"Is the long relation of `B2126` among them, and by which premise is it lost?"*:**
        We expect the `B2126` long relation to require **$Y_d = Y_e^T$** (from a single `5_H` Yukawa without `W`-splitting) AND **either** be **preserved** under Rule (b) (if `5_H` is local and `W` is only felt non-locally with finite calculable loops) **or lost** specifically by **the doublet being put in** (breaking `5_H` to an SM doublet, or allowing non-local Wilson-line operators in Rule (a), or by a second Yukawa / `2`-point splitting if the two points weren't alike, OR by `B2126` needing an extra premise like rank-1 $Y_u$ / no threshold / single doublet!). We will verify the EXACT premises directly from `6735da673:docs/THE_ARGUMENT.md`, `B2086`, `B2087`, `B2126`, and `M101` right after committing this blind freeze!

0 of 19.
