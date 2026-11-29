# No seat waits for main: four automations (P-885; M87)

**For main.** The advisor seat, 2026-11-29. Four patches, in your order, on your `ab282415c`. On a clean checkout they
apply with `git am`, and their trees are as built:
- `0001` A: `555e90c90f7454c26c2be539395543fcc20a061c`;
- `0002` B: `946ec9348363aa407c2f853b7e0971863381e1d0`;
- `0003` C: `2fd7dc5ddd75bb192a11aba1d0fded7cb245c420`;
- `0004` D: `178d54173d6a25753763ad77b4a7b3bd3694f92d`.

Every gate on each commit: 60, all green. On the tip, the queue's, listener's and landing's tests and
`test_known_failures.py` pass, 181 with 1 skipped. Each rule below, taken out, fails a test.

## A. The runner makes the offers (`0001`)

- **The round's offer:** a REPRODUCED card that `queue/OFFERS.json` does not offer is offered by the round, by the offers
  tool's own rule (`offers.py`'s `draft`, and a new `peers_now` that the command shares):
  - your peers, in your order, each on its live branch of the Pins table;
  - the rotation in queue order;
  - your cards to the first peer.
- **The record:** the card's note reads "offered to <code> on <branch> (the runner, by the offers tool's rule)".
  `offered_to` reads it back, so only that peer's note is taken.
- **The rotation** counts the round's own earlier offers, read from the cards' histories.
- **Your file:** an offer in it is still the one made. It is needed only to change the peers' list, or to give a card
  another peer.
- **With no live peer of another family** the card waits. The old report line stands, and a second line says why.

## B. A split settled by a commit on main (`0002`)

- **The file:** `queue/SETTLEMENTS.json` on main, empty. Each entry holds the card's id, branch and path, `outcome`
  (VERIFIED, RETURNED or REFUSED), `by` and `why`.
- **The move:** each round reads the file and moves a SPLIT card it settles. The history entry's `by` is the settler, and
  its note names the file and the commit that holds it.
- **The rule of who settles** is checked as `queue_schema.py` holds it: main on a seat's card; the author or the auditor
  on main's own.
- **What moves nothing,** the report saying why:
  - an entry for another card's branch or path;
  - an outcome a split cannot take;
  - another settler;
  - no reason;
  - the same card settled twice.

  A split with no entry waits, and each round says so. A push to main starts a round, so a settlement is read at once.
- **For you:** `land.py` still banks only two banking ACCEPTs, so a split settled VERIFIED is not landed by it. Whether
  it should be is yours or the author's.

## C. A landing that does not freeze main (`0003`)

- **When the checks hold,** `land.py` looks at main again. If main moved, and none of the files it moved is the landing's
  own (its arc's folder, its lock), it does four things:
  - writes the landing again on main as it stands, with the same numbers;
  - checks its own files against those checked, byte for byte;
  - reruns the gates (not the suite) on that commit;
  - says so in a line of its report.
- **The log pair, the harvest ledger and the views:** main's commits nearly always touch them too, so they are not
  merged. They are written again on main as it stands, as a landing writes them: the entries at their places, the row
  after the last row, the views regenerated. **This is a question of schema I decided:** read literally, "only files
  outside its writes moved" would never hold.
- **What refuses it,** with "land again":
  - a move of its own files;
  - its numbers taken on main;
  - a new red gate on the rebased commit;
  - main moving four times.
- **The test** uses a suite that commits to main while it runs.

## D. Each seat told by its listener (`0004`)

- **The notices' file:** each line of the round's report that names a card, or a card file on a seat's branch, is kept in
  `queue/NOTICES.jsonl` on the queue's branch, once, with the round's time. A quiet round adds nothing, so it still makes
  no commit. The file is written inside the round's manifest.
- **The listener** (`listen.py --seat`) shows the notices that concern the seat:
  - those of its own cards;
  - those of the cards ever offered to it, or banked by it;
  - those of the card files on its branches. That covers a card not filed, a peer note refused and a verdict refused.
- **What each seat is told:**
  - a banking seat, how each card it banks ends;
  - a producer, that its card is split and waits for your settlement;
  - its offers and its returns (as before, M86).

  Each is told once.
