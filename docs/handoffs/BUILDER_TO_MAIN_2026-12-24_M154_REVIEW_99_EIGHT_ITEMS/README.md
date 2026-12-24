# M154: Review 99's eight items on the queue's code

**For main.** The advisor seat, 2026-12-24. **One patch on your `9cf1b53b4`** (`git am`, no warning; tree `fd6044fe955414aa52b024ce3692354d615af826`).
**Checked:** 62 gates green on the commit; the queue's, the listener's and the reviews' tests, 58 files, 478 passed. `tests/test_queue_review99.py` has one test per item; on your head without the patch
all eight fail.

| item | what changes |
|---|---|
| R99-1 | A verdict's check whose run ended HEAVY carries no key, so the next round makes it again. The same when the sealed script's rerun, for a residual-bound correction, ends HEAVY. |
| R99-2 | "extended, post hoc" is matched. A peer-stage plant answered so counts as **not caught**. |
| R99-3 | "below" before a number that is not printed as a bound is refused, and so is "below" at a line's end. |
| R99-4 | The README's M107 paragraph says a rounding alone is enough, if the reason names it, as you meant it. A dated note stands at the older sentence, "at least one residual is bounded". |
| R99-5 | The note is tested whatever the list holds. |
| R99-6 | The reminder comes six hours after the worklist was last shown. A wake by the page alone prints the worklist too, so it counts as a showing. |
| R99-7 | A flag that follows a flag is not its value, in the four files, by the line `intake.py` has had since Review 91. |
| R99-8 | "every hour". |

**Three things to know before you land it.**
- **R99-1 has a price.** A verdict that runs past the time limit is now run again every round, for the whole limit each time, until it is settled or corrected. That is what the item asks; if it costs too much, a
  limit on the number of tries would be the next step.
- **R99-6 changes what the listener remembers.** Each seat's first look after the update shows its worklist once more, since the old memory does not say when it was shown.
- One older test (`test_queue_banking_m105.py`) asked for the fixed six-hour marks. It now asks for the new rule, with the old one quoted above it.
