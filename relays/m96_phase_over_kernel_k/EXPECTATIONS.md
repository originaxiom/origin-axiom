# Pre-Registered Expectations — Card M96: One Phase Over All of K (Blind, P-900, 0 of 19)

- **Seat / branch:** `fam3-v1-high-02`, `agy/self-consistent-loop-2026-11-11`
- **Card:** `M96` (blind, `P-900`, data-free, `0 of 19`; sealed main answer `0c8408e2...` NOT inspected, no other seat consulted)
- **Pre-registration rule:** Committed and pushed **before** writing or running any code for `M96`.

## Expectations (Testable Predictions + Explicit Pass / Fail Criteria)

- **E1 (Question 1 — $H_1(K; \mathbb{Z})$ as an $S_4$-module, shortest odd runs, and $L^4$):**
  - $K = \ker(\mathrm{PGL}_2(\mathbb{Z}) \twoheadrightarrow O \cong S_4)$ has index `24`, $\chi(K) = -2$, and is free of rank `3` ($\pi_1(\mathbb{R}P^2 \setminus \{3\text{ pts}\}) \cong F_3$).
  - Its abelianization $H_1(K; \mathbb{Z}) \cong \mathbb{Z}^3$ carries the **3D cube rotation representation $\mathbf{3}_{\text{rot}}$** of $O \cong S_4 \subset \mathrm{SO}(3)$, realized explicitly as the **BCC lattice** $\Lambda_{\text{BCC}} = \{(x, y, z) \in \mathbb{Z}^3 : x \equiv y \equiv z \pmod 2\}$:
    - The **shortest odd runs** $(LP)^3$ and its images under the moves lie on the **`4` body diagonals** $\pm(1, 1, 1), \pm(1, -1, -1), \pm(-1, 1, -1), \pm(-1, -1, 1)$ (fixed by the 3-fold rotations $LP$, etc.; any `3` of the `4` form a $\mathbb{Z}$-basis of $H_1(K; \mathbb{Z})$ with $v_1 + v_2 + v_3 + v_4 = 0$).
    - **$L^4$** (and its conjugates) lie on the **`3` face axes** $\pm(2, 0, 0), \pm(0, 2, 0), \pm(0, 0, 2)$ (with $c_1 + c_2 + c_3 = (2, 2, 2) = 2(1, 1, 1)$, matching the $\mathbb{R}P^2 \setminus \{3\text{ pts}\}$ relation $c_1 c_2 c_3 \gamma^2 = 1$).
  - **Pass / Fail for E1:** PASS if exact Reidemeister–Schreier abelianization of $K \subset \mathrm{PGL}_2(\mathbb{Z})$ confirms rank `3`, $\mathbf{3}_{\text{rot}}$ $S_4$-action, body-diagonal placement of $(LP)^3$ and its conjugates, and face-axis placement of $L^4$ (`2 x` coordinate axis). FAIL otherwise.

- **E2 (Question 2 — Count of $\psi : K \to \mu_5$ giving one whole generation on every shortest odd run):**
  - Out of all $5^3 = 125$ homomorphisms $\psi : K \to \mu_5$, requiring $\psi(v) \in \{\omega_5^2, \omega_5^3\}$ on all `4` body diagonals $v_1, v_2, v_3, v_4$ (with $v_1 + v_2 + v_3 + v_4 = 0$) forces exact `2` of the `4` to take $\omega_5^2$ and `2` to take $\omega_5^3$.
  - Therefore there are **exact $\binom{4}{2} = 6$** such homomorphisms $\psi$ — namely the `6` face-axis vectors $(\pm 2, 0, 0), (0, \pm 2, 0), (0, 0, \pm 2) \in (\mathbb{Z}/5\mathbb{Z})^3$.
  - **Pass / Fail for E2:** PASS if exhaustive check over all `125` homomorphisms confirms exact count `6`. FAIL otherwise.

