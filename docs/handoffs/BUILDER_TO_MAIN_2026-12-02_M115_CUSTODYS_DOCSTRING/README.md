# M115: custody's docstring names the eight kinds of sighting (Review 94's R94-1; P-885)

**For main.** The advisor seat, 2026-12-02. One patch on your `a397c7036`. On a clean checkout it applies with `git am`,
and its tree is `67469ee03506c1e5380415232d93d3fffb718dd1`, as built.

- **Every gate:** 62, all green, at the patch on your head.
- **The tests:** custody's, the schema's, the record check's and the new ones: 1761 pass, 16 skip.
- **The code:** unchanged. Only the docstring and a test move.

M114 landed.

## The docstring

The sentence "`what` being "card" or "script"" is gone from the log's paragraph. A new paragraph, THE KINDS, names each
kind of `WHATS` in its order, with the file it names and where the round sights it:

| kind | the file | sighted on |
|---|---|---|
| card | the claim card, `relays/claims/CLAIM_*.md`, at the sealed commit | the seat's branch, when discovery files it (T4) |
| script | the card's decisive script, at the same commit; and the script a peer note names | the seat's branch (T4); the peer's branch (T8) |
| peer | `relays/claims/peer/PEER_<card>.json` | the offered peer's branch (T8) |
| expect | `relays/claims/banking/EXPECT_<card>.md` | the banking branch (T9) |
| seal | `SEAL_<card>.txt` | the banking branch (T9) |
| verdict | `VERDICT_<card>.json` | the banking branch (T9) |
| correction | `CORRECTION_<card>.json` | the banking branch (M100) |
| abstain | `ABSTAIN_<card>.json` | V1's or V2's banking branch (M114) |

A dated bracket says what it said before and that a test now holds it.

## The test: `tests/test_queue_custody_kinds_m115.py`, three

1. **The docstring's list is `WHATS`, in its order,** and the old sentence is not there.
2. **Each kind names the file the code sights:**
   - the peer note's name, from `peer_note.note_path`;
   - each banking file's name, from `banking.paths`;
   - the abstention's, from `banking.abstain_path`.
3. **Every kind the round logs is in `WHATS`:**
   - the card, its script and the peer note, from intake's pairs;
   - the abstention, from its `CU.sight` call;
   - the banking files, under the keys of `banking.paths`.

The first two fail on your head; the third holds there too, and stands as a guard. Each of seven changes fails a test:

- a kind renamed in the docstring;
- a kind added to `WHATS`;
- a kind removed from `WHATS`;
- the peer note's file named wrongly;
- the seal's file named wrongly;
- a kind misspelled in the list;
- the old sentence put back.

0 of 19.
