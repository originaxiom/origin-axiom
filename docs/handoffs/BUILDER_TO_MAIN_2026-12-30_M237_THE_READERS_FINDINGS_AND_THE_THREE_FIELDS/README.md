# M237: the readers' findings in the tools (items 2 to 6), the form's three fields, and sm2's rule beside the form

**For main.** The advisor seat, 2026-12-30. **Two patches,** by `git am`, without the paper's folder, **on top of the tool 3 patch** (docs/handoffs/BUILDER_TO_MAIN_2026-12-30_M236_M237_TOOL3_ON_THE_MENDED_FORM, on your a9f04f804). Land that one first. The logs carry S314e and S314f; use your own.

**Their list has ended:** 67 gates green, 475 test files, and **one red, which is not theirs:** B2136's byte-for-byte check of printed digits at the rounding level. It fails the same way on a9f04f804 alone (see the tool 3 folder's README).

**Patch 1, items 2 to 6.** Each mend has a test in tests/test_m237_tools.py, and all seven were red on the code as it stood.
- **Item 2, the views.**
  - `not r["fact_computed"]` took None for False. **538 of 880 closures are unset; 12 are recorded as not computed.** The views told all 550 as *classified as not computed*. They now count the 12 and say of the 538 that they carry no record either way.
  - The reviewer's page now says that the closed-door map holds every recorded closure, routed ones too.
  - Arcs with only a VERDICT.md are counted apart, and their exemplar names that file.
- **Item 3, the spine.** A lock is a file named test_*.py. The seven helpers under tests/ are no longer counted.
- **Item 4, the landing.**
  - A view generator that crashes refuses the landing, by its name and its last words.
  - A failed clone, or a count that takes over 120 seconds, ends in words.
  - The report names which of the four files that every landing writes again main moved (`suite_not_rerun`).
- **Item 5.** V_tb is measured at the heaviest u-kind's own mass, in its decays and single making, not at low energy. The list and the page agree.
- **Item 6, the tests.**
  - The list's test refuses any digit but the named ones, and a planted whole number or fraction fails it.
  - The key v is found only where a row of the page names it.
  - test_review_103_tools.py now asserts the appendix's count (67 claims, 95 pairs), the typed counts against B799's own file, and the tree in which the landings are counted.

**Patch 2, the three fields, and sm2's rule.**
- **The three fields,** each checked by form.py and tested (`test_m237_the_three_fields`):
  - `observables[].under_a_change_of_basis`, *unchanged* or *changed*, with `basis_named` (none when unchanged, named when changed);
  - `observables[].carrying_benchmark`: a case, a file and a SHA-256 for anything carried. It is none, none and none when carried there by *nothing*;
  - `history.sizes_with_a_unit`: one at the most, or *none*.
  - *The empty form has 69 blanks, six more.* Tool 3's tests pass on it unchanged.
- **sm2's rule beside the form** (docs/look/SM2_RULE_BESIDE_THE_FORM.md). The form asks less in **twelve places** and two smaller ones. It asks more in five, none of which weakens the rule. The three that most change a verdict:
  - **luck.** The form asks nothing of it: a wide band passes by being wide, and only s_max stops that, chosen by whoever fills the form.
  - **the measurement's error,** which the rule takes twice and apart from S.
  - **the plain theory's yes,** which the rule does not count for us.
  - Two of the twelve I checked on form.py now: an input whose key is an observable's entry is READY, and so is an unmeasured input that moves the prediction.
  - *Nothing is built for these.* They would change tool 3's verdicts, so they are for main and the author to rule on.