- **E3 (Question 3 — Action of one tick $LP$ on the `6` $\psi$'s):**
  - The tick $LP$ acts on $\mathbf{3}_{\text{rot}}$ as a $120^\circ$ rotation cyclically permuting the `3` axes ($x \to y \to z \to x$).
  - It partitions the `6` solutions into **two 3-cycles** ($\{(2,0,0), (0,2,0), (0,0,2)\}$ and its negative) and **keeps `0` of them fixed**.
  - **Pass / Fail for E3:** PASS if `LP` has `0` fixed points and `2` orbits of length `3`. FAIL otherwise.

- **E4 (Question 4 — Minimal tick-invariant collection of whole-generation copies, and net count on each shortest run):**
  - Minimum number of copies kept by the tick $LP$ is **`3`** (one full 3-cycle).
  - Net generation count on the `4` shortest odd runs: **net `3`** (`+3` or `-3`) on the tick's own run $(LP)^3$ (the axis $(1, 1, 1)$), and **net `1` of the opposite hand** (`-1` or `+1`) on each of the other `3` shortest runs!
  - **Pass / Fail for E4:** PASS if minimum is `3` copies with net `(+3, -1, -1, -1)` (or `(-3, +1, +1, +1)`). FAIL otherwise.

- **E5 (Question 5 — Continuous circle phase $\phi : K \to \mathbb{R}/\mathbb{Z}$ acting by $6Y$, inside $(1/6, 1/4) \cup (3/4, 5/6)$ and at the edge $\{1/4, 3/4\}$):**
  - **Inside `B2056`'s range $(1/6, 1/4) \cup (3/4, 5/6)$:** Because four angles in $(1/6, 1/4)$ sum to $(2/3, 1)$ (never an integer) and three positive + one negative sum to $(1/4, 7/12)$ (never an integer), exact `2` of the `4` shortest runs must lie in $(1/6, 1/4)$ and `2` in $(3/4, 5/6)$. Thus the solution set consists of **`6` disjoint open components** (around the `6` $\mu_5$ solutions), permuted in **two 3-cycles by $LP$ with `0` fixed points**, so a tick-invariant collection STILL requires **at least `3` copies** and gives **net `(+3, -1, -1, -1)`** (up to overall sign)!
  - **At the edge $\{1/4, 3/4\}$:** Four copies of $1/4$ sum to $1 \equiv 0 \pmod 1$! Thus the tick $LP$ **DOES fix a single copy** (two fixed points, $\phi = (1/4, 1/4, 1/4)$ and $(-1/4, -1/4, -1/4)$ in BCC dual coordinates, giving $Q, L$ same hand and $u, d, e, \nu$ on the wall across all `4` shortest runs — minimum **`1` copy**, not `3`!). Stepping off the edge into $(1/6, 1/4)$ destroys the fixed point and forces `3` copies.
  - **Pass / Fail for E5:** PASS if both the interior (`6` components, `0` fixed, min `3` copies, net `(3, -1, -1, -1)`) and edge (`2` fixed points, min `1` copy) are confirmed. FAIL otherwise.

- **E6 (Question 6 — What is put in, and what happens on longer runs of $K$):**
  - On longer odd runs $(x, y, z) \in \Lambda_{\text{BCC}}$ of $K$ (enumerated across all `132` cube-unturned odd runs up to $N = 15$), each copy $\psi = (2, 0, 0)$ gives a whole generation iff $x \equiv \pm 1 \pmod 5$; when $x \equiv \pm 2 \pmod 5$ it splits $\mathbf{10}$ opposite to $\mathbf{\bar 5}$, and when $x \equiv 0 \pmod 5$ it hits the wall (`0`). Thus longer runs do **not** uniformly carry `3` whole generations — the `3`-copy orbit is whole on all `3` copies only when $x, y, z \in \{\pm 1\} \pmod 5$.
  - **Strict scope:** Blind, data-free (`0 of 19`).
