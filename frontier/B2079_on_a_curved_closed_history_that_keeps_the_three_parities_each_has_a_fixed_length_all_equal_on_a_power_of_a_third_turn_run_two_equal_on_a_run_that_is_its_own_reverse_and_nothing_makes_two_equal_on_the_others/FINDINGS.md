# B2079 — On a curved closed history that keeps the three parities each of them has a fixed length: all equal on a power of a run that turns the cube by a third, two equal on a run that is its own reverse, and on the others met so far all three different

**Verdict: PROVED** for the rule of which are equal (Theorem 1, by hand; Mostow's rigidity cited); the lengths are computed, in floating numbers. **The work of the session of the closed line** (cld-fermat, package K7, harvest row 2257; its expectations first, two computations and a hostile reading with a third, all inside that session), made again by main with a program of its own. Main adds a written proof of the rule and section 3. **Read hostilely by agy-002** (M146, harvest row 2270; its expectations first): the rule stands. The proof of part b had a step missing, which agy-002 has supplied; the title said too much, a list had lost one history, and two counts took in histories that are not curved. All is mended where it stood. *(The folder's name still says that nothing makes two equal on the others; that is not proved.)* The question of P-916. No run is picked. Data-free: nothing here is compared with anything measured. **0 of 19.**

![The three lengths of the three parities on eleven closed histories](figures/three-lengths.svg)

## The question

Two records have three parities: odd and even, even and odd, odd and odd. Some histories keep each of the three. If the closed space of such a one is curved, nothing in its shape is free but the size (B2073). **So each parity has a length of its own there, and it is fixed. What are the three, and when are they alike?**

## What is put in

- An odd history that keeps each parity, closed along the turn done twice with **no axis,** and its two-sided space N. The session asks for more, that the history leaves the cube of the undisturbed state unturned, as a wave with a hand did before B2071.
- The length of a parity is that of the shortest closed curve of N in that class modulo 2, where the curvature is -1.
- *Not put in:* which history.

## Seen first

- **Swept** (2026-12-25): `VERDICT topic-sweep /three (fixed )?lengths|length of (a|each) parity/: 1 of 1819 arcs on main match (NEGATIVE 1); 2 register rows match (QUEUED 2)` (the arc is on another subject; the rows are P-916 and P-922); `VERDICT topic-sweep /shortest closed (curve|geodesic).{0,80}(class|parit)/: 0 of 1819 arcs on main match (none); 1 register rows match (QUEUED 1)` (P-916).
- **B2073** (no dial left; three ticks, where the three lengths are free), **B2061** (three states on a history that leaves the cube unturned), **B2067** (the five histories of level five).
- **Literature** (from memory): a closed hyperbolic space is told by its loops, so that whatever maps the group to itself keeps every length (Mostow).

## 1. Which are equal

