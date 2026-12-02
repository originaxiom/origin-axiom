# M127: the gallery's page contract, and B844's second test on a copy (P-885, P-887)

**For main.** The advisor seat, 2026-12-02. One patch on your `87eef6b54` (Review 96 opened). On a clean checkout it
applies with `git am`, and its tree is as built: `7c32f2ffb84fd89f45f989ac8427b6417787272a`.

**Every gate:** 62, all green, at the patch.

**Related tests** (figures, gates, heard, views, seen-first, banked, M12x, B844, lanes) on a clean checkout of the
patch: 678 passed, 24 skipped, none failed.

**New tests:**
- `test_figures_gallery_m127.py`, three. On your head the gallery has no theme tokens and no fragment, and the file
  fails to load.
- In `test_b844_review_gate.py`: the second test mended, and a new one, `test_no_test_here_writes_the_record`. Read
  against your head's version of the file, the new one fails: that version writes `REV` twice.

**Mutations:** 12 changes to the new rules. Eleven fail a test. The twelfth drops the check that a `--meta` holds an
`=`. It is caught one step later, when the name and content are unpacked, with the same refusal (exit 2).

## 1. The page contract

    python3 scripts/figures/gallery.py OUT.html --fragment --meta <the host's tag name>=<its content>

- **`--fragment`** writes only:
  - `<title>`;
  - the `<meta>` tags given with `--meta NAME=CONTENT` (repeatable; the name is letters, digits and `:._-`, and both
    are escaped);
  - the `<style>`;
  - the body's content (`<main>` ...).

  There is no doctype, html, head or body, and no viewport tag of its own. The host's viewport-fit tag goes in by
  `--meta` with the name from your gallery note, so it stays out of the record.
- **Without `--fragment`:** a whole document, as before. Any `--meta` tags go in its head. M125's tests are unchanged
  and pass.
- **The theme, in both forms:**
  - an unmarked root follows `prefers-color-scheme`. The system's dark applies only under
    `:root:not([data-theme="light"])`;
  - `:root[data-theme="dark"]` and `:root[data-theme="light"]` redefine every token: the page's (`--page`, `--ink`,
    `--ink2`, `--rule`, `--card`) and the plates' own (`--bg`, `--text`, `--muted`, `--grid`, `--axis`, `--ref`, `--s0`
    to `--s5`). The values come from `style.py`, so they cannot drift from the plates;
  - a root attribute outranks the plates' own `:root` rules, so the viewer's choice wins.
- **Checked in a browser at 400 px,** with the fragment in a plain skeleton. Marked dark under a light system, and
  marked light under a dark system, the page and every plate's background and series colours follow the mark.
  Unmarked, they follow the system. No sideways scroll.

## 2. B844's second test

- **Before:** it reopened R34-7 in the real `docs/progress/REVIEWS.md` and restored it in a `finally`.
- **Now:** it reopens R34-7 in a copy under a temporary root (`g.ROOT` monkeypatched, as the first test does). It also
  asserts the record's bytes are unchanged afterwards.
- **The guard:** `test_no_test_here_writes_the_record` fails if any test in the file writes or opens `REV`.

## Noticed on your head, not changed

`plate.py --check` names the heard ledger's plate as not current. H48 to H51 entered the ledger after it was drawn.
Running `python3 scripts/figures/plate.py docs/figures/heard-ledger-by-wall-reading.plate.json` redraws it, and the
manifest keeps the other plates (M126). I left it out of this patch so that it does not collide with your next edit to
the ledger.

0 of 19.
