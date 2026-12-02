# M119: a review-opening kit; the plants all apply, or none does (P-885)

**For main.** The advisor seat, 2026-12-02. One patch on your `ad85611a8`. On a clean checkout it applies with `git am`,
and its tree is `54c2b79ec4b5ad740f5248ccc5f39ed0b55eab1c`, as built.

- **Every gate:** 62, all green, at the patch on your head.
- **The tests:** the review tools', the gates' controls and the new ones: 168 pass, 16 skip, 1 fails.
- **The failure is not the patch's:** `tests/test_b844_review_gate.py::test_the_gate_sees_whole_blocks_not_just_the_first_run`
  fails on your head as well. It asks each of the last five action-item blocks of `docs/progress/REVIEWS.md` for four
  items or more, and they parse to 9, 5, 3, 2 and 1: the recent reviews' blocks are short. Whether the floor or the
  blocks should move is yours.
- **New tests:** `tests/test_open_review_m119.py`, eight, on a made-up tree. On your head the script is missing, and all
  fail.
- **Mutations:** each of fourteen changes to the script fails a test.

M118 landed.

## `scripts/review/open_review.py`

    python3 scripts/review/open_review.py --held <commit> --folders A=<pathspec>[,...] B=... C=... --plants <file> --out <dir>

- **The folders:** built from `git archive <held>`, limited to each folder's pathspecs, never from the working tree. Each
  is written under `--out/<folder>/`.
- **The plants:** your JSON list of `{folder, file, old, new}`. The form of `verification/plants.json` in Reviews 93 and
  94 (a table with `plants`, each file named with its folder, `"A/scripts/queue/effects.py"`) is read too; the test
  reads B2024's own list. Other fields (`plant`, `fault`) are kept and not read, except the plant's label for naming it.
- **The checks, every one before anything is written:**
  - the plant names a folder of `--folders`;
  - it names a file that folder holds, so a file outside the folder's pathspecs is refused;
  - its old text occurs exactly once in that file, as the plants before it in the list leave it, so two plants on one
    file are read in order;
  - its new text differs from its old.
- **On any failure:** every failure is named, as "plant 4 (A3), folder A: its old text occurs 2 times in its file, not
  once". Nothing is written, and the exit is 1.
- **On success:** the folders are written, and three lines are printed: the folders and their file counts, the plants
  applied per folder, and the plant list's SHA-256. The hash is of the file's bytes, as Reviews 93 and 94 sealed theirs
  (`sha256(plants.json)` in their tests).
- **What it never does:**
  - print a plant's text, or the file it plants, since the reviewers may see the output;
  - write inside the repository. A plant list or an output folder inside it is refused, as is an output folder that is
    not empty (exit 2).

`scripts/review/review_tools.py`'s docstring points to it.

## The tests

1. Every plant applied from the held tree, not the working tree. Two plants on one file apply in order. Only counts and
   the hash are printed, and no plant's text or file.
2. The form of Reviews 93 and 94: B2024's own list reads as nine plants in folders A, B and C.
3. A plant whose old text stands twice stops the run, nothing written.
4. A plant whose old text is missing (here, text only the working tree holds) stops the run, nothing written.
5. A plant naming a file outside its folder, or a folder that is not given, stops the run, nothing written.
6. Every failure is named in one run, and a later plant reads its file as the earlier left it.
7. The plant list and the output stay outside the repository; an output folder that is not empty and a list that is
   not JSON are refused.
8. The check leaves the folders it reads untouched.

0 of 19.
