# EXPECT — Q0277 (sm2; refiles Q0271; the computation part of Q0030), written before any run for this card

On Q0030 I left this part undecided. Now with my own code at 70 digits, from the card's definitions:
- Bronze's fixed point by Newton from my own starts, all shapes in the upper half-plane; its z against fac_8 and tr J against the printed quartic;
- the two mixed second derivatives of the volume at 0, by the chain rule with the derivatives of the Bloch-Wigner function, checked by finite differences: above 1 along
  the linear chart, 0 along the curved one. By hand: V is F-invariant, so its mixed term must vanish in coordinates where F has no secular term up to second order;
- the closed orbits from the printed seeds (12 digits), polished by a periodic Newton of my own; the excess volumes; the five-term fits and floor(10^12 D_2).

**Doubts.** What exactly is fitted when D_2 is left out "on the penultimate 3 values of k" is not spelled out; I will try the readings and say which give the factor above 1000.
Whether the seeds' last digits are right. **Expected verdict: ACCEPT**, RETURN if the reading matters or a digit is off.
