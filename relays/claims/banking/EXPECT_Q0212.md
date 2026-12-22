# EXPECT — Q0212 (sm2), written before any run

Q0212 refiles Q0164, which I returned. The refile states each joint's class and the logical step, and the settlement
asks banking to check that the countermodels in fact lie in their classes.

My own code, with main's frame C written in beside it (sm2_frame_kernel.py, from B1940/B1691/B1723/B1927 on main), at
tau_0 = 23/100 + 137i/100 with L_0 = 5/2. The constructions are read from the card and the pre-registration it names.
Each countermodel must be unchanged, within 1e-20, under T, S (L + ln|tau|), the mirror -conj(tau) and the swap
1/conj(tau) (L + ln|tau|). "Separation" means the largest difference of the 7-vectors (W-: up|St, down|S, ckm|St|S).
- T0: inverting the points (a, b) -> (-a, -b) and a fixed unitary scramble Y_s -> U_L Y_s U_Rs^H leave the 7-vector
  unchanged.
- C02: the level-N average over the N^2 - 1 nonzero points (i/N, j/N), for N = 2, 3, 4, 6, 7. Expect: finite and
  invariant, with separations from N = 5 of 0.16686 (N = 3) and 0.056902 (N = 7). GL(2, Z/N) only permutes the points.
- C03: the frame's section DR replaced by D^2 R = D_{3/2}(DR) and by E_4 R + 3 D^2 R. Expect: invariant, with
  separations 0.096202 and 0.53784 from DR, and the constant (1, 2, 3) breaking invariance by about 0.024716.
- C04: W+ as well as W- invariant, with separations 0.06007 and 0.095633 (my Q0164 numbers).
- C07: rho_gen on BLOCKS, obtained from the section's modular transformation. Expect: order 48 and commutant of
  dimension 1. H = I + u u^H / |u|^2 with u the section (R or DR) in BLOCKS order and Y -> H^-1/2 Y H^-1/2. Expect:
  covariant, invariant, with shifts 0.093586 and 0.039558; diag(1, 2, 5) breaks invariance by about 0.051857.
- C08: down at 2(a, b) (k_2 = 2), and the decoupled average over all 12 x 12 pairs of classes mod +-1. Expect:
  invariant, singular-value ratios equal to the frame's, overlap shifts 0.46466 and 0.39013. Scalar rescalings
  Y_s -> g Y_s leave the 7-vector unchanged.

**Expected verdict: ACCEPT** if every countermodel is in its class (invariant within 1e-20) and separated as stated
(within 5e-5 of the card's figures). RETURN if a construction is not determined by the card and its pre-registration.
REFUSE if a countermodel breaks its class or a separation fails.
