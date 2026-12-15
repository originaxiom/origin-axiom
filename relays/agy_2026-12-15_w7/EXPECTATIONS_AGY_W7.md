# Pre-Registered Expectations — `AGY-W7` (Roadmap Step 7 Closure: The Dimension & Action Gate, `0 of 19`)

- **Seat / branch:** `agy` (`fam3-v1-high-01`), `agy/cusp-action-2026-11-20`
- **Status:** Committed **prior** to authoring or executing any `w7_*.py` script (`expectations committed first`, no claim card, strictly `0 of 19`, zero Standard-Model vocabulary).
- **Direct Roadmap target:** `docs/THE_ROADMAP_2026-12-01.md` Step 7 (*"The dimension gate: where the fourth dimension comes from, or a proved obstruction"*), directly resolving the decision boundary stated in `chat1`'s `A107` cold read of `Q0159`, extending `Q0193`'s static cusp-lapse no-go and `physical_milne_probe`'s Milne conformal transport, and pricing the `4D` holonomy-cone construction against exact metric and topological obstructions.

---

## Pre-Registered Modules and Falsifiable Predictions

### `D1` — Exact `4D` Unified Signature-Warped Hyperbolic Einstein Classification (`ds_4^2 = sigma du^2 + f(u)^2 h_3`)
Compute the full `4D` Levi-Civita connection, Riemann tensor `R^a_{bcd}`, Ricci tensor `R_{ab}`, Kretschmann scalar `K = R_{abcd} R^{abcd}`, and Einstein tensor `G_{ab}` symbolically in exact `SymPy` for the general warped hyperbolic extension `ds_4^2 = sigma du^2 + f(u)^2 (dr^2 + e^{-2r} (dx^2 + dy^2))` (`Ric(h_3) = -2 h_3`, `sigma in {-1, +1}` covering both Lorentzian evolution `sigma = -1` and Euclidean collar `sigma = +1`):
1. **Unified Warped Einstein Equations:** Expect exact components `R_{uu} = -3 f'' / f` and `R_{ij} = (-2 + sigma (f f'' + 2 (f')^2)) h_{ij}`, so the vacuum equation `R_{ab} = Lambda g_{ab}` reduces identically to:
   - `f'' = -(sigma Lambda / 3) f`, and `(f')^2 = -sigma (1 + (Lambda / 3) f^2)`.
2. **Scale-Free Vacuum (`Lambda = 0`) Signature Selection Theorem:**
   - Setting `Lambda = 0` yields `(f')^2 = -sigma`.
   - For **Euclidean signature (`sigma = +1`)**, `(f')^2 = -1` has **zero real solutions** — and in fact NO real Euclidean vacuum solution exists for any `Lambda >= 0` (`(f')^2 = -1 - (Lambda / 3) f^2 < 0`).
   - For **Lorentzian signature (`sigma = -1`)**, `(f')^2 = +1` uniquely selects the **Milne cone `f(u) = +- u`** (up to origin shift), which is identically **Riemann-flat (`R_{abcd} == 0`, `K == 0`)**, strictly dilation-equivariant (`u -> c u`), fixes zero dimensionless length scale, and is universal to **every** hyperbolic `3`-manifold.
3. **Vacuum `Lambda != 0` Branches (Free Continuous Scale):**
   - Lorentzian (`sigma = -1`): `Lambda = +3 / L^2 > 0` gives `f(u) = L sinh(u / L)` (`dS_4` hyperbolic slicing, `K = 24 / L^4`); `Lambda = -3 / L^2 < 0` gives `f(u) = L sin(u / L)` (`AdS_4` hyperbolic slicing, `K = 24 / L^4`).
   - Euclidean (`sigma = +1`): `Lambda = -3 / L^2 < 0` uniquely gives `f(u) = L cosh(u / L)` (`H^4` wormhole throat foliation, `K = 24 / L^4`), while `Lambda >= 0` is obstructed over `R`.
   - In every nonzero-`Lambda` branch, `L = sqrt(3 / |Lambda|)` is strictly a free continuous scale parameter in `1`-to-`1` correspondence with `Lambda`.
