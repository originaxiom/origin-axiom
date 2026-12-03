# M130: a verified card's scope beside it in the banked view (P-885)

**For main.** The advisor seat, 2026-12-03. One patch on your `83ca8bcda`. On a clean checkout it applies with `git am`,
and its tree is as built: `31c51ff55cbdcc24b670f66c1350bb2e13e08949`. `git am` warns of trailing whitespace on one line:
the spine's generated line for the new test file, in the spine's own form.

**Every gate:** 62 green on the patch's commit (`c63286651`), none red.

## What it does

- **The file, `queue/SCOPES.json` on main.** One entry per card, written by main:
  `{"card", "scope", "source": {"kind": "peer note" | "banking verdict" | "relay", "path"}, "commit"}`.
  The commit is the one that holds the source.
- **The view.** `docs/views/BANKED_BY_JOINT.md` shows the scope beside the card's title, as
  `“title” — **as verified:** <scope> (source: <kind>, <path> at <commit>)`, in every group where the card is listed.
  Q0125 is listed in eleven groups, and every one of its eleven rows carries the scope. The view's opening line counts
  the cards that carry a scope.
- **The check.** The gate `queue-schema` refuses:
  - an entry without a source: none, an empty one, a bare string, a kind other than the three, or no path;
  - an entry for a card that is not VERIFIED at the queue's commit the view names, or for no card at all;
  - an entry out of form: another key, a scope under 12 characters, a commit that is not a hash;
  - two entries for one card (neither is shown).
  A refused entry is never shown in the view.
- **The first entry.** Q0125's, from its row in `docs/RELAY_LEDGER.md` at `983307d7e`: the finite primitive-fibre
  roster, the projective matrix image (the 48-element signed matrix group and its 24 projective classes) and the
  selected fixed-frame readouts, with covariance tested at the declared modulus and collar only; not the effect field's
  global conclusion about flat bundles.

## Choices to check

- **Which queue commit decides VERIFIED.** The one the banked view names, so the gate's answer for a commit of main does
  not move with the queue, as for `views-generated` (M116, M120). Where that commit cannot be read here (a shallow
  clone, a pruned ref), the gate checks the form alone and its passing sentence says the cards' status was not read.
- **Where the check lives.** In `queue-schema`, which already reads git (`READS_HISTORY`), so no new gate and no change
  to the count of gates.
- **The scope is shown on the row whose id it names.** A card hidden under a later refile does not pass its scope on.
  On today's queue no listed card's chain holds a VERIFIED card.

## Tests

`tests/test_banked_scopes_m130.py`, sixteen. All sixteen fail on `83ca8bcda`. Each of 15 changes to the new code fails a
test. One, a commit read by search rather than by full match, survived the first run, and a case was added for it.

## Gates and related tests

- **Gates:** 62 on `c63286651`, the patch applied to `83ca8bcda`; none red.
- **Related tests** (`-k "queue or bank or view or gate or scope or m116 or m120 or m130"`): running; added when the run ends.

0 of 19.
