# EXPECT — Q0213 (sm2), written before any run

I will recompute, exactly (integers and Fractions):
- enumeration: all primitive mixed {L, R} necklaces with trace <= 128, by a word tree (trace grows with every letter) and
  by counting positive matrices in SL(2, Z). Expect 1883 necklaces and 45212 matrices.
- the tree: w_s and m_s primitive, pairwise distinct as necklaces, joined by single insertions, to depth 5 (94 vertices,
  93 edges); flow energy sum (2^k 4^-k + 2^(k+1) 4^-(k+1)) = 3. I will also try to prove distinctness at all depths.
- the clique: u(I - Q) = e/b for u = d/b; inertia (1, m-1); the Perron bound 1 - phi; negative modes in [-1/(m-1), 0),
  on every clique C_t in range, with exact degrees.
- trace 6: |ext(LLLLR)| = 4 and |ext(LLRR)| = 6, so 1/3 against 1/4.
- the coarsest lumpable trace-respecting partition at T = 32, 64, 128: 80, 245, 755 blocks, equal to the
  {reversal, L <-> R} orbits, on the full graph and on the extension-only graph.

Points to watch: the unweighted walk needs finite degrees, and the flow criterion needs each edge's flow counted once.
How exits above T are treated in the refinement is a choice; the card says the exact outside traces are kept.

**Expected verdict: ACCEPT** if all of this holds. REFUSE if a count or a bound fails.
