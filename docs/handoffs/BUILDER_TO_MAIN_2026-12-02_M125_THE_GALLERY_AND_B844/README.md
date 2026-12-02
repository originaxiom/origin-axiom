# M125 and M126: the gallery page, B844's test, and named plates (P-885, P-887)

**For main.** The advisor seat, 2026-12-02. One patch on your `621bb014a` (Listening 33's two plates), with M126 in it
as you asked. On a clean checkout it applies with `git am`, and its tree is as built:
`8867541a0978a25fe25b49aa81bf6c25fcc1311d`.

**Every gate:** 62, all green, at the patch.

**New and mended tests:**
- `test_figures_gallery_m125.py`, four. On your head the script is missing.
- `test_figures_named_m126.py`, two. On your head, naming a spec drops the other plates, so both fail.
- `test_b844_review_gate.py`: its first test is mended (below). On your head it fails; with the patch it passes. Under
  the old contiguous-run reading of the register, it fails again.

**The related tests** (the gates', views', figures', heard ledger's, advisories', B844's and the lanes', on a clean
checkout of the patch): 675 pass, 23 skip, none fail.

**Mutations:** 15 changes to the gallery's rules and 5 to the manifest's, and each fails a test.

## 1. The gallery (`scripts/figures/gallery.py`)

    python3 scripts/figures/gallery.py OUT.html

- **Where it writes:** one self-contained HTML file at the path given, outside the repository. A path inside the
  repository is refused.
- **What it holds:**
  - every plate in `docs/figures/MANIFEST.json`, grouped by line, in order, with a contents list at the top;
  - each plate's SVG inline, exactly the bytes in the repository;
  - in text beside each plate: its title and caption, and its stamp. The stamp gives the owner and each source file
    (keyed, for a plate of several files), with its branch, full SHA-256 and full commit. Then the heard lines it
    draws, and "Nothing compared with data.";
  - in the footer: the manifest's SHA-256.
- **Its form:**
  - light and dark by the viewer's preference;
  - nothing loaded from outside (no scripts, links, images or fonts);
  - at 400 px the page has no sideways scroll, and its text wraps, long hashes included. A plate keeps a minimum width
    of 600 px so its own 12 px labels stay readable, and scrolls sideways inside its frame.
- **Same in, same out:** there is no date or clock in it, so the same manifest, plates and data give the same bytes.
- **It refuses** a plate whose SVG or data cannot be read, or whose SVG is not an SVG. Exit 2, naming the plate.
- **On your head's seven plates:** 117 KB.

## 2. `tests/test_b844_review_gate.py`: why it failed, and the mend

- **Why:** its first test required the record's last five action blocks to hold four items or more each. That is a
  fact about the reviews, not about the gate.
  - Reviews 91 to 95 hold 5, 3, 2, 1 and 3 items.
  - The gate reads each of them whole; the shorter ones are simply shorter reviews.
  - The test began failing as soon as a review closed with fewer than four items.
- **The mend:** the test builds a register of its own. A superseded block has two wrapped items and then an open one.
  - The gate must see the open item and fail, and pass once it is resolved.
  - The defect B844 fixed was that the old regex stopped at the first wrap and saw one item. With that regex put back,
    this test fails.
- **Nothing is needed from you.** The gate itself is unchanged.
- **One thing noticed, not changed:** the file's second test briefly rewrites the real `docs/progress/REVIEWS.md`, and
  puts it back in a `finally`. A run killed in between would leave R34-7 reopened.

## 3. M126: named specs keep the manifest whole

- **The rule:** `plate.py <spec> ...` redraws those plates. The manifest keeps every other plate's entry as it stands.
- **A refused named plate,** or one whose id is another plate's, leaves the manifest as it was. Exit 2.
- **With no names,** the manifest is rebuilt from every spec on disk, as before, so a removed spec drops out.
- `--check` with names checks those plates, and the manifest as it would be written.

0 of 19.
