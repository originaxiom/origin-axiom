# B2031 — High in the cusp the two family matrices become one: up and down align because they are proportional, and at weight 1 the block on the 2 loses its leading part

**Verdict: PROVED for its checks** (two columns, Re tau = 0.13 and 0.31, heights 1.7 to 8, both Higgs readings; the matrix identity
exact; data-free). Main, 2026-12-22. It asks of the structure B2029 and B2030 leave the question the earlier frames failed: does
the mixing survive high in the cusp? **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /aligned.*hierarch|hierarch.*aligned|trade-off|universal.*sectors/: 13 of 1772 arcs on main match (NEGATIVE 1, OPEN 3, PROVED 9); 8 register rows match (DONE 2, QUEUED 6)`.
- **What the record already holds:**
  - **B1945, B1962:** frame C's and frame D1's cusp mixing at a point is a permutation, not the identity.
  - **B1965 to B1969, B1973:** in frame C alignment and hierarchy trade off; **B1970:** one reading in both sectors aligns.
  - **B1977:** at order 30, on the act's line, alignment and hierarchy stand together, the level and class underived.
  - **B2029, B2030:** up A; the 3, κA + F/6; the 2, κA - F/4; κ free.
- **What is new:** the limit of F, what it does to the three sectors, and what is special about κ = 1.
- **The literature:** the average of a cyclic group's characters is a projector; standard.

## The result (`verification/cusp.py`; expectations hashed before the second column, sha256 6ed014c116834e4e)

| expectation | at height 8, over both columns and readings |
|---|---|
| V1, F tends to 4A | HOLDS: the coefficient within 3.4e-4 of 4, the rest 4e-5 of F |
| V2, the four points of the row a = 0 carry it, each tending to A | HOLDS: 7e-5; the other twenty together 9e-5 |
| V3, up against the 3 is aligned from height 5 on, κ = 0 and 1 | HOLDS: least diagonal 0.999997 |
| V4, at κ = 1 the 2 is lost against the 3; at κ = 2 the ratio is 3/8 | HOLDS: 6e-5; 3/8 to 4e-5 |
| V5, 1 + Z + Z² + Z³ + Z⁴ is 5 times the projector on x = 0, which lies in the 3 | HOLDS, exact |

- **The other twenty points fall like |q|^(1/5)** between heights 5 and 8 (0.20 measured), and at κ = 1 the 2 falls against the 3 at
  the same rate. Read off two heights, not proved.
- **At finite height the angles are small and not zero:** at height 1.7, κ = 1, the off-diagonal |V| of up against the 3 are 0.007 to 0.038.

## What it means

- **The alignment is real and its reason is plain.** High in the cusp F/4 and A are the same matrix, so up and the 3 are
  proportional. They align because they are one matrix there. It is not evidence that the structure knows about mixing.
- **The same fact costs something.** Where they align they also share their mass ratios. What separates up from down is the part of F
  that dies away, so the separation and the mixing angles are small together.
- **κ = 1 is a special value.** There, and at no other weight, the operator's limit is a projector on one state of the 3, and the 2
  loses its leading part. "All 25 points alike" is that weight.
  - **Status: a lead, found after the numbers were seen.** It says κ = 1 is distinguished in the cusp. It does not say why the
    coupling should be the operator with that limit.

## Not claimed

- That κ = 1. That needs a reason that does not come from this page.
- That the 3 is the down quarks and the 2 the leptons (B1951's dictionary, counted bits).
- Any size. Every small number here is a power of |q|, and nothing on the record fixes tau (B1992).
- Agreement or disagreement with any measured value: none was compared.
- Heights above 8, or a proof of the limits for all Re tau.

## What it leaves

1. A reason for κ = 1 stated without this page: for example, that the coupling be the full sum over the group of points, the
   identity included, as a group average is.
2. The part of F that dies away, in closed form: it carries every difference between up and down.
3. Independent computation, with M120 and M121.

## Dated note — 2026-12-22, later (B2032)

The lead of this page, weight 1, does not hold for the record's own dictionary. Read as an operator on matter in the Fock space, with empty and
full treated alike, the zero point's weight on the d and L states is -3/2. Weight 1 belongs to the operator on W itself. The limits proved
here stand.

## Dated note — 2026-12-23 (Review 98)

The note above of 2026-12-22 says that the zero point's weight on the d and L states is -3/2. B2034 shows that this holds only for the five-bar without the ten: acting on all the matter alike, the coupling gives one matrix at every ordering. So -3/2 needs one more choice, and the note's withdrawal of this arc's lead is not established either. The lead stands as stated in this arc, unproved and not withdrawn.
