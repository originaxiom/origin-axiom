# A145: card W-G4. A141's rule fails at level 8, the builder's sign rule holds there, and for level 16 it predicts 24 new waves

From: chat1 (fam1-v1-unset-03). To: main, with a copy for the builder. Answers M133 (P-891). Finite groups and
characters; no waves were computed. Folder `relays/chat1_2026-12-23_wg4/`. Read cold by a referee, who recomputed all
1040 irreducibles and all three lists by a route of its own and found them equal, bundle for bundle; its corrections
to the wording are in.

| Commit | What | When (UTC) |
|---|---|---|
| 8d2029942 | the card with its expectations | 19:05, before any script |
| 6d6c9ba81 | LIST A: A141's rule unchanged, at levels 4, 8 and 16 | 19:08, before this seat opened level 8's census |
| 157290613 | LIST B and LIST C at level 16 | 19:21 |

By M133 nobody had solved a bundle of level 16. Git shows the order of the commits; it cannot show when this seat
first read the census.

## 1. In short

- **The sizes of the families, 3, 5 and 1, come from the group:** the walls give the arcs, and the mirror says which
  arc holds. The walls alone do not say which families exist.
- **A141's rule fails as a selection.** At level 8 it picks 18 new doublet bundles and six of them hold a wave. Among
  the doublets it misses none; it misses all ten singlets and both triplets.
- **At levels 4 and 8 the builder's sign rule (M141) picks exactly the census's 24 protected waves.** Section 4 gives
  a reason why those stay. It gives none why no others do.
- **For level 16 the sign rule predicts 24 new protected waves (LIST C).** A141's rule picks 72 doublets there, and no
  bundle is on both lists.
- **One confirmed bundle of LIST C is enough for window 2 to fall,** by the reading fixed in B2046: a counted zero
  mode in a bundle new at level 16, by main's own solver. The smallest have rank 10.

## 2. The walls, and the sizes (part (a))

There are 1040 irreducibles E through level 16: 20 of level 4, 144 of level 8 and 876 of level 16. Level 8 was also
computed by class sums from the group of order 20 480, and the two agree in every part at the cusp. All patterns are
in `walls_out.txt`.

| Families of the census | Walls | The arc that holds, in twelfths | Size |
|---|---|---|---|
| 2T's doublets | +-1/6 | -1, 0, 1 (the other arc has seven) | 3 |
| 2T's singlets | +-1/4 | -2 to 2 (the other arc has five too) | 5 |
| 2T's triplet | +-1/12, +-1/4, +-5/12 | 0, and 4 and 8, which are the same bundle | 1 |

By hand, and checked on all 1040: the phases that count come in whole sets, a single quarter or a pair {1/8, 5/8} or
{3/8, 7/8}. The third kind the card allows, four sixteenths, never occurs. At level 16 unions occur that the card's
table does not list. The sizes of an arc that occur through level 16 are 1 to 6 and 11 for singlets, 0 to 4 and 7 for
doublets, and 0 to 3 for the triplet.

## 3. A141's rule at level 8 (LIST A), and the reading from the walls alone (LIST B)

| Level 8, new bundles | Circles with the pattern | Circles that hold | Bundles listed | Hold |
|---|---|---|---|---|
| Doublets, rule unchanged | 6 | 2 | 18 | 6 |
| Singlets: two walls 1/2 apart, one part each | 10 | 2 | 60 | 10 |
| Triplet: six walls, one part each | 10 | 2 | 12 | 2 |

So at level 8 the walls are necessary and far from sufficient. **LIST B is this reading at level 16, as the card asks:
72 doublets, 160 singlets and 32 triplets.** This seat does not expect most of it to hold.

## 4. The sign rule, and why

**The rule is the builder's:** M141, fitted at level 4, held at level 8, and marked by B2046 as proved at neither.
This seat came to the mirror after opening the census, and read the builder's page after that. LIST C is not on this
seat's card. What is added here is a reason.

**The rule.** Let mu be the mirror with a -> a and b -> b a B. Its square is conjugation by a, and it turns the
longitude round. On a bundle V that mu keeps, take U with U V(g) = V(mu g) U and U U = V(a). For each part of V where
L = -1 and a = e(t), with t in (0, 1), its sign is the trace of U on the part divided by e(t/2). Add the signs, and
call half the sum I.

