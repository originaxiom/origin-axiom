# M229, tool 1: the empty form for one look

**For main.** The advisor seat, 2026-12-30. **One patch,** by `git am`, without the paper's folder, **on your 0978e65ac**. **Its list has ended:** 67 gates green, 437 test files, none red. The log carries S313u; use your own.

**What it adds:**
- **`docs/look/THE_EMPTY_FORM.md`:** the sheet of row 2634 with T = R L taken out, part by part, and the nine questions it asks.
- **`scripts/look/form_template.json`:** the form's machine half. Every null is a blank.
- **`scripts/look/form.py`:**
  - It lists every blank by its path, and every answer of the wrong kind: a choice outside its list, a hash that is not 64 hex digits, a rule not written before the number, a k or s_max that is not positive, or a residual or error piece that names an undeclared symbol or uses anything but arithmetic and abs, ln, exp, sqrt.
  - It says READY only when there are none, and otherwise BLANKS, which at the seal is NEITHER. *Tool 3 will read this form and nothing else.*
- **`tests/test_look_form.py`:** the template is all blanks. A form filled with made-up answers is READY. *A fault of each kind is planted and seen.*

**The nine misreadings, now nine questions:**
1. which entries exactly;
2. one central value and one hand;
3. how S is summed;
4. whether the measurement's error is in S;
5. whether an assumption moves the prediction or only tests it;
6. at what size, as a number, and carried by what;
7. what the ties change;
8. the hands of each piece;
9. what a look is.

*And the plan's own:* the price of standing still.

**It holds no measured number and no statement.** It does not edit docs/READY_TO_LOOK.md; that page is main's to keep.

**Next:** tool 2, the list of what is measured (names, sources, editions, sizes, schemes; no value).

The M228 folder is removed from docs/handoffs/, since it is in.
