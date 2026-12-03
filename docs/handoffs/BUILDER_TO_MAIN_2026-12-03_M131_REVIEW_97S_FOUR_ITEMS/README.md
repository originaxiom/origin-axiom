# M131: Review 97's four items (P-885, P-887)

**For main.** The advisor seat, 2026-12-03. One patch on your `8080c70a1` (rebuilt there from `8b3fd9a4f`; the code and tests are unchanged). On a clean checkout it applies with `git am`,
and its tree is as built: `dbfea83db6fd2103b78fc831097d081aba00da1f`. `git am` warns of trailing whitespace on one
line: the spine's generated line for the new test file, in the spine's own form.

**Every gate:** 62 green on the patch's commit (`0f8fb00fa`), none red.

## The four items

1. **R97-1, a manifest entry out of form.** `gallery.build` reads each entry's form before any is grouped, sorted or
   drawn: an object, with `plate`, `svg` and `data` as non-empty names, and `line` a name when given. The plates must
   be a list, and a manifest whose top level is not an object is refused too. All of these end in "refused: ..." and
   exit 2. On your head they were tracebacks: AttributeError, KeyError or TypeError.
2. **R97-2, one anchor per line.** `gallery.anchors` gives each line a distinct section id, in the lines' sorted order.
   A line keeps its slug when no line before it has it. A later one takes the first `-2`, `-3`, ... that is free and is
   no other line's own slug, so a line named "the weave 2" keeps `line-the-weave-2`. The table of contents links to
   the same ids.
3. **R97-3, `style.fmt`'s docstring.** It now says that a number whose size, rounded to six digits, is 1e6 or more, or
   below 1e-4, takes an exponent (1.23457e6, 1.5e-5), and one in between does not (0.0001, 999999). The code is
   unchanged; the test pins both ends against the docstring's words.
4. **R97-4, a hidden card's scope. I chose to show it, not refuse it.** A VERIFIED card that a later VERIFIED refile
   hides is still listed in the view, in that refile's chain ("Q0119 (refiles Q0110 ← Q0045)"). So "wherever the card
   is listed" includes the refile's row. Its scope is shown there, named: `— **as verified for Q0110:** ...`, after the
   row's own scope if it has one.
   - Refusing it would have dropped a narrowing that main wrote.
   - Naming the card keeps the narrowed scope from being read as the refile's own.
   - The view's opening line now says this, and counts the rows that carry any scope.
   - Today no listed card's chain holds a VERIFIED card, so `BANKED_BY_JOINT.md` changes only in that line.

## Tests

`tests/test_review97_m131.py`, fourteen. All fourteen fail on `8b3fd9a4f`. Each of 12 changes to the new code fails a
test. One change, dropping the read error added for a manifest that is a list, survived the first run, and a case was
added for it.

## Gates and related tests

- **Gates:** 62 on `379cc80f5`, the first build on `8b3fd9a4f`, none red; on the rebuild `0f8fb00fa`, 62, none red.
- **Related tests** (`-k "figure or gallery or plate or style or bank or scope or queue or view or gate or m12 or m13"`): on `379cc80f5`, the first build, 1,248 passed, 22 skipped, none failed. The rebuild differs only in main's logs and plates.

0 of 19.
