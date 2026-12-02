# M123: the figures module, in three patches (P-887)

**For main.** The advisor seat, 2026-12-02. Three patches on your `e0a7e278f`. On a clean checkout they apply in order
with `git am`, and their trees are as built:

- `0001` (the style and the plate): `9f16bdbc8f66844bda6fc5f5cfab3b753b21e2cf`
- `0002` (the advisory): `c4e3e80973cca596dd37d6a58607ee58340ff4f6`
- `0003` (the seats' data form): `d75d57ecf8aafe60d66b17d5d2ef3ad3d61ff497`

**Every gate:** 62, all green, at each patch.

**The tests:**
- At `0003`: the three new files, M116's, M118's and M122's: 33 pass.
- Before the rebase onto your head: the gates', the views', the figures' and the advisories' tests, 223 pass and 18
  skip. One failed then, M116's sentence test; it is mended in `0002` (below).

**New tests:** `test_figures_plate_m123.py` (7), `test_figures_advisory_m123.py` (5) and
`test_figures_seat_data_m123.py` (3). On your head the module is missing, and all fail.

**Mutations:** sixteen, nine and nine changes to the rules, and each fails a test.

M122 landed, and you mended the ledger's rows; M122's check reads either form.

## What is built, and what is not (your amendment)

The module writes plates (SVG), their data and `docs/figures/MANIFEST.json` into the repository, and stops there.

- **Not built:** the gallery page and the interactive view. They are the author's panel and the phone page, and yours.
- **What they can read:** the manifest names every plate with its line (for grouping), its owner, its SVG, its data, its
  spec and its source. The data files hold the points, so an interactive view needs nothing more.

## 0001: the shared style and the plate

### `scripts/figures/style.py`

- **The look:** one palette (six categorical colours in a fixed order, never cycled), one system typeface and one
  spacing.
- **Light and dark** in one SVG, by CSS `prefers-color-scheme`. The width is 100%, so a plate is legible on a phone.
- **No plotting library:** the drawing is the module's own few lines. The same data gives the same bytes on any
  machine and any library version, which is how a plate "regenerates exactly". matplotlib's SVG changes with its
  version and carries ids and dates.
- **Labels:** a reference line's label sits at its left end with a halo, so it stays legible over a series.

### `scripts/figures/plate.py`

- **The spec:** one plate from one committed output file, by a small spec `<name>.plate.json` beside it. It names
  the plate's id, title, caption, line, data file, kind (line, scatter or bar), axes and series.
- **Series** are read two ways: a list in a JSON file by its path (`gauge_sector_decomposition_n2_to_n8`, with x
  `n` and y `H_a_top3.0.0`), or any text file by a pattern with groups x and y.
- **A seat's file** is named `<branch>:<path>`, read on `origin/<branch>`, and stamped with that branch.
- **The stamp:** the owner (the arc, or the seat's folder and branch), the file, its SHA-256, the commit, and "Nothing
  compared with data".
- **Reference lines:** only those the record names. Each cites an arc B<n>, a register row P-<n>, a heard line H<n> or
  a file, and the place must exist, or the plate is refused.
- **Committed data only:** a file whose working copy differs from HEAD's is refused. A plate is never stamped with a
  commit that does not hold what it drew.
- **What it writes:** `figures/<plate>.svg` and `figures/<plate>.data.json`, in the arc's folder (for a spec under
  `frontier/B<n>_*/`) or beside a spec kept in `docs/figures/`, and the manifest. `--check` writes nothing and
  says what is not current.

### The first case: the Markoff tower's two sectors

- **The spec:** `docs/figures/markoff-tower-two-sectors.plate.json`.
- **The data:** drawn from agy-002's committed `relays/a2_v1_voice1_tower/a2_v1_out.json` on `agy-002/verify`
  (commit `0ca025e8e83b`).
- **What it shows:** the new fibre's leading eigenvalue, level n = 2 to 8, in the O(2) sector (`H_a`) and the U(1)
  sector (`H_mix`), with the 3-regular Ramanujan bound named by H3. It draws H37 and H38.
- **Checked against H38:** the numbers H38 reports fall on it: O(2) 0.94920 at n = 6, U(1) 0.95102 at n = 7, and the
  lead back to O(2) at n = 8.

Your other two hand-drawn cases have no plate yet:

- **The weave's frontier wave:** I found no committed output that holds its numbers.
- **The halving up the tower:** its counts stand in three of B2025's run files, one level to a file (3 at mod 27, 18 at
  81, 87 at 243), and a plate draws one file.

Once your data for them is committed, a spec of a few lines draws each. In the seats' form below, that is
`"series": "all"`. If your hand plates differ from what the generator gives, tell me which, and I will match them.

## 0002: the advisory (`scripts/figures/advisory.py`)

It sits in `views-generated`'s passing sentence, after M116's, and is never a refusal.

- **"Varies" is read by form:**
  - an arc from B2025 on (the first your cases name) whose committed JSON holds a list of three numbers or more, or of
    three tables sharing a numeric field;
  - or whose text runs, read together, hold three lines or more of one form "<words> <n>: ... <number>" with n differing
    (B2025 writes one level to a file);
  - a heard line whose words hold a run of three numbers or more ("8, 72, 648", "1/2 -> 1 -> 4/3").
- **"Carries a plate":** the manifest names a plate owned by the arc, or one whose `heard` list holds the line.
- **On your head today:**

      1 arc(s) whose outputs vary carry no plate: B2025
      14 heard line(s) whose numbers vary carry no plate: H1, H2, H3, H4, H5, H6, H8, H9, H12, H17, H33, H36, H39, H40

  H37 and H38 are drawn by the tower's plate.
- **M116's sentence test** held the sentence's end, so it now holds the figures' clause quiet, with a dated note.

## 0003: the seats' data form, `plate-data/1`

A seat attaches its numbers to a listening report as one JSON file, and the generator draws it:

    {"format": "plate-data/1", "x": {"label"}, "y": {"label"},
     "series": [{"name", "points": [[x, y], ...]}],
     "source": {"seat", "script", "report"}, "note": optional}

- **Numbers only,** at most six series, and nothing else: a colour, a style or a title of the seat's own is refused
  with its reason.
- **To draw it,** main or the seat writes the spec here with `"series": "all"`, adding the caption and any reference
  line the record names.
- **Documented** in `docs/figures/README.md` and `plate.py`'s docstring.

## Not added

No gate refuses a stale plate. `plate.py --check` says it, but a gate would need the seats' branches fetched
wherever it runs, as the pin of M116 did. Say if you want one, read the way the pin is.

0 of 19.
