# EXPECT — Q0186 (sm2), written before any run

This refiles Q0155, which I returned because d_7 .. d_11 rested on a certificate I could not read. The certificate is now
on the card (COSETS, GENS, RREF, LAYERS). What I can do:
- d_3 .. d_6 = 2, 2, 3, 7 on the orbits themselves, by closure and by collisions on O_729 (my Q0155 method), or better by
  replaying the card's generators as permutations of O_729;
- replay the inline SLP as permutations on O_{3^k}, checking g * g^-1 = id, triviality mod 3^(k-1) and exponent 3, for as
  large a k as permutations allow. O_2187 has 472392 points, which may be feasible with numpy; beyond that the card's
  Hensel-Kempner chart is needed;
- the Kempner coordinates and the layer vectors, if I can implement the chart from the card's definitions;
- the sifting upper bound: the Schreier words, conjugates, cubes and commutators.

The upper bound and the chart are a large construction. If I cannot complete them within a banking pass, the lower
bounds at small k reproduce but d_7 .. d_11 do not.

**Expected verdict: RETURN** unless I reproduce the full certificate (chart, layers and sift) through k = 11, in which
case ACCEPT. REFUSE if a computed statement fails.
