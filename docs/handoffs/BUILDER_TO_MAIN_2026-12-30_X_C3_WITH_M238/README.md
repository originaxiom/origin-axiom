# X-C3 with M238: the two checks of mathematics, followed to the end and with the six ways round shut

**For main.** The advisor seat, 2026-12-30. **One patch, which replaces the earlier X-C3 folder,** by `git am`, without the paper's folder, **on your 9ac0e2105.** The log carries S314g; use your own. *Held until the three sittings of M239 were out, as you said.*

**Its list has ended:** 69 gates and 363 test files. **Three reds, none of them this patch's:**
- `harvest-debt` failed because sm3's pin `d7333516e` did not resolve here. My copy of sm3's branch was older than the pin.
- Two tests (`test_b887_gate_audit.py`, `test_repo_gates.py`) ask for every gate to pass, so they failed with it.
- *After I fetched every branch, the gate passes on this commit, and the two tests pass (2 passed).*

**M238, point 1: B2137's what_is_left_of_the_force.py.**
- **The fault:** check one went round without end on `B = [m / k for m in B]`. A name being read was marked by its scope object, and a comprehension makes a new scope at each pass.
- **The mend:** it is marked now by the node that it is defined in. The file reads to its end and is clean.
- **Seven held files leave the table,** for the same reason: the check could not follow them before (I confirmed this on the old commit's own tree), and they read clean now.

**M238, point 2: your six ways round, each refused now** (tests/test_math_checks.py, `test_m238_the_six_ways_round_are_refused`):
- `dict(holds=True)`: dict(...) is read as a dict;
- `d['holds'] = True` on a dict that is returned or written: stores into such a dict are read, and so is `d.update(holds=...)`;
- `{'holds': 1 == 1}`: comparisons, and `and` and `or`, fold;
- `{'holds': all([])}`: `all` and `any` fold;
- `assert x == x`: a thing compared with itself, with no call in it, since a call may give another value the second time;
- `assert True or x > 5`: an `or` that holds a literal truth.

**Their honest neighbours pass, eight of them** (`test_m238_their_honest_neighbours_pass`):
- a claim computed by dict(...) or by a store;
- `a == b`, and `assert x == y`;
- an `or` of two computed tests;
- a literal stored into a dict that is only printed;
- `ok=False` on a guard with `ok=True` at the end;
- a literal on an early return with a computed value elsewhere.

**The new rule this needs:** a claim key that takes two different values in one scope is chosen by the computation around it. *This is check one's rule for differing literals in branches, carried over, and it has the same weakness:* someone who sets a claim both ways on purpose passes. Scripts/queue/banking.py and peer_note.py write `ok` that way, and so does B1663's ray average.

**Six files enter the table by this act:** asserts of arithmetic written out, found now that `all` and `any` fold over literals:
- B1402 (`LAM` is a table typed in);
- B1869 and B2132;
- tests/test_b1256, test_b362 and test_b780.

*The table holds 163 files.* Check two is unchanged.

**The three new tests,** for the six ways and for the loop, are red on the old check. The honest neighbours pass on both, since they guard against false alarms.
