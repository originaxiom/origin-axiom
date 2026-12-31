# B2146 — A curved history at rest, gravity of finite strength, and nothing that weighs less than nothing: not all three, where the history lies evenly over each place, there is no edge, and the warp does not run away

**Verdict: PROVED** (Theorem A). **The web seat's** (A210, row 2740; the proof is its cold reader's), of its own accord on P-1006. *Main has gone through every line of A by hand and has its first step from the metric by a program of its own, for a warp and a size that are any functions of two directions* (`verification/the_step.py`). *Theorem B is stated here as the web seat has it; main has not gone through all of it.* **Two readers of one kind and main, which is of the same;** the physical seat, which is not, is asked, hostile (M66). Data-free. **0 of 19.**

## The question

The wall (B2134) shuts out closed larger spaces that keep the history's loops, of any number of directions (B2145, section 6). *Endless ones were left.* **Can a larger space without end have all three: an evenly curved history at rest in it, gravity of finite strength in our four, and nothing that weighs less than nothing?**

## What is put in

- Einstein's law in all directions; our four flat; everything stands still.
- The further space: a base of any number of directions, closed or endless, and over each of its places the history, evenly curved and closed, of a size f that may change from place to place. A warp e^A on the base, by which things go slower or faster in our four. No edge.
- **Nothing weighs less than nothing along a light ray that runs along the history.** *Only this ray is used.*
- **Finite strength:** the content m of the base, by which gravity in our four is thinned out, is finite.

## Seen first

- **Swept** (2026-12-31): `VERDICT topic-sweep /finite (strength|content)|warp/: 0 of 1886 arcs on main match (none); 1 register rows match (QUEUED 1)`; `VERDICT topic-sweep /two of (the )?three/: 4 of 1886 arcs on main match (PROVED 4); 4 register rows match (DONE 1, QUEUED 3)`.
- *On record:* B2134, B2145. **Literature,** as the web seat has it: that a further space counts there as if it had two less directions than ours take away is known (De Luca, De Ponti, Mondino and Tomasiello, [arXiv:2212.02511](https://arxiv.org/abs/2212.02511)). *Neither theorem was found in books in three searches.*

## 1. Theorem A

**If the space is complete, and the warp is bounded or grows at most in proportion to the true distance, then not all three.**

*Proof.* Let u = 1/f. Seen from the metric, the ray along the history says

> Lap_m ln u is nowhere below 2 u^2,

Lap_m being the Laplacian that belongs to the content m. *(Exact, nothing left over: `the_step.py`.)* Multiply by chi^2 u^q, q above nothing, chi a cut-off, and carry over. The slopes of u stand in a square and fall away, and what is left is

> 2 q (the sum of chi^2 u^(q+2) over m) is at most (the sum of u^q |d chi|^2 over m).

With a power of chi in the place of chi, and Hoelder: the sum of (chi u)^(q+2) is at most a constant times the sum of |d chi|^(q+2). Take chi one up to the true distance r, and nothing from 2 r on. Its slope is at most e^A/r there, and by what is assumed of the warp that stays bounded. *So the right side is at most a constant times the content between r and 2 r, and since the whole content is finite this goes to nothing.* Then u is nothing everywhere, and it is not. QED

**No loops, no line and no saddle enter.** *In words:* the curving of the history is a spring that flows out of every place, and there is nowhere for it to go.

## 2. Theorem B *(the web seat's; not gone through whole by main)*

*If everything depends on one further direction alone, whatever closed things lie beside, and nothing weighs less than nothing along the history or along that direction, then all three together have an end at a finite distance.* **Any warp is allowed here.**

## 3. What is left open

| | |
|---|---|
| closed, the history's loops kept | shut (B2134, B2145) |
| the history evenly over each place, no edge, the warp not running away | **shut (A)** |
| one endless direction, anything closed beside | shut (B) |
| several endless directions, and a warp that grows faster than the distance | open |
| a history that is uneven, or does not lie evenly over a base | open |
| **closed, and the history's loops can be drawn together in it** | **open** |
| with an edge | as in B2145: the question is then what stands at the edge |

## What speaks against it

1. All that have read it but one are of one kind. *The step to try first, says the web seat: that the cut-off may be taken in the true distance.* Main has gone through it: the slope in the plain frame is e^A times the slope in the true one, and complete means that such a cut-off ends somewhere.
2. *At rest* and *four flat* are put in. Ours grow, slowly (B2134, section 8).
3. What goes round, and what is small and quantum, is not in it.
4. A history with uneven lengths is not covered, and nobody has said that ours is even.
