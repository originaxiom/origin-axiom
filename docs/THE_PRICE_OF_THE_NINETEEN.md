# THE PRICE OF THE NINETEEN — what the field has bought of the Standard Model's free parameters, at what price

<!-- doc-currency: frozen -->
> **READING, since 2026-12-26, and kept as written:** what the literature has claimed of relations among the nineteen, and at what price (B1670), of October 2026. It is in use as reading, and says nothing of where the work stands. Today: where each question stands is in `docs/THE_PATH.md`.

*Opened 2026-10-17 by the referee lane (B1670, sealed ad3dd5d44). The page for readers; the numbers are the sealed
instrument's (`frontier/B1670_the_price_of_the_nineteen/verification/the_price_of_the_nineteen.json`), recomputed
in-sandbox from PDG 2024 and Huang–Zhou 2021 at every landing. A row is a relation among the nineteen that the
literature has claimed; its price is what it assumes beyond the Standard Model; its status is against today's data
under the sealed rubric (HOLDS |pull| ≤ 2; APPROXIMATE within 10%; FAILS; FIT; STRUCTURE). "Buys" means: HOLDS or
APPROXIMATE without a fitted continuous parameter, one degree of freedom per independent equation.*

**The measured state (B1670):** six of the nineteen degrees of freedom are bought — one gauge relation, m_H, m_s from
Georgi–Jarlskog, m_τ from Koide, θ_C, θ̄ — never for free except Koide, never more than two by one framework, and
thirteen by nothing. This is the comparison class for any claim about the nineteen, the program's included: a
structure that bought one dof at a GUT's price would be average for the field; three would be the best anyone has.

## The ledger

| relation | dof of the nineteen | price (inputs beyond the SM) | computed here | status | buys |
|---|---|---|---|---|---|
| gauge unification, sin²θ_W = 3/8 at M_X, MSSM content above 1 TeV (Georgi–Quinn–Weinberg 1974; Amaldi–de Boer–Fürstenau 1991; Langacker–Luo 1991) | one relation among g₁, g₂, g₃ | a GUT group; the particle content to M_X (TeV supersymmetry); thresholds | one loop from α̂, α_s: the three couplings meet within 0.42 decades at 10^16.2; the unification-predicted sin²θ_W = 0.2291 vs 0.23129 (−1.0%) | HOLDS (σ: 1% theory) | 1 |
| the same with SM content | — | a GUT group | the pairwise meetings span 3.98 decades; predicted sin²θ_W = 0.2076 (−10%) | FAILS | 0 |
| Koide, (m_e+m_μ+m_τ)/(√m_e+√m_μ+√m_τ)² = 2/3 (Lett. Nuovo Cim. 34, 201 (1982); Phys. Lett. B 120, 161 (1983)) | m_τ given m_e, m_μ | none (a scale choice: pole masses; no accepted mechanism) | Q = 0.6666645 ± 0.0000051 (pull −0.4); m_τ predicted 1776.97 MeV vs 1776.93 ± 0.09 (pull +0.4); at M_Z running masses Q = 0.66782, off by 1.2·10⁻³ | HOLDS (pole masses only) | 1 |
| Gatto–Sartori–Tonin, sin θ_C = √(m_d/m_s) (1968) | θ_C | a texture zero in the (1,1) entries | 0.22488 ± 0.00137 vs |V_us| = 0.22501 ± 0.00068 (pull −0.1) | HOLDS | 1 |
| the Fritzsch nearest-neighbour texture's |V_cb| = √(m_s/m_b) | |V_cb| | zeros at (1,1), (2,2), (1,3) | 0.1365 vs 0.0418 (factor 3.3) | FAILS | 0 |
| Georgi–Jarlskog m_μ = 3m_s at M_X (1979) — graded at M_Z | m_s given m_μ, m_b, m_τ | a Higgs with a colour-charged component (the 45 of SU(5) or the (15,2,2) of Pati–Salam); a GUT group; running | the double ratio (m_μ/m_τ)/(m_s/m_b) = 3.16 ± 0.07 at M_Z vs 3 (pull +2.4, +5.4%); at 2·10¹⁶ GeV the published running gives 2.77 (SM) and 3.29–3.32 (MSSM) | APPROXIMATE (at M_Z) | 1 |
| Georgi–Jarlskog m_e = m_d/3 — graded at M_Z | m_d given m_e, m_b, m_τ | the same | (m_d/m_b)/(m_e/m_τ) = 3.37 ± 0.08 at M_Z vs 3 (pull +4.8, +12%); at 2·10¹⁶ GeV: 3.84 (SM), 3.20 (MSSM, tan β = 10) — APPROXIMATE there | FAILS (at M_Z) | 0 |
| criticality / asymptotic safety, λ(M_Pl) = 0 (Shaposhnikov–Wetterich 2010; Degrassi et al. 2012; Buttazzo et al. 2013) | m_H | no new physics to M_Planck; one UV boundary condition | the NNLO stability bound with today's m_t, α_s: M_h,crit = 128.40 ± 1.39 vs 125.20 ± 0.11 (+3.2 GeV, 2.3σ); λ(M_Pl) = −0.0105, Λ_I = 10^11.2 GeV; one-loop control crosses zero at 10^8.3 | APPROXIMATE (+2.6%; the SM is metastable, not critical) | 1 |
| the quasi-infrared fixed point of y_t (Pendleton–Ross 1981; Hill 1981) | y_t | a large top Yukawa at M_Planck | m_t = 215–221 GeV for y_t(M_Pl) = 1.5–10 vs 172.57 (+24–28%) | FAILS | 0 |
| the Veltman condition (1981) | m_H | cancellation of the one-loop quadratic divergence | m_H = 312.9 GeV vs 125.2 | FAILS | 0 |
| θ_C = π/14 from Δ(6·7²) (Yao–Ding 2015) | θ_C | a finite group of order 294 and a residual symmetry | 12.857° vs 13.003 ± 0.040° (−1.1%, pull −3.7) | APPROXIMATE | (same dof as GST) |
| Froggatt–Nielsen powers of λ (1979) | the six light mass ratios | a U(1) charge per field; λ; O(1) coefficients | exponents 7.92, 3.76, 4.67, 2.67, 5.49, 1.90: two of six within 0.2 of an integer (base rate 0.4 each, expectation 2.4) | STRUCTURE | 0 |
| b–τ unification at M_X | m_b given m_τ | a GUT group; the MSSM with tan β | one loop: SM 0.665; MSSM 0.85, 0.84, 0.88 at tan β = 3, 10, 50 | FIT | 0 |
| θ̄ = 0 by a mechanism (Peccei–Quinn 1977; Nelson 1984, Barr 1984; weight-zero determinants, Feruglio–Parriciatu–Strumia–Titov 2024, Penedo–Petcov 2024) | θ̄ | a new U(1) and particle; or spontaneous CP with vector-like quarks; or CP + SUSY + reducible representations with chosen weights | — (by construction) | HOLDS | 1 |
| θ̄ = 0 by m_u = 0 | θ̄ | none | m_u(2 GeV) = 2.20 ± 0.07 MeV (pull −31) | FAILS | 0 |
| modular fits near fixed points or the cusp (Feruglio 2017 onward; Novichkov–Penedo–Petcov 2021) | a sector's masses and mixing | a finite modular group; τ; O(1) coefficients | — | FIT | 0 |

