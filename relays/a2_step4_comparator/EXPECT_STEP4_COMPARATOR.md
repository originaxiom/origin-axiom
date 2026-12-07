# Fair Topology-First Root Comparator (`A2-STEP4-COMPARATOR`, Roadmap Step 4) — Pre-Registered Expectations (`0 of 19`)

- **Seat:** `agy-002` (`fam3-v1-high-03`), branch `agy-002/verify`
- **Date:** `2026-12-07`
- **Protocol:** Expectations committed **prior** to running `a2_step4_comparator.py`. Strictly intrinsic topology/geometry ONLY (**zero `Frame C`, zero fibration assumed, zero 19-parameter fitting, 0 of 19**), evaluated under **one identical rule** across the whole comparator set of `5` orientable 1-cusped hyperbolic manifolds + the `m207` signed word seed.

---

## 1. The Fair Comparator Roster (`THE_ROADMAP_2026-12-01.md` Step 4 + `V6`/`E2`)

We compare ALL five census roots side-by-side under the EXACT same topological, geometric, and representation pipeline built solely from `data/census/census_le6_one_cusped.json` (`a2_frozen_census_1199_proj.json`):
1. **`m004`** (`2` tets, $H_1 = \mathbb{Z}$, $4_1$ figure-eight complement — baseline);
2. **`m015`** (`3` tets, $H_1 = \mathbb{Z}$, $5_2$ knot complement — Roadmap Step 4 named comparator);
3. **`m016`** (`3` tets, $H_1 = \mathbb{Z}$, Lehmer-minimum $1.176281$, exact volume twin of `m015`);
4. **`s447`** (`6` tets, $H_1 = \mathbb{Z}$, `2T` + `full-248` $F_{25}$ lock — Roadmap Step 4 named comparator);
5. **`m003`** (`2` tets, $H_1 = \mathbb{Z}/5 + \mathbb{Z}$, exact volume twin of `m004`, `BD_5 = 0` torsion control);
6. Plus the remaining four `H_1 = Z, 2T, full-248` peers (`m266, s136, s560, s850`) as census context, and the `2T`-maximal signed matrix seed **`m207 = -(LR)^2`** (`Epi(2T) = 240`).

## 2. Intrinsic Invariants Measured Identically Across All Manifolds

1. **Exact Topology & Fibredness Signals (`0` fibration assumed):**
   - Exact Fox Alexander polynomial $\Delta_M(t) \in \mathbb{Z}[t]$ ($\Delta(1) = +1$), degree, monicity ($\Delta(0) = \pm 1$, necessary condition for fibredness), Mahler measure $M(\Delta_M)$, and rational homology $H_1(M)$.
2. **Exact Hyperbolic Geometry & Cusp Shape (`gluing_rect` Newton solver, residual `< 1e-10`):**
   - Complex ideal tetrahedron shapes $z_j$, hyperbolic volume $\operatorname{Vol}(M)$, chirality ($M \cong \overline{M}$ amphichirality test via multi-set $\{z_j\}$ vs $\{\overline{z_j}\}^{-1}$ symmetry / cusp $\tau_{\text{cusp}}$ reality), and **holonomy cusp shape $\tau_{\text{cusp}}(M) = H(l) / H(m)$** directly from the meridian/longitude affine holonomies along the triangulated cusp!
3. **Finite & Complex Representation Tower (`D_5, BD_5, 2T = SL(2, F_3), PSL(2, 7)` + `SL(2, C)` Character Points):**
   - Surjection counts onto `D_5`, `BD_5`, `2T`, `PSL(2, 7)` (without hand-picking generators), plus peripheral image $H_{\text{per}}$ and exact $2T$ character-class invariants!
   - **Pre-registered question (Roadmap Step 4):** On intrinsic invariants alone (without `Frame C` or `19` parameters), which manifold ranks highest on each axis, and is `m004` genuinely distinguished or equaled/outranked by `m015`, `m016`, `s447`, or `m207`?

0 of 19.
