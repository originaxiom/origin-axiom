# Card M163 (`P-989`) — Short Reckoning: One Layer Beneath *Which History* and *Why the Force Parts*

*Seat: `agy-exp` · Pre-registration: [`EXPECTATIONS.md`](EXPECTATIONS.md) (`32f8f62d3`, committed & pushed before paper read or code) · Script: [`m163_p989_reckoning.py`](m163_p989_reckoning.py) · Results: [`m163_p989_reckoning_results.json`](m163_p989_reckoning_results.json) · Plate: [`plate_m163_f_structures_and_quartic.json`](plate_m163_f_structures_and_quartic.json) · Data: **0 of 19**.*

**Verdict: `P-989` ENDS ON THIS ROAD (fails the pre-registered `< 2` choice gate, fails dynamical stability, fails ghost-free gauging in Lorentzian signature, and selects neither *which history* nor *which parting*).**

---

## 1. Exact Choice Cost: Removing the `40` Mixed Pieces AND Narrowing `45 → 24`

Merging lines `2`, `9`, and `11` of `docs/THE_ARGUMENT.md` into one `14`-dimensional spinor (`Spin(3,11)` Majorana–Weyl `64`) turns **3** lines into **1** (saving **`3 - 1 = 2`** lines gross before reduction). The `91`-dimensional algebra splits as `91 = 6` (motion) `+ 45` (`so(10)`) `+ 40` (space–letter mixed).

1. **Killing the `40` pieces alone costs `1` choice — and leaves `45`, not `24`:** A single $\mathbb{Z}_2$ reflection $\sigma = \operatorname{diag}(-I_4, +I_{10}) \in \mathrm{O}(14)$ (also in $\mathrm{O}(3,11)$) has exact centralizer `51 = 6 + 45` (`0` mixed, residual `0.0`), leaving `so(10)`.
2. **Exact Single-Element Theorem (exhaustive over all `45` Lie classes of $\mathfrak{so}(14)$ and all `195` conjugacy classes of $\mathrm{O}(14)$):**
   - A single partial complex structure ($f$-structure) $J_{k=5} = \operatorname{diag}(0_4, J_{10})$ ($J^3 + J = 0$, rank `10`) *does* kill all `40` mixed pieces and narrow `45 → 25` simultaneously in both $\mathfrak{so}(14)$ and $\mathfrak{so}(3,11)$ (`motion = 6`, `internal = 25`, `mixed = 0`, residual `0.0`).
   - **However, NO single element $X \in \mathfrak{so}(14)$ or $g \in \mathrm{O}(14)$ EVER reaches `dim = 30 = 6 + 24` ($\mathfrak{so}(4) \oplus \mathfrak{su}(5)$).** Across all `45` Lie classes and `195` $\mathrm{O}(14)$ classes, the minimum centralizer containing $\mathfrak{so}(4) \oplus \mathfrak{su}(5)$ has dimension **`31`** (center dim `1`): it is welded to the anomaly-free letter-counting $\mathfrak{u}(1)_X$ generator $Q_X$ (spectrum `{-5:2, -3:10, -1:20, +1:20, +3:10, +5:2}` on the chiral `64`), which **Line 3** of `docs/THE_ARGUMENT.md` explicitly forbids (*"does not count them"*).
   - **No dynamical selection (Li 1974 theorem, verified on $S^6$):** Among the eight $f$-structure orbits $k = 0 \dots 7$ (where $k=5$ ties $k=4$, $\mathfrak{so}(6)\oplus\mathfrak{u}(4)$, at dim `31`), any renormalizable quartic adjoint potential $V(\Phi) = -\frac{\mu^2}{2}(-\operatorname{Tr}\Phi^2) + \frac{\lambda_1}{4}(-\operatorname{Tr}\Phi^2)^2 + \frac{\lambda_2}{4}\operatorname{Tr}(\Phi^4)$ gives $I_4/I_2^2 = 1/(2k)$ and makes **$k = 5$ a saddle point for EVERY sign of $\lambda_2$** (constrained Hessian signature `(2 neg, 4 pos)` for $\lambda_2 > 0$, `(4 neg, 2 pos)` for $\lambda_2 < 0$). Its only minima are $k=7$ ($\mathfrak{u}(7)$, `20` mixed pieces) and $k=1$ ($\mathfrak{so}(12)\oplus\mathfrak{u}(1)$, `32` mixed pieces).
   - **Net algebraic cost:** Even counting the hand-placed rank-`10` $f$-structure $J_{k=5}$ as `1` choice, removing the mandatory surviving $\mathfrak{u}(1)_X$ (`31 → 30`) is an irreducible **`2nd` choice** (`>= 2` choices → `1 + 2 = 3` lines, **net saving `<= 0`**).

