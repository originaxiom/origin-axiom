# EXPECT — Q0244 (sm2), written before any run

The claim is analytic; the card says its script checks algebra only and that the onset theorem needs hand review. I will go through PROOF.md (sections 2 to 6)
at the card's commit line by line, and compute in my own way what can be computed:
- sharp propagation on R x H^3, from the heat kernel of D^2 (checked for Q0245) and not from the conformal map: cos(tD) lives on r = t, and
  the interior part of sin(tD)/D is a kernel that D kills;
- the brackets of e8 on so(16) + 128 with explicit gamma matrices: Jacobi, the charge and current of two transported copies, <[x,Jx],b> = 1;
- the marked transports: Z = -1 on the 128, U^5 = 1, joined fifth power J with J^2 = -1, the peripheral fixed space of dimension 8, twelve weights in one orbit;
- the cusp: that every nonperipheral loop at depth D is at least 2D long and some are 2D + O(1).
By hand: the lower bound, the open dense sets and the projection on [x, H(g)x], the passage to the coupled solution, the two cusp bounds.

**Doubts.** Ties at the shortest return; whether one countable family of envelopes serves all x; whether the smooth solution always lives past the onset.

**Expected verdict: ACCEPT** if no step fails; RETURN if a hypothesis is missing on the card.
