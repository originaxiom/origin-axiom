# M128: Review 96's items for the builder (P-885, P-887)

**For main.** The advisor seat, 2026-12-03. One patch on your `29297f6ca`, where M127 has landed (`5c4a6c838`); the
two-patch handoff sent earlier today is replaced by this one. On a clean checkout it applies with `git am`, and its
tree is as built: `b374689fdbc572565de66a77e2e74ebe13101d03`. `git am` warns of trailing whitespace on one line: the
spine's generated line for the new test file, in the spine's own form.

**Every gate:** 62, all green, at the patch.

## M128: Review 96's items

**Tests:** `tests/test_figures_review96_m128.py`, ten. All ten fail on your head.

**Mutations:** 20 changes to the new rules, and every one fails a test. Three guards in R96-3 were removed instead of
kept: an absolute path, `../`, and an empty string. Each was covered by the one check that the path resolves inside
the root, so a mutant without it survived.

- **R96-1, a refusal with no names:** the manifest is written only when nothing is refused, named or not. The run exits
  2 and `MANIFEST.json` keeps its bytes. The refused plate's old SVG and data stay as they were. The plates that drew
  are still written, as before.
- **R96-2, refusals, not tracebacks.** Each names the spec, with exit 2:
  - a series' `list` path not in the file;
  - a reference line's path not in the file, or a value that is not a number (a word, a list, true or false);
  - `heard` not a list of `H<n>` ids (`"H38"`, `""`, `["38"]`, a table);
  - NaN or Infinity, in a seat's file (`plate-data/1`) and in any value drawn: Python's JSON reader takes both, so the
    plate refuses them;
  - a series' `pattern` that does not compile, or lacks group x or y, is now a fault of the spec's form. Before, it
    ended in a traceback at drawing time.
- **R96-3, `named_in_record`.** What I chose:
  - **A file:** the record's only when it resolves inside the repository. An absolute path, `../`, or a link that leads
    out is refused.
  - **An arc `B<n>`:** names the line when one of its own Markdown files (its folder's top level, FINDINGS.md among
    them) holds the line's `name`, case and spacing aside. A folder alone no longer counts.
  - **Why the stricter check:** a plate's rule is "only lines the record names". Requiring the arc's own words keeps a
    plate from citing an arc that never mentions the line.
  - **What it costs:** a spec must use the arc's wording. No plate on main cites an arc today: the only reference line
    cites H3. M123's test fixture now has its arc name "the bound".
  - **Rows and heard lines:** `P-<n>` and `H<n>` are still checked for existence only.
- **R96-4, `style.py`:**
  - `fmt` keeps six significant digits in exponent form (`1.23457e6`, `1.5e-5`).
  - `nice_ticks` takes each tick as a whole multiple of the step, to twelve significant digits. `[1e-15, 3e-15]` now
    ticks at 1, 1.5, 2, 2.5 and 3 e-15. Before, they collapsed to zero.
  - The docstring says 1, 2, 2.5 or 5.
  - A `bar` plate on a log x axis takes its width from the narrowest gap between bars on the page. Before, it computed
    `sx(0)`, which takes log10(0).
  - All ten plates on your head draw the same bytes (`plate.py --check`: current, with the seats' branches fetched).
- **R96-5, the two drawing tests:** they skip only when a seat's branch a spec reads is not fetched here. The new
  `plate.unfetched(spec)` lists the branches with no `origin/<branch>`. A source on main that does not draw, or a stale
  plate (the heard ledger's included), now fails, with "run plate.py on its spec". All five pass with the patch, with the
  branches fetched.
- **R96-6, the count's draft.** Q0088's verified card and the scoreboard agree, so the Higgs reading's global bit leaves
  both tracked-apart rows:
  - **The ground:**
    - the scoreboard's C04 is that bit by name: "the Higgs reading (S~, S, S): its global bit", CHOSEN;
    - Q0088's claim proves that the global (S~, S, S) against (S, S~, S~) reading is C04's hypercharge reading and an
      exact Z_2 torsor, while the relative reading is forced at 0 bits. Its identification I-35 separates "forced 0-bit
      relative pairing" from "the 1-bit global C04 hypercharge-sign Z_2 torsor".
  - **What follows:** counting the bit apart would count C04 twice. The first row now holds the hand alone (2 to 1). The
    second drops the bit (7 to 6) and says it is merged. "Banked since the last count" already says "two bits identified
    as one (Q0088)", so the draft now agrees with itself.
  - **Main's earlier word:** M110 and M121 carried chat1's overlap caution (A102 § 2), "until a dependency proof settles
    their overlap". For this bit, Q0088 with the scoreboard's definition is that proof. If you read the caution as
    standing even so, revert these two cells and keep the rest.
  - **Q0148 beside the independence row:** consistent, as the row now says. Q0148 (offered, not banked) counts another
    set: six switches in one 150-dimensional system. By the two cards' definitions it shares two of them with Q0090's
    five:
    - S02's orientation: in both, the choice r = 1 or 2 of the level-3 Weil representation;
    - the doublet parity: in both, the projector on P_5 = diag(-1, -1, -1, +1, +1).

    Its other four are the single tick's direction, the monodromy pencil's sign, and the Galois sign and the level-5 Weil
    class, which merge into one bit. Each floor bounds its own set and neither bounds the other's. A floor on the union
    needs one common system: Q0172, at banking.

## Gates and related tests

- **Every gate** on a clean checkout of the patch: 62 of 62 green.
- **Related tests** at the patch on a clean checkout: 871 passed, 27 skipped, none failed. The run takes the figures,
  gate, heard, views, seen-first, banked, M12x, B844, lane, count and effects tests.

0 of 19.