---

## 2. Full Literature Audit of Nesti & Percacci (`arXiv:0909.4537v2`, all 7 pp. read) + Signature Obstruction

| Group | `(p-q) mod 8` | Min chiral spinor (real dim) | Motion `6` (`c, nc`) | Internal `45` (`c, nc`) | Mixed `40` (`c, nc`) | Fit to curved 3-history & 1/3 families |
|---|---:|---:|---|---|---|--- |
| `Spin(14)` (`one_layer.py`) | `6` | `128` (complex `64`) | `(6, 0)` | `(45, 0)` | `(40, 0)` | **No** $\mathrm{SO}^+(3,1)$ holonomy; even families only |
| `Spin(3,11)` (Nesti–Percacci) | `0` | **`64` (real MW)** | `(3, 3)` | `(45, 0)` | **`(10, 30)` ghosts** | Holds $\mathrm{SO}^+(3,1)$ & `1` family; `30` non-compact mixed |
| `Spin(1,13)` | `4` | `128` (complex `64`) | `(3, 3)` | `(45, 0)` | **`(30, 10)` ghosts** | Holds $\mathrm{SO}^+(3,1)$, but even families only (`p. 5`) |
| `Spin(4,10)` | `2` | `128` (complex `64`) | `(6, 0)` | `(45, 0)` | **`(0, 40)` ghosts** | **No** $\mathrm{SO}^+(3,1)$ holonomy; even families only |

- **Direct `128×128` Clifford verification of Nesti–Percacci Appendix (Eq. 18–25):** Exact `0.0` residuals for $B B^* = I$, $[B, \hat\gamma] = 0$, $B\Sigma^* = \Sigma B$. All `51` generators of $\mathfrak{so}(3,1)\oplus\mathfrak{so}(10)$ commute with internal chirality $\hat\gamma_{10}$ (`0.0`), while all **`40` mixed generators anticommute with $\hat\gamma_{10}$** (`0.0`), acting **antilinearly** on $(\mathbf{2}_L, \mathbf{16})$ and violating fermion number by `±2` (Nesti–Percacci Eq. 5, p. 2 & p. 5).
- **Physical cost in Nesti–Percacci (`arXiv:0909.4537v2`, pp. 4–5):** Just to break $\mathrm{SO}(3,11) \to \mathrm{SO}(3,1) \times \mathrm{SO}(10)$ (killing the `40` mixed pieces while **still leaving `45`**!), they require **two** background fields with hand-aligned VEVs (Eq. 11–12): a rank-`4` soldering one-form $\theta^i_\mu$ **and** a 4-index antisymmetric tensor $\varphi_{ijk\ell}$ (`1001`). They leave `SO(10) → SU(5)/SM` completely open (`p. 5`, *"less clear what degrees of freedom are needed"*), put `3` families in by hand (`p. 5`), note that larger orthogonal groups (`SO(16)`/`SO(3,13)`) force mirror antifamilies (`p. 3, 5`), and acknowledge **Planck-mass ghosts** in the omitted bosonic action (`p. 5`). Total physical cost: **`>= 3` choices** (`net saving <= -1`).

---

## 3. Selection Power (The Web Seat's Question)

- **Does it say *which history*?** **No.** Every curved hyperbolic 3-history has holonomy $\Gamma \subset \mathrm{SO}^+(3,1) \subset \mathrm{SO}(3,11)$; the embedding places zero restriction on $\Gamma$, its trace, or its word.
- **Does it say *which parting* (`3+2` vs `4+1` vs `5+0`)?** **No.** All three $\mathbb{Z}_2$ letter signs have $\det = +1$ inside $\mathrm{SO}(10) \subset \mathrm{SO}(3,11)$ and commute with $J_{k=5}$ identically (`0.0` residual), leaving `su(5)` subalgebras of dims `24`, `16`, `12` with zero preference; without $J_{k=5}$, the `3+2` sign alone leaves `24` space–letter mixed generators alive.
- **Does it bring the `3` families (Line 10)?** **No.** One `Spin(3,11)` Majorana–Weyl `64` gives `1` family; Line 10 remains separate.

**Bottom line:** `P-989` fails its pre-registered gate (`>= 2` choices algebraically, `>= 3` physically, zero net line saving, indefinite-signature ghosts on curved histories, and zero selection of history, parting, or families). Close this road.
