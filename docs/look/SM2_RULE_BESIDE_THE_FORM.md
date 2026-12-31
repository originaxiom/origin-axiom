# sm2's rule beside the form: where the form asks less

*The builder, 2026-12-30, for main's M237. sm2's rule is relays/sm2_M96_rule/RULE.md on sm2's branch, half a page, written for any statement. The form is scripts/look/form_template.json with its page, THE_EMPTY_FORM.md. No statement was looked at for this, and none is named. Nothing here changes the form: it says where the form asks less, and what would close each gap, for main to take or leave.*

**In twelve places the form asks less than the rule.** They are in the rule's order. The three that most change a verdict come first in the list at the end.

| # | the rule asks | the form asks | what would close it |
|---|---|---|---|
| 1 | a number that is above nothing by its nature is taken in logarithms | nothing: the residual is any expression | a question, *is it above nothing by its nature?* If yes, the residual is in ln, and form.py checks this |
| 2 | S added up, **never by squares**, since the signs are not known to be independent | lets S be summed *in quadrature* | take *in quadrature* off the list of choices, or let it stand only with a written reason why the pieces are independent |
| 3 | a thing that takes several values enters as the worst of them; several bands are several statements | lets a walked bound be combined by COMBINE_ANY, a YES at any one value | COMBINE_ANY only for a no that the walk shows sure; for a yes, the worst case |
| 4 | the measurement's error enters as **twice** its own, as E beside S, and is **never a reason to widen S** | lets the measurement's error be *not in S;* when it is in S, it enters once and is multiplied by k with the rest | E as its own field, twice the error, and no NO unless \|residual\| > S + E |
| 5 | k is no choice: the blur is taken whole, the error twice | lets k be any positive number, chosen by whoever fills the form | k fixed at 1 on S, or a floor on it written into the rule's file |
| 6 | **a yes needs luck below one in twenty,** from a range for D that someone who did not make the statement gave beforehand; neither if luck does it more often | **nothing of luck at all:** a YES is \|residual\| ≤ k·S | a field for the range D could have come from, by whom it was given, and the share of that range that passes; the program says YES only below 1/20 |
| 7 | not to be asked if luck alone passes one time in three | s_max, chosen by the one who fills the form, and tied to nothing | s_max taken from luck: not asked when the share that passes is above 1/3 |
| 8 | luck counts k times for k statements, histories or ways of taking one, **and for those tried and laid aside** | asks for the others reckoned and not asked, the ties and the other hands, but **counts none of them into anything** | the count of tries as a number on the form, which multiplies luck |
| 9 | a number nobody can measure that stands **in P** makes no statement | lets an unmeasured input or an assumption move the prediction, walked over its bound | an unmeasured symbol may stand in S only; in the prediction, the form is NEITHER |
| 10 | a measured input goes in only if it is no part of what is asked, and is named; if P hangs on it, the statement is about both | names its key, but does not check that it is not one of the observables' entries, nor say that the statement is then about both | form.py refuses an input whose key is an entry of an observable; the page says that the statement is then one about both |
| 11 | **a statement with no number** (a never, a count, a yes or no): a no is one case seen by two who do not work together; a count's luck is one over the counts that would have been believed | has no place for such a statement | a second form, for statements without a number |
| 12 | **what the plain theory says as well is no yes for us** | asks *does the plain theory say it too,* and then lets a YES stand whatever the answer | when the answer is yes, the program's YES is NEITHER; its NO stands |

**And two more, smaller.**
- *After the look,* the rule counts any statement made from what was learned as one more try. The form keeps one folder of records, but nothing counts the tries across forms. This is the same gap as row 8, seen from after the look.
- *Who:* the rule asks that those who made the statement do not look, and that those who look do not know it. The form asks who allows the look and who runs it. It does not ask **who made the statement,** so the two cannot be held apart. One field, *made by,* and a check that it is not *runs it*, would close it.

**Where the form asks more than the rule.** In these places the rule is silent and the form asks:
- the rate bound (M236);
- the carry factor, and now the benchmark for the carrying (M237);
- the scheme, the edition of the values and the hashes;
- a basis named, and one size with a unit at the most (M237).

*None of them weakens the rule, and none is needed by it.*

**The three that most change a verdict:**
- **row 6, luck.** As the form stands, a statement with a wide band passes by being wide. Only s_max stops that, and the one who fills the form chooses s_max.
- **row 4, the error twice and apart.** With the error in S and k free, the measurement's error can be the reason that S is wide enough.
- **row 12, the plain theory.** A yes that the plain theory also gives is counted for us.

*All three ask for changes to tool 3's verdicts, not to the form's words alone. They are therefore for main and the author to rule on before anything is built.*
