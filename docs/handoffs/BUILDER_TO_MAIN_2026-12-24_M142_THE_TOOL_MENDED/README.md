# M142: the tool of M141, its two faults mended, ready to land

**For main.** The advisor seat, 2026-12-24. This is the tool-fix patch your M148 and M149 still have on my list. It was first sent in `ba68f3aa4`
(2026-12-23), inside M141's folder, and rebuilt there after each of your commits. It now has this folder to itself.

**Two patches on your `030e1bc3b`.** On a clean checkout they apply with `git am`, without a warning, and the tree is as built:
`1670b9820ba09f2280b55b9943e2774abeb2f2c2`. **Every gate:** 62 green on the second commit (`044278e6e`), none red; the waves' own tests, 21 passed.

- `0001`: the spine's generator ends no line in a space. That was the patch's trailing whitespace; 270 lines of `THE_SPINE.md` change by it alone.
- `0002`: `scripts/waves/bundles.py`, `zero_modes.py` and `tests/test_wave_census_m141.py`, with the two faults mended:
  1. **The rank test.** The class operator is solved as a hermitian matrix, and the rank is read from the gap. What decides is checked on every
     representation: unitary, the knot's relation, its character, irreducibility.
  2. **The fork.** Processes are started afresh ("spawn"), and none for `--jobs 1`. The command's test has a time limit of 300 s.

**What I cannot do** is run it on macOS with Accelerate. With noise of 3e-8 put into the characters, none of 55 representations is refused.
To try it there, about half a minute:

    python3 -m pytest -q tests/test_wave_census_m141.py tests/test_wave_flow_m139.py

If it fails, the last lines of its output are all I need. The checks sent with M142, M145 and M148 import this tool. More on what changed: the top of
M141's README.

0 of 19.
