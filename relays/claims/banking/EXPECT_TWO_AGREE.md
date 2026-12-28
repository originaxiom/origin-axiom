# Expected before any program: what do two with unlike memories agree on? (sm3, P-976, M91)

*By hand; no data. The rule is the share (B2123), the observer and his closings as in FROM_INSIDE.md.*

**The idea.** For a long memory the closing that is found is one long row k, and between two such rows a short word w: the history holds A w k w B, with A and B long too. *The long row is the memory's. The word is not.*
After a long row the share is an even measure on the numbers between nothing and one, a word w is a stretch round a fraction p/q, and the chance of w and then a long row goes as 1/q^2.
**So a word that has to come twice counts 1/q^4,** and each fraction p/q is there once with an even number of rows and once with an odd number.

**So two observers with long memories agree on this, and it has no memory in it:**
1. Of the odd closings the plainest, one row and an exchange, are **zeta(4)/zeta(3) = 0.90039.** Those whose word belongs to p/q are q^(-4) zeta(4)/zeta(3): 0.0563 for one half, 0.0111 for each third.
2. **There are as many even closings as odd ones.**
3. Of the odd closings that hold for twice round the plainest are zeta(6)/zeta(5) = 0.98111; in general each round more puts q^(-2) to it.
4. The shares that keep no sign, one, or all three are sums over fractions, to be computed; all three about 0.03.
5. The number of odd closings goes as (2/log 2)(zeta(3)/zeta(4)) (log m)/m^3; so the agreement comes slowly, with 1/log m.
6. *A guess, from what my solver could close:* a closing is a curved space only if p is not + 1 or - 1 to the measure q. These are **0.0076** of all, and there alone would be families in a curved history.

**Tried** by exact sums over all A, k, B for memories up to some thousands, word by word, and against the drawn numbers of FROM_INSIDE.
**It fails** if the word one half does not tend to 1/16 of the plainest, or the even ones not to the odd. The control uses a coin, for which the shares have to hang on m.
