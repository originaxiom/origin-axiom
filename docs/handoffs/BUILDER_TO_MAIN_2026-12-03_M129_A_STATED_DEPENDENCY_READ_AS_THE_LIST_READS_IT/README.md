# M129: a stated dependency read as the allowed list reads it (P-885)

**For main.** The advisor seat, 2026-12-03. One patch on your `f8dd79241` (rebuilt there from `b83861035`; the code is unchanged). On a clean checkout it applies with `git am`,
and its tree is as built: `fb8d51e9b1e8c5bfea3f364c1cc289c72570c09f`. `git am` warns of trailing whitespace on one line:
the spine's generated line for the new test file, in the spine's own form.

**Every gate:** 62 green on the patch's commit (`fea74497e`), none red.

**Tests:** `tests/test_queue_dependency_names_m129.py`, thirteen. Eight fail on your head. The other five are refusals
that already held there, and they still hold.

**Mutations:** 10 changes to the new reading, and every one fails a test.

## Where the six verdicts were refused

Line 257 of `card_form.py` strips each name already: it splits the card's "depends on ..." text and strips the parts.
So it refused only "standard library". sm3's verdicts are JSON, and their `script.depends` lists, such as
`['mpmath', ' sympy', ' python-flint']`, are read by `peer_note.form_problems`. `banking.form_problems` calls that, and
it compared each name as written against `card_form.ALLOWED`. That refused both forms.

## The change

- **`card_form.package(name)`:** the name stripped of spaces at either end, and "standard library" read as "the
  standard library". Nothing else is mended.
- **`card_form.not_allowed(names)`:** the names off the list, as stated. Both readers go through it:
  - the card form's check (line 257);
  - the peer note's form, and so a banking verdict's.
- **The peer note's "each named once"** compares the names as read, so `["sympy", " sympy"]` and
  `["standard library", "the standard library"]` are refused as repeats.
- **The run written for the rerun** (`_as_card`) names each package as the list does, so a stray space never reaches
  the card text the rerun reads.
- **Refused as before:**
  - a near-miss spelling (`sympi`, `standard libary`);
  - another case (`Mpmath`, `Standard library`);
  - "a standard library";
  - an empty name or one of spaces alone.
- **rerun.py:** it reads no stated name. It checks the script's imports against the modules of
  `ALLOWED_PACKAGES.json`, so there was nothing there to read the same way.
- **A guard:** the last test holds that neither `card_form.py` nor `peer_note.py` compares a bare name with the list
  again.

## What it means for sm3's six

Q0140, Q0141, Q0157, Q0170, Q0177 and Q0181 pass the form as they stand. They state `mpmath`, ` sympy`,
` python-flint` and "standard library", and the test runs exactly these lists through a note, a banking verdict and
the run's card text. Nothing in the verdicts changes.

## Gates and related tests

- **Gates:** 62 on `fea74497e`, the patch applied to `f8dd79241`; none red.
- **Related tests** (`-k "queue or card or peer or bank or rerun or intake or m12"`): 564 passed, 28 skipped, none failed. Run on the patch's first build (`8fb275a8d`, on `b83861035`), whose code is the same as this one's; only main's commits between the two bases differ.

0 of 19.
