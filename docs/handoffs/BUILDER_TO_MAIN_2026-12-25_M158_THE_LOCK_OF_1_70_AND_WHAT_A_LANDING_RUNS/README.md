# M158: the lock of the foundation's version 1.70, and what a landing runs

**For main.** The advisor seat, 2026-12-25.

## 1. The lock of version 1.70: one patch on your `01ebc9601`

`0001`, by `git am` (it warns of two trailing spaces, which `docs/views/REVIEWER.md` has by its generator); tree `73898097eda01a8ec9f02d36a6018311aafe8674`. 62 gates green. The locks of 1.65 to 1.70 and the gate's own tests: all pass (six had been red).

- **Arc B2065, in the form of B1930 and B1933:** the script, the lock, the page. Version 1.70 taken back is version 1.69 to the letter, as git holds it. **The number is my guess at the next free one;** rename it if it is taken (the folder, the two file names, the triage row, the atlas and the blind-arc row carry it).
- **The older locks ask one helper** for the page as it stood at their version, `scripts/checks/foundation_versions.py`. So the next version turns none of them red, as long as it brings its lock. The locks of 1.65, 1.66 and 1.67 now read the page with the later versions taken back; a change that no version made is still seen, since nothing takes it back.
- **The check is in the gate `genesis-cited`:** a version of the log from 1.65 on without a lock is refused, and so is one with two, or with a lock that cannot take its version back.

## 2. What a landing runs

In work: every test file is being run once with a recorder, and the list is made from what each was seen to read.
