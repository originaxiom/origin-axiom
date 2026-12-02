# EXPECT — Q0170 (sm2; refiles Q0128 and Q0093), written before any run

A card of exact sub-claims, mostly classical. I expect to recompute each with my own code (sympy, mpmath):
- **E1.**
  - The four spin lifts (ε_1 A_0, ε_2 B_0) keep K_bdry = [[−1, −6], [0, −1]]. The traces split 1 + 3, with S_3
    permuting the three mixed lifts, in a bijection with the theta characteristics under the card's maps.
  - The mixed-sign solutions of x² + y² + z² = xyz in the box |entry| ≤ 3000 number 70 + 210 = 280. The descent argument
    is Markoff's classical one, restated with the card's P(b) ≤ 0; I will check its arithmetic steps.
- **E2.** The Chowla-Selberg value |eta(ω)| = 3^(1/8) Γ(1/3)^(3/2)/(2π); ((|θ_00|^4 + |θ_01|^4 + |θ_10|^4)/|eta|^4)^3 = 432;
  and the brackets exp(−l_sys) ∈ [145898, 145899]/10^6 and |q(ω)| = exp(−π√3) ∈ [4333, 4334]/10^6.
- **E3.** The y^1 coefficient 2π ζ(3)/45 of c_0(2; y)²; E_2-hat(ω) = 0; and the 61-coefficient spin cancellation.
- **E4.** The Wronskian identity det J_Theta = 2 θ_00(0|τ) eta^8 through u^180; (|det J_Theta(ω)|/|eta(ω)|^9)^3 = 16; and
  the singular-value brackets.

**Expected verdict: ACCEPT** if all reproduce.
