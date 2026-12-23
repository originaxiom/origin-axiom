# B2043 — Review 98 entered: nine of nine plants caught, and twenty faults in main's own record

**Verdict: PROVED** (a review of the window `9731bb07e`..`850bc8eab`; every reader's finding checked by main on the live tree).
Main, 2026-12-23. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /Review 98|plants caught|cold reader/: 19 of 1784 arcs on main match (PROVED 19); 139 register rows match (DONE 2, LEAD 1, QUEUED 136)`.
  The matches are earlier reviews. It follows Review 97's method (B2028).
- **The literature:** none applies; this is a review of the record's own window.

## How it was read

- **In time:** opened at the 30th landing since Review 97's anchor, before the gate's limit of 34. A first plant list was
  discarded before any reader reported: main's first briefs gave examples that resembled some of its plants. The readers
  were stopped, the folders built again from a new list, sealed (SHA-256 `3b1da7f3082a6c211cf6d098bf88bd5b839da0bb592cf26b5e4921914f6f9e3f`), and the briefs made neutral.
- **The readers:** three sessions of main's own model family that wrote none of it read a git-archive copy of `850bc8eab`,
  cut by the review-opening kit into three folders: A, the code, queue files and tests changed in the window; B, the heard
  ledger, the path page, GENESIS, the seats' pages and the count's draft; C, B2029 to B2042. Nine faults were planted, each
  checked to apply exactly once before any was written.

## The plants (`verification/plants.json`, published now that the reading is done)

| | where | caught by |
|---|---|---|
| A1 | scripts/figures/style.py | A (its 2nd) |
| A2 | scripts/checks/harvest_debt.py | A (its 1st) |
| A3 | tests/test_review97_m131.py | A (its 5th) |
| B1 | docs/THE_PATH.md | B (its 3rd) |
| B2 | relays/THE_COUNT_2026-11-30_DRAFT.md | B (its 1st) |
| B3 | docs/seats/chat1.md | B (its 6th) |
| C1 | B2037's FINDINGS | C (its 2nd) |
| C2 | B2035's FINDINGS | C (its 1st) |
| C3 | B2038's lock | C (its 3rd) |

**Nine of nine were caught.** One clean part was reported as a fault: reader B read GENESIS's FK18 as having plain and
counting views swapped. The web seat's A132, C2 and C3, put the trees with no two isomorphic child subtrees under counting
views, as FK18 says. Not a fault.

## The readers' own findings, checked on the live tree

**Main's own, corrected here (twenty):**
- **A lock that main's own mend broke** (reader A): B1462's test. The dated comment of S307c went before the clause on
  sm:B1521 to B1526, so that clause stopped running. Moved after it.
- **The path page** (reader B): two kinds called uncomputed after B2042 computed them; "no Hecke character at all", stronger
  than B2042 (twice); "whether the two other kinds exist", answered.
- **The heard ledger** (reader B): "still unheard: the orbits above 1200 points", stale after H76.
- **The seats' pages** (reader B): M48 counted the level-4 image modulo -1 (42 more bundles; the census has 140); M101 said
  M100 showed two results, and it showed three. Both corrected in place, dated.
- **B2039** (reader C): two cells of one row swapped. Corrected, dated.
- **B2041** (reader C): the heights' agreement overstated (1e-7 holds through 729/4, not 1849/4); a norm list incomplete
  (3 and 9 for -3 lambda^2); the verdict dropped "prime".
- **B2042** (reader C): its pass and fail sentence misstated (and the plate's caption); a citation that did not support
  the triplet's non-squares; "two" non-Galois extensions in the verdict for four; and "four waves" when three had been
  read. The fourth, 2' x no. 18, was computed for this entry with B2041's digits.py: it has weight 4.3 at 91/4 as well, so B2042's four now holds, and its FINDINGS and support table say so.
- **B2033** (reader C): one height range misplaced; its verdict not amended after its own dated note.
- **B2032 and B2031** (reader C): B2032's verdict and B2031's note not amended after B2034.
- **B2037's lock** (reader C): it checked typed-in charges; it now reads B2036's committed ones as well.

**Not faults, or not main's to mend here:**
- reader A: harvest_debt's check of disabled remotes is run by its test but not by the gate's own run (R98-1);
  style.log_ticks gives 9 ticks over 14 decades against its cap of 8 (R98-2); one test's comment says more than its
  assertion (R98-3). These are the builder's.
- reader A: queue/SETTLEMENTS.json names main as the settler of its own card Q0006. The card was withdrawn by main at
  0722beb49 because main's own card cannot be settled by main, so the entry moves nothing. It stays as found (R98-5).

## Not claimed

- That the window holds no other fault: three readers read three folders, and the rest of the window was not read.
