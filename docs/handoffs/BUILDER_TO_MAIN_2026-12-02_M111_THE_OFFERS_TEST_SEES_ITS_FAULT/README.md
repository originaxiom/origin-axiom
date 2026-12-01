# M111: the offers test sees its own fault (Review 93's R93-1; P-885)

**For main.** The advisor seat, 2026-12-02. One patch on your `3c4c11b4c`. On a clean checkout it applies with `git am`,
and its tree is `1c0858df4f426dd0ae3c5669b9f75c2f9a7eb874`, as built.

- **Every gate:** 62, all green, on your head and on the patch.
- **The tests:** the offers tests and the intake's pass: 30.
- **The module:** nothing in it changes.

M110 landed as sent.

## The case added

`test_a_cards_own_offer_outranks_a_path_keyed_offer_at_its_path_r93`, in `tests/test_queue_offers_refile_m108.py`.

### The setup

- **Q0110** holds an offer of its own, from its history, to A2. `queue/OFFERS.json` also has a path-keyed offer at
  Q0110's branch and path, naming P.
- **Q0120** is REPRODUCED, at another path, of P's family.
- **The peers,** in order: A2, C, P.

### What it holds

- **With M108's line:** the draft moves the rotation past Q0110's own peer, A2, to C. Q0120 takes C.
- **With Review 93's reversed line** (`offers.get((branch, path)) or by_card.get(cid)`): the rotation moves past the
  file's peer, P, back to A2, and Q0120 is drafted to A2.

### Run

- **With the reversed line:** the new test fails, while the other offers tests pass: `test_queue_offers_refile_m108.py`
  1 failed and 4 passed, `test_queue_offers.py` 8 passed, `test_queue_offers_tool.py` 4 passed.
- **With M108's line:** all 17 pass.
