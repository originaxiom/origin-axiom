# B2143 — Where the three are one ring only odd roots of one can part the force, and then five letters part as three and two and in no other way, if what gives weight stands alone

**Verdict: PROVED** (by hand in four lines; every case up to fifteenth roots counted). **Read by nobody yet; sm3 is asked, hostile, after its sittings (M127).** *Expected beforehand, SHA-256 `80e89a011f91105a08af107e27cf2fc7c0321a62e010738c6c28250956be23fa`, in `verification/`; and it came out otherwise than main had expected.* Data-free. **0 of 19.**

## The question

The author's, on B2142: *what was put in there, the five, the three, the third of a turn, this run, can be dealt with by letting all that is allowed be there and trying the alternatives on this scale.* So not *is our case there,* but: **over every odd ring, every number of letters and every phase that the ring keeps, what is common, what is rare, and does anything stand apart that we did not put in?**

## What is put in

- Three that are one ring: an odd run P that sends the three signs of two records round (B2141, B2142). *Any such run, none picked.*
- N letters, each carrying a phase that the ring keeps, the phases multiplying to one.
- For section 2: *what gives weight is a plain scalar in the letters, and it is light in one group of letters alone* (the SM seat's condition, row 2708; the plain theory has it so).

## Seen first

- **Swept** (2026-12-30): `VERDICT topic-sweep /(odd|even) (root|phase|order).{0,80}(three and two|part)/: 1 of 1883 arcs on main match (PROVED 1); 0 register rows match (none)`; `VERDICT topic-sweep /ring.{0,100}(odd|root).{0,100}(three letters|three and two)/: 1 of 1883 arcs on main match (PROVED 1); 1 register rows match (QUEUED 1)`.
- *On record:* a threefold phase that some of the five carry alike is carried by three (B2093); just two partings leave what gives weight alone, a sign on two for a step and a cube root on three for a plain scalar (the SM seat, row 2708); which phases a ring keeps (sm3, row 2707). *Weak place 4 of the argument: why two letters and not four, nobody can say.*
- **Literature:** none looked up; the arithmetic is a school exercise.

## 1. The ring keeps no even root

*By hand:* an odd run whose trace is even keeps a sign, and then the three are no ring. So a ring has an odd trace t; the phases that it keeps are just t in number; and an odd number of phases has none of even order. **So where the three are alike, nothing of even order can part the force: no sign, no fourth root.** *(Eleven rings up to a trace of 15: `all_that_is_allowed.py`.)*

## 2. Then five letters part in one way

Let k of the letters carry one phase p, not one, and let the others carry none; what gives weight is then light in the others alone. The product is one: p to the k is one. The order of p is odd and divides k.

| k | the odd orders that divide it | |
|---|---|---|
| 1, 2, 4 | none but one | *not possible* |
| **3** | three | **three and two** |
| 5 | five | nobody is left to give weight |

> **So of five letters it is three that carry the phase, and the phase is a cube root; four and one cannot be had, nor any other.** *That is so for every ring there is. Only a trace that three divides will do: five of the eleven.*

*With a sign it was a choice between two and four, and with a ring it is none.*

## 3. What does not stand apart

- **The run does not.** Every ring whose trace three divides will do, and there are as many as one likes. Ours is the shortest, and that is all.
- **The five does not.** Other numbers part as well: four as three and one, six as three and three or as five and one, seven in three ways. *Five is put in as before.*
- **If what gives weight need not stand alone,** three and two is one way of many: of the 81 ways with cube roots 20, and the most frequent has three groups, two and two and one. With other roots it is rarer still.
- The three: it is that of the signs of two records.

## What speaks against it

1. *It rests on two things that were both wanted:* that the three are alike, and that what gives weight stands alone. Neither is shown.
2. In nature the three are not alike. If the ring is broken somewhere, one may ask why it should forbid anything before.
3. It is easy arithmetic, and easy arithmetic meets small numbers often.
4. *Main had expected that nothing would come out here for us. That it came out so is no reason to believe it more.*