**Counts (the cells T1–T4):** dof bought 6; HOLDS with an empty price 1 (Koide); the most bought by one hypothesis
set 2 (SUSY GUT: the gauge relation and m_s); dof bought by nothing 13.

## How to read it

- A HOLDS at a price is a relation, not an explanation: unification holds given a group and a content nobody has
  seen; Koide holds given nothing and is understood by nobody.
- The Georgi–Jarlskog rows are graded at M_Z; the relation lives at M_GUT, and the Yukawa part of the running moves
  the double ratios by −12% to +14% between the two scales (the factual review's E2, from Antusch–Hinze–Saad 2025). In
  the MSSM at M_GUT the first-generation relation would be APPROXIMATE and buy m_d (T1 7, SUSY GUT 3). Antusch and
  Spinrath (2009) found the Clebsch 3 disfavoured against 9/2 or 6 for the same reason. A successor arc grades at M_GUT.
- The nineteen are renormalised couplings; every relation here is tested at a scale (M_Z, 2 GeV, pole, or M_X by
  one-loop running). Koide is the one relation that holds at a scale (the pole) and fails at another (M_Z): a fact
  about pole masses that no symmetry at a high scale explains.
- The weave (B1671): its parameter-free sector buys nothing (m₂/m₁ ≥ ½ and θ_C = 0 for every τ), and its strong CP
  angle is π·Re τ. On this ledger the program's structure would enter with zero rows bought; that is the honest
  comparison the referee's report 03 asked for.

## Extending the ledger

A row is added by: naming the relation and its source; listing its price; recomputing its status in the sealed
instrument from the data table (never by quoting a paper's number as the result); re-running B1670's cells. The
counts move only through a new sealed arc.
