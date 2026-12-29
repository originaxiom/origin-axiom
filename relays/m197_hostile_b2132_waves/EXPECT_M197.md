# Blind Pre-Registration & Expectations: Card `M197` (Hostile Wave Audit of `B2132` §1)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Main Ref:** `094486ea3` (`M197`, `B2132` §1, `row 2602`)  
**Blinding Custody:** Committed **strictly before** opening `sm3`'s `row 2602` report/code or writing/running any script in `relays/m197_hostile_b2132_waves/`.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## 1. Pre-Registered Expectations for Questions (1), (2), and (3)

### Expectation E1 — Question (1): Do Both Keepers Hold Together in One Law for $u$ and $d$ on Actual Waves?
- On a closed curved odd history $M^3 / \langle T \rangle$ that reads the same backwards (with a reversal-invariant $\mathbb{Z}_2$ Wilson sign $W$), we construct the explicit $\mathrm{O}^+(3,1)$ holonomy and exact harmonic/cohomological zero-mode waves (`1` size/step + `2` bendings, twisted for $Q, L$ and untwisted for $u^c, d^c, e^c$).
- **Expected result:**
  1. **When reversal $\tau$ is 3D orientation-reversing ($\det\tau_{3D} = -1$)**: $\tau$ acts antilinearly on the complex 1D space $H^1(M^3; \mathfrak{sl}_2(\mathbb{C})) \cong \mathbb{C}$, giving eigenvalues **`(+1, -1)`** on the 2 bendings. If $\tau$ leaves the 4D chirality fixed only by combining with 4D CP (complex conjugation of Yukawas/phases), we will check explicitly whether $\tau$ imposes a **real-linear** (`+1, -1` block decoupling) OR **antilinear** (`Y = \tau Y^* \tau^\dagger`, which constrains *phases* / CP rather than forcing zero real mixing!!) constraint on $Y_u$ and $Y_d$!
  2. **When reversal $\tau$ is 3D orientation-preserving ($\det\tau_{3D} = +1$, preserving 4D chirality directly)**: $\tau$ acts $\mathbb{C}$-linearly on $H^1(M^3; \mathfrak{sl}_2(\mathbb{C})) \cong \mathbb{C}$, forcing its eigenvalues on the 2 bendings to be **`(+1, +1)` or `(-1, -1)`** — NEVER `(+1, -1)`!
  3. **Simultaneous $u$ and $d$ check:** Provided a linear symmetry $\tau$ acts with eigenvalues $(+1, +1, -1)$ on both $Q$ and $(u^c, d^c)$ (and $H$ is a $\tau$-eigenstate) AND `P-979`'s spin-`1/2` vs `3/2` parity holds simultaneously on $Q, u^c, d^c, H$, **both** keepers hold in one law for $u$ and $d$ simultaneously — **unless** either (a) $\tau$ is antilinear (4D CP) rather than linear, or (b) $\tau$ acts as `(+1, -1, -1)` (making Keeper 1 and Keeper 2 coincide!). We will test **actual explicit self-reverse curved hyperbolic histories** (`LR`, `LLRR`, `LLLRRR`, `F^5 = M_5`, `LFL`, `LLFLL`, `LFLFLFFF`) directly to see which exact case occurs!

### Expectation E2 — Question (2): What on `THE_ARGUMENT.md`'s List Breaks One of the Two Keepers?
Going round once with every ingredient on `docs/THE_ARGUMENT.md`:
- **Breaks Keeper 1 (Reversal $\tau$):**
  1. Generic non-self-reverse odd history (Line 6/8 does not require self-reversal).
  2. A $\mathbb{Z}_2$ Wilson sign not preserved by reversal (Lines 13–14 do not require $\tau^*(W) = W$).
  3. Any 4D CP-violating phase ($\theta \operatorname{Tr}(F\wedge F)$ at the two alike points, or complex Yukawa phases) **if** the 3D orientation-reversing $\tau$ acts as 4D CP!
