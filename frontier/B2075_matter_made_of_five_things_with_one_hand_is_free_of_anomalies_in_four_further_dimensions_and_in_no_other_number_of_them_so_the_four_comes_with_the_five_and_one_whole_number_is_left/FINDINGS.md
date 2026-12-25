# B2075 — Matter made of five things, all of it with one hand, is free of anomalies in four further dimensions and in no other number of them, if nothing else is there: the four comes with the five, and one whole number is left on the list

**Verdict: PROVED** for its statement, given the rest of B2071's list (exact; by hand, and checked in exact numbers; data-free). Main sealed it on 2026-12-25 at 05:44 (SHA-256 83ab4c4a1dbea2ee364d268a7d278d23100588340183c2b72d356fd25d4a868f, `verification/sealed/`), and agy-exp found the same blind (M109, harvest row 2241; its expectations committed first), with the proof that is given here and with more than main had on what a further field could do.
A hostile reading of the page is asked (M35 to sm2, M142 to agy-002). *Mended by main on the same day, before any was in: that all of matter has one hand is no further choice only once the number four is given. Section 1a leaves two and four, and a line that is on the list already shuts two out.* The question of P-917. No run is picked. **0 of 19.**

![In which numbers of dimensions matter made of so many things is free of anomalies](figures/only-five-picks-one.svg)

## The question

B2071 keeps a list of everything this line puts in, and at its end stand two whole numbers: four further dimensions, and three copies. **Does anything that is on the list already fix the first?**

## What is put in

- From B2071's list: matter has the even half of the exterior algebra of the five for its index, and SU(5) is gauged; there are further dimensions, with lengths, a time and a spin in them; something charged stands; what stands has to be free of anomalies.
- **All of it has one and the same hand there.** That is not a further choice: a closed odd history has one wave of one hand, and every state of matter is that wave (B2071, theorem 1). *(As long as no field runs along the five. That none can is proved in B2071 for four dimensions, so it may not be used here without a word: section 1a.)*
- **Nothing else is there.** This clause is not new. B2071's own theorem, that nothing can run along the five, leans on it as well, since a further field might let more stand. Here it is worked out what it shuts out (section 3).
- *Not put in:* how many further dimensions there are.

## Seen first

- **Swept** (2026-12-25): `VERDICT topic-sweep /number of (further |extra )?dimensions|why four dimensions|four (further |more )?dimensions (only|because)|dimension of space-?time (is|must|has to)/: 0 of 1815 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /free of anomal\w+ in (four|six|eight|D)|anomal\w+ in (six|eight|ten|higher) dimensions|Dobrescu/: 1 of 1815 arcs on main match (PROVED 1); 1 register rows match (DONE 1)` (B1961); `VERDICT topic-sweep /Green.Schwarz/: 0 of 1815 arcs on main match (none); 1 register rows match (QUEUED 1)`.
- **B1961** reads, in the web seat's W27, the clause of Dobrescu and Poppitz (three generations from a large anomaly in six dimensions) as a consistency condition with a hidden choice. There the states do not all have one hand; here they do.
- **Literature** (two searches, 2026-12-25, extracts only; the rest from memory). The parts are well known. That the sixteen of SO(10) are free of anomalies in four dimensions is in the textbooks; the traces of the antisymmetric representations in higher dimensions are in Frampton and Kephart (Phys. Rev. D 28, 1010, 1983); that halves of the exterior algebra of SU(n) are free in four dimensions for every n but three belongs to a class in arXiv:hep-th/0005079; unified theories in six, eight and ten dimensions are gone through in arXiv:hep-ph/0108094, with a further field of forms; three generations from six dimensions are in arXiv:hep-ph/0102010.
  *Nobody was found who turns it round: the five given, and the four asked for.*

## 1. The theorem

Let matter be the even half of the exterior algebra of N things, every state with the same hand in D further dimensions (D even, or there is no hand), and let the group SU(N) of the things be gauged.

**Theorem. For D = 2, 6, 10, ... it is never free of anomalies. For D = 4, 8, 12, ... it always is if N is even; and if N is odd, three or more, just when D is at most 2 N - 6.** So three things fit no number of dimensions, **five fit one, and it is four,** seven fit two, and so on: *five is the only odd number of things that fixes the number of dimensions.*

