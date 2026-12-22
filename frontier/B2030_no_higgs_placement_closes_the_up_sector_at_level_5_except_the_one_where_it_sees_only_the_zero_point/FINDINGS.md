# B2030 — No placement of the Higgs closes the up sector at level 5, except the one where it sees only the zero point

**Verdict: PROVED for its checks** (the obstruction by hand and by computation in nine cases, at two base points, in both Higgs
readings, under T and S; the exact statement for every even placement by arithmetic mod 5; data-free). Main, 2026-12-22. It
answers the up half of P-866's join on frame C's construction, and it corrects a reading of P-871. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /placement|Higgs zero|up sector.*level 5|25th roots|two doublets/: 27 of 1771 arcs on main match (NEGATIVE 4, OPEN 1, PROVED 22); 24 register rows match (DONE 12, QUEUED 12)`.
- **What the record already holds:**
  - **B1953:** the down sector closes at level 5; the up sector's phases are 25th roots and no phase table repairs it.
  - **P-871 (B1957):** with the Higgs's zero at c q_H w, the phase at a point under tau + 5 closes for up at c = 2 and for down at
    c = 0, so no single placement closes both.
  - **B1962:** in the unitary frame of the Higgs's flat twist the coupling is frame C's at charges q' = q - c q_H/2.
  - **B1970:** the record's dictionary has two doublets, one for up and one for down and leptons.
  - **B1955 § 3:** in the exterior algebra the up coupling is invariant and carries no level-5 label (generic, conditional).
  - **B2029:** the coupling at the zero point, A, is finite and obeys the 24 points' own law.
- **What was tried here first and failed:** one placement per doublet, up at c = 2 and down at c = 0. It does not close (below).
- **The literature:** quadratic phases of theta functions under T; standard. Nothing here is new as mathematics.

## The obstruction

Under tau + 5 the coupling at a point in row 5a changes by zeta^(E'(5a)^2), with E' = q'_L^2 + q'_R^2 mod 5. T^5 fixes every
point, so phases put on the points cancel from it: **E' must vanish, or no covariant sum over the 24 points exists.**

For up, q_L = 1 and q_R = -4 are the same charge mod 5. So E' = 2(1 - s)^2, with s = c q_H/2. It vanishes only where both charges
vanish mod 5, and then the coupling cannot depend on the point.

## The result (`verification/placement.py`; expectations hashed before the run, sha256 d8f29a9f792ca504)

| sector | c | charges | E' | T^5 by row, measured | a phase table exists | distance to the zero point's coupling |
|---|---|---|---|---|---|---|
| up | 0 | 1, -4 | 2 | 0, 2, 3, 3, 2 | no (0.40 of a turn) | 0.99 or more |
| up | 2 | -2, -7 | 3 | 0, 3, 2, 2, 3 | no (0.40) | 0.99 or more |
| **up** | **4** | **-5, -10** | **0** | **0** | **yes** | **0** |
| down | 0 | 1, 2 | 0 | 0 | yes (8e-16) | 0.99 or more |
| down | 2 | 4, 5 | 1 | 0, 1, 4, 4, 1 | no (0.20 or more) | 0.95 or more |
| down | 4 | 7, 8 | 3 | 0, 3, 2, 2, 3 | no (0.40) | 1.0 |
| leptons | 0 | -3, 6 | 0 | 0 | yes (3e-16) | 0.99 or more |
| leptons | 2 | 0, 9 | 1 | 0, 1, 4, 4, 1 | no (0.20 or more) | 0.95 or more |
| leptons | 4 | 3, 12 | 3 | 0, 3, 2, 2, 3 | no (0.40) | 1.0 |

- **Y1 to Y4 hold.** The measured phases are E'(5a)^2 in all nine cases; the phase table exists exactly in the three with E' = 0;
  at c = 4 the up coupling at each of the 24 points is A up to a phase.
- **Disclosed: in the case up, c = 4 the solver of the pointwise law returns a residual of about 1.** It finds the unitaries from the
  points' Gramians, and there all 24 are the same matrix, which does not fix a unitary. The covariance of that case is
  therefore not shown by this script. It is B2029's X2: A obeys the law with the down sector's unitaries, to 2e-15.

## What it means

- **Two doublets do not rescue the up sector.** The obstruction is a square, because an up quark's two halves carry one charge mod 5.
- **On this structure the up sector sees only the zero point.** With B2029, level 5 leaves two family matrices, A (the zero
  point's) and F (the phased sum over the 24), and one weight:
  - up: A;
  - the 3: κA + F/6;
  - the 2: κA - F/4.
  That agrees with B1955's reading of the up coupling as carrying no level-5 label, reached here from the frame's side.
- **P-871 is narrowed.** Its closing of the up sector at c = 2 is true for tau + 5 in the holomorphic frame it used. In that frame the
  phases under S are of no finite order. In the unitary frame, where both are finite, c = 2 does not close.

## Not claimed

- That the couplings of the world are these three. They are what covariance under T and S leaves on this construction, given
  B1951's dictionary and its counted bits, and given that a coupling is the gauge-invariant part (B2029).
- Odd c, where the off-diagonal entries carry a further sign (P-871).
- Why the up doublet should sit at c = 4 and the down doublet at c = 0. Covariance selects them; nothing else on the record does.
- Any size or mixing: tau, the Higgs reading, the end and κ remain. Nothing was compared with data.

## What it leaves

1. An independent computation (the web seat, M121).
2. The mixing between A and κA + F/6 as a function of tau and κ, data-free, and whether anything fixes κ.