- **Breaks Keeper 2 (`P-979`'s charge):**
  1. Line 10 (*"direction of the history"* carried by space's Levi-Civita connection): allows all 5 bulk couplings ($\mathbf{2}\otimes\mathbf{3} = \mathbf{2}_{1/2}\oplus\mathbf{4}_{3/2}$), breaking Keeper 2 at $O(1)$ (`M105` §4).
  2. Line 3 (the 7D `SU(5)` gauge force) + hyperbolic curvature at 2-derivative / 1-loop order (`X q^2`), mixing `1/2` and `3/2` via $\sigma^{ij} F_{ij}$ / covariant curvature.
  3. Additive Yukawa terms at the two alike special points (not protected by `P-979`'s bulk charge unless imposed at the points too).
  4. The scalar doublet itself (not on the argument's list): any component off the closed step or a second doublet breaks Keeper 2 (and/or Keeper 1).

### Expectation E3 — Question (3): Is There a Self-Reverse Curved History Where the Lone Family Is NOT One of the Light Two?
- **Expected result: YES — we expect to exhibit an explicit self-reverse curved hyperbolic history where the lone $\tau$-family is the HEAVY family (NOT one of the light two)!** Specifically, on any self-reverse curved hyperbolic 3-manifold whose reversal isometry $\tau$ is **3D orientation-preserving** ($\det \tau_{3D} = +1$, e.g. strong inversion reversing the fiber direction AND reflecting the punctured torus simultaneously), $\tau$ acts $\mathbb{C}$-linearly on the 2D bending space $H^1(M^3; \mathfrak{sl}_2(\mathbb{C})) \cong \mathbb{C}$ with eigenvalues **`(-1, -1)`** (while fixing the 1D scalar size `+1` or vice versa!). In that case, `spec(tau) = (+1, -1, -1)` isolates the **HEAVY** family as the lone family and leaves the two light bendings in the **SAME** $\tau$-eigenspace — allowing **$O(1)$ light-pair mixing**! We will compute $\det(\tau_{3D})$ and the exact $2\times 2$ eigenvalues of $\tau$ directly on explicit self-reverse hyperbolic histories to verify whether this occurs!

---

## 2. Explicit Kill Criteria (*"What Would End `B2132` §1"* — Said Beforehand)

`B2132` §1's headline claim (*"hardly any quark family turns into another on self-reverse curved histories"*) is **ENDED (FALSIFIED BEFORE ASKING THE AUTHOR)** if **any one** of the following is proved directly from explicit curved-manifold waves:
1. **Kill 1 (Antilinear CP Collapse):** On self-reverse curved odd histories, the 3D orientation-reversing isometry $\tau$ that splits the 2 bendings `(+1, -1)` acts in 7D chiral theory as **4D CP** (antilinear conjugation), which constrains only CP phases and does **NOT** forbid real off-diagonal Yukawa mixing between the `+1` and `-1` bendings once complex phases/$\theta$ are absent or present — wait: we will check the exact real-vs-complex selection rule of 7D orientation-reversing $\tau$!
2. **Kill 2 (Orientation-Preserving Heavy-Lone Flip):** On explicit self-reverse curved odd histories, the 4D-chirality-preserving reversal $\tau$ ($\det\tau_{3D} = +1$) acts on the 2 bendings as **`(-1, -1)` or `(+1, +1)`** (NOT `(+1, -1)`), so the lone family is either the **heavy** family (`(+1, -1, -1)`) or absent (`(+1, +1, +1)`), leaving $O(1)$ light-pair mixing!
3. **Kill 3 (No Common Law for $u$ and $d$):** The $\tau$-parities of $Q$ (twisted), $u^c$ (untwisted), $d^c$ (untwisted), and $H$ (twisted) force $Y_u$ and $Y_d$ into incompatible $\tau$-blocks (e.g. killing tree-level $Y_u$ or $Y_d$ on the heavy slot).

Conversely, `B2132` §1 **SURVIVES OUR HOSTILE AUDIT** only if an explicit self-reverse curved odd history with a reversal-invariant $\mathbb{Z}_2$ sign exhibits a **4D-chirality-preserving linear** $\tau$-action with eigenvalues `(+1, -1)` on the 2 bendings AND compatible `u, d` heavy-row parities AND survives every allowed ingredient on `THE_ARGUMENT.md`.

0 of 19.