*Proof (agy-exp's; main had the sum by hand and by machine).* Let the things have the charges x_1, ..., x_N, with sum 0. The sum of e^(charge) over all states of matter is half of the product of (1 + e^x) and half of the product of (1 - e^x), and with the sum of the charges 0 that is

> 2^(N-1) times ( the product of all cosh(x/2), plus or minus the product of all sinh(x/2) ).

The anomaly in D dimensions is the part of degree D/2 + 1 of this, together with gravity's own factor, which has even degrees only. The first product has even degrees only, with all signs alike, so it spoils every D for which D/2 + 1 is even. For D/2 + 1 odd the second is left alone. For even N it has even degrees only, and there is nothing. For odd N it begins with x_1 x_2 ... x_N, in degree N, and has every odd degree from there on: so there is nothing just as long as D/2 + 1 is below N. QED (`verification/the_four.py`, `verification/shorter_proof.py`.)

*By one charge alone, for the five:* over a generation the sum of (6 Y)^m is 6 + 3 (-4)^m + 6^m + 3 2^m + 2 (-3)^m. It is 0 for m = 3, which is D = 4, and for no other m from 2 on.

## 1a. If a field runs along the five (main, added 2026-12-25)

A field T of SU(5) along the run gives different states different hands. That none can stand is B2071's theorem, and it was proved in four dimensions. To use it here would be to let the four in by the back door. So both are left open at once, the number of dimensions and the field.

**Theorem 1a. Let matter be there once, on a closed odd history with an axis of any order or none, and let any field T of SU(5) that goes over the closing run along it. Something charged stands and nothing has an anomaly only in four dimensions with no field, or in two dimensions with one.** *Proof.* Gravity's factor has a part in every even degree, so of the sum over the charges every part of degree D/2 + 1, D/2 - 1, D/2 - 3 and so on has to vanish by itself.
In D = 6, 10, 14, ... the part of degree four is among them, and between the fourth powers of the fifteen charges there is no relation at all: no hand is left. In D = 4, 8, 12, ... the part of degree three is among them, and between the cubes there is one relation, all fifteen hands alike; so they are all 1, T is 1 (B2071), and section 1 leaves four. In D = 2 only the squares are asked, and there are five relations between them. With the signs 1, -1, -1, -1, -1 along the run nothing has an anomaly there, whatever the axis. QED (`verification/with_a_field.py`: the relations; and every field for axes up to six, D up to fourteen.)

**So the five leaves two numbers, two and four,** and it is not an anomaly that shuts out the two. It is a line that is on the list already: there are further dimensions *in which matter has a spin* (B2071, section 3, row 4). In two of them, one of space and one of time, nothing can turn, and so nothing has a spin; a wave goes to the left or to the right, and that is all. Main had not seen that this line does any work here. *Whoever does not hear that in the word spin has to say "not two", and has one choice more.*

*Seen on the way:* with no axis every charged state has a hand under every field, and "something charged stands" says nothing there.

## 2. With the half-turn's forces it is the same

If only the forces are left that cannot tell the half-turn (B2074), nothing changes: the twelve still hold all four charges of SU(5), and an anomaly is told by the charges alone (agy-exp).

## 3. What a further field could do

The clause "nothing else is there" does real work. agy-exp went through it, and main has it again by its own lines (`verification/further_fields.py`).

| further dimensions | with SU(5) whole | with the half-turn's twelve forces |
|---|---|---|
| 2, 6, 10, 14, ... | no field of forms can save it: gravity's own part is no product *(other matter, put in for it, might; Review 100)* | the same |
| **4** | **free, nothing needed** | **free, nothing needed** |
| 8 | no field of forms can: x_1 x_2 x_3 x_4 x_5 is no product of lower invariants | **one field of forms can:** there it is a product, the three's own cubic times the two's own square |
| 12, 16, 20, ... | one field of forms can: x_1 ... x_5 is a factor throughout | the same |

So four is the only number that needs nothing. Whoever lets one field of forms in can have twelve; and with the forces of B2074, eight.

## 4. What it does to the list

**The number four goes out. Fourteen choices are left, and one whole number, the three.** *B2064 had put in three: four, five and three. The five went with the run, whose own level it is (B2065); now the four goes with the five; the three is left.*

Is it a trade? Main has called a trade a saving twice in one night, so: what comes in is nothing that was not used before. That there are further dimensions with a hand stays a choice, as it was. "Nothing else is there" was needed for B2071's own theorem, and it belongs at the head of every list of this kind. *agy-exp counts it as one more: fifteen and one.* Either way a whole number, which could have been anything, is gone. *(On the board it is sixteen and one: that the fields are flat is counted there, S01, and which history, E15, section 4a. And section 1a: the four goes given that matter has a spin in the further dimensions, a line that was there before.)*

## 4a. Which history (main, added 2026-12-25; P-920)

**One thing this line puts in had never been counted: which history it is.** The list is for every closed odd history, and each has the group of its own level (B2065). Whoever speaks of the Standard Model's group has to be on a history whose level is five, and those are five out of endlessly many, of the traces 1, 4 and 6 (B2067). To say so is to put the number five in after all, by another door. (The foundation has a door of its own: SE3 postulates that the ground is the tick, and the tick's level is five. sm3 has the measure for it, that a choice of history is worth as many choices as it takes to name it, M35.)

