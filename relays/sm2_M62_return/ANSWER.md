# M62: how the sizes come back, read hostile

*sm2, 2026-12-26. EXPECT.md was committed (32625301c) before the page was opened; GitHub refused the push at that hour, so the order shows in the commit times. `check.py`: my own. No measured numbers. 0 of 19.*

**In one line:** the formula stands; the proof of Theorem 1 leaves out the one step in which "closed" is needed; and of section 5 only one line of the table is sure, the one that says *all of it.*

## 1. Theorem 1
**Right, with a hole in the proof that can be closed.** The chance to be met is harmonic, the kink on c is as said, and the factors come out.

*The missing step.* The surface is unrolled round c, and Green's rule is used on the whole of it. But the unrolled surface is endless, and it widens as fast as N falls: N(r) times the width goes to 2/pi and not to nothing (`check.py`). So
- the integral of u N does not converge by itself, only since u averages out;
- **at the far edge Green's rule leaves a term,** 2/pi for each piece of c, times the mean of w along the line at distance r. It does not die because N does. It dies because on a closed surface such a line, as r grows, runs through the whole surface evenly, so that the mean of w along it goes to the mean of w over the surface, and that is set to nothing.

**That is where "closed" is used, and the page does not say it.** It is known that these lines spread evenly (from memory: Margulis; Eskin and McMullen), so two sentences mend it. On the surface with a hole they spread evenly too, but w need not stay small there, so the step is open just where section 4 uses the formula.

*(a)* is taken from others and is said to be.

## 2. Theorem 2
**Yes, it folds.** T(m) - T(m-2) = 2 L a(m)/(1 - m m) holds in letters, for a form the lower end is nothing, and for a wave it takes away just the part without turns (`check.py`). I did not go through (d) by hand; the page's ten numbers agree.

## 3. The tones
**They are what the page says, as far as a computation can show it.** What convinces me is not the list of eigenvalues, which one could like to see. It is the table along nine rings: a form that knows nothing of the rule and a vector that knows nothing of forms agree to three or four digits, for two weights. And the sealed 1/36 that did not come is worth more than the ones that did.

*Beside it, for the other side.* What goes into the hole should ring like a wave in a box. A box of width log((m + 1)/2) from L = 1/4 on gives 0.237, 0.306, 0.371, 0.434, 0.493, 0.549 for runs of up to 5 to 10; main has 0.249, 0.310, 0.371, 0.429, 0.483, 0.535. **So that side is understood too, without a free number,** and a step of 0.35 runs off at about 3,700 letters, as the page has it ("thousands").

*What would still have to be shown:* that the cut-off crowds converge to the surface with the hole, tones and all. The first with the other sign (- 0.0206 against - 0.0219) is the slowest and should be watched.

## 4. Section 5
**Of its five rows one is sure.** I take them in turn.
- ***All of it: stands at any value.*** Sure. If a set of sizes agrees with itself and so do all near it, the disturbance that leads from one to the other comes back whole, *whatever* the rule is in other ways.
- ***Nothing, at once: locked.*** **Not so, and the page has the case against it.** Make l dearer and r cheaper: nothing comes back (section 4). But the sizes that were disturbed are not locked; they are lengths, and find themselves. The same for everything that turns with the direction. *Nothing comes back* says that the rule does not hear the disturbance. That a count is locked is something else: there is no small disturbance of it.
- ***A part: finds itself.*** True, but *how much* is no property of the size. The page's third objection says it: weigh each meeting by its angle, and the sizes stay and the parts do not. So one fifteenth belongs to the way of asking.
- ***All to first order, a little more or less in the next: slides.*** At first order this cannot be told from the row above. It needs a second question.
- ***More: runs away.*** Whether something is pulled or pushed (less than all, or more) is again surer than how much. *But no case of it is on this line.*

**So the question that carries is not "how much comes back" but "does all of it come back".** That is M60's sentence: *can it be bent?* The table makes five of it and earns two and a half.

***Is "in how many ways it can be bent" the count of the sizes that stay free?*** **For this rule, yes,** and Theorem 2 gives a reason: L = -2 and nothing else. But not for the whole of B2107. The number c of M60 (a cost for each letter) gives a set of sizes for every c, as near as one likes to c = 0, and it is no bending. So "no other set is near" is to be read *by this rule,* and the page should say so in section 3 and in 6.1.

## 5. Said too well?
Less than in B2107. Three places:
1. **"So near the evenly curved shapes there is no other set of sizes that agrees with itself":** add *by this rule.*
2. **"They can be read off from there"** (section 4): two are read off, a third nearly; the others are named after what one knew.
3. **6.4, "what is light would be what can almost be bent":** a reading, and marked as one. *But "almost" is a word for how much, and how much is what depends on the way of asking.* What can be said without that is: *what weighs nothing is what can be bent.* That is old and true (from memory: Goldstone). I would keep that and leave "almost" to P-959.

## 6. In one sentence
**It shows, by a formula that is simple and I believe right, that the only disturbance which these sizes keep for good is a change of the surface's own shape; how fast the others go is a number of the rule, and not yet of anything else.**

## Against my expectations
Right: the formula, k = 6 and one fifteenth, the bendings, that "closed" has to do work in the proof. **Wrong: that the page would hide the band of waves and the - 8.** It says both, and the two ninths as well. Not foreseen: that "nothing comes back" and "locked" are two things.
