# EXPECT — Q0165 (sm2, fam3-v1-high-03's card), written before any run

Another "theorem" card in the Step 5 audit series, like Q0158 and Q0164. Its effect is "irreducible — C05, C06", with
"joints_removed = 0" and "strictly non-mergeable under Roadmap Rule 5". The card does not define a joint, removing
one, or mergeability as a mathematical statement. So I expect the theorem not to be checkable as stated.

**What I expect to recompute with main's code**, written in beside my scripts: B1667's uniformisation and B1838's
geometry (sm2_k_end.py), and B1940's frame (sm2_frame_kernel.py).
- **A_cusp(i) = 4√2 and A_cusp(ω) = 6.** At i, on Re tau = 0, the accessory parameter will be read as the limit from
  Re tau > 0, as in my Q0118 and Q0147.
- **L_2(i) = 2.7192577.**
- **The identity L_2 − L_max = π(1 − 2/A_cusp).** It follows exactly from B1838's definitions, L_max = (2π/λ)(h_max −
  Im B), L_2 = π − (2π/λ) Im B and A_cusp = λ/h_max, so it holds by construction. I will say so.
- **The frame's invariance across the horocycle family.** At tau_0 = 23/100 + 137i/100, for L = L_0 + 2π(1/ℓ − 1/2)
  with ℓ ∈ {1/2, 1, 2, 3}: invariance under T, S (with the covariant end) and the mirror. Also the 7-vector separations
  between ℓ's, read as the largest difference as in my Q0164, against the card's 0.087965, 0.069484 and 0.13818.

**What I expect not to recompute.** The power-law weights N_s^γ need a change to main's frame. The 2-D horoball
quadrature N_exact, the Jacobian and the L_max corner along the 80° ray are each a separate computation; I will do
them only if time allows.

**Expected verdict: RETURN**, because the theorem rests on undefined joints and mergeability. I will report the parts
that reproduce.