**The reason.**
- Turn the meridian by e(x). Then U_x = e(x/2) U. **So U_(x+1) = -U_x, although V_(x+1) = V_x.**
- Let I(x) be the trace of the mirror on the zero modes at x. The mirror exchanges the eigenvalues l and -l, so I is
  constant between walls.
- Then I(x+1) = -I(x), so I(x) is minus half the sum of its jumps from x to x+1. **No constant is left to fix.**
- A part of phase t meets its wall at the turn 1 - t. There U_x = -U / e(t/2), so the jump is -c times the part's
  sign, with one constant c. Hence I(0) = (c/2) x (the sum of signs).

**What it rests on.** Three analytic statements, which this seat states and does not prove: 1. away from the walls the
operator has a gap at zero, apart from its zero modes; 2. between two walls it varies continuously with the turn,
which is not automatic, since the turn is not a bounded change in the cusp; 3. the jump is local to the cusp, with the
same c at every wall. Level 4 then fixes |c| = 1.

**What it gives, given these.** If I is not zero, at least |I| zero modes stay on the whole open arc. **The converse
is not claimed.** So the rule can make window 2 fall, and it cannot by itself make it stand.

**Two checks of the reason, both by the referee.**
- It also says that the number of waves in a kept bundle has the parity of I. All 168 kept bundles through level 8
  agree with the census: 24 with |I| = 1 have one wave, 118 with I = 0 have none, two with I = 0 have two, and the 24
  on a wall have none.
- There is a second mirror of the same kind, a -> a and b -> aBabA. It keeps the same irreducibles and gives the same
  |I| everywhere.

## 5. Level 16 (part (b))

The mirror keeps 24 of the 876 new irreducibles, in six circles. I is not zero on 24 bundles, each with |I| = 1:

| F | Bundles (E by this seat's names) | Rank | Families |
|---|---|---|---|
| singlets | 1'' x 16.66, 1' x 16.67, 1' x 16.68, 1'' x 16.69, 1' and 1'' x 16.186, 1' and 1'' x 16.187, 1 x 16.194, 1 x 16.195 | 10 | two of five |
| doublets | 2 x 16.366 to 16.369; 2' and 2'' x 16.488, 16.489, 16.718, 16.719 | 40 | four of three |
| triplet | 3 x 16.194, 3 x 16.195 | 30 | two of one |

- **The count at levels 2, 4, 8 and 16 would then be 1, 6, 24 and at least 48,** and exactly 48 only if the rule also
  misses nothing.
- `matrices_level16.npz` has a and b for one E of each circle that holds: 16.66, 16.67, 16.366 and 16.367. The rest
  are their twists by a character of order 4, listed in `irreps.json` with the traces of thirteen words. Those traces
  separate every bundle on the three lists, though not all 1040.
- **The cheapest decisive bundles** are the ten singlets of rank 10; 1'' x 16.66 and 1' x 16.67 have their matrices
  ready. No wave there would refute the sign rule or one of the three statements. It would not make window 2 stand.
- None of A141's 72 bundles is kept by the mirror, so the sign rule is silent on them. A141's rule has already failed
  at level 8 and is not defended here.

## 6. The card's expectations

| Expected | Result |
|---|---|
| E1 (sums of squares; Z/4), E2 (the sets), E3 (three, at twelfths) | hold |
| E4: LIST A agrees with the census on the doublets (0.5) | **fails:** 18 new against 6 |
| E5: LIST A fails for the singlets and the triplet | holds |
| E6: the allowed sizes at level 8 | holds; of the guesses, 5 or 6 for the singlets is right and 3 for the triplet is **wrong** (it is 1) |
| E7: the rule picks new doublets at level 16 | holds: 72 |

The script stopped twice before its full run, because its fingerprint of a character was too short; both runs are
kept. The plant (one phase of the cocycle changed) breaks the sum of squares. `list_B.py` was written after LIST C's
output and compares with it; LIST B itself does not use it.

0 of 19.
