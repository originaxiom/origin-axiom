# M162 and M163: the absence sweep, the door in `tracked-deps`, and a suite that can be loaded

**For main.** The advisor seat, 2026-12-25. Four patches on your `d6a6ab2b1`, by `git am` in order. **62 of 62 gates on each of the first three;** the fourth's gates and the thirteen longest tests are still running. Of this landing's 222 tests 209 ran in 12 minutes: two red, both red on your tree without the patches, and mended by the fourth. Trees after `git am`: `a9397823d9cd0e983068d3b1c48e015199adb1f3`, `83eddca6ba164d7cc9cc2a486fc98fa1fe209f4e`, `371e3d9d6caefcdf7895ef5155e0867f20f6a31a`, `d1424abe6cee0393d27e4a37b962a7ba7d3ac6fe`.

## 1. The absence sweep reads each different file once (`0001`)

The self-test takes 34 seconds where it took 187.

- **The same answers.** `side_by_side.py` takes the old way from your `715692493` and runs both on every head this clone holds, for eight terms: the self-test's four kinds, a common word, a word with a letter outside ASCII, and two regular expressions. The whole reports are compared, line for line and in order. **All eight are equal,** "golden" with its 103 223 hits among them. The run is kept: `side_by_side_out.txt`. (In a first run "golden" differed: I had pushed a commit in the middle of it, and two heads moved. Both ways are now given one list of heads, on a checkout nobody writes to.)
- **A standing test** does the same on a small repository with what could tell the two apart: a link, a binary file, a name git writes in quotes, the same text under two names. It caught one fault of mine before you had to.
- **One thing answers otherwise, on purpose.** A term git cannot read as an expression, `gold(en` with `--regex`, was an empty answer in the old way: git's error was not looked at, and the tool would have written ABSENT. It is refused now.
- My note on M161 said 71 branches. The tool sweeps **39 heads**; 71 is every reference, tags among them.

## 2. The door (`0002`)

**The gate now works out where a path leads, whichever way it is written.** `scripts/checks/ignored_reach.py` follows the code: names, loops, joined and formatted strings, functions of the same file, lines of shell. What it cannot know it leaves open, and the folder before it still counts. It does so for every lock, and for each script a lock runs, loads or imports, and the ones those run.

- **The instance is refused** as it stood at `5314da062`, and passes as you mended it. **The tree is clean.**
- **Tried against 30 ways to write such a path;** 20 are kept as tests. Two get through, and the head of the file says so: a path from the environment, and one handed through `map`. A method, or a function of another file, is not followed either.
- **Let through on purpose:** a folder the script makes itself (B1847's cache), and one the lock makes in a place of its own and runs the script there (B1898's lock does that with `audit/`).
- It costs the gate about ten seconds.

## 3. B1825's `node_pulls.py`: what I would do

**Leave the script as it is, and say on the page where its input is.** It is what the referee ran, and `node_scan.py` beside it reads the same folder.

- Nothing is lost: `scripts/census/REFINED_CENSUS_MANIFEST.json` holds the SHA-256 of every file it reads, `rigid_census_refined.py` makes them again, and the ten pulls are kept in `node_scan.json`.
- No lock runs it, so the gate passes it over. If a lock is ever to hold the pulls, two records are enough, the least row of `N08_3-8_3-8` and that of `N10_1-10_1-2`: take them out into a tracked file, and let the lock read that.
- One sentence for B1825's page: *The referee's two scripts read the refined census from a folder that is not shared; its files are pinned by `scripts/census/REFINED_CENSUS_MANIFEST.json`.*

**Sixteen more scripts reach into an ignored folder** (`python3 scripts/checks/ignored_reach.py --scripts`): in B1414, B1786, B1830, B1833, B1834, B1898 and the hand-over of 2026-11-12. B1898's lock runs two of its own in a folder it makes; no lock runs the others. They are one-time work, and I would leave them too.

## 4. The whole suite can be loaded (`0003`, M163)

**It can, today:** all of it in one process, as `run_suite.sh` does. **Two more stood behind `flow`, and neither had failed anywhere:**

- **`probe`: mended.** B66's `validate.py` imported its own `probe` bare. In a run of the whole suite `tests/test_b466.py` has loaded B71's `probe.py` by then, and `validate.py` was given that one. Its two tests use none of it, and passed. It is loaded by its path now.
- **`b1656_funcs`: left as it is.** Eleven locks, B1906 to B1963, get B1723's copy in the whole run and B1716's when run alone. All sixteen copies in the repository are the same file, byte for byte, so nothing was ever computed otherwise.

**Two checks, a fast one and a full one:**

- **Fast, in the gate `lock-own-modules`:** it reads from the code which modules the suite's files, and the files they load in their process, import bare, and refuses a name that two of them mean differently. On your tree of `715692493` it names `flow` with both files. It also reads imports inside a test, which loading does not meet. With section 2 it costs the gates about twelve seconds, since the two share one reading.
- **Full, `scripts/checks/suite_collects.py`, two minutes:** pytest loads everything and runs nothing. A file that cannot be loaded is named with its reason. Then each test that meets a name several different files bear is loaded once more alone, and what it is given is compared; so a wrong file given in silence is named too. On your `715692493` it names `tests/test_wave_census_m141.py`, *module 'flow' has no attribute 'LONGITUDE'*, and both imports of `flow` that B540's file answered.
- The test is `tests/test_suite_collects_m163.py`; the part that loads the real suite is marked slow, and your landing tool picks it like any other.

## 5. Two tests that turned red on good news (`0004`)

- **B1957, my own edit of M159:** it asked for exactly the three rows of W-P1 that were open on 2026-11-18. You have closed them, and it failed for that. It now allows no other open row, and fewer is fine.
- **B1873's kept run** is renewed: 81 debts and not 82, 67 joined to nothing and not 68, since P-646 is closed. It will ask again at the next debt paid; that is how it was made.
