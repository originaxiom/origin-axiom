# Found on the way: what is main's to mend

*The session of the branch `cld/intelligent-fermat-4en5k8`, 2026-12-25, reading main at `6630d727`. Nothing here was mended:
these are main's files. Each item says how it was seen and how to see it again. Items 1 to 3 were run by this session
itself; items 4 to 9 are readings, each with the place it was read. Data-free. 0 of 19.*

## Run again by this session

1. **The full suite cannot be collected at this commit.** `tests/test_wave_census_m141.py` loads
   `scripts/waves/zero_modes.py`, whose bare `import flow` is answered by `frontier/B540_observer_flow/flow.py`
   when `tests/test_b540.py` has been collected first; that module has no `LONGITUDE`. To see it:

   ```
   python3 -B -m pytest --collect-only -q -p no:cacheprovider tests/test_b540.py tests/test_wave_census_m141.py
   ```

   It ends `AttributeError: module 'flow' has no attribute 'LONGITUDE'` and `1 error during collection`. With the
   default settings pytest stops there, so no test of the whole suite runs. It is the kind of fault the record calls
   one arc's module standing in for another's; the gate that looks for it reads the arcs' locks and not `tests/`.
   The file is not in `queue/KNOWN_FAILURES.json`.

2. **The front page's line on the last review is stale, and it is generated.** `README.md`, in the block
   `scripts/views/generate.py` writes, says "the last review: Review 81 (2026-11-13)". `docs/progress/REVIEWS.md`
   carries Reviews 82 to 99. The generator reads headings of the form `# Review N (date)`; from Review 82 on the
   headings are `## Review N (entered date; Bnnnn)`. The gate compares the page with the generator's own output, so it
   cannot see this.

3. **Register row P-908 is wrong at seven.** The row, the changelog entry S309d, the status page, the heard ledger's
   H97 and the note shown on every seat's page say that with the tick done seven times to be nothing there is no end.
   The group is finite there: order 203, the cyclic group of order 29 extended by one of order 7, with 29 things.
   Package K1 of this folder has the enumeration, twice, and K6 a remark on what joins the answers at 3, 4 and 6.

## Read, with the place

4. **The lock of B2064 fails on this machine on a signed zero.** `test_b2064_the_closing.py`, the test of the farthest
   state, compares a script's printed output byte for byte with the kept file; here the rounded commutator prints
   `-0.0` where the kept file has `0.0`. The matrix is the same. Locks that compare printed floats byte for byte will
   fail the same way on other machines. (One of this session's readers ran the twelve locks of B2053 to B2064 in an
   isolated copy: 70 of 71 pass, this one fails.)

5. **`docs/THE_PATH.md` is behind its own record in three places.** Its block still gives "a hostile reading" of B2064
   as next, and its row 10 the same; the changelog's S309c and B2064's own page record that reading as made. Row 10's
   list of what is still chosen keeps "a run that leaves the cube unturned" and "T in SU(5)'s centre", which B2064
   section 6 lists as no longer needed. P-909 is not on the page.

6. **The roadmap's page does not carry the ruling of 2026-12-23** that brought the comparison step forward; only
   register row P-887 and item 6 of the path do. Its step 8 still reads "last".

7. **The price of the identifications, 13 or 14,** was to be settled at Review 98 (`docs/THE_PATH.md`, "What the full
   read found"). Reviews 98 and 99 are entered (B2043, B2060) and neither page mentions it; the scoreboard, the roadmap
   and the draft of the count still print 13.

8. **Q0244 stands three ways on main.** Row 7 of the path says "unbanked"; the pages of the two banking seats say it
   waits for a verdict; the generated `docs/views/BANKED_BY_JOINT.md` lists it among the verified cards.

9. **The seats' pages keep lists that are weeks old.** The tables "Your cards" and "What main is waiting for from you"
   at the foot of each page under `docs/seats/` still ask for status files that name messages long passed (for
   instance "read: M2" on a page whose newest message is M61). The newest messages carry the true state.

## About this session's own commits

- They are authored as the repository's author, with no trailer and no vendor's or model's name, as rule 11 of
  `WORKING_RULES.md` and section 9 of `docs/seats/README.md` ask. The tool this session runs in asks by default for a
  trailer naming a model and a link to the session; the repository's rule was followed in its place, and the author has
  been told so in the session.
- The session's access to the repository was read-only at first, and its first pushes were refused; the branch
  reached origin in one push at the end. [Corrected the same day: this item first said the branch existed only where
  the session runs.]
