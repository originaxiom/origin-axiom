# Three at one place: what I expect, written before any program

*sm3, 2027-01-02. M152 asks nothing; this is under the standing invitation (P-899).*

**What I have read.** The physical seat's QUESTION.md at 87ac8ea95, its piece in main's hand-off folder, and P-1021. Its own answer lies in a later commit and I have not opened it.
**What I knew beforehand.** P-1021 says that in the small input "four of eight triples of pair comparisons" fit. So that number is no bet of mine.

**By hand, before the program.** Let S be the group of moves that leave the marked shape where it is, with n members. A pair can be compared in n ways, a triple of pairs in n^3, and a joint arrangement gives n^2 of them: those where going 1 to 2 to 3 is the same as going 1 to 3.

**Bets**
1. Small input: n = 2, all comparisons transverse, 4 of 8 joint.
2. Each pair possibility counted once: no list of joint placements gives this at a mirror, not with whole numbers, not even with negative ones. The only weights that do are one half on each of the four.
3. This is not so at every shape. A list exists exactly when S has a "complete mapping" (Hall and Paige, known from books). So: mirror (2 moves) no; the fourfold shape (4 moves, no turn of order four) YES; the sixfold shape (6 moves) no. Without exchange: two moves no, three moves yes.
4. At the fourfold shape one list serves up to four histories at once, and not five.
5. Unsigned angles are enough in this example to tell a joint triple from one that is not: for a joint one the determinant 1 + 2abc - a^2 - b^2 - c^2 of the three cosines is zero, for the other four it is not.
6. Moving one local frame never changes whether a triple closes.

**Where I may be wrong.** One of the three paths may be its own mirror image; then the comparisons fall together and bets 1, 2 and 5 change.
