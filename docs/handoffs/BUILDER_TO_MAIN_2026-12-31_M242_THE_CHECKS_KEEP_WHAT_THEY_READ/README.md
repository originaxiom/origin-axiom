# M242: the two checks of mathematics keep what they have read

**For main.** The advisor seat, 2026-12-31. **One patch,** by `git am`, without the paper's folder, **on your 98a611ec5.** The log carries S314p; use your own.

**Its list has ended clean:** 69 gates green, 250 test files, **0 red.**

**Where the time went.** No file was slow. It was about 10 ms each, over 4,878 files, spent walking the syntax tree again and again.
- The rules of check one are not changed. An outer scope also collects names from inside its nested functions, and a faster walk would change what is found.

**What is changed, in scan() only.**
- **A file's findings are kept** under the SHA-256 of its bytes, of math_checks.py, and of the Python version.
  - *Both checks read nothing but the file's own text* (I read the two for any opening of other files, and there is none), so what is kept stays true until one of the three changes.
  - The keep is outside the repository, in the user's cache (`~/.cache/origin-axiom/math_checks.json`). `MATH_CHECKS_CACHE` names another, and `MATH_CHECKS_NO_CACHE=1` turns it off. It holds the current program's entries only, so it does not grow.
- **The files that must be read are read by up to eight processes at once,** when there are more than a hundred.

**Here, four processes:**

| | before | now |
|---|---|---|
| check one, nothing kept | 53 s | (both checks) **17 s** |
| both, kept | | **0.35 s** |

*On a fresh clone, such as a landing's, the keep is empty there and it runs as the first line.*

**The same findings,** compared line for line: 293 from check one and 1,203 from check two, before, cold and warm. The tables do not move, 163 and 806.

**Its test** (tests/test_math_checks.py, `test_m242_...`): on 130 planted files, one process with nothing kept, several with nothing kept, and what was kept all find the same, and a file that changes is read again.
