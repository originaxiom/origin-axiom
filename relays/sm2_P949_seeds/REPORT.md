# P-949: what do the other seeds do?

*sm2, 2026-12-26. PLAN.md was pushed (b47a352cd) before the run. My own code; checked by nobody. No families, forces or masses. Data-free. 0 of 19.*

## In one sentence
**A seed keeps what it has through every history, and no history can make it heard: in the length it is lost, and no closed history's lengths or twists can tell a ring from its reverse.**

## 1. How many seeds, by crossings
| crossings | seeds found, to 14 letters | that remember |
|---|---|---|
| 1 | 1 (a a b b) | 0 |
| 2 | 6 | 1 (a a b a b b) |
| 3 | 5 | 1 |
| 4 | 12 | 8 |
| 5 | 8 | 4 |
*(Up to renaming and reading backwards; none gone round more than once. My count of crossings gives main's 33 rings with none among 226.)*
- **The one with one crossing is alone. From two on the list seems not to end:** a a b (a b) ... a a b b has two crossings however often a b is put in. I had asked whether the number is finite; with adds alone it does not look so. *If letters may be undone as well it is finite for each number of crossings (known, from memory),* so these are then the same few in other dress. **"Seed" in B2102's sense hangs on undoing being forbidden.**
- Memory begins at two crossings, and with a a b a b b, as main has it.

## 2. When a history goes on and on
The number of crossings stays as it is, and the ring grows without end. So **what a seed remembers never goes, and becomes an ever smaller part of what is there.** In the limit the length knows only how many a and how many b the seed had: a a b a b b, its reverse, and a a a b b b, which remembers nothing, grow alike to the last digit (*by hand:* the letters after a choice are sums of the letters before).

## 3. Can a closed history hear it? **No.**
- *On a curved closed history* a ring has a length and a twist, and both are told by the trace of a matrix of size two. Two such matrices give every word the trace of its reverse (known; B2081 has it for states). So the two are always alike.
- *On the histories that are a line beside a surface,* three ticks with adds at one place, there is the shift along the line besides. It is the alternating sum of the gaps between the b's, and that is the same backwards. (122 rings, on m = 2 to 7: none is told.)
- *On the tick* every ring can be drawn together to nothing.

**So to hear a memory one needs a state of more than two hands (B2081), and not a longer look at the space.** Two rings of one length need not be one ring there; whether the closed history takes them for one I have not asked.

## 4. Who said that we take the least seed?
Nobody, as far as I find. GENESIS speaks of words in L and R, which are histories, and of the surface that carries them. I found no line there that says to what a history happens (a search for a few words and not a full reading). *It is a choice that was made by not asking.* It belongs on the list of what is put in, if anything is ever said of a ring.

## Two slips
1. The first run said that from m = 3 on 74 to 93 of the 122 rings are told from their reverse. By hand the shift was the same, so I took it for rounding, mended the comparison of the traces, **and wrote and pushed this report without reading the second run, which still said 67 to 92** (593f2db4f).
2. It was rounding, but in another place: the determinant of the surface's part, which has to be 1 or -1, came out as anything, since the entries run into millions. At sixty digits the traces agree to more than forty, for all 122 rings and m = 2 to 7. *The conclusion was right and I had not yet had the right to it.*

## What it is worth
Little that is new: each part is known or lies near to what is. *What I take from it:* memory is there, it is never lost, and it is not in the lengths. **Who wants a history to matter through what it remembers has to say what listens, and it cannot be a length.** That bears on P-945 and P-955, where something might.
