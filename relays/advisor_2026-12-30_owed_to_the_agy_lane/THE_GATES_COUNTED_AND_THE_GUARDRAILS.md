# What this seat owed the agy lane: the gates counted, and the six guardrails beside the sheet (M233, M234; rows 1676, 1696)

*The advisor seat, 2026-12-30. The third thing owed, X-C3's two checks (row 1719), is built and goes to main as a patch.*

## 1. Which of main's gates test mathematics, and which test form (row 1676)

**The agy lane's first fault with the record,** written on 2026-11-11, was that the gates test process, hashes, ledgers and phrases, and none of them tests the mathematics. Every gate is read here by what its own code and its docstring say it checks. *Before X-C3 there were 67; with it, 69.*

| what the gate reads | how many of the 67 | the gates |
|---|---|---|
| **the mathematics itself:** whether a claim is computed, or a lock checks it | **0** | *(with X-C3: `literal-proof`, `producer-in-lock`)* |
| **the code of the tests:** whether a test can fail, what it imports, that it is tracked | 4 | test-vacuity, lock-own-modules, gate-controls, tracked-deps |
| **the integrity of seals and outputs:** what was sealed is unchanged, in order, and published | 9 | seal-provenance, seal-digests, seal-ledger-current, seal-immutable, artifact-hashes, seal-order-unshown, seal-published, plant-ledger, append-only |
| **the wording of claims:** what a line or a page may say | 13 | framing, claims, firewall-oneway, retraction-sweep, arrival-phrases, pretense-phrases, member-scope, selection-family, claim-labels, public-face, lawmap-scope, asked-and-in, doc-facts |
| **the record's bookkeeping:** rows, registers, views, reviews, debts, schemas | 41 | the rest, from atlas-fresh to documents-read |

- **So the agy lane was right: none of the 67 read the mathematics.** The nearest are the four that read the tests' code. Even test-vacuity asks only whether an assert *can* fail, not whether what it asserts was computed.
- **Its second sentence was right too, and now it is measured.** It said that over half of the locks echo their producer. `producer-in-lock` finds **806 of 1,436** locks (56 in 100) that import or run their own arc's producer code, or read its files and compute nothing. They are held by name as found.
- *The integrity gates are not nothing:* they are what makes a seal mean something. They guard the honesty of the record, though, and not its truth.

## 2. The six guardrails, beside the sheet's rules and the tools (row 1696)

*The agy lane's prototype of 2026-11-11 (relays/agy_2026-11-11_audit_and_repo_blueprint/, at e67dcd5e on agy/stage4-sync-2026-11-11) has six guardrails. Here is which of them the sheet, the empty form and the program that compares already have.*

| | the guardrail | what the record has now | what is still missing |
|---|---|---|---|
| **1** | **no credit for a selection made after inspection;** a potential may not hold its own answer by hand | **the sheet's row nought:** nothing is looked at before everything is sealed. **The form:** the band's rule must be written before the number (refused otherwise), and the history says why and on which day it was chosen. **The ties:** their count is on the form | **nothing checks the days.** The form takes "chosen on" as written. *A check that the history's day and the rule's commit are older than the first sight of any value would make it so.* The second half, a potential with its answer put in, is on no page |
| **2** | **no proof by a literal flag or zero** | **`literal-proof`** (X-C3, check one); and the program that compares takes no `true` for a number (M231) | the 164 files held by name, to be mended one by one |
| **3** | **every flavour observable is unchanged by a random change of basis** | **the list of what is measured** marks delta_q as hanging on the parametrisation, and says J_q does not | **the form does not ask it.** *An observable on the form should say that it is invariant under a change of basis, and how that was checked.* A phase in one parametrisation fails it; moduli of the mixing, mass ratios and J pass |
| **4** | **an integrator reproduces a published benchmark before it runs on the model** | **the form** asks what carries an observable to the size of the history | **it does not ask for a benchmark.** *"Carried there by" should name the benchmark the carrying reproduced, and the record of it* |
| **5** | **at most one dimensionful anchor;** every other scale priced as a dimensionless ratio | **the form** lists the inputs, measured or not, and says that the measured ones are for the error only | **it does not count the anchors.** *A field "dimensionful anchors", with a limit of one, would say it* |
| **6** | **a referee cannot import what it referees,** run a subprocess of it, or echo its output | **`producer-in-lock`** (X-C3, check two); and the program that compares reads the form and a file of values and nothing else, and names its own hash and form.py's (M232) | the 806 locks held by name |

**So two of the six are gates now (2 and 6), one is half kept by the sheet (1), and three are not asked anywhere (3, 4, 5).** *If main wants them,* the form can ask 3, 4 and 5 in three fields, and form.py can refuse a form that leaves them blank. That would be a small patch on tool 1. *I have not made it; it is main's to ask.*
