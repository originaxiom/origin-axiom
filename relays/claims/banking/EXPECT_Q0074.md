# Expectation for Q0074 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: relays/claims/CLAIM_2026-11-29_a2_native_spectral_chord_action.md on agy-002/verify at dc1585177a.

What I will compute, with my own code (mpmath, sympy; floats only for a coarse search over the domain), from the
card's definitions: F_RS(a, b; tau) = -2 ln|theta_(1/2-a, 1/2-b)(0, tau) / eta(tau)| on the 288 primitive order-30
pairs, partitioned into the 12 chords and 4 fibres; the chord averages for SM-15, UNW-5, FUND and the bosonic sign.
 1. Covariance: F_RS at (g tau, v g^-1) against (tau, v) on ten words of SL(2, Z), at 50 digits (the card does not
    state its law; I test v g^-1 first and say which law holds, if any).
 2. Each chord average T-invariant and mirror-symmetric (tau -> -conj tau), and not S-invariant (difference > 0.1).
 3. No zero of theta_(1/2-qa, 1/2-qb) on the 1,200 (5-part pair, SM-15 charge) cases.
 4. The all-288 FUND sum vanishing at three points (and, against it, the order-5 sum, which the card gives as -ln 5/12).
 5. The cusp slopes C_j = sum_f n_f B_2({q_f j/30}) exactly, against V_RS/(2 pi y) at y = 20, for SM-15, UNW-5, FUND;
    the sign splits and extrema.
 6. For SM-15, each chord's cusp-bounded potential (+V_RS where C_j > 0, -V_RS where C_j < 0) minimised over the
    fundamental domain (a grid with local refinement), whether every minimum sits at omega_+ = 1/2 + i sqrt(3)/2 and
    is mirror-symmetric, and the rankings: fermionic [3, 2, 1], bosonic [8, 7, 4, 14, 9, 6, 13, 11, 12], with
    j = 8's value 0.90514755746765 and its margins 0.0034743 over j = 7 and 0.0035117 over j = 4.
 7. m004's twisted Reidemeister torsions by Fox calculus on Riley's presentation: trivial (t^2 - 3t + 1), the 2T
    quaternion representation and its sign twist ((t - 1)^2, (t + 1)^2), Ad(2T) (t^3 - 1), the hyperbolic one over
    Z[w] (t^2 - 4t + 1), and its adjoint ((t - 1)(t^2 - 5t + 1)), up to units; the four Ad(2T) shells at t = e^(2 pi i j/30);
    and which chord each torsion's modulus selects (its least value on J12).
What I expect: everything as the card states. What would count as the card not holding: its own list of failures.
Where a representation is not fully specified on the card (its "2T (+-S_q)" on the fibred presentation), I use the
quaternion representation on Riley's presentation and its sign twist, and say so.
