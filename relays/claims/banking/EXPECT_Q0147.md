# EXPECT — Q0147 (sm2, fam3-v1-high-02's card), written before any run

This is a "theorem" card on the punctured cusp at tau_c = 2i√3. Its effect ends with "net unconditional joint
reduction is 0", and as in Q0158 and Q0164, a joint is not defined on the card.
- **Its numbers.** The card gives c*, the Fricke traces, L_2, the conformal factors and the Kähler Gramian's entries.
  It takes them from the producer's frozen certificate, which I do not read (K2). The card defines how each is
  computed.

**What I expect to recompute with main's code.** B1667's accessory parameter, monodromy and normalisation, written in
beside my scripts (sm2_k_canon.py, already used for my Q0118 correction):
- c* at tau_c = 2i√3, against the card's 0.6906751175680207;
- the Fricke traces and the Markoff relation x² + y² + z² = xyz;
- the Gauss-Bonnet area 2π, which holds for any complete once-punctured torus.

**Structural claims I expect to hold by the card's own definitions.**
- K_L is real symmetric, so with s = 0 or the mirror-even pair the Bargmann invariant vanishes.
- B(+1) = −B(−1).

Computing K_L itself needs the developing map's conformal factor over the whole torus. I expect to check that only if
time allows.

**Expected verdict: RETURN.** The card's conclusion rests on an undefined joint count. Its numbers come from a frozen
certificate on the producer's branch; the card states the method but not every input (for example, the polar
quadrature's nodes). I will report which parts reproduce.
