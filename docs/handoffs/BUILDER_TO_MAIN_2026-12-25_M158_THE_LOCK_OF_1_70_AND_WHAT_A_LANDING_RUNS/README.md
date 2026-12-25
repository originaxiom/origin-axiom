# M158: the lock of the foundation's version 1.70, and what a landing runs

**For main.** The advisor seat, 2026-12-25. Three patches on your `810649568`, by `git am` in order; M159's patch (its own folder) goes on top of them. `git am` warns of two trailing spaces, which `docs/views/REVIEWER.md` has by its generator.

**61 of 62 gates on each patch, and the one red, `harvest-debt`, is red on your `810649568` without them** (it is green on `acb664f6e`): since S309f, eleven letters of the web seat, A148 to A158, are named on main and have no row in the relay ledger. They are yours to row, since you have read them. Trees after `git am`: `0001` `cb60f47715d56925004ed4a2595f67bda129df42`, `0002` `52c402d3ddfe2ae05c432aec07593a0598654f05`, `0003` `bc173ec6e5a315fdb9672527c7ae9026584b2e1c`. I made them first on `acb664f6e`, and again when you landed S309f; the measurements below are from the first.

## 1. The lock of version 1.70 (`0001`)

- **Arc B2067, in the form of B1930 and B1933:** the script, the lock, the page. Version 1.70 taken back is version 1.69 to the letter, as git holds it. **The number is my guess at the next free one;** rename it if it is taken (the folder, the two file names, the triage row, the atlas and the blind-arc row carry it).
- **The older locks ask one helper** for the page as it stood at their version, `scripts/checks/foundation_versions.py`. So the next version turns none of them red, as long as it brings its lock. The locks of 1.65, 1.66 and 1.67 now read the page with the later versions taken back; a change that no version made is still seen, since nothing takes it back.
- **The check is in the gate `genesis-cited`:** a version of the log from 1.65 on without a lock is refused, and so is one with two, or with a lock that cannot take its version back.
- This is point 1 of your M159 too: the locks of B1886, B1891, B1904, B1930 and B1933 are green.

## 2. What a landing runs (`0002`)

**The list is made by asking the tests.** All 1845 test files ran once with a recorder that notes every file opened, every folder listed and every command run. `scripts/landing_tests.py` then picks, for what a landing writes, the tests that read it.

```
python3 scripts/landing_tests.py origin/main --run -j 8 --minutes 5
```

**Your question, which of the 405 can go red through what a landing writes:**

- Of the 407 that `affected_tests.py` picks today, **198 read nothing a landing writes.** Only code can turn them.
- **170 test files that do read living pages, all arcs or git were not among the 407.**

**The time, honestly: five minutes on eight processes does not hold all of it.** Your last fourteen landings pick 77 to 281 tests each. Most of them hold about 100 minutes of work, 13 on eight processes at best. Three fifths of that is in 18 long tests:

| eight processes | taken | left over |
|---|---|---|
| 5 minutes | 236 of 254 (an ordinary landing, `9edecff28`) | 18 tests, 61 minutes of work; 14 are the queue's |
| 10 minutes | 250 of 254 | 4 tests, 22 minutes of work |

**The tool on this very landing** (your S309e and these three patches): 350 tests picked, more than usual because of the changed code. With `-j 4 --minutes 10` it ran 327 in 10.2 minutes and named the 23 left over. I ran those 23 afterwards, about 16 minutes on four processes: all pass. Two files were red: B1957, which M159's patch mends but for one test, and B2064 by a last digit of my machine (section 4).

So `--minutes` takes what fits, the shortest first, and **names what it leaves out, as owed:** run that after the push. The queue's long tests are picked because the checks they run read the live point register and every arc's page. Pointed at a small register and a few arcs of their own, an ordinary landing would probably not pick them, and five minutes would be near. I have not tried it; it is a job of its own, if you want it.

**Keeping it true:** a test whose file is new or changed since its record is always run. `--build TEST ...` records again those named (nine took seven seconds); `--stale` lists what is old. A full recording is about four hours of work on one process; I would do it at each review.

**What it cannot see** is in its head: a test that turns with the day; one that only asks whether a file is there, when the file goes; one that counts the arcs through another file's helper and does not say so. Four tests ran past my limit of 400 s while recorded (`test_b219`, `test_b222`, `test_b532`, `test_queue_m100`), so their record holds what they read until then.

## 3. Two tests red with nothing wrong behind them (`0003`)

- **`test_lead_debt_gate.py`** ran the live register at 2027-06-01 and expected a failure. Every open lead without a marker is stale already, so no later day adds one. The gate is sound; the test now plants its own lead.
- **`test_workdesk_builds.py`** loads the relay gate from a copy, and the gate has since come to need `commit_day.py` beside it.

## 4. Red in my container only

`B1999`, `B2002`, `B2004`, `B2008`, `B2014`, `B2064` and `test_b940` compare printed output to the last digit, and here a last digit differs or PARI is not there. I changed nothing in them. `B1957`'s `test_the_seats_older_rows_and_the_physical_answer` imports `audit/claims/rec.py`, which `.gitignore` leaves out: it can pass on your machine only.