**Theorem 1 (the session's). a. If the run is a power of a shorter run that turns the cube by a third, the three lengths are equal. b. If the run is its own reverse, two of them are equal; the third is that of the parity which the reversal keeps, and it can be read off the word.**

*Proof.* a. The shorter run goes with its own power, so it is a symmetry of N, and it turns the three parities in a ring. b. Write the run in the letters L and P, the swap. It is its own reverse when, read as a ring, it is U U' with both U and U' their own reverse. Let S change the sign of the second record, as an exact map of the free group: x goes to y x y^-1 and y to y^-1. Then S L S is the inverse of L, and S P S is H P, with H the half-turn; H goes with L, and P turns it into its inverse. *H done twice is not nothing, but the full turn round the loop of the two records,* so the H's have to be watched (agy-002). Put F = U S. Two neighbouring swaps undo each other's H, and an odd number leaves one: F takes the run W to W^-1, up to one H or its inverse in front. Done twice, since W turns H round as well, that H is gone: **F W W F^-1 is the inverse of W W exactly,** and so F is a symmetry of N. (Of N, and not of the space with T divided out.) Modulo 2 each letter exchanges two of the parities. The run keeps all three, so its number of letters is even; and its number of swaps is odd. So one of U and U' has an odd number of swaps. A word that is its own reverse has them in pairs but for the letter in the middle, so there the middle letter is a swap and the number of letters is odd; and then it is odd in the other one, too. *An odd word that is its own reverse is modulo 2 one exchange, carried over: it exchanges two parities and keeps one.* Symmetries keep lengths (Mostow). QED (`verification/parity_rule.py`, on every such run of up to 13 adds; `verification/reversal.py`, the map F)

*Where neither holds no symmetry of the run makes two of them equal* (agy-002, for every run, by the units of real quadratic orders and by continued fractions). That another symmetry of the closed space does it, or chance, is not excluded: the closed loop of the two records is much longer than the three lengths, so the known way to exclude it is not open. That they do differ is computed, on the runs below.

## 2. The nine of the session

Every run of up to eleven adds that leaves the cube unturned and whose space is curved. F is the tick.

| history | adds | trace | own level | volume | the three lengths (main) | alike |
|---|---|---|---|---|---|---|
| L L F L L F L L F | 9 | 36 | 325 | 9.103608 | 0.533736, 0.533736, 0.533736 | all three, a power |
| F F F F F F F F F | 9 | 76 | 1445 | 14.747406 | 1.096966, 1.096966, 1.096966 | all three, a power |
| L L F F L F L F F | 9 | 44 | 485 | 9.867177 | 0.264114, 0.621884, 0.621884 | two, its own reverse |
| L F F L F F F F F | 9 | 60 | 901 | 12.745984 | 0.550048, 0.550048, 1.386878 | two, its own reverse |
| F F F F L L L F L L L | 11 | 68 | 1157 | 10.911459 | 0.259123, 0.259123, 0.748978 | two, its own reverse |
| F F L L F L F L F L L | 11 | 92 | 2117 | 13.728123 | 0.383811, 0.383811, 1.620544 | two, its own reverse |
| F F F F L F L F L F L | 11 | 140 | 4901 | 17.178330 | 0.731285, 0.731285, 0.948822 | two, its own reverse |
| F F F L F L L L F L L | 11 | 84 | 1765 | 13.371995 | 0.344569, 0.503958, 1.400303 | none |
| F F F L L F L L L F L | 11 | 84 | 1765 | 13.371995 | 0.344569, 0.503958, 1.400303 | none |

The session has the same triples, to every place that both keep, and says which parity has which (`verification/session/three_lengths_final.tsv`); main asks for the set of three. The last two are each the other's reverse, and have one two-sided space. Four more unturned runs of up to eleven adds are not curved: F F F, L L L L F F F, L L L L L L L L F F F and F F L L L L F L L L L (the session, the last two with Regina).

## 3. More of them, if matter is the forms (main's)

A wave with a hand asked once for a history that leaves the cube of the undisturbed state unturned. If matter is the forms (B2071) every closed odd history has its wave, and the cube says nothing. Then all histories that keep the three parities count (that they keep them is put in, for the question asks for it), and up to eleven adds there are 47 and not 13; 36 of them are curved, and not nine. On 26 of the 47, and on 22 of the curved, neither of the two reasons holds. The first ones with three different lengths have nine adds:

| history | adds | trace | own level | volume | the three lengths (main) | alike |
|---|---|---|---|---|---|---|
| L F L F F F F | 7 | 24 | 145 | 8.260902 | 0.651284, 0.651284, 0.833469 | two, its own reverse |
| L L L F L F F F F | 9 | 40 | 401 | 9.464855 | 0.224933, 0.773742, 0.812040 | none |
| L L F L F L F F F | 9 | 48 | 577 | 11.335849 | 0.396518, 1.039139, 1.377558 | none |

(The reverses of the last two have the same three. On L L F F F, L L F L L F F, L L L L L L F F F, L L L L F L L F F and its reverse the program meets no curved space.)

## 4. What it can be used for, and what not

- **None of them has five for its own level** (for the nine that is the session's own limit, `verification/session/own_level_out.txt`). Of the five histories of level five only three ticks keeps the three parities, and there the three lengths are free. *So matter of five things and three fixed lengths are not to be had together, as long as the index of matter is the run's own level.* [Later the same day, B2082: it need not be.]
- The rule is the one that the SM seat finds for waves in the place of lengths (harvest row 2256): all three are apart where the run is neither a power nor its own reverse, and only such a run can be told from its reverse.
- *No reading is attached to a length or to a ratio of two.*

## 5. What stands against it

1. **On three histories the lengths are certain:** agy-002 has enclosed the structure of L F L F F F F, L L F L L F L L F and L L L F L F F F F in intervals, and shown by a list with nothing left out that the three are the shortest. On the others the lists of closed curves are in floating numbers, and that a curve is the shortest, and not only the shortest met, rests on listings that agree.
2. That N is hyperbolic is enclosed in ball arithmetic by the session for the nine, on a triangulation that one program made. Of the three, agy-002 has enclosed two (item 1), L F L F F F F and L L L F L F F F F; for the third it rests on that program.
3. Which history: nothing here says. To name one is as many choices as it takes to say it (row 2238).

## Not claimed

- That the three parities are three of anything in nature. Any number of nature.
