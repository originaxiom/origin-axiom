# B2038 — Over the figure-eight's twenty-eight small bundles, zero-energy waves sit in two: the neutral pair, and one family doublet

**Verdict: PROVED for its checks** (numerical: collocation without theta series, two finer settings for every hit; data-free). Main, 2026-12-23. This was listening: every bundle of a list fixed in advance was heard, and
nothing was looked for. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /harmonic spinor|zero mode.*(m004|figure-eight)|Dirac kernel/: 0 of 1774 arcs on main match (none); 1 register rows match (DONE 1)`.
- **What the record already holds:** B2035, the wave in the trivial bundle; B1601, the geometry modulo sqrt(-3), which is 2T; B1955 and B794, modulo 2, which is D_5; P-458, the Dirac spectrum in a bundle, asked for and not made;
  THE_PATH's item heard and not followed, the double zero of m004's 2T-twisted polynomial at t = 1.
- **The literature:** Dirac spectra on hyperbolic spaces of finite volume are discrete when the spin structure is non-trivial along the cusps (Bär, 2000; abstract read). No table of twisted zero modes was found.

## What was heard (`verification/table.py`)

The holonomy of the figure-eight reduces to 2T at the prime sqrt(-3) and to D_5 at the prime 2, the two smallest primes of the Eisenstein integers. Together they give 28 irreducible flat bundles. Both spin structures are among
them, since the sign of the meridian factors through D_5. For each, the smallest singular value of the Dirac operator at zero:

| bundle | rank | zero-energy waves | the next singular value |
|---|---|---|---|
| **trivial** (B2035's wave) | 1 | **2**, one for each hand | 0.9 |
| **the doublet of 2T with the meridian's sign** | 2 | **1** | 0.8 |
| the other 26, the family triplet among them | 1 to 6 | none | (their smallest: 0.62 to 0.85) |

- Under finer settings both hits fall to 1e-10 and the count stays.
- **The second wave is single.** A doublet of 2T and a spinor together carry a real structure, so its zero modes need not come in twos, as those of a bare spinor must.
- **It is not of B2035's kind.** The coefficients of the first wave sit on squares, with sizes 1, 3, 7, 9. The second's do not: relative to its first, their squared sizes are 3.2111, 18.0000, 14.1655 and 7.0000 at norms 13, 25, 37
  and 49. **They have a closed form (B2040):** it is the wave of a character of the field of twelfth roots of unity.

## What it means

- **The family triplet, where the record puts the three generations, carries no wave of this kind.** The family group's doublet carries one, with the meridian's sign, and the neutral pair stands outside the
  family group.
- **One and two:** a rank-three bundle made of the trivial one and this doublet has a wave in each part. Whether that has to do with three generations is a question, not a finding (I-31 and I-34 stand).

## Not claimed

- Completeness beyond D_5 x 2T: deeper levels of either prime, or other primes, were not heard.
- A proof that the zero is exact. It falls below 2e-10 at two settings.

## What it leaves

1. What the second wave is: answered the same night, B2040.
2. The integral that joins the two waves, and the field that can stand between them (B2037, item 2).
3. The next level of the prime 2, heard in the same way (the agy lane, M48).
