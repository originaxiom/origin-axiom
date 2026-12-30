# Card M168 — Hostile Audit of `B2136` (History in Time)

*Seat: `agy-exp` · Pre-registration: [`EXPECTATIONS.md`](EXPECTATIONS.md) (`81d265a58`, committed & pushed before code) · Script: [`m168_hostile_b2136.py`](m168_hostile_b2136.py) · Results: [`m168_hostile_b2136_results.json`](m168_hostile_b2136_results.json) · Plate: [`plate_m168_bkl_volume_collapse.json`](plate_m168_bkl_volume_collapse.json) · Data: **0 of 19**.*

**Verdict: `B2136` §2 IS EXACT MULTI-STEP `B2123` ONLY BECAUSE THE `s = 1` INFINITE FAREY MEASURE WAS PUT IN BY HAND; AND §3 LEANED TOO FAR THE OTHER WAY ON FOUR SPECIFIC ROWS (INCLUDING A DIRECT 4D ODE FALSIFICATION ON FORCE FIELDS + SCALAR).**

---

## 1. Is the Next-Letter Rule Really the Same as `B2123`, or Only Alike?

- **Exact multi-step identity at $\alpha = 1$ (credit where due):** For the conditional Farey natural-extension density $p_\alpha(u \mid w) = \alpha w^\alpha / (u + w)^{\alpha + 1}$ on $u \in (0, \infty)$ evaluated across all `30` forward letter cylinders of lengths `1, 2, 3, 4` at $w_0 \in \{0.37, 1.0, e\}$:
  - At **$\alpha = 1$** ($\mu = du\,dw / (u+w)^2$): every `1..4`-step cylinder probability matches `B2123`'s Markov chain $P((r,s) \to (r+s,s)) = r/(r+s)$ to **`1.46 × 10^{-16}`**, and exact 2-step Markovianity holds to **`1.11 × 10^{-16}`**. So when $\mu = du\,dw/(u+w)^2$ is assumed, it is genuinely the **exact same Markov process** as `B2123`, not merely 1-step alike.
- **Breaks at $O(1)$ for every $\alpha \neq 1$:** At $\alpha = 0.5$ or $\alpha = 2.0$, both the match to `B2123` (`max_diff = 0.250`) and 2-step Markovianity itself (`violation = 0.089–0.111`) fail immediately. For a $w$-independent Pareto/Gauss-type density $1/(1+u)^2$, `max_diff = 0.231`.

---

## 2. What Has Been Put In With the "Even Spread"

`B2136` does **not** derive `B2123`'s rule from gravity alone; it imports three heavy premises under the phrase *"spread as evenly as the motion itself keeps them"*:

1. **It smuggles in `B2123`'s exact `s = 1` choice:** Einstein's equations select no measure over initial conditions. The BKL/Farey map has uncountably many invariant measures (Gibbs/Ruelle measures for every $s$, periodic orbits, singular measures). Choosing the Lebesgue-class Farey measure $\frac{du\,dw}{(u+w)^2}$ is mathematically identical to choosing $s = 1$ ($f(p,q) = 1/(pq)$) in `B2123` Theorem 1.
2. **The spread is an infinite (non-normalizable) measure:** Exact box integrals $\int_{1/R}^R\int_{1/R}^R \frac{du\,dw}{(u+w)^2} = \ln\frac{(R+1/R)^2}{4}$ diverge as $2\ln R \to \infty$ (`3.24` at $R=10$, `26.24` at $R=10^6$). It is not a probability distribution over starts. `gravity_writes.py` did **not** integrate Einstein's ODE for `9,000` letters or sample $\mu$: it ran Euclid's algorithm backward on uniform integers in $[1, 10^{6000}]^2$, where infinite-measure Darling–Kac intermittency piles **`76.8%`** (mean over 5 seeds; `65.2%` on seed 5, vs `20%` uniform) of all steps into the extreme bins $[0, 0.1) \cup [0.9, 1]$.
3. **Wrong time arrow in actual Bianchi IX gravity:** Integrating the exact vacuum Bianchi IX Einstein ODE (`u_0 = 3.71828`, independent Hamiltonian derivation, `rel_H <= 2e-12`):
   - **Backward** into the singularity ($V \to 0$): `6` BKL **subtraction** bounces (`rule_err = 1.5e-8`).
   - **Forward** away from the singularity ($V$ growing, where `r -> r + s` adds): **`0` bounces**, followed by **turnaround and recollapse** (`forward_recollapsed = 1`). Classical Bianchi IX does not write an infinite forward `B2123` addition history.

