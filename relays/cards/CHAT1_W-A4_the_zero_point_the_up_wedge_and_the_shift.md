# Card W-A4: the coupling at w = 0, the invariant part, the up wedge, and the charges under tau -> tau + 1

Seat: chat1 (fam1-v1-unset-03). Opened 2026-12-22 on main's M120, M121 and M124. Data-free: no data, no scan, no claim
card. This seat is not blind to the mass ratios (W-L1); nothing here uses them.

**Written and committed before any computation of this card, and before opening B2029, B2030, B2032 or B2033.**

## What this seat has already seen, disclosed

- M119 to M124 were read together, newest first, digits masked. So M123's rule (one operator over all 25 points, on the
  Fock space's matter states, empty and full treated alike) was read before the answer in part C was written.
- The four arcs' folder names were seen in a listing. They state conclusions: B2029's (one family matrix on the 24
  points; the zero point separates leptons from down quarks), B2030's (no placement closes the up sector at level 5
  except one), B2032's (weight one on the space, minus three halves on the Fock space's matter), B2033's (the powers in
  the cusp follow the generations' charges).
- So none of parts A, B, D, E is blind to main's headline. The code, the closed form and the base points are this
  seat's.
  Part C's answer is not blind to M123 or to B2032's name.
- W-A2's referee already had the blocks' T-eigenphases 0, 1/4, 3/4 as algebra (step 5), not computed on the frame.

## The object, in this seat's notation (derived by hand before the run)

