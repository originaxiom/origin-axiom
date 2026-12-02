# Listening 32: the census of the halving at mod 81 (main, 2026-12-02; written before any run)

The question, in the whole's own terms: up the 3-tower, does the whole show a halving orbit at mod 81 beyond the lifts of
mod 27's three sisters, or does it fall silent there? B2017's census, unchanged (same moves, same leaves, same categories
(a), (a'), (b), (c), same exact/numerical/left-out thresholds), run at N = 81 alone.

Expected before the run:
- E1. The orbit of (3, 3, 3) is in (a) at mod 81 (B2002, B2003 exact there).
- E2. The orbits through (3, 3, 12) and (3, 3, 15) at mod 81 halve as at mod 27: (a) and (a') respectively. Not sure:
  they may merge with (3, 3, 3)'s orbit or split.
- E3. No other orbit at mod 81 is in (a) or (a'): silence elsewhere. Not sure; this is the question.
- E4. Many orbits at mod 81 are above 2400 points and are left out; the census's coverage is partial and is said.

## The run at mod 81 (census81_run.txt), read against the expectations

- E1 held: the orbit of (3, 3, 3) is in (a).
- E2 held in form, with a structure not foreseen: each of mod 27's three sisters lifts to three orbits of 648 points,
  spread over the leaves k = 0, 27, 54. The (3, 3, 3) and (3, 3, 12) families are in (a), with C fixing 3 points; the
  (3, 3, 15) family is in (a'), with C fixing none. Nine orbits in all.
- E3 FAILED: the whole is not silent at mod 81. Nine new orbits of 216 points halve, on three new leaves k = 9, 36, 63
  (k = 9 mod 27), all in (a'), with C fixing none. Through (3, 9, 9), (9, 9, 24), (9, 9, 30); (6, 9, 9), (9, 9, 21),
  (9, 9, 33); (9, 9, 12), (9, 9, 15), (9, 9, 39). Their points at mod 27 lie on leaf 9 in category (c), so the halving
  switches on there at the next level.
- E4 held: 63 orbits above 2400 points (sizes 2916, 3888, 10368, 11664) are left out, unread.
- No leaf k = 18 mod 27 halves in what was run.

## Expected before the run at mod 243 (census243.py; written before it runs)

- F1. Orbits of at most 2400 points only. (3, 3, 3)'s orbit (5832 points) is left out, as are most of the families above.
- F2. Whether a new family switches on at mod 243, on leaves not seen before, is the question. No expectation either way.

## The run at mod 243 (census243_run.txt), read

- Not silent. 87 orbits halve (60 exact, 27 numerical; 603 orbits above 2400 points left out, unread).
- Mod 27's sisters reappear on leaf 0 with 72 points at three scales: (9, 9, 9), (9, 9, 90) in (a) and (9, 9, 153) in (a');
  the same at 18 and 36.
- Mod 81's new family reappears with two coordinates 27 ((3, 27, 27), (27, 27, 78), ...), 216 points, (a'), on the nine
  leaves k = 9 mod 27; mod 81's family itself lifts to 27 orbits of 1944 points, (a') numerically.
- 24 further orbits of 216 points halve on leaf 0, (a'), through (9, 9, 18), (9, 18, 18), ...
- No leaf k = 18 mod 27 halves at mod 81 or mod 243.

## Predicted before the targeted run at mod 729 (targeted.py; seeds only, no census)

- P1. If the cascade continues, the orbit of (27, 27, 27) at mod 729 has 72 points and halves in form (a), and that of
  (27, 27, 27 + 9 * 27 * k) style siblings likewise. Tested: (27, 27, 27).
- P2. The orbit of (3, 81, 81) at mod 729 has 216 points and halves in form (a').
- P3. The order-6 character fits each orbit that halves, and fails on a leaf k = 18 mod 27 orbit at mod 81 (control).
- P4. The sisters' group at mod 27 (order 216, through (3, 3, 3)) and the new family's group at mod 81 (order 216, through
  (3, 9, 9)) are isomorphic. No expectation held firmly; it is a question.

## The targeted run (targeted.py, stabilizer.py), read

- P1 FAILED: (27, 27, 27) at mod 729 has 8 points and does not halve.
- P2 held: (3, 81, 81) at mod 729 has 216 points and halves in (a'); the family (3, 3^m, 3^m) at mod 3^(m+2) continues.
- P3 FAILED as a control: on leaf k = 18 mod 27 at mod 81 the character fits (|G| = |H| = 5832) and the orbits do not halve.
  The fit alone does not give the halving; main had said it did.
- P4: the groups through (3, 3, 3) at 27, (3, 9, 9) at 81 and (9, 9, 9) at 243 share every invariant computed (order 216,
  trivial centre, derived orders 36 and 4, the same counts of element orders).
- The stabilizer: what part of the character survives on a point's stabilizer sorts every case run: index 1, form (a');
  index 3, form (a); index 6, no halving; the character not fitting, no halving.

## Expected before the census of the law (law_census.py)

- L1. On every orbit of at most 1200 points at mod 27 and mod 81: form (a') exactly when the character fits with index 1
  on the stabilizer; form (a) exactly when it fits with index 3; no halving otherwise. Index 2 has not been seen; what it
  gives is a question.

## The law's census, read (law_census_run.txt, index3.py)

- L1 held on every orbit of at most 1200 points at mod 27 (112) and mod 81 (420), with one refinement: index 3 splits by
  C. Where C fixes points (3 of them), the orbit halves in (a): 2 at mod 27, 6 at mod 81. Where C fixes none, it does
  not halve: 3 at mod 27 (leaf 18), 27 + 9 at mod 81 (leaves 9 and 18). Index 1: (a') on all 13. Index 2, index 6 and
  "does not fit": no halving on any of 51 + 19 + 36 and 200 + 70 + 96.

## Expected before the cheap law's census (cheap_law.py)

The character's image on a point's stabilizer is computed along the orbit's graph under C and sigma alone (a potential
in Z/6, the subgroup its defects generate), without the orbit's group. Predicted, with no group order:
- L2. form (a') exactly when the image is trivial; form (a) exactly when the image has order 3 and C fixes points;
  no halving otherwise. It is to agree with every orbit classified at mod 27 (118), 81 (up to 2400 points) and 243 (up to
  2400 points); "the character does not fit" is predicted to add nothing.
- Then, for the 63 orbits at mod 81 and the 603 at mod 243 above 2400 points, L2's predictions are written down before
  any of them is checked against its spectrum.

## The cheap law's census, read (cheap_law_run.txt, disagree.py)

- L2 FAILED as written. Trivial image -> (a') held on all 94 orbits (1, 12, 81). Image of order 3 with C fixing points
  -> (a) held on 14 and failed on 9: the 8-point orbits through (9, 9, 9) at 27 and (9, 9, 9), (18, 18, 18), (27, 27, 27),
  (36, 36, 36) at 81 (and four at 243), where C fixes 2 points, |G| = 24 and the character does not fit. The group
  condition of L1 is not redundant. No other disagreement on 112 + 420 + ... classified orbits.
- (Seen after the run, not a result: on every orbit that halves in (a), C fixes exactly 3 points; on the failures, 2.)

## Expected before the left-out run at mod 243 (leftout243.py)

The full law L1 (the character fits; its image on a stabilizer trivial -> (a'); of order 3 with C fixing points -> (a);
otherwise no halving), checked numerically (B2017's double-precision classifier) on orbits the census left out:
- M1. The 27 orbits of 5832 points on leaf 0 (the Markoff orbit of (3, 3, 3) among them): 9 with trivial image halve in
  (a'); of the 18 with image of order 3 and C fixing 3 points, those where the character fits halve in (a), the others not.
- M2. Controls, predicted not to halve: the 27 orbits of 5832 points on leaf 18 (image 3, C fixing none), 9 orbits of
  2916 points on leaf 4 with image 6 and C fixing 3, and 9 of 2916 points on leaf 22 with image 2.

## Found after the runs, not predicted: the reduction and a proof of the clean halving (twist.py, twist2.py)

- Every move is C^a sigma C^b: L = sigma C^2, C L C^-1 = C sigma C, C^-1 L C = C^2 sigma (a + b = 2 mod 3);
  R = sigma C, C R C^-1 = C sigma, C^-1 R C = C^2 sigma C^2 (a + b = 1 mod 3). With P_q the projection on C = w^q,
  P_q C^a sigma C^b P_q = w^(q(a+b)) P_q sigma P_q. So W on the sector q is 3 (w^(2q) + w^q) S_q, S_q = P_q sigma P_q:
  W = 6 S_0 on the neutral sector and W = -3 S_1 on the charged one. Checked numerically on 7 orbits: i(W_L - W_L^T) =
  -sqrt3 W on q = 1 to 1e-15, on halving and non-halving orbits alike, as the algebra says.
- THEOREM (the clean halving). If an orbit carries phi: O -> Z/6 with phi(Cv) = phi(v) + 2 and phi(sigma v) = phi(v) + 3
  (the order-6 character trivial on a point's stabilizer), the charged spectrum of W is exactly half the neutral one, with
  nothing left out, at every N. Proof: C has no fixed point (2 != 0 in Z/6), so both sectors have the same dimension;
  U = zeta^phi (zeta = e^(2 pi i/6)) gives U C U^-1 = w C and U sigma U^-1 = -sigma, so U carries one sector onto the other
  and S_1 onto -S_0 (up to conjugacy); then W on q = 1 is -3 S_1 ~ 3 S_0 = (1/2)(6 S_0) = (1/2) W on q = 0. The 2 is
  |1 + 1| / |w + w^2|.
- Not proved: the halving with left-out modes (a), where C fixes 3 points and the character fits with image of order 3 on
  the stabilizer; the parity part alone gives each sector a spectrum symmetric about 0.

## Expected before B2009's exceptions are computed on other orbits (exceptions.py; after B2025 was filed)

B2009's derivation holds on any orbit where rho factors through G: the charged spectrum is half the neutral one except on
the irreducibles chi with m = <chi|S, 1> != m' = <chi|S, psi>. Computed by GAP's character tables, as B2009, on:
- X1. every orbit in the whole's form (a) at mod 27 and 81 (2 + 6): the exceptions are six, of degrees 1, 1, 1, 1, 2, 2,
  and their count weighted by C's neutral dimension, sum of (m - m') dim_0, is 3 (the three left-out modes), as on
  omega's orbit.
- X2. the orbits where rho factors, psi has order 3 and C fixes nothing (3 at 27; the 27 + 9 at 81): a question; what
  distinguishes them from X1 in the exceptions is what is asked.
- X3. a sample of the orbits where rho factors with psi of order 2 or 6: a question.

## B2009's exceptions on other orbits, read (exceptions_run.txt)

- X1 HELD on all 8 orbits in (a) at mod 27 (2) and 81 (6), omega's among them:
  - |S| = 3 on every one;
  - six exceptions of degrees 1, 1, 1, 1, 2, 2, the same as on omega's orbit in B2009;
  - the three with m > m' have a neutral dimension of 1 each (weighted count 3);
  - the three with m' > m have none, so they add nothing to the charged side.

  By B2009's derivation the (a) halving on these 8 orbits is derived, not only read out.
- X2: on the orbits where psi has order 3 and C fixes nothing (3 at 27, 9 of 36 at 81), |G| = 216 and |S| = 3 as on
  the mod-27 sisters, but S is not C's. The exceptions are ten: (1,0,1,0) x2, (1,1,0,1) x2, (2,0,2,1), (2,2,0,0),
  (3,0,3,1) x2, (3,3,0,1) x2. Three of them, (2,0,2,1) and (3,0,3,1) x2, put blocks on the charged side that nothing
  on the neutral side meets, so there is no halving.
- X3: psi of order 6 (4 + 4 orbits, |G| = 72, |S| = 6) and psi of order 2 (4 + 4 orbits, |S| = 4 or 2). Each has
  exceptions with m' > m and a neutral dimension of 1, which put unmatched blocks on the charged side, so there is no
  halving.
- So, in B2009's terms, the form (a) is: every exception with m' > m has no neutral line, and those with m > m' carry
  exactly three. It holds exactly where the stabilizer is C's own group (C fixes points).
