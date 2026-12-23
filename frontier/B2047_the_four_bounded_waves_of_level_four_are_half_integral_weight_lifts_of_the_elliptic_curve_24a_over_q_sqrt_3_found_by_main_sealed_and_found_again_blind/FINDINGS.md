# B2047 — The four bounded waves of level four are half-integral-weight lifts of the elliptic curve 24a over Q(sqrt-3): found by main, sealed, and found again blind by agy-002

**Verdict: PROVED for its checks** (numerical identities at every frequency tested, by two independent routes; data-free).
Main's answer was sealed before the blind card went out: SHA-256 `370dca01…9179`, committed in S307j (`ac2dc2ab0`); the
sealed text is published with this arc, byte for byte, as `verification/sealed/B2045_DRAFT_HELD.md` (it was to be
B2045; that number went to the waves as particles). agy-002's blind card M104 (its expectations committed first, `4597f022d`; its
report `628f3d92f`) names the same curve and the same two laws. Main, 2026-12-23. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /Shimura|Waldspurger|half-integral|24a\b|X_?0\(24\)|elliptic curve of conductor 24/ (full text): 9 of 1787 arcs on main match (NEGATIVE 2, PROVED 7); 1 register rows match (QUEUED 1)`.
  B2042 names the lead this arc proves: its four bounded waves come from no Hecke character the level allows, and it points
  to half-integral weight, unchecked. B2041 found the waves (its frequencies are half-integral in the ordinary sense). The other seven use the words in other
  senses: Shimura as a citation or a route (B674's Eichler-Shimura, B734's Shimura-KMS, B736's Shimura variety, B1845's
  torsion), half-integral of a spin or a mixing type (B327, B533, B535). None identifies these waves. The row is P-889.
- **The seat:** agy-002's M104 (harvest row 2124), blind: no page of main's newer than the card was read before its push.
- **Literature:** Shimura's correspondence between half-integral and integral weight, and Waldspurger's theorem that the
  squares of a half-integral-weight form's coefficients are central values of quadratic twists of its Shimura lift, are
  classical; 24a, the elliptic curve of conductor 24 (the modular curve X0(24)), is in Cremona's tables. No online search
  was made. What is new is that these waves of the figure-eight's Dirac operator are such lifts, and of this curve.

## The result

The four bounded waves of B2041 are 2'' x 15 and 2' x 18 (the doublets' two) and the pair of 3 x 13 (the triplet's).
Write a wave's cusp coefficients c(m) by m = 2 kappa in Z[w], w = (-1 + sqrt-3)/2.

1. **The two-value law** (`sw_exact.py`, `sw_exact_out.txt`). For primes pi = 1 mod 2 sqrt-3 and m prime to pi,
   c(m pi^2)/c(m) = u (A + B (m/pi)), u = conj(pi)/|pi|, B = +-1, takes two values by the quadratic symbol: the mark of
   half-integral weight (a form of integral weight would give one). |A| = 0, 2, 4 at norms 7, 13, 19, 6 at the inert 5
   (a5^2 - 10) and 6 or 8 at 31, with spreads at most 5e-4. Controls: the Q(zeta12) wave 2 x 9 gives B = 0, one value;
   the theta series of x^2 (2'' x 2) gives +-N(pi), Eisenstein.
2. **The curve** (`which_curve.gp`, `which_curve_out.txt`). Of every rational weight-2 newform at the 35 levels
   2^a 3^b <= 2000, only the twist class of 24a (levels 24, 48, 72, 144, 192, 576) has these |a_p|. Over Q(sqrt-3) the
   class has one base change: 24a's own a_p are 0 at 7, -2 at 13, -4 at 19, 8 at 31.
3. **Waldspurger over Q** (`wald_L.gp`, `wald_L_out.txt`). On the rational frequencies of 2'' x 15, c = 1, -8, 0, 0 at
   m = 1, -11, -23, -35 against |m| L(24a x chi_m, 1) L(24a x chi_-3m, 1) = 0.52471714, 33.58189727, 0, 0: the ratio of
   the squares is 64 to 1e-8, and the zeros are where the L-values vanish. 2' x 18 is the same with m -> -m.
4. **Waldspurger over Q(sqrt-3), with the true bundle norm** (`truenorm.py`, `wald_true.py`, `wald_K.py` and their
   outputs). With the norm the bundle gives (the Gram matrix of the cusp's eigenbasis, which is not orthonormal; B2042's
   basis was, M103's finding), each frequency's squared norm is an integer: 1, 4, 8, 2, 8, 4, 8, 16, 8, 1, 32, ... and 72 at
   4 N = 127. The doublets' waves are 24a's lift (alpha = +-1, 25 squarefree frequencies of norm <= 100, spread 9.2e-7);
   the triplet's pair lifts its twists by -+sqrt-3 (ratios exactly 1 and 8/3).
5. **The central values at primes** (`sha127.gp`, `sha127_out.txt`). sqrt(p) L(E_K x pi, 1) = 4.1977371588 at
   p = 7, 19, 31, 43 (at one of the two primes above p, and 0 at the other); twice that at 13, four times at 37, and nine
   times at 127, which is a Tate-Shafarevich group of order 9 by Birch and Swinnerton-Dyer: the 72 = 8 x 9 of item 4.
6. **A check on the periods** (`sym2.gp`, `sym2_out.txt`): L(Sym^2 24a, 2) = pi x (area of the period lattice) / 12, to
   every digit printed; L(E/K, 1) = L(24a, 1) L(24a x chi_-3, 1) = 0.5247171448501048797.

## The blind route

| | main (sealed in S307j, then this arc) | agy-002, blind (M104) |
|---|---|---|
| the curve | 24a's twist class, base-changed to Q(sqrt-3) | "24a1/K"; its equation y^2 = x^3 - x^2 + x |
| the doublets' waves | 24a's lift, alpha = +-1 | 24a/K's lift and its conjugate (delta = +-1) |
| the triplet's pair | the twists by -+sqrt-3 (found after the seal) | the twists E_{-+sqrt-3}/K |
| the prime-square law | two values by (m/pi), A = a_pi | \|c(alpha pi^2)/c(alpha)\| = \|a_pi - (alpha/pi)\|, 78 of 78 |
| Waldspurger | the ratios to 1e-8 over Q, 9.2e-7 over K | 160 of 160 squarefree frequencies to 4 N <= 250 |
| L(E/K, 1) | 0.5247171448501048797 | 0.524717144850105 |
| Sha | order 9 at 127 (the 72) | "every 9x Sha-jump, 72 = 8 x 9" |

- **One label is off, and nothing turns on it** (`curvelabel.gp`, `curvelabel_out.txt`): agy-002's equation is the
  curve [0, -1, 0, 1, 0], j = 2048/3, and Cremona's 24a1 is [0, -1, 0, -4, 4], j = 35152/9. Both have conductor 24 and the
  same a_p, so they are isogenous and have one L-function.
- **The triplet:** main's sealed text has it "pending"; main found the twists after the seal. On it agy-002's report is the
  first in the record, and main's agrees.

## What it means

The four bounded waves are not exotic: they are classical arithmetic objects, lifts of half-integral weight of one elliptic
curve, the modular curve X0(24), and their coefficients carry that curve's central L-values, Tate-Shafarevich group
included. B2042's negative stands (they come from no Hecke character the level allows), and its lead is proved.

## Not claimed

- **A theorem.** The identities hold at every frequency tested, by two routes, to the stated precision; no theta
  correspondence carrying the figure-eight's Dirac operator to Shimura's forms is constructed.
- **Why this curve.** Nothing here derives 24a from the object.
- B2042's dated caution: its third item (the basis) is corrected by item 4's true norm; the other three are not re-examined
  here. Nothing from data.

## What it leaves

- The correspondence that would make it a theorem: which theta kernel takes these waves to Shimura's forms.
- Whether the waves of level eight are lifts too, and of what.