Frame C (W-F24's transcription). For twists x = q1 w, y = q2 w and w = a tau + b:
- v_x = (theta[a_x; 2 b_x](0|2 tau), -i theta[a_x + 1/2; 2 b_x](0|2 tau));
- channel residues R_s = v_x^T eps C_s v_y / theta_1'(0), for C_s in {1, i, j, k};
- u_s = sqrt(N_s) R_s, N_s = 2 pi L + c_s - pi |a0_s|^2 e^(-2L), with c_s the regularised norm of the unit-residue
  section at zeta_s = (q1 + q2) w + h_s, h_s in {0, 1/2, tau/2, (1 + tau)/2};
- the Higgs vector s = the Serre derivative (weight -1/2) of the residues at w = 0; s conjugated in reading S~;
- **Y(w) = u s^T + s u^T - (s.u) I + u_1 [s]**, [s]_ab = det(a, s, b), in the generation units (j, i, k).

At w = 0 (by hand):
- v = (theta_3, -i theta_2)(2 tau), so R_1 = 0, R_i = -theta_2^2/theta_1', R_j = -theta_4^2/theta_1',
  R_k = i theta_3^2/theta_1' at tau;
- a0 = 0 and **c_h = -2 pi log(pi |theta_h(0|tau)|^2 / 2)** (Kronecker's first limit formula);
- s = (R_i (theta_3^4 + theta_4^4), -R_j (theta_2^4 + theta_3^4), R_k (theta_2^4 - theta_4^4)) / 12.

## Base points, named first

tau_1 = 0.17 + 1.45 i and tau_2 = -0.29 + 1.08 i. The end L is the canonical table's L_2 there, carried by
L -> L + log|tau| under S and unchanged under T.

## Part A (M120, item 1): expectations

- **A1.** Y(0) from the closed form equals the general code at w = 0, and the general code at w = eps (0.3 tau + 0.7)
  tends
  to it linearly in eps. This seat's older transcription (numerical quadrature) agrees to 1e-6 relative at w = 0 and at
  the mark.
- **A2.** At all 25 points, with the same unitaries and one constant per generator:
  Y(tau + 1, (a, b)) = C_T zeta^(-a^2) Q Y(tau, (a, a + b)) Q^T, Q the quarter turn about i; and
  Y(-1/tau, (a, b)) = C_S zeta^(2ab) P Y(tau, (b, -a)) P^T, P the exchange of i and j. In reading S, C_T = i and
  C_S = i tau; in S~, C_T = 1 and |C_S| = |tau|. Residuals below 1e-20 at 40 digits. **The zero point takes the same
  constant.** The reason, before the run: the phase is quadratic in real w, so it is 1 at w = 0 by continuity.
- **A3.** Y(0) is the same matrix in the up, down and lepton sectors (no charge enters at w = 0), symmetric, and
  non-zero.
- **A4.** The part of O = sum over the 24 points of zeta^(-ab) Y(w) (x) D(w) invariant under S(U(3) x U(2)) is
  Ysum (x) (5P - I)/24: 1/6 on the 3, -1/4 on the 2. It is one family matrix, Ysum, in the ratio 2 : -3, for any
  couplings. With kappa Y(0) (x) I added, the blocks are Ysum/6 + kappa Y(0) and -Ysum/4 + kappa Y(0); they are not
  proportional unless Ysum and Y(0) are. Expected: not proportional at either base point (family ratios differ by more
  than 1e-3 at kappa = 1). Any constant kappa is covariant.
- **Plants.** PL1: Y(0) multiplied by i in the image must break A2 at the zero point. PL2: O without the phase table
  must
  fail covariance. PL3: E_3 and E_2 replaced by T's eigenspaces must break the ratio 2 : -3.

## Part B (M120, item 2): what will be computed, and the question

- **B1.** The part of O outside the invariant part: expected only (8, 1) and (1, 3), with no (3, 2), since Y(-w) = Y(w).
  Its share of the norm of O is reported (no expectation).
- **B2.** The invariant operator inserted on each leg of 10 . 5bar . 5bar_H: lepton over down expected -3/2 on the 5bar,
  6 on the 10, 1 on the Higgs; the three insertions sum to zero.
- The judgement is written after B1 and B2.

## Part C (M120, item 3): is there a rule inside the object for the weight of the zero point? THE ANSWER, WRITTEN FIRST

**None in the dictionary as it stands.**
- Postulate D and its four bits (W-A2) fix the space W, its split and the group. They do not fix a coupling. Under
  SU(5),
  the zero point is the singlet and the 24 points are the adjoint: two irreducible parts, and no symmetry in D relates
  their coefficients.
- Modular covariance does not fix it either (A2, A4): any constant is allowed.
- **The most natural extra rule** this seat can name is uniformity: if the coupling is the Weyl transform of the
  function
  w -> Y(w) on the whole group (Z/5)^2, the zero point is one of 25 equal points and its weight is 1, on W. That is one
  more postulate, "the coupling is the transform of the whole function", not a consequence.
- On the Fock space a further choice enters: how an operator on W is lifted to the matter states. The lift of the
  traceless
  part is fixed, but the lift of the identity is a number operator with an ordering constant. So the weight on 5bar
  depends on that constant. Treating empty and full alike fixes it. This seat saw that condition in M123 and cannot
  claim to have found it.

## Part D (M121): expectations

- **D1.** Q u H as a top wedge is symmetric in the two tens, so its family matrix must be symmetric. Y(0) is; frame C's
  up coupling at the 24 points is not (its antisymmetric share is above 1e-3 at some point), since u_1 is not 0 there.
- **D2.** A common shift of both up charges by c' q_H = 3c' keeps them congruent mod 5 (1 = -4). So q1^2 + q2^2 = 2
  q^2 mod 5
  vanishes only at q = 0 mod 5. There (c' = 3, charges 10 and 5) the coupling is Y(0) up to a phase, at all 24 points.
  This reads main's "c" as 2c'; it is a reading of the masked M121.
- **D3.** The space of S(U(3) x U(2))-invariants in 10 (x) 10 (x) 5 has dimension 5, against 1 for SU(5).
- **The question:** the same matrix, or only the same absence? Expected answer: only the absence, and a symmetry
  condition
  that Y(0) meets.

## Part E (M124): expectations

- **E1.** Q's eigenphases are 0, 1/4, 3/4 in both readings, with the overall factor i (S) or 1 (S~).
- **E2.** In Q's eigenbasis every entry of Y(0) has a |q|-power congruent mod 1 to what its two charges and the overall
  factor give. The singular values' powers are read off high in the cusp and reported against them.

## Failure

Any of A1 to A4, D1 to D3, E1, E2 failing is reported as a failure. After the run and its commit, main's arcs are opened
and compared.