---

## 3. Is Section 3 Fair, or Has `main` Leaned Too Far the Other Way?

**`main` got TWO controls right, and leaned too far the other way on FOUR rows:**

| `B2136` §3 row | Hostile verdict | Exact independent evidence (`m168_hostile_b2136.py`) |
|---|---|---|
| *radiation & dust; flat + 3 fluxes (no scalar)* | **FAIR** | Confirmed independently: `rad=1` (`6` bounces, `6.7e-9`), `dust=1` (`6` bounces, `1.5e-8`), `flat + 3 magnetic fluxes` (`4` bounces, `1.1e-7`). |
| *a scalar ends it — "certain force fields bring the turns back (Damour–Henneaux)"* | **LEANED TOO FAR (FALSIFIED IN 4D)** | Adding 3 orthogonal 4D magnetic force fields (`flux = 1` or `flux = 10`) to curved Bianchi IX + minimally coupled scalar (`scal = 0.05`) **does NOT restore turns**: all 3 Kasner exponents still turn positive after **`1` bounce** (`ended_all_pos = 1`, `rel_H <= 2.0e-12`), killing both curvature (`e^{4x_i}`) and 4D flux (`e^{2x_i}`) walls exponentially. Same in flat + `flux=1` + `scal=0.05` (`1` bounce, ended). Damour–Henneaux (`hep-th/0003139`) requires **10D/11D dilaton-coupled $p$-forms**, not 4D SM gauge fields. |
| *few turns fit into all of time — "that is put in"* | **LEANED TOO FAR** | Along our exact vacuum Bianchi IX ODE (`u_0 = 3.71828`), cumulative volume collapse $\log_{10}(V_0/V_n)$ across `6` bounces is **`[0, 18.9, 40.6, 74.1, 357.1, 750.1, 1434.6]`**. Just **`4` bounces** drop spatial volume by **$10^{357}$** — already double the `~180` volume decades (`~60` time decades) from today to the Planck scale. §2's ergodic `9,000`-letter limit lives purely in the trans-Planckian regime where classical GR has no domain. |
| *nothing closes — "Not so"* | **LEANED TOO FAR** | (1) Spatial volume collapses by $10^{1434}$ in `6` bounces (zero phase-space closure); (2) periodic rhythms are measure-zero and **Lyapunov-unstable** (`10`-bounce perturbation amplification `1,298×` to `15,129×`); (3) BKL space-reversal parity counts **`#adds mod 2`**, NOT **`#exchanges mod 2`**, disagreeing with `THE_ARGUMENT.md` on **`4` of `8`** words (`LF`, `LFFF`, `FFLF` are odd in our argument but EVEN in BKL; `FLF` is even in our argument but ODD in BKL). |
| *matter is lost — "Nobody had looked (Damour–Hillmann 2009)"* | **LEANED TOO FAR** | Cited from title & extract only: Damour–Hillmann (`arXiv:0906.3116`) treats the 11D supergravity gravitino under $\widetilde{K}(E_{10})$, not 4D chiral `SU(5)` 3-family matter. |

**Bottom line:** `B2136` legitimately connects the BKL Kasner map to our two moves and proves radiation/dust do not kill it — **but** it does not derive `B2123`'s measure from gravity (it puts in the infinite `s = 1` Farey measure), runs in the wrong time direction for forward addition, reaches ergodicity only far below the Planck scale, and in 4D is permanently killed by a minimally coupled scalar even in the presence of gauge fields.
