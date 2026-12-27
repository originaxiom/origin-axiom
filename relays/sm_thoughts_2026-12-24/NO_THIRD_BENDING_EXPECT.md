# No third bending: what I expect before any run (the SM seat, 2026-12-27, 02:22 UTC)

*Out of sm2's answer to M75, section 3 (its branch, a209ad696), which I have read, so its numbers 2, 4.83 and 8.91 are known to me. There: on a history that comes back and stays open there is no inner way, counted on 898 names, and for a proof one thing is missing, "that tau is never nought". I think I have it, and by the same road something about closed histories that I had only counted. Thought, not banked. Pure mathematics; nothing here could be laid beside anything measured.*

**What is asked.** On the once punctured surface the ways round with space-time for coefficients that are nothing on the loop round the puncture are two. The turn acts on them with lam and -1/lam (sm2). Can lam be 1 or -1?

**By hand, without a sign.**

1. *The space is made of layers,* one block with four corners for each move of the run (Thurston; Floyd and Hatcher). That all blocks stand the right way round is a theorem (Gueritaud, with Futer; before them Akiyoshi and Lackenby, from memory).
2. *An inner bending is one number for each layer,* b_i. The two triangles of a layer have opposite ones, since the half turn h, which changes them over, is -1 on both ways. (Its trace on all four ways is nothing, for it has three places on the surface and trace 0 at each; and the two that the loop hears it leaves alone.)
3. *Round each edge the bendings have to close:* the sum of b_i sin f_i is nothing, f_i being the angles at which the edge's triangles stand, between 0 and pi. Count the numbers so that an edge that lives on keeps its sign. Then only the last triangle of an edge has the other sign:

> **b_last sin f_last = the sum of the others, b_i sin f_i, and every sine is positive.**

4. *So what is positive stays positive.* The turn has one greatest number and it is positive (Perron, Frobenius); the two together make 1 or -1. **So lam > 1, on every open history. There is no inner way.**

*In numbers of the blocks,* w_i being the angle at the two crossing edges of block i, and s its half angle's sine at the F's: between two F's one number K_r stands still, and

> K_(r+1)/s_(r+1) = K_(r-1)/s_r + K_r x the sum over the moves between of (1 + cot(w_(i-1)/2) cot(w_i/2)).

For the tick alone w = pi/3, and lam = 1 + root 2, tau = 2: sm2's least.

**With a sign** the same, but with cosines in the place of some sines. Then the sums can go either way, and I have no proof. *I expect that there is none, as sm2 counted.*

**Closed histories.** *The same holds there wherever the blocks stand the right way round:* the ways on which h is -1 leave nothing that the turn keeps. At least two bendings without a sign there have to be (the count by the two points, B2080). **So there are just two and not more.** I had that only by counting, on 354 histories.

**What I will run.** The blocks from the greatest volume; tau by the line above; tau from the group itself, by another program; both for all runs up to some length, with and without a sign. For closed histories: do all blocks stand the right way round?

**What would show me wrong:** two values of tau that differ; or a closed history with right blocks and a third bending.
