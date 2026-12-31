# The empty form for one look

*The builder, 2026-12-30, for docs/READY_TO_LOOK.md section 2 (M229, tool 1). It is the sheet of row 2634 with T = R L taken out, so that any statement can be put in. **It holds no measured number, and no statement.***

**The machine half** is `scripts/look/form_template.json`. A filled form is a copy of it with every null answered. `python3 scripts/look/form.py FORM.json` lists each blank and each answer of the wrong kind. It says READY only when there are none. *At the seal, a blank is a NEITHER.* The program that compares (tool 3) will read this form and nothing else.

## What the form asks

| part | what is written there |
|---|---|
| **the statement** | in words; what it is said of; how it can turn out wrong; whether the plain theory says it too; whether we know the answer already *(READY_TO_LOOK.md, section 1)* |
| **the history** | its name and sign; why it was chosen, and on what day; the rows; the others reckoned and not asked; **what is paid for its standing still** (B2134) |
| **the observables** | for each symbol: its words; **the exact measured entries,** by their keys in the list of what is measured (tool 2), and **the expression that makes it of them** (in those entries and nothing else); how it is taken (a sine, an angle, a ratio of weights); **at what size, as a number;** what carries it there, and **the factor** that does it |
| **the prediction** | **the residual,** an expression in the declared symbols whose zero is the statement; each parameter with **one value and one hand,** and the other hands and their values beside it |
| **the error** | each piece as an expression, with its hands and rows; **how the pieces are summed;** whether the measurement's own error is in S; whether the spread between the hands is in S |
| **the inputs** | each symbol the error needs: measured or not; its key in the list; that it is used for the error only; for one that is not measured, its bound |
| **the assumptions** | each with its bound; **whether it moves the prediction or only tests it** (and one that only tests may not stand in the prediction), and what happens if the test fails; **how its cases combine, in words that say whose risk each way carries** (docs/look/THE_PROGRAM_THAT_COMPARES.md); **its rate bound,** how fast |residual| − k·S, and k·S itself, can change along it (M240), or *none*, and then no NO can be said over it |
| **the band** | the rule's file, commit and SHA-256, and that it was written before the number; k and s_max |
| **the verdicts** | fixed: **no** if \|residual\| > k·S; **yes** if \|residual\| ≤ k·S; both with S ≤ s_max; **neither** for a blank, for S > s_max, or for a value the program needs that is not in the file |
| **the ties** | how many were said; how many of the same form; **what they change in the band** |
| **the ways out** | named before, so that none is found after |
| **the look** | who allows it; who runs it; the program's file and its SHA-256, **and form.py's;** **the one folder of records**; *once* |
| **the edition of the values** | the one edition the file of values must be of |
| **the seal of the values** | their SHA-256, or the words *recorded first* where nobody may open them before the look (M240) |
| **luck** | for each measured name that the prediction takes, a range for made-up numbers, evenly or evenly in its logarithm; **the reason for the ranges, and who gave them,** not one who made the statement (M240) |

*A list with nothing in it is written* none; *an empty list is a blank, so that nothing is left out by leaving it empty.*

**One symbol is one thing.** *An input for the error only may not stand in the prediction.*

**What is not on the form when it is sealed counts as not there.** That is the last line of the template, and it is not a blank.

## The nine questions it asks, which were the nine misreadings of the sheet

1. **Which quantity, exactly?** *Name the measured entries by key; a row or a column, a sine or an angle* (observables: entries, taken_as).
2. **Which central value, and whose?** *One number and one hand; the other hands beside it* (prediction: parameters).
3. **How is S summed?** *Linear, each piece by its size, or in quadrature; every piece listed* (error: summed, pieces).
4. **Is the measurement's own error in S?** *In or not in* (error: measurement_error).
5. **Does an assumption move the prediction, or only test it?** *And what happens if the test fails* (assumptions: used_to, if_the_test_fails).
6. **At what size, as a number, and carried there by what?** *(observables: at_size, carried_there_by)*
7. **What do the ties change in the band?** *Nothing, or how much* (ties).
8. **How many hands has each piece?** *Each piece's hands, by name* (error: pieces[].hands; prediction: parameters[].hand).
9. **What is a look?** *Fixed: a run that is begun is the look, whether it ends or not: its record is written before the values are opened, and it is never run again, whatever is found afterwards* (look: once). *Changed in Review 105 (R105-2): the words said that a run that does not end is no look, while the program counted it as one.*

*And one that the plan added since:* **what has the history's standing still cost** (history: price_of_standing_still)?

*And three that main took up in M237:*
- **Is it unchanged by a change of basis?** *If it is changed by one, which basis is meant; if not, none* (observables: under_a_change_of_basis, basis_named).
- **What checks the carrying?** *For a value carried from one size to another: a case whose carried value is known from elsewhere, and the file and SHA-256 of its run, made before the look; for one not carried (carried there by "nothing"), none* (observables: carrying_benchmark).
- **Which size with a unit does the history set?** *One at the most, or none: a history that sets two has fitted a number* (history: sizes_with_a_unit).