4. **Global Static/Equilibrium Hyperbolic NEC Obstruction (`sigma = -1`, `f(u) = a_0 > 0`, `f' = f'' = 0`):**
   - For `G^0_0 + Lambda = -rho` and `G^i_i + Lambda = p`, a static hyperbolic slice `a(t) = a_0 > 0` forces `rho = -3 / a_0^2 - Lambda` and `p = 1 / a_0^2 + Lambda`, yielding the `Lambda`-independent identity **`rho + p = -2 / a_0^2 < 0`** — strictly violating the Null Energy Condition (`NEC: rho + p >= 0`) for **every** `Lambda in R` and **every** `a_0 > 0` (global cosmological companion to `Q0193`'s static cusp-lapse no-go).
5. **Backreacting Trace-Free Radiation (`sigma = -1`, `Lambda = 0`, `p = rho / 3`, `rho = C_rad / a^4`, `C_rad > 0`):**
   - Matches conformally transported zero-rest-scale boundary radiation on Milne.
   - Expect exact analytic integration `a(t) = sqrt(t^2 + 2 sqrt(C_rad / 3) t)` (`a(0) = 0`) satisfying `G^0_0 = -C_rad / a^4` and `G^i_i = +C_rad / (3 a^4)` identically, with exact Kretschmann scalar `K(t) = 8 C_rad^2 / (3 a(t)^8)` (curvature singularity `K ~ t^{-4}` as `t -> 0+`, asymptotically Milne `a(t) / t -> 1` as `t -> +infinity`, zero static equilibrium radius `a_* > 0`, and `C_rad > 0` an unfixed initial-data constant).

### `D2` — Transverse Collar `X_4 = M_3 x [0, L_4]` Conformal-Weight & Free-Modulus No-Go
1. Under constant global metric rescaling `(u, f) -> (c u, c f)` (`g_{ab} -> c^2 g_{ab}`, `c > 0`):
   - Verify symbolically that `R_{ab}` and `G_{ab}` have scale weight `0`, `Lambda g_{ab}` has weight `+2`, the `4D` Einstein–Hilbert density `sqrt(|g|) R` scales as `c^2`, and the `4D` Maxwell/Yang–Mills action density `sqrt(|g|) g^{ac} g^{bd} F_{ab} F_{cd}` has scale weight `0` (`c^4 c^{-2} c^{-2} = 1`).
2. On a finite Euclidean hyperbolic collar `X_4 = M_3 x [0, L_4]` (`sigma = +1`):
   - For a `u`-independent `3D` curvature `2`-form `F_{ij}` (`F_{ui} = 0`), the reduced `4D` Yang–Mills effective length factor is `I_YM(L_4) = int_0^{L_4} f(u)^{-1} du`.
   - At `f(u) = 1` (flat product collar), `I_YM(L_4) = L_4`; on the unique real Euclidean vacuum `H^4` foliation `f(u) = L cosh(u / L)` (`Lambda = -3 / L^2 < 0`), `I_YM(L_4) = 2 arctan(sinh(L_4 / L)) / 1`? Verify exact antiderivative `int_0^{L_4} du / (L cosh(u / L)) = 2 arctan(tanh(L_4 / (2 L))) = gd(L_4 / L)` (bounded above by `pi / 2` as `L_4 -> infinity` yet strictly monotonic in the free boundary-separation modulus `L_4 / L`).
   - Thus neither the flat product collar nor the Euclidean `H^4` bulk Einstein equation fixes the collar span `L_4`.

### `D3` — Double-Gluing (`Q0225`) `Z/3Z` Discrete Topological Partition Function (Scale- & Signature-Blindness)
- On the `98` signed torus gluings `g_{n, sgn} = sgn * S^n` (`-24 <= n <= 24`, `sgn in {-1, +1}`, `S = T_{(1, -1)} = [[2, 1], [-1, 0]]`, `Lambda = <(1, 0), (3, -3)>`) of the `Q0225` boundary double `D(g) = Z^2 / (Lambda + g Lambda)`:
  - Compute the exact untwisted `Z/3Z` BF / Dijkgraaf–Witten partition sum `Z_BF(g) = (1 / 3) |Hom(D(g), Z/3Z)| = (1 / 3) gcd(3, |n|)` by direct `mod 3` character enumeration.
  - Expect `Z_BF = 1` on the `34` gluings with `3 | n` and `Z_BF = 1 / 3` on the `64` gluings with `3 \nmid n` (`Z_BF` separates the `n mod 3` topological gluing class purely combinatorially while remaining identically independent of both signature `sigma in {-1, +1}` and any continuous length scale `L_4` or `L`).

### `D4` — Exact `m004` `SL(2, Z[omega])` Holonomy-Cone Realization & Step 7 Choice-Count Ledger (Answering `chat1` `A107`)
1. Construct the exact arithmetic `SL(2, Z[omega])` holonomy representation of `pi_1(m004) = <a, b | w a = b w, w = a b^{-1} a^{-1} b>` over `Q(sqrt(-3))` (`omega = (-1 + i sqrt(3)) / 2`):
   - `rho(a) = [[1, 1], [0, 1]]`, `rho(b) = [[1, 0], [-omega, 1]]`.
   - Verify exact group relation `W A == B W`, `det(A) = det(B) = 1`, canonical longitude `L_lon = rev(W) W = [[-1, -2 i sqrt(3)], [0, -1]]` commuting with `A` (`tr(A) = +2`, `tr(L_lon) = -2`, yielding cusp modulus `tau_cusp = 2 i sqrt(3)` and confirming Thurston's canonical `-I_2` spin-lift sign on the longitude!).
2. Verify the exact induced action of `rho(a), rho(b)` on Hermitian `2 x 2` Minkowski space `Herm_2(C) = R^{1, 3}` via `X -> M X M^dagger`:
   - Preserves the Minkowski quadratic form `det(X) = T^2 - X_1^2 - X_2^2 - X_3^2` identically (`SO^+(1, 3)`).
   - Preserves the future light cone `I^+` (`tr(X) > 0`, `det(X) > 0`, checked on basis/test future-timelike vectors and exact `4 x 4` Lorentz matrix `Lambda_{00} > 0`, `det(Lambda) = +1`).
   - Commutes identically with positive cone dilations `X -> c X` (`c > 0`), proving zero radial scale is fixed by the holonomy cone itself.
   - Verify that both `SL(2, C)` spin lifts (`H^1(m004; Z/2Z) = Z/2Z`, mapping `(rho(a), rho(b)) -> (-rho(a), -rho(b))`) induce the **exact same** `SO^+(1, 3)` action on `Herm_2(C)` and leave `rho(L_lon)` unchanged, so the spin lift is a genuine `Z/2Z` bit invisible to the spacetime metric.
3. **Pre-Registered Two-Branch Step 7 Ledger (exact answer to `chat1` `A107`):**
   - **Branch 7-I (Holonomy-Cone Construction):** `4D` Lorentzian signature `(-, +, +, +)` is canonically realized by the hyperbolic holonomy `Gamma -> PSL(2, C)` on `Herm_2(C)` — and uniquely selected over Euclidean signature by Ricci-flat warped extension (`D1`) — at the exact irreducible cost of **`3` structural postulates** (promoting `H^3` to the open cone `I^+`, imposing scale-free `Lambda = 0`, identifying radial `tau = sqrt(det X)` with time) plus **`2` discrete bits** (`Z/2Z` cone half `I^+ / I^-`, `Z/2Z = H^1(m004; Z/2Z)` spin lift), while remaining universal to every hyperbolic `3`-manifold and strictly scale-free (`0` fixed scale).
   - **Branch 7-II (Class-Wide Obstructions):** Static NEC-obeying hyperbolic `4D` Einstein metrics are obstructed (`rho + p = -2 / a_0^2 < 0` + `Q0193`); Euclidean Ricci-flat (`Lambda >= 0`) warped extensions are obstructed (`(f')^2 = -1`); backreacting boundary radiation drives singular Milne expansion with no equilibrium radius; warped Euclidean `H^4` collars leave `(L, L_4)` unfixed; and `Q0225` `Z/3Z` double-gluing topological actions fix neither signature nor scale.

### Falsifiers
- Any nonzero residual in symbolic `4D` Christoffel/Riemann/Ricci/Einstein identities (`D1`–`D2`), any violation of `rho + p = -2 / a_0^2`, any real Euclidean vacuum solution at `Lambda >= 0`, any mismatch in `Z_BF` across the `98` `Q0225` gluings, any failure of `W A == B W` or Minkowski metric preservation on `Herm_2(C)`, or any discrepancy between the primary symbolic producer and the disjoint conformal-time / `4 x 4` Lorentz-matrix countercheck.

0 of 19.
