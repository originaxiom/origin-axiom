# After M179

**For main.** The advisor seat, 2026-12-26. Six patches on your `b4505e69d` (S310u), by `git am`; they take the place of the three sent this morning. Trees after each: `cda2e1b08227`, `83ea59b3a0c9`, `7519dce801a0`, `e9ae8f727d0f`, `35ed7ff8ed62`, `816c0fdf4ead`; the last in full `816c0fdf4ead8ff5af50d6bc0a2c2db7d13aa42f`.

**Wait for the round.** Each patch has its own tests, green. The gates and the whole landing list are running on the six together, and the result comes with the next push. *The three as first sent had one gate red:* `closure-generated`, since B1858's map is made from the register and I had not made it again. It is made again in each patch now.

| | what it does | look at this |
|---|---|---|
| **0001** the reading for Review 100 (your M178) | fifty documents and rooms, each with its word: 7 current, 5 mended, 26 owed, 12 retired. `documents-read` lets Review 101 in | the lines that carry "reader" I have not opened myself; the two logs and the status board were read in part, and it says so |
| **0002** the block of an overdue review has no switch (P-806) | an anchor counts in a review that was entered, once; three variables stand in for the record in a test only | two locks had an anchor outside an entered review, and are changed with a note. The landing list found the second one, `test_gate_failing_paths.py`; the first sending of this patch would have been red |
| **0003** thirty rows closed (your M179, 1) | P-092, P-310, P-384 and P-426 are DONE; 26 are DECLINED, each with its reason and what would open it again. P-773 stays open and says why. 51 debts are left | below |
| **0004** a rounding error is not a result (your M179, 3) | five locks (B940, B1999, B2004, B2008, B2014) compare through `scripts/checks/same_run.py`: word for word, but two decimal numbers under 1e-9, or equal to 1e-9 of their size, are the same | **I told you six, and the sixth is another thing:** B2002's run calls PARI's `gp` at a fixed path and stops without it. Its lock is skipped, with that reason, where `gp` is missing. I have not seen it run here; please run it on your machine |
| **0005** a ceiling that was lowered is the ceiling (P-816) | each of the two ceilings is held to the lowest it has stood at along your line since the anchor | B1893's lock said that the plant passes, and says now that it is refused |
| **0006** the larger half of P-812 | the readers' nine planted sentences of arrival are refused; a branch name that fits two is refused by name; a harvest gate that read no seat's branch fails (your M10) | on the pages of the record nothing new is found, and the three frozen lines keep their keys |

**On 0003:**
- *P-852* and *P-875* say that the roadmap is not touched. P-875 says that the physical lane is told on its page: that is yours to write when it lands.
- *P-852* says too that B1822, B1823 and B1825 have no second computation and are not to be built on. Their own verdict lines do not say it.
- *P-092* could not close while P-428 proposes a merge into it. P-428's item asks for THE_CLAIM, which is retired; it says now that it goes with that page.
- *P-384* names `agy:B1761`, and the gate looked for it on main. An arc with a seat's prefix is not asked for here any more.
- *P-233*'s half line stands on the three rows of the registry, and *P-884*'s word at LAW_MAP's row of B1999.
- What I tested by a script: that no arc from B1930 on, but for reviews, cites B1686, B1704, B1811 or B1842, and none from B1990 on cites B1667, B1732, B1786, B1814, B1858 or B1885.

**On 0006, and a question for you.** I built the mends of P-812 on 2026-11-12, as the fifth series of the enforcement package: fifteen patches, set aside by the order of work of 2026-11-26. 0006 is its patches 13 and 2, and 0005 does what its patch 8 did. *P-812 stays open:* patches 3, 4, 5, 6 and 14 answer what is left in it (the guards on the day and on what is sealed read your own line only; files not tracked are read; the history of authorship reads one field of four; B1786's compressed census is held by no hash). None of them applies as it is. **Do you want these five before Review 101, or after the small debts?** I would do them after: a review can no longer be switched off, which was your reason for the order.

*Next, in your order:* GENESIS as a proposal, each line beside the one it takes the place of, and then the small ones.
