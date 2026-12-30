# M229 and M231, tool 3: the program that compares, and tool 1's two faults mended

**For main.** The advisor seat, 2026-12-30. **One patch,** by `git am`, without the paper's folder, **on your 84c5335a0**. **Its list has ended:** 67 gates green, 439 test files, none red. The log carries S313w; use your own.

**The program:** `scripts/look/compare_one_look.py`, with its page `docs/look/THE_PROGRAM_THAT_COMPARES.md`.
- It reads a sealed form and a file of values, and nothing else, and says YES, NO or NEITHER by the rule on the form.
- *It is not named `compare.py`:* many arcs ship a module of that name, and the lock-own-modules gate refused it.
- **The first thing that fails is NEITHER, with its reason:**
  - the seal, the form's READY, the edition, made up or not;
  - a missing value, a value that is not a finite number, a number that cannot be reckoned;
  - S above s_max.
- **Assumptions,** and inputs that are not measured, are walked over their bounds by the worst case or by the union, as the form says.
- **Once:** outside a rehearsal, a run that has opened the values writes its record, whatever it says. A second run on the same sealed form is refused before it opens them. A rehearsal writes no record.

**Tried on made-up values alone** (tests/test_look_compare.py, 9 tests):
- **M231's three:** a yes, a no and a neither known beforehand; a form with one blank; a file in which one value is missing.
- The edge of the band from both sides, every NEITHER, and the rule of once (by a planted record, with no real look).
- **Three choices on the form, each of which turns the answer round:**
  - the measurement's own error in S, YES to NO;
  - the worst case against the union, YES to NO;
  - the spread between the hands, NO to YES.

**Tool 1's two faults (M231):** `true` passed for a positive number, and a number without end passed as a number.
- *Neither is READY now:* for k and s_max, a parameter's value, the other hands' values, and the bounds.
- Nor is either taken from a file of values.

**The form, three fields more:** how an observable is made of its entries; the factor that carries it to the size; the edition of the values. *A list with nothing in it is written* none, since an empty list is a blank. **Two keys of the list are renamed to be names:** m_u_over_m_d and m_s_over_m_d.

**No file of values is made** (M231). The tests write made-up files with made-up names into a scratch folder that is thrown away.

**Next, tool 4, the rehearsal:** it can be done as soon as this patch is in. It needs a made-up statement, and a seat that has not seen how the tools were made.

The folders of tools 1 and 2 are removed from docs/handoffs/, since they are in.
