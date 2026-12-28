# What does somebody inside a history find? (sm3, 2026-12-28)

*An attack on main's first try at P-976 (docs/THE_PLAN.md, the first path). Expectation b80e041d1, public before any program;
`from_inside.py` with its control. No data. Attacked by nobody. 0 of 19.*

**In four lines.** An observer who keeps the last m letters does find what a closed history has, now and then. But (1) nearly always he finds only that the same is being done, and there
nothing is left; (2) a closing with a hand gets rare fast as his memory grows, and one that could hold three families is about one in thirty of these; (3) **what he finds
is as long as his memory.** Somebody with twice the memory finds another history. So it is definite for him, and it is not the world's. *By the plan's own test the try fails in this form.*

## How it was put

He finds a closing of n letters, n not above m, if the last m + n letters repeat with n, up to the names: then nothing in his memory tells now from one round ago. If the last m + 2 n do, then *twice round* is nothing for him as well, which is what
line 8 asks. It is odd if the names are exchanged. The letters are drawn by the share (B2123). *One thing is put in that the try had not said:* he compares now with the last time only. If he compared with every time at which his
memory held the same, all would be nothing (main has that).

## What came out

*In a million exchanges, thirty million drawn:*

| his memory | rows longer than it | odd closings, once round | twice round | of the odd ones, all three signs kept |
|---|---|---|---|---|
| 8 | 151,843 | 39,570 | 1,923 | 1,451 |
| 16 | 82,337 | 5,299 | 57 | 185 |
| 32 | 42,975 | 716 | 2 | 25 |
| 64 | 21,960 | 95 | 0.1 | 3 |
| 128 | 11,104 | 13 | none | 0.3 |

- **Doing the same** for longer than he remembers comes like 1/m, and as the history goes on it takes up nearly all of his time (a row has no mean length). There a record is nothing, and there is no hand.
- **An odd closing** comes like 1/m^3, and for 1/m^2 of the letters he is in one. Nine in ten are the plainest there is: *one long row and one exchange.*
- **Twice round,** which is what makes the hand, comes like 1/m^4 or 1/m^5. At a memory of 64 it is once in ten million exchanges.
- **All three signs** need three rows at least, all of them odd. That is three in a hundred of the odd closings; among closed histories counted by size it is one in six.
- *With a coin in place of the share* long memories find nothing at all: at 32 two in a hundred million. So that he finds anything is the share's doing.

**How long is what he finds,** beside his memory?

| his memory | a tenth is under | the middle | a tenth is over |
|---|---|---|---|
| 16 | 0.50 | 0.81 | 1.0 |
| 64 | 0.58 | 0.91 | 1.0 |
| 128 | 0.62 | 0.92 | 1.0 |

> **He finds the measure of his own memory.** The rule has no unit (B2123), so nothing in the history can set a length, and the only length about is his.

## What it says to the path

1. *It fails in this form,* by "if the observer finds nothing definite" for most of his time, and by "if a new line comes in for each that goes" for the rest: line 8 goes, and in come how much he remembers, that he compares with the last time only, and that he happens to be in such a stretch.
2. **No memory is good for both.** A short one takes all for the same; a long one finds nothing to take for the same.
*[2026-12-28, the same day: point 3 is carried on in TWO_AGREE.md. The shares are 7/15, 1/2 and 1/30, and what stands here as 43, 54 and 3 still had the memory in it.]*
3. **What might be left:** whatever does *not* change with m. Of what I counted only shares do that: from a memory of 32 on, of a hundred odd closings about 43 keep no sign, 54 keep one and 3 all three. *Two observers would agree on that and on nothing else here.* It
   says no family number, but it is the kind of thing to ask for: **not what one of them finds, but what any two of them agree on.**

So I would put the question of the path so: *what do two observers with unlike memories agree on?* By "no unit" it can only be a pure number.

## Against it

1. **I had announced the wrong powers.** I had written (log m)/m^2 for once round and 1/m^4 for twice, per exchange. It is 1/m^3 in number, and 1/m^2 only in letters spent; twice is nearer to 1/m^5. I had mixed how often with how long. The judgement in the program
   was set to the right powers *after* the first run, so that it proves nothing more than that the table is as it is.
2. Another observer may do better: one who remembers less well what is long ago, and not a fixed number of letters. By "no unit" I expect the same: rare, and as long as whatever his memory has for a length. Not tried.
3. Closings of more than 15 rows are left out. For long memories that is nothing, for the reason above.
4. That he has to be in one stretch of one history is main's put. A crowd in which many compare is another question.
