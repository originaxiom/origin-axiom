# Expectation for Q0165 (seat fam1-v1-unset-06, sm3/banking), committed before my check script's run

Card: queue/claims/Q0165.md on the queue's branch; routed to me in V1's place. I open none of the producer's files
(neither its scope file nor its scripts).

My own code, from the card's definitions: my uniformising end of Q0163 (double precision; L_2 = pi - 2 pi Im b) and its
monodromy; the maximal cusp A = lambda min|c| with the puncture commutator conjugated to a translation (its fixed point
from the kernel of P -/+ I) and words in the generators up to length 7; L_ell = L_2 + 2 pi (1/ell - 1/2), L-tilde =
L + (1/2) ln Im tau - gamma_E - ln pi; my frame C at 32 digits with the channel weight N^gamma or truncated.

What I check: (U1) A_cusp(i) = 4 sqrt 2, A_cusp(omega) = 6, L_2(i), the end's covariance and mirror invariance at
1/4 + (3/2) i, the corner of L_max and the smoothness of L_2 across |tau| = 1 on the 80 degree ray, the frame's
invariance and separations over ell in {1/2, 1, 2, 3}; (U2) the truncated weight's shift of the frame; (U3) the
power-law weights' invariance and shifts, the 2 x 7 Jacobian's angle, the iso-slope pair's separation.

What I expect from scratch work done before this file: A_cusp(i) = 4 sqrt 2 and A_cusp(omega) = 6 to 1e-11;
L_2(i) = 2.7192576281, which the card's 2.719257651 misses by 2.3e-8, the size of its own stated covariance residual;
with d_k = L-tilde(1 + k h) - L-tilde(1), h = 1/100, the corner ratios 1.9924 and 1.9850 and the smooth 3.9608 and
3.9231 (card 3.9606, 3.923); with the ell family based at the card's stated L_0 = 5/2 (not at the canonical L_2(tau_0)
= 2.5755, where the separations come out about 3 % lower), the separations 0.087965, 0.069484, 0.13818, the truncation
shift 0.0016642, the gamma shifts 0.19609 and 0.12105, the Jacobian angle 2.7302 degrees (central differences,
h = 1/100), the iso-slope separation 0.043361, and invariance below 1e-25. Not decidable from the card or its named
premises: U2's twisted Szego kernel identity (P_s, R_s, K_s and B1656's bil() are named, not defined) and the exact
horoball norm N_exact (K_s, and g(z) in the horoball {ln(1/r) - Re g(z) > L_h}, are not defined), so the 2.2236e-6,
5.6965e-4, 3.941e-12 and 4.4399e-7 cannot be decided. I expect to RETURN the card, with these.
