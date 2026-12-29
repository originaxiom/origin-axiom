# Blind Pre-Registration & Expectations: Card `M195` (Hostile Audit of `sm3` `M105`, Row `2589`)

**Seat:** `agy-002` (`origin/agy-002/verify`, `P-885` code `fam3-v1-high-03`)  
**Date:** 2026-12-29  
**Blinding Custody:** Committed **strictly before** fetching `0311d7280` or opening `sm3`'s `relays/sm3_bank/M105/REPORT.md` or `main`'s attack on `M105`.  
**Policy:** Strictly **`0 of 19`**, **`ZERO_NON_RELAY_DIFFS`**.

---

## Target Sentence Under Hostile Attack
`sm3` (`relays/sm3_bank/M105/REPORT.md`):
> *"What turns space turns the label, and nothing else does; and space is curved."*

Claimed consequences on a curved history: (a) the three families are no copies, (b) they are `1` and `2` for every law, and (c) *"nothing keeps them all apart."*

---

## Blind Expectations (Sealed Before Reading `M105` or `main`'s Attack)

### Expectation E1 — Question (1): One Choice or Two?
- **Blind verdict:** **AT LEAST TWO choices** (in fact `2` for the first clause + `1` for *"space is curved"* = `3`!), NOT one:
  1. **"What turns space turns the label"** fixes the label's representation under the local spatial frame group $\mathrm{SO}(3)_{\text{space}}$ to be the vector $\mathbf{3}$ (carried along by the spatial frame, breaking $U(3)_{\text{fam}}$ copies via curved $\mathrm{SO}(3)$ holonomy).
  2. **"And nothing else does"** is a **separate, independent restriction** that forbids:
     - (i) an independent flavor gauge connection on an abstract $\mathbb{R}^3$-bundle (forcing the connection to be strictly the Levi-Civita connection of $M^3$ alone, cf. `sm3` `M98` row `2549`),
     - (ii) full 7D Lorentz rotations $\mathrm{SO}(1, 6)$ mixing the 3D label into the 4D spacetime directions (explicitly asserting a `3 + 4` split), and
     - (iii) extra discrete twists/signs acting solely on the label (like the sign-family alternative in `THE_ARGUMENT` line 10).
  3. **Extra hostile check:** Even *"what turns space turns the label, and nothing else does"* does **NOT** forbid space's own rotation $\mathrm{Spin}(3)$ from coupling the `spin-1/2` matter spin to the `spin-1` label ($\mathbf{2}\otimes\mathbf{3} = \mathbf{2}_{1/2}\oplus\mathbf{4}_{3/2}$)! We will check whether `M105` accidentally sneaks in spin/label separation (keeping `1/2` and `3/2` unmixed) under *"nothing else does"*.

### Expectation E2 — Question (2): Is *"Nothing Keeps Them All Apart"* True on Every Curved History?
- **Blind verdict:** **NO — FALSE on symmetric curved hyperbolic histories!** Specifically, we expect **two** distinct obstruction families built from exact discrete isometries $\operatorname{Isom}(M^3)$ of curved hyperbolic 3-manifolds (which commute with the folding involution $T$ and act on the 3-family space `1 size + 2 bendings`):
  1. **Histories that read the same backwards (palindromic / self-reverse curved histories, e.g., $M_5 = F(2,10)$ or `w = rev(w)`):** The reversal involution $\tau \in \operatorname{Isom}(M^3)$ ($\tau^2 = 1$) acts with eigenvalues $\in \{+1, -1\}$ on the 3 families — specifically splitting the 2D bendings into $(+1, -1)$ (or splitting `3 = 2 + 1`), which **keeps at least ONE family completely apart from the other two** (block-diagonal $2\times 2 \oplus 1\times 1$ Yukawas $\implies$ **exact zero 3-generation mixing / $J_{\text{CP}} = 0$**!).
  2. **Curved histories with a larger isometry group ($\mathbb{Z}_3$ / cyclic repetition $w = u^3$, or $V_4 = \mathbb{Z}_2 \times \mathbb{Z}_2$ from simultaneous reversal + mirror/shift, or dihedral $D_k$ on $M_k = F(2,2k)$):** A $\mathbb{Z}_3$ symmetry with eigenvalues $(1, \omega, \omega^2)$ OR a $V_4$ symmetry with 3 distinct characters $(++),(+-),(-+)$ (or $(+-),(-+),(--)$) **keeps ALL THREE families completely apart (`1 + 1 + 1`, strictly diagonal Yukawas, $V_{\text{CKM}} = I_3$)**!
  - We will directly compute the exact action of reversal $\tau$, mirror $\mu$, and cyclic shift $F$ on the 3 zero modes (`1` size + `2` bendings) of explicit curved hyperbolic histories (including Fibonacci $M_5, M_7, M_9$ and palindromic/repeated/mirror-symmetric words!) to verify which ones force `2 + 1` decoupling and which ones force full `1 + 1 + 1` decoupling!

### Expectation E3 — Question (3): What Does the Plain 4D Theory Have to Add to Say the Same?
- **Blind verdict:** Plain 4D theory (with 3 copies and no curved internal space) faces a sharp dilemma and must add **AT LEAST TWO separate ingredients** (a flavor group/split **plus** a symmetry-breaking sector):
  1. **To make the 3 families `1` and `2` for every law (no copies):** Plain 4D must replace $U(3)_{\text{fam}}$ with an explicit flavor representation splitting $\mathbf{3} = \mathbf{1} \oplus \mathbf{2}$ (e.g., gauging or imposing $O(2) / S_3 / \mathrm{SO}(2) / U(1)_F$, or giving one family different charges/couplings).
  2. **To avoid keeping the `1` and the `2` apart:** The very symmetry that enforces `1 + 2` for every law in flat 4D **forbids** mixing between `1` and `2`! So plain 4D must ALSO add a **symmetry-breaking sector (flavon / spurion)** in the $\mathbf{2}$ (or $\mathbf{3}$) to break $O(2) / S_3$ and let the `1` and `2` mix (importing extra fields + VEVs/parameters).
  - By contrast, on a **generic asymmetric** curved 3-manifold, `1` and `2` are separated topologically/cohomologically (scalar $s=1$ vs. tensor $s=2$) with **zero** remaining discrete symmetry, so mixing is allowed without adding a flavon — **provided** the history itself has no discrete isometry (Q(2))!

0 of 19.
