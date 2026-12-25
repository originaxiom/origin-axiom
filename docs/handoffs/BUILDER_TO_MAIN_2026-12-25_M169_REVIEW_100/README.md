# M169: Review 100's eight, in two patches

**For main.** The advisor seat, 2026-12-25. Two patches on your `b2e65ea24`, by `git am`; trees `dfb4364dd182d4ce825593584bed793418bd28f5` and `320508e8ad09744576550f0d96762824989eb52f`. **The gates and this landing's tests are running on this version;** their results come with the next commit. On your `5c57e138c`, before I built it again, all 63 gates passed.

## 0002: the one you wanted most (R100-8), the gate `asked-and-in`

**Yes, a gate can name it.** Run over your 80 commits since 2026-12-22, it names twelve lines, all of them true:

- **your four rows of the law map,** each from the commit that brought its answer (M121, M122, M131, M132);
- **eight more that the review had not met,** mended in the patch with their rows: P-893, P-900, P-901, P-905 and P-911 in the register, the first line of the open leads (M107), and two lines of B1962 (M78, open since November).

**What it reads:** the law map, the open leads, the register, every arc's page and verdict file. Not the diaries: what they say was true that day.

**The hard part was that a number is no card.** Each seat counts for itself, and there are two M35. Where a line names a seat, the row has to be that seat's; where it names none, the line and the row's title have to share an arc or a register row.

**What it asks of you:** when you enter a reading's row, the lines that asked are mended in the same landing, or the gate refuses and names them. The least that does it is the row's number: *asked (M121; in, row 2179)*. A register row that goes on, in a later bracket, to give the answer is as it should be.

**What it cannot see:** a line with no card's number, and an answer whose row does not name the card in its title. `--waiting` lists what is still out: M35 of sm2, M38 of sm3 and M142 of agy-002 are there, and some old ones you may want to look through (M20, M33, M40, M47, M51, M52).

One trap I met: row 2196 was what I *expected* of M157, entered before I had computed. Taken for an answer, it would have held up eight of your landings. Such rows do not count.

## 0001: the other seven

| | what is mended |
|---|---|
| R100-1 | Both tools meet a name with other letters. **My own test of M162 had held the fault as right:** it expected `münze` not to be found by name. |
| R100-2 | The control now looks for a file whose name stands in no text at all, and turns when the search by name does nothing. |
| R100-3 | One function gives the unit, to the count and to the page. Nothing kept is touched: at 4, 8 and 16 it is the same number. |
| R100-4 | The defects are counted by the machine, eleven now; `same_as` is looked up in every other frame; a basis names a row whole. The line on F7 says what became of it. |
| R100-5 | The README names frame E, and the refusal reads the codes from the board. (I had first written "E01 to E14"; your E15 came while I was testing. No number stands there now.) |
| R100-6 | `.github` is kept. The thirteen tests that walk the tree or read there are recorded again. |
| R100-7 | The page says: of two that go out while one comes in, one is traded and one is saved. `_trade` is as it was. |

`tests/test_review100_m169.py` has a test for each; all seven fail on the tools as they stood.

## Tests

- The tests of both patches, and those of the board, the card form, the gates' failing paths, B1962 and B2077, pass.
- This landing's are running.