**With section 1 it can be said without a number.** The levels that closed odd histories have are 1, 5, 13, 17, 25, 29 and on: all their primes are 1 modulo 4. At level one there is no group. At level N, thirteen or more, matter has (N - 3)/2 numbers of further dimensions to choose from, five at the least. **Only on the five histories of level five does what stands leave exactly one, and it is four** (`verification/which_level.py`). So who says *what stands shall leave no choice in the number of further dimensions* has said five and four with one yes.

*A second mark, for whoever puts the four in:* in four dimensions the force of SU(N) gets weaker at short distances, with this matter, only for fewer copies than 11 N / 2^(N - 3). At level five that is up to thirteen copies, at level thirteen not even one, and from there on it is worse. So among the levels of histories only five has a force that does not blow up there (one loop, for SU(N) whole; at distances where the history's own three dimensions are felt the question is another, section 6).

*That is one choice more on the board, E15: sixteen and one.* It is a choice and no reason; nothing says that a history has to leave nothing open. Among the five nothing need be chosen, as far as this list goes: they all do the same. *(With a field along the things the higher levels have more numbers still, never fewer; and on level five two dimensions stand beside the four, section 1a.)*

## 5. The same matter in one sentence (P-918)

The SM seat has said B2071's matter in one breath (harvest row 2236):

> Matter is one field, all of one hand, in the even half of the exterior algebra of the history's three directions and its five places together.

A right-handed state is a left-handed one of the opposite kind, and the opposite of a k-form of the five is a (5 - k)-form. So it is the same field, 128 states, with the same equation, on every closed odd history and with any field of SU(5) on it (agy-002, M139, row 2242; main by hand). It works because the number of places is odd, and because the group leaves the top form alone.

**It saves nothing.** The SM seat had hoped for twelve and had asked others to count. agy-002: "all of one hand" stands where "the hand by the parity" stood, "even in all" where "the even half" stood, and three real directions and five complex places in one algebra are charged, since the equation takes them apart again. Fourteen, or thirteen at the kindest. *It is kept because nobody has said it better.*

## 6. What stands against it

1. That there are further dimensions at all, with a time and a spin, is put in and has no reason here.
2. The clause of section 3.
3. In other theories different states have different hands in six dimensions, and then six can be had. Here they cannot, because the hand is the history's one wave.
4. It does not say why five. That is the own level of the tick and of a few more runs (B2065). For a run whose own level is thirteen five numbers of dimensions would do, from 4 to 20, and matter would have thirteen things.
5. *That two dimensions are not meant hangs on the word spin (section 1a).*
6. A theory with these forces is not complete by itself in more than four dimensions: with the history's own three there are seven, and the forces get strong at short distances. Nothing here speaks to that.

## Not claimed

- That there are four further dimensions; only that, if this matter has a hand in any, there are four. Why there are three copies. Any number of nature.
