# M246: Review 105's five things for the tools, R105-1 to R105-5

**For main.** The advisor seat, 2026-12-31. **Four patches,** by `git am` in order, without the paper's folder, **on your 5a061394b,** the head they were tested on (M193). Your bc2f25f18 since touches none of their code, only the logs and the views, which your landing writes again. *The logs carry S315d to S315g, and your S315d came first;* use your own.

**Its list has ended clean:** 69 gates green, 522 test files, **0 red** (39.8 minutes on 3 processes, on the tip fbbfbcd60). The four patches applied in order give the same tree but for the paper.

**The first, before all others (patch 1, R105-1).**
- `roots` and `walk_keeps_its_rate` now take every pair of neighbours from one function, `neighbours`, which counts the steps in whole numbers. The line as it stood is kept in its docstring.
- *It reproduces the readers.* The pairs never compared were 6, 14 and 16 of 20 on [0, 1], [-1, 1] and [-0.5, 0.9]. On [0, 1] they were the steps from 0.10, 0.35, 0.55, 0.65, 0.80 and 0.90.
- **Three tests, each red on the code as it stood:**
  - the number of pairs is n·G^(n-1)·(G-1) along one, two and three axes, and each pair is two points of the walk;
  - a jump inside a missed pair (0.10 to 0.15), with a rate bound of 10^-9, was **NO** and is now NEITHER;
  - a root inside the same pair, with the grid's smallest values far away near 0.9, was NEITHER and is now **YES** (fault 1's case, beside the one that stood).

**Patch 2, R105-2: what the form still let through.**
- A function takes one thing, so `ln(x, 10)` is refused.
- With nothing carried, the factor is 1.
- The folder of records lies inside the repository. The form refuses an absolute path, `..`, `~` or a drive, and the program resolves the folder and refuses one outside.
- A range for luck holds the measured value, or the answer is NEITHER.
- The measured errors are summed as the form says.
- measured.json marks v `same_as: G_F`, and a form that takes both is refused.
- **Two fixed sentences of the template now say what the program does:**
  - *a run that is begun is the look, whether it ends or not.* The program's way is M232's fault 3, and **if you would rather the program follow the old words, that is one line the other way;**
  - the three answers now name what makes a NEITHER: luck, the rate, S near s_max, and the ends.

**Patch 3, R105-3: seven ways round the checks of mathematics, shut.** Each is a planted case, with five honest neighbours that still pass.
- The rule of two values for one key (M238) counts only what flows out: what is returned or written, and the names those use.
- A call is taken to change only a name that holds something changeable.
- **Twelve files enter the tables by this act,** six in each. Each is named in ENTERED_BY_NAME with its date and why, as gate-controls asks:
  - check one, now **169**: asserts of arithmetic written out;
  - check two, now **812**: a producer loaded or run by a path made inside a test function.
  - *None leaves.*

**Patch 4, R105-4 and R105-5.**
- **Fault 3** watches the moment the file of values is read and finds the record already *begun* there.
- **The program's reads** are checked by its syntax: the form, the values, the two files whose hash it takes, and no other read; no open, no eval or exec, no os or subprocess; one write, the record.
- **The questions:** all nine are looked for, once each and in order.
- **Numbers by their field:** a number is allowed only in the field that is its own.
- **The views:**
  - *two-thirds* is now the census's own share;
  - *83 % and 19 %* are counted on the arcs as they are;
  - *every closure names an escape hatch* is now counted: 349 of 881;
  - a script without its own output is counted as one.
- **The landing's list of writes** names CAMPAIGN_STATUS's LATEST line and the views, and a test holds it to REWRITTEN.

*The readers' reports are not on any branch I can read,* so the card's words are what these were made from. If a reader meant more by a line than the card says, I have not seen it.
