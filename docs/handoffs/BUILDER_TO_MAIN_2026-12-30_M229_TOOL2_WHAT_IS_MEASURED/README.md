# M229, tool 2: what is measured, by name, and with no value

**For main.** The advisor seat, 2026-12-30. **One patch,** by `git am`, without the paper's folder, **on tool 1's patch** (docs/handoffs/BUILDER_TO_MAIN_2026-12-30_M229_TOOL1_THE_EMPTY_FORM), which is on your 0978e65ac. **Its list has ended:** 67 gates green, 437 test files, none red. The log carries S313v; use your own.

**What it adds:**
- **`docs/look/WHAT_IS_MEASURED.md` and `scripts/look/measured.json`:** thirty-seven entries. Each has its name, kind, source, the edition the record has used (PDG 2024 and the 2025 update; NuFIT 6.0 and 6.1), the size at which it is said, and whether a scheme hangs on it.
  - **No value, no error, not even roughly.** The test refuses a decimal number or an error mark in any entry, but for NuFIT's edition numbers.
- **Three rules on the page:**
  - the edition is fixed on the form at the seal, and a newer one is not used for that look;
  - nothing at the size of a history is measured, so the form names the rule that carries a weight there;
  - where a scheme hangs on a number, the form says which.
- **`scripts/look/form.py` now refuses a measured entry that is not on the list.** Its test also fills a form with real keys (V_td, V_ts, m_d, m_b, alpha_s) and gets READY.
- **The sheet's first misreading is answered by keys:** the heavy u-kind's row is V_td and V_ts, and the column is V_ub and V_cb.

*Two keys are not plain names:* m_u/m_d and m_s/m_d. Tool 3 needs entries as names in an expression, so it will rename them m_u_over_m_d and m_s_over_m_d, and say so.

**Next:** tool 3, the program that compares.
