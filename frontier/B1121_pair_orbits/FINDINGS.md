# B1121 — L176: F₄(ℤ) on idempotent PAIRS — the machinery is validated, the pair question is inconclusive at the bound

**Status: banked (frontier). Verdict OPEN (an honest INCONCLUSIVE-AT-BOUND; the
validated machinery + the stated bound are the contribution). L176's cell (the
outside session's C-P3-adjacent pair lane, pointed at Route A). Gate 5 untouched.
Lock `tests/test_b1121_pairs.py`.**

## The question (L176)

Route A's rank-6 → rank-4 needs a PAIR (B1094: "the pair is the object"). Does F₄(ℤ)
(integral Jordan automorphisms) act TRANSITIVELY on orthogonal pairs of rank-1
idempotents in the split integral exceptional Jordan algebra J₃, or does the orbit
SPLIT (a computable separating invariant)?

## What was established (this bench, own reimplementation)

**The machinery is built and VALIDATED** — reimplemented from the outside session's
description (the scripts were not shipped):
- automorphy on the Jordan product: 500/500 exact (the load-bearing check — a map
  connecting two idempotents must be a genuine automorphism);
- the norm/trace/cubic invariants preserved: 500/500 + 60/60 across every control
  (Leibniz derivation, Jordan identity, Freudenthal identity, N-vs-Newton,
  N-vs-closed-form);
- the SINGLE-idempotent positive control CONNECTS (the outside session's transitivity
  on rank-1 idempotents reproduced — the isotropy⟺nilpotency mechanism, the split
  lattice's isotropic supply);
- the division-form control collapses (zero isotropics — the rigid picture).

## The honest verdict: INCONCLUSIVE-AT-BOUND

*[Dated note 2026-12-02, owed by P-332 since 2026-11-14 and found missing by the builder's relay-ledger reading (M112):
the inconclusive verdict below was the bound of a {-1, 0, 1}^8 search box. Two readers since built explicit integral
automorphisms carrying pairs to the canonical pair (378 basis pairs; a 120-case census), and agy-002's A2-P332 verified
them exactly in F4(Z), with an unconditional Peirce-zero reduction (harvest row 1791;
relays/AGY002_TO_CC_2026-11-14_M22_P332_F4Z_TRANSITIVITY.md). What that settles, and what stays for Eichler's criterion,
is as P-332 records. This arc's verdict, OPEN at its bound, is left as it was.]*

Neither outcome was reached within the search bound:
- **NOT proven PAIR-TRANSITIVE**: the BFS did not connect the hand-built orthogonal
  pair seed D to the automorphism-derived seed orbit {A,B,C} within the depth/pool/
  cap/time bound — all runs capped before exhausting the group. (The A-derived seeds
  B,C DID connect back to A — a sanity check the pair-BFS machinery works.)
- **NOT proven ORBIT-SPLIT**: no separating pair-invariant was found among the
  natural candidates (det(E+F), joint-kernel theta, the cross cubic-form coefficients).

So **L176 remains OPEN**, now with validated tooling and a stated bound. The
contribution is the machinery (reusable, controls green) + the honest boundary: a
larger search (bigger pool/depth/cap) or a cleverer invariant would decide it. Route
A's pair-orbit lane is neither advanced nor closed — it is instrumented.

## Fences

No claim of transitivity or split — the search was bounded and did not settle it. The
validated machinery is the real result; the bound is stated, not hidden. No SM value;
Gate 5 untouched.

*[Dated note 2026-12-24 (S307v), main: OPEN-BY-DESIGN(2026-12-24): the verdict records a search that stopped at its stated bound without deciding the pair question, and that is this arc's result; L176's machinery is validated here, and a deeper run is owed only if a result comes to rest on L176. Entered when the lead-debt ratchet counted this arc stale on the day it passed 21 days untouched.]*
