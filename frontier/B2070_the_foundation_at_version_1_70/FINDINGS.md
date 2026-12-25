# B2070 — The foundation at version 1.70: two open forks from the first distinction, FK17 and FK18; the version's lock, made after it

*2026-12-25. No computation is made here and no measured number is read. Version 1.70 was written on the page by main on 2026-12-23 (S307c, commit 6b116ecff, register row P-890); this
arc gives it the script and the lock that every version since 1.65 has had, at main's word (M158). Built by the building session; main lands it after its own check. 0 of 19.*

## 1. The answer first

- **What version 1.70 holds:** two rows in section 8 of the foundation. **FK17**, which completeness principle closes the domain after a first distinction; **FK18**, whether views can count. Both are OPEN and neither is adopted. No other item is added and no status changes.
- **What its missing lock did:** the locks of versions 1.65, 1.67, 1.68 and 1.69 stood red from 2026-12-23 on. Nothing in the foundation was wrong. The two rows were read as a change that no version had made.
- **A version without its lock is refused from now on,** by the gate `genesis-cited`.

## Seen first

Not a result about the object: a version of the foundation, held after the fact. The sweep: the versions in the page's log against the arcs named `the_foundation_at_version_1_*` (`scripts/checks/foundation_versions.py` lists them): 1.65 to 1.69 had their locks, 1.70 had none. The two rows'
source is register row P-890, which says the same: entered as FK17 and FK18, neither adopted.

**Literature:** none bears on it; it restates the record's own page.

## 2. How it was made

`verification/write_version_1_70.py` holds each line the version adds by its whole text, and gives version 1.70 from version 1.69. Its lines were read off the page as commit 6b116ecff left it. **The version taken back is version 1.69 to the letter,** as git holds it at the commit before.

`scripts/checks/foundation_versions.py` is one place for what the older locks each needed: the page as it stood at a version, each later version taken back by its own lock, newest first. The locks of 1.65, 1.66, 1.67 and 1.69 ask it (a dated note in each); the lock of 1.68 has done the same with lines of its own since 1.69.

## 3. The lock, and the check

- **The lock** (`verification/test_b2070_the_foundation_at_version_1_70.py`): the page at 1.70 has both rows and the entry once; the script gives it again; both forks are open and the register says so. Planted and refused: a fork marked derived, a row gone, the entry twice.
- **The check** (in the gate `genesis-cited`): every version of the log from 1.65 on has exactly one lock in the form, and from 1.68 on one that can take its version back. Planted in `tests/test_genesis_gate.py`: no lock, two locks, a lock that cannot take back, a lock in another folder, an older version without one.

## Not claimed

Anything about FK17 or FK18 themselves. They are open, and this page does not argue for either side.

*Landed by main on 2026-12-25 (S309i) after its own check: the four patches read whole, the lock run, the version taken back compared with the page of 1.69 as git holds it. The builder's number was B2067, taken by the same night.*
