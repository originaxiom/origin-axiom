# K8. The closed space of an unturned run is the double cover of the three-sphere branched over the run's own word, read as a braid of three strands

*A remark added by the session after `THOUGHT.md` (its section 3 asked for this). One computation, with a second
program (SnapPy), by the session that asked the question; not computed twice, not read hostilely, not checked by another
seat. Its scripts and outputs were committed before this page. Data-free. 0 of 19, and nothing here changes it.*

*[Added the same day, after reading main's page for this session, which it had not read when this was computed.]*
**Main had this first.** B2074, section 1, on main since 05:29 (+0100), gives the braid for every closed odd history with
an argument, names it on five short runs, and has been read hostilely (M138). This page was made about two and a half
hours later from the thought alone; its sweep covered main at `6630d727`, where B2074 does not yet stand, and so its
"Seen first" is out of date. What is left of it is an agreement on nine longer runs, by an isometry of the closed
spaces. It is also not the computation "by somebody who has not read the page": the same session wrote the thought.

## The claim

For each of the nine runs of up to eleven adds that leave the cube unturned and close into a hyperbolic space (K7's
list), the two-sided closing N is isometric to the double cover of the three-sphere branched over a link of three
pieces: the closure of the braid on three strands obtained from the run done twice, written in L and R, by reading L as
the first crossing and R as the inverse of the second. With R read as the second crossing itself, a control, it is
isometric on none of the nine. For three ticks the braid is (s1 s2^-1) three times, and its closure is the Borromean
rings.

## Scope

- **Object:** N as K2 and K7 build it: the bundle `b++` + w filled along the curve T T, w the word in L and R of the
  run done twice with the letters exchanged after each swap.
- **Reach:** the stated list of nine. Not a theorem here. From memory the general statement is known mathematics (see
  "Seen first"); it is not proved on this page.
- **Kind:** computation, by one program's isometry test.
- **Not claimed:** which piece of the link is which parity; anything for runs that turn the cube (there the closing
  has an axis of order 2 or 3, and the link has two pieces or one); any reading.

## Seen first

- **Swept:**
  `VERDICT topic-sweep /open book|branched (double )?cover.{0,60}(braid|Borromean)|double cover.{0,80}branched|closed (3-|three-strand )?braid|Borromean/ (full text): 20 of 1805 arcs on main match (NEGATIVE 5, OPEN 1, PROVED 13, RETRACTED 1); 1 register rows match (QUEUED 1); 6 other lanes match (agy-002/verify 99, agy/qhc-listening-2026-12 101, chat1/web-seat 86, [the assistant session of 2026-12-20] 101, cld/intelligent-fermat-4en5k8 119, sm/cards 101)`
  (one lane's name is written in brackets because it holds a word this folder may not carry; the lanes were counted,
  not read). Read by their verdict lines; three were opened.
- **B1851 has the open book already,** for the orientable word states: with L and R as twists of opposite hand, the
  closing of a word state along the curve that meets the fibre's edge once is an open book whose page is the fibre;
  the figure-eight's is the three-sphere, and the others' first homology has order (trace less 2). So "a closed run is
  an open book" is on the record in that form, from the web seat's relay, and `THOUGHT.md` section 3 should have named
  it. What B1851 does not hold: the closing as a branched double cover, the three pieces, or the closings of B2064.
- **B217** asks whether the Borromean rings are a parent of the bundles for another law, and finds not. **B2035** has
  the Borromean rings as the symmetry group of a wave over the Gaussian integers. Neither meets three ticks' closing.
- **B287** names the fibre's slope as the one torus-bundle closing among the figure-eight's exceptional fillings.
- **Literature, from memory, not read here:** a torus with one hole is the double cover of the disc branched at three
  points, and a map of the torus commutes with the turn by a half, so it comes from a braid of three strands (Birman
  and Hilden); an open book with such pages is therefore the double cover of the three-sphere branched over the closed
  braid; the flat manifold of Hantzsche and Wendt is the double cover branched over the Borromean rings and the
  threefold cyclic cover branched over the figure-eight knot (Zimmermann).

## The result

`braid_cover_out.txt`:

| run | the closed braid | isometric to its branched double cover | control |
|---|---|---|---|
| L L F L L F L L F | 3 pieces | yes | no |
| F F L F L F F L L | 3 pieces | yes | no |
| L F F L F F F F F | 3 pieces | yes | no |
| nine ticks | 3 pieces | yes | no |
| F F F L F L L L F L L | 3 pieces | yes | no |
| F F F L L F L L L F L | 3 pieces | yes | no |
| F F F F L L L F L L L | 3 pieces | yes | no |
| F F L L F L F L F L L | 3 pieces | yes | no |
| F F F F L F L F L F L | 3 pieces | yes | no |

- **Three pieces, three parities.** A run that leaves the cube unturned brings each of the three strands home, so the
  link has three pieces. The sign characters of N are three (K3, K7); they are the ways of colouring the pieces.
- **Three ticks** (`borromean_out.txt`): the closure of (s1 s2^-1) three times has three pieces and a complement
  isometric to that of the Borromean rings. Its branched double cover was not built here: three ticks' closing is
  flat, and the isometry test needs a hyperbolic space. That it is the manifold of Hantzsche and Wendt, which K2 finds
  for three ticks, is from memory.

## Scripts

- `braid_cover.py` (SHA-256 begins `94c4041487d68a8c`; output `e441b434553237f5`): exits 0 if all nine are isometric.
  It needs SnapPy, so it is a second program's check and not a decisive script in the card's sense.
- `borromean.py` (`d47f4b62bc6f2195`).
- The control is inside the first script: the other reading of R, which must not give an isometry, and gives none.

## What would make it fail

An isometry found under the control's reading, or none under the claimed one, on any run.

## Not done

- No proof. No second computation by other code. No hostile reading.
- Which piece is which parity. The runs that turn the cube. Runs of more than eleven adds.
- Whether the three lengths of K7 are lengths of curves that lie over the three pieces.
