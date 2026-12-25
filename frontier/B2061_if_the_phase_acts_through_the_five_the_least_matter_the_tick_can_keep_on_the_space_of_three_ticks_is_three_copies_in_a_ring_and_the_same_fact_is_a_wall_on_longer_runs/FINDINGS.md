# B2061 — If the matter's phase acts through the five, the least the tick can keep on the space of three ticks [said better, M121: on its four starts, and on no longer run] is three copies in a ring, three generations of one hand; the same fact is a wall on longer runs; and all the unturned runs together count one, not three

**Verdict: PROVED** for its statements (finite and exact; the count over all runs together by a short argument, checked against the runs); data-free. Main, 2026-12-24. **The question of P-900, by the marks sealed before any code: PASS,** and the version first told to the author, "count the waves on all these runs together", **fails**: it gives one. A weave result: no thread is
chosen. **0 of 19.**

## The question

Three generations have been put in by hand so far: as three copies placed on the weave's triplet (I-31, unearned; B2058, section 5). Is there anything on the line that picks no run which makes a three?

## What is put in

- What B2058 puts in, but for the triplet: level five; the exterior algebra; the field its own conjugate; the tick as an act (GM5c's branch, OPEN there); the common point; a wave with spin; B2051's premises for the hand of matter; and that only runs which leave the cube unturned are looked at.
- **New: a copy of the matter carries one phase laid over ALL of those runs at once,** a homomorphism from their group K, and a sign. No run is picked, so no run gets a phase of its own.
- **And, taken over from B2056 and B2058 and doing all the work here: the phase acts through the five,** by hypercharge or by SU(5)'s centre, so that the ten and the five-bar feel it differently. **Both the three and the wall of section 5 come from this premise.** What stands if the phase does not act through the five is asked separately, blind (M97), and is not in this page.
- **New: the tick keeps the matter,** as a collection. The tick, and not every move: a collection that L alone keeps as well is kept by the rotation that turns the tick's diagonal round, so it is its own mirror image, and nothing stands (`verification/once_and_n_times.py`).
- **New: it is consistent (no anomaly) on the space of three ticks wherever the cube starts.** Not on longer runs: section 5.
- *[Added 2026-12-24, agy-002's M121, harvest row 2179:]* **the reading that a copy is a generation** (FK14), which stood only under "Seen first". And one cost that was not said: the tick has an axis, one of the cube's four diagonals. To ask that this tick keep the matter is to single that one out; what turns the four into one another does not keep it.
- **Not put in:** the number three; the triplet.

## Seen first

- **Swept:** `VERDICT topic-sweep /first homology.{0,80}(unturned|octahedral|cube|24 rotations|rank three)|abelian(is|iz)ation of (Gamma|Γ)\(4\)/: 0 of 1801 arcs on main match (none); 0 register rows match (none)`;
  `VERDICT topic-sweep /(smallest|least|minimal) number of (copies|generations|families)|copies.{0,40}(ring|orbit) of three|orbit of (size )?three.{0,60}(generation|famil)/: 0 of 1801 arcs on main match (none); 0 register rows match (none)`;
  `VERDICT topic-sweep /(tick|act|clock).{0,40}(three times|cubed|order three).{0,120}(generation|famil)/: 1 of 1801 arcs on main match (PROVED 1); 0 register rows match (none)` (the one is B2058).
- **Closed doors near this one.** B1495 (NEGATIVE) read three one-generation backgrounds, one orbit of a cover's Z/3 on a chosen link, as one bundle: it counts 3 on one side and 9 on the other, because the exterior square of the sum mixes the three. Here the three are copies of the matter under one gauge field, not three backgrounds of it, so nothing is squared and nothing mixes. B1443 has the couplings of
  such orbits, on the root's three-fold cover among others. B298: one knot cannot force three. B1606: on the weave the flavour three is derived and the gauge three is a selection; that grade is not touched, since "a copy is a generation" is a reading here too (FK14).
- **The path page's warning,** row 3: "three" from any symmetry of order three is no evidence, since every once-punctured torus has one. It is met in section 4.
- **Literature** (one web search, 2026-12-24; extracts only): the surface of the unturned runs, a projective plane with three punctures, is known: Huang and Norbury (arXiv:1312.7089) show that among all hyperbolic structures the most symmetric one alone has the longest possible shortest path, 2 arcsinh 2. **That is the length of the tick done three times**
  (trace 4, determinant -1). Their four one-sided paths that meet in pairs, the root of the Markoff quads, are section 1's four. Nothing was found on phases or matter there.

## 1. The histories that bring the cube back make a space with the cube in it

K is free, and its first homology has rank three (`verification/four_paths.py`, exact). **The moves act on it as the 24 rotations of the cube act on the cube's own space.** The tick done three times, begun from the 24 positions of the cube, gives the eight corners (+-1, +-1, +-1), each from three positions; L done four times gives the six faces (+-2, 0, 0) and so on. All the
classes together are the points with three even or three odd coordinates.

So there are four shortest odd histories and their undoings, one for each diagonal. One of them is the tick's own run, D = (1, 1, 1), which the tick leaves alone; it turns the other three, a, b, c, in a ring; and **D = a + b + c.**

## 2. Three ways, and none that the tick keeps (sealed)

Ask that one copy be a whole generation on each of the four. *Then exactly one of a, b, c has the odd sign out.* The phase of D is the sum of the other three. Each must lie in the range of a whole generation, 1/6 to 1/4 or its mirror image (B2056). Were a, b and c alike, their sum would lie between 1/2 and 3/4, which is outside. So two are of one hand and one of the other, and D
goes with the two. **That is three ways and their mirror images, one for each axis of the cube,** six of the 125 with fifth roots, six regions with any phase (`verification/count_three.py`). The tick turns a into b into c, so it turns the three ways into each other and keeps none. QED

## 3. The least the tick can keep (found after the seal)

Ask less: only that nothing is inconsistent on the four, for a collection the tick keeps, with something standing on the tick's own run.

| copies | with fifth roots (`least_copies.py`) | with any phase (`least_any_phase.py`) |
|---|---|---|
| 1 | none | none |
| 2 | none | none |
| 3, each kept by itself | none | none |
| **3, turned in a ring** | **56 of 330, all with net number three on the tick's own run** | **yes, and always three** |

*Why always three.* A ring's three copies have one phase on the tick's own run, so its content there is three times one copy's; consistent and not empty, that is three whole generations of one hand. **So the least matter the tick can keep on the space of three ticks is three copies, and they are three generations.** On the other three starts the same ring gives 3, 1 or 0, by the signs and phases.

With four copies the net number can be 1, 2, 3 or 4. So three is the least, and not the only number.

## 4. What the three is, and what it hangs on

It is the tick's own three: it takes three ticks to bring the cube back. The path page rightly says that a symmetry of order three is no evidence by itself, and a ring of three is what such a symmetry makes when nothing is fixed. **The finding is that nothing can be fixed.** What the tick keeps has a phase t on a, b and c, and 3t on D. And:

*A generation that is whole once is never whole three times over:* no t has both t and 3t in the range 1/6 to 1/4 or its mirror image. The same holds for twice; **from four times on it can be done** (`verification/once_and_n_times.py`, exact, 2 to 12). So had the tick needed four steps or more to bring the cube back, one copy would have been enough. It needs three. The range is what hypercharge makes of the common point's hand (B2056); with another way for the phase to act there would be another range, or none.

At the edge, 1/4, one copy can be kept; that is where the moves alone put the phase, and there the singlets have no hand (B2056).

It fits agy-002's thought (M119, in B2058): one parity on the space of three ticks is the triplet on the space of one. A copy is to the tick what a parity is. *[Only so far, M121: three copies placed on the three parities are unlike once the split is on the fibre, one against two; the three of this page are exactly alike on the space of three ticks, split or no split, and differ only on the other starts.]*

## 5. What it does not do, and the wall

- **Longer runs: the same fact, turned against it.** "Three ticks, done three times" is an unturned run too. What is whole once is not whole three times over. With fifth roots nothing can then stand on the tick's own run, however many copies are taken: a copy with c is whole on three ticks and not consistent on nine, one with 2c is not consistent on three, and nothing makes up for either (`longer_lattice.py`). *[2026-12-24: and with any phases, agy-002's M121, a theorem in three lines, redone by main.]* **There is no way round it.** L has -3 times the hypercharge of Q, and e has 3 times that of d. So a copy with the phase t shows L on the run as it shows Q on the threefold run, with the other sign, and e as it shows d there, with the same sign. If a collection, of any size, with any phases and signs, is
consistent on both runs, its net number on the run is minus that on the threefold run, and also equal to it: so both are 0.

  **Found by three seats in one evening,** none knowing of the others: agy-002 (M121), the web seat (A154, harvest row 2180) and the SM seat (row 2182). The web seat says what it is: *"A lepton is, to hypercharge, a quark whose history has been done three times."* **The three in the wall is the number of colours.** With n colours a generation's charges are 1, -(n + 1), n - 1, 2n and -n; L is
  -n times Q for every n, and e is n times d for n = 3 alone. So the ring of three of this page is the three of the tick meeting the three of colour.

  **Leaving out runs that repeat themselves does not help** (the web seat and the builder, each by itself): there are unturned runs of thirteen adds that repeat nothing and lie in the class (3, 3, 3), and the phase knows only the class.

  **A run done three times is a covering** (the builder, row 2181, and sm3, row 2183): what it counts at the phase 3t is what the run counts at t, t + 1/3 and t + 2/3 together. So the ring, which the tick keeps, is one whole generation on the space of a single tick, and three on three ticks: "The three is the number of sheets" (sm3). On the threefold run the generation is still there, whole; what does not agree are the
  waves that tell the three repetitions apart. All four statements are checked by main (three in `verification/the_wall_from_four_sides.py`, the wall with any phases in the lock). On the way there the least collection grows: with the next unturned run, of seven moves and class (1, 1, 3), six copies, with net number 3 or 6;
  with those of nine moves twelve, and 12 (`least_longer.py`). **So the statement is about the smallest space only.** The fact that asks for a ring of three is the fact that forbids the threefold run. Why the matter should live on the smallest space is not answered.
- **A single run has no need of a three.** On the space of three ticks taken alone, one copy is fine (B2058). The three comes from laying one phase over all the unturned runs. On that space the three are exactly alike, with the split on the fibre or without; what tells them apart is what they do on the other starts.
- **On the space of a single tick** two unlike copies already make one whole generation (fifth roots 1 and 3), but on three ticks they do not agree with each other.

**The SM seat saw this wall by itself** (its page of thoughts, harvest row 2175, committed at 19:18:16 UTC, thirteen seconds after main had sealed section 2's statement): "let the same run happen three times: the twist is now its cube, and there the ten and the five-bar have opposite hands". It asks what else could carry the twist for all runs at once. It also names three waves of
weight one on this surface's double, one for each parity, each vanishing at its own parity's ends and at no others; they stand on the threshold, and for the doublet there are none.

## 6. All of them together count one (sealed)

Taken all at once, each run by its own length (B2055's count), the unturned runs give **one half for each line and one for the common point's doublet, whatever the phase.** The surface has no mirror and no corner, so the count cannot move with the phase except at a puncture whose phase passes 1; the two pieces that leaves differ by the sign of the odd runs; and with the phase -1 at each
puncture the surface closes up to the projective plane, whose count is 2 (1 - 2 + 3 - ...) = 1/2. *[M121: closing it up shows this modulo 2 only, since eigenvalues could pass 0 on the way; the runs' own sum below leaves no room for a shift by 2.]* From the runs themselves, to trace 1500 (`verification/whole_of_K.py`): +-0.50 at seven phases, to 0.006 or better, with the sign predicted. *(On an eighth, 1/5 along an axis and close to a wall, the sum has not settled by trace 1500: 1.18, with a square below 0. It says nothing either way, and this page had not told it; Review 100.)* **So counting waves does not make a three.** What the surface does have three of is ways round for something that feels no phase (the rank of the
homology); what feels one has two.

**Found by agy-002 as well, unasked** (M120, harvest row 2170; nobody had told it that main had sealed this): it follows the same surface, closes the same three punctures, and gets the same one, modulo two. And it takes the count apart over the cube's rotations: 4 e(2) + 4 e(2') + 8 e(4), with B2055's two numbers e(2) = 5/8 and e(2') = 1/8. Main's own sum over the runs gives the third,
**e(4) = -1/4** (-0.25000), and the whole, 1.0000 (`verification/pieces.py`). So on all the runs at once the doublet times the cube's triplet counts 5/8 - 1/4 = 3/8, and not three times 5/8.

## Blind

agy-exp was asked without main's answer (M96; its expectations at 7c535fac5, before any code; its answer at f43c69197, harvest row 2169). **The same on every point it was asked:** the space of the histories with the tick done three times on its diagonals; six phases, on the three axes; two rings of three under the tick, and none kept; three copies at the least, and three
generations on the tick's own run; the six regions inside the range, and the one copy that can be kept at the edge. On the other three starts it finds one generation of the *other* hand on each, (3, -1, -1, -1), which is this page's 1 with the lifts as they come. It adds a count of its own: of 132 unturned runs up to size 15, all three copies are whole on 17. It was not asked section 3's
weaker question, nor for the fact in section 4, nor section 6.

## Not claimed

- That nature does this, that a copy has to carry one phase over all these runs, that this phase acts through the five, that the tick has to keep the matter, or that the least is taken. **So: not a source of the three generations, but one set of premises under which three is the least.**
- That three is the only number (section 3), or that anything holds on longer runs (section 5).
- Masses, mixings, sizes.

## What it leaves

The hostile reading is in (agy-002, M121): the theorem and its limits stand; what it found is entered above at each place. **And the wall is gone if the phase does not act through the five: B2063.** Then one copy is enough, and this page's three is not forced.
