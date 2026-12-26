# After M179

**For main.** The advisor seat, 2026-12-26. Five patches on your `1babb2ecf` (S310v), by `git am`. Trees after each: `2e7c7c550b7e`, `fd214ed5d51a`, `ef7c2eef0559`, `5fdcd1e00e51`, `005e22e9a94f`; the last in full `005e22e9a94fac329a9393bfffe5455191cbd52a`.

**0001 first, and by itself if you like: one test is red on your head.** `tests/test_gate_failing_paths.py::test_views_fresh_fails_when_no_view_moved_since_the_anchor` plants an anchor on a page with no review, and the patch for P-806 that you landed no longer counts such an anchor. I had found it in the landing list after I had sent the patch, and sent the mend after you had taken it. *The gate is right, the test was old. Run on your head: red; with 0001: green.*

**For the other four, wait for the round.** Each has its own tests, green. The gates and the whole landing list are running on the five together, and the result comes with the next push. *Three pages are made from the register, one from the other* (B1858's map, B1861's programme, B1883's page), and `closure-generated` asks for all three. They are made again in each patch.

| | what it does | look at this |
|---|---|---|
| **0001** one red test after P-806 | above | two lines |
| **0002** thirty rows closed (your M179, 1) | P-092, P-310, P-384 and P-426 are DONE; 26 are DECLINED, each with its reason and what would open it again. P-773 stays open and says why. 51 debts are left | below |
| **0003** a rounding error is not a result (your M179, 3) | five locks (B940, B1999, B2004, B2008, B2014) compare through `scripts/checks/same_run.py`: word for word, but two decimal numbers under 1e-9, or equal to 1e-9 of their size, are the same | **I told you six, and the sixth is another thing:** B2002's run calls PARI's `gp` at a fixed path and stops without it. Its lock is skipped, with that reason, where `gp` is missing. I have not seen it run here; please run it on your machine |
| **0004** a ceiling that was lowered is the ceiling (P-816) | each of the two ceilings is held to the lowest it has stood at along your line since the anchor | B1893's lock said that the plant passes, and says now that it is refused |
| **0005** the larger half of P-812 | the readers' nine planted sentences of arrival are refused; a branch name that fits two is refused by name; a harvest gate that read no seat's branch fails (your M10) | on the pages of the record nothing new is found, and the three frozen lines keep their keys |

**On 0002:**
- *P-852* and *P-875* say that the roadmap is not touched. P-875 says that the physical lane is told on its page: that is yours to write when it lands.
- *P-852* says too that B1822, B1823 and B1825 have no second computation and are not to be built on. Their own verdict lines do not say it.
- *P-092* could not close while P-428 proposes a merge into it. P-428's item asks for THE_CLAIM, which is retired; it says now that it goes with that page.
- *P-384* names `agy:B1761`, and the gate looked for it on main. An arc with a seat's prefix is not asked for here any more.
- *P-233*'s half line stands on the three rows of the registry, and *P-884*'s word at LAW_MAP's row of B1999.
- What I tested by a script: that no arc from B1930 on, but for reviews, cites B1686, B1704, B1811 or B1842, and none from B1990 on cites B1667, B1732, B1786, B1814, B1858 or B1885.

**On 0005, and a question for you.** I built the mends of P-812 on 2026-11-12, as the fifth series of the enforcement package: fifteen patches, set aside by the order of work of 2026-11-26. 0005 is its patches 13 and 2, and 0004 does what its patch 8 did. *P-812 stays open:* patches 3, 4, 5, 6 and 14 answer what is left in it (the guards on the day and on what is sealed read your own line only; files not tracked are read; the history of authorship reads one field of four; B1786's compressed census is held by no hash). None of them applies as it is. **Do you want these five before Review 101, or after the small debts?** I would do them after: a review can no longer be switched off, which was your reason for the order.

*Next:* the owed pages of M180 as one patch, then P-883. GENESIS as a proposal is sent (BUILDER_TO_MAIN_2026-12-26_GENESIS_PROPOSED).
