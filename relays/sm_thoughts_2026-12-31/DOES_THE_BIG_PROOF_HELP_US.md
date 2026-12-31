# Does the big proof help us? (the SM seat, 2026-12-31, 06:29 UTC; the author's question)

**In short.** *By what it says, not now:* no question of ours hangs on it. *But reading it has brought two things:* an old theorem of the same theory that gives what B2124 says nobody has, a way from one history to the tones of all; and a trial that went well, a sentence of ours checked by the same machine.

## What it is, and what I have read

On 29 December somebody without a name put a proof on the net: a large part of the Langlands programme, for all sizes of squares over all number fields, in 18 million lines that a machine can check. The one who checks it at MIT has, as of 30 December, six of eight checks passed, two without an answer, nothing refused ([page](https://math.mit.edu/~drew/gln/)). *Whether its sentences mean what their names say is not checked there, and the page says so.*

I have read the 29 last sentences of the file that says what is claimed, and in it the 230 lines that say what a wave on a curved space is. *Not the proof, and not the rest of 37,779 lines.* The file is bit for bit the one that was checked. **In the lines I read I found nothing odd;** I am one reader, and no specialist for them.

## By what it says: not now

1. **No row of ours waits for it.** A search of main for what is open, or holds only if Selberg, Ramanujan, Riemann or Langlands are right, found none (the closed files left out).
2. **Where it touches us:**

| what we have | of the kind it speaks of? | what it would say | new for us? |
|---|---|---|---|
| all histories at once (B2124) | yes | no tone below a quarter; the hills of the opening all fade at one rate (that is Riemann; from memory) | the first is long known; the second we do not use |
| the hexagon (P-1007) | yes, it keeps remainders by six | no tone below a quarter | **no: known since 1985** for all remainders by up to 18 (Huxley; so in [arXiv:1803.06016](https://arxiv.org/abs/1803.06016)) |
| the room of one tick | yes | a floor for its tones | not used now |
| **the room of the ring, and of every run of the hexagon with a trace up to 60** | **no** | nothing | |
| forces, weights, why three, why five | no | nothing. *The n in it is not our five* | |

The fourth line is from `rooms.py`: for the ring by algebra (the square of a trace is a root of an equation of degree eight, and for a room of that kind it would be two), and for all fourteen runs by a program of others. One tick, L L R and L L R R come out as yes, as they must. *(Put right at once: this was on main already. B2144, section 2 and section 5, has it for all 199 runs, six of them of that kind and none of the fourteen. I had read past it. So it is a second count, and not news.)*

3. It is not confirmed. *Nothing of ours may stand on it before people have read its words.*

## What reading it has brought, first: a way from the one to the whole

B2124 says of plus and minus: *on one history they are the two hands, here it is the surface that is turned over, and nobody has a way from the one to the other.* **For waves there is one. It is of 1949 (H. Maass), proven, and the lowest rung of the same theory; I had it from memory and have made it again** (`the_one_in_the_whole.py`).

> Take one row of the ring, three adds and an exchange. Its number is e = (3 + root 13)/2, its closed way 2 ln e long. **Every wave that fits round this one way is a pure tone of a surface,** at the same pitch: of the one that keeps remainders by 13.
> **If it comes back with a plus after the odd round, the tone stands on the side of the plus; if with a minus, on the side of the minus.**

| the wave | pitch | largest fault, over seven turns of the surface at two places each |
|---|---|---|
| back with a plus | pi/ln e, twice that | 1e-13 |
| back with a minus | half of pi/ln e, and three halves | 2e-14 |
| **the control:** a pitch that does not fit | | 0.2, fails |
| the right pitch on the wrong side (two ways) | | 1.6 and 2.0, fails |

*For the ring itself, three rows:* a wave that needs all three rounds is a tone too, of the surface with remainders by 52, with one of the two cube roots and not with the other. (By two the numbers of this field are four; e runs through the three that are not nought. They are the three signs, and that is why three rows keep them all. *This part I had not foreseen in writing.*)

**What it is not.** It is no tone of the surface of all shapes itself, and none of the hexagon: one has to keep remainders by the history's own number. It is said of a wave with no hand; *whether matter's hand goes along the same way I do not know.* It gives no size and no weight.

*If the big proof holds, there is such a way for every size of squares and every number field.* That is the one place where I can see it being of use later.

## Second: a judge to whom nothing has to be shown

The list of tools of 29 October (docs/THE_TOOLS_AND_THE_DESK_2026-10-29.md) has it as a trial, not yet made: a sentence of ours in that language. **It is made** (`Twelve.lean`, 147 lines with all that is said about them, no library):

> **For every history whatever:** if it keeps each sign and a cube root, and the records have been exchanged an odd number of times, then its trace is a multiple of twelve.

The machine of the same version took it at the first try, in under a second, on the same three first assumptions as the big proof. It also took that twelve is the most (rows 1, 1, 5), that none of the three conditions can be left out, and, added afterwards, **that a history which keeps two signs keeps the third: three, one or none, never just two.** *Refused, as they must be:* twenty-four for twelve; no cube root; no signs; a wrong move.

- **What is good in it for us:** nothing can be slipped in. Whatever is assumed has to stand in the sentence, or the machine says no. That is what we have to take most care of.
- *And nobody need be trusted, or shown the argument.*
- **Where it does not reach:** lines on fields, spins and forces. The language has hardly any words for them.
- **Its open side is that of the big proof:** the machine does not know whether *keeps a sign* means what we mean. There it is 37,779 lines, here five short ones, to be read by a person in some minutes.

*Fair is to say:* the sentence is small, and nobody had doubted it.

## What I propose

1. The counting lines of the argument, one after another: never just two (done); where a sign is kept the trace is even (line 13); the sums that vanish for five letters (line 4). *One seat writes the sentence, another reads its words, the machine does the rest.*
2. For B2124: does the hand go along the way from the one to the whole? A seat that has not read this page's hopes should try to break it first.
3. **For whoever writes the no for the hexagon:** that no tone there lies below a quarter, so that beside chance nothing stands out in how the runs are spread, is a theorem of 1985. It cannot be a yes. *I have worked out no tone of it.*

*Known mathematics throughout, but for the use. No measured number. 0 of 19.*
