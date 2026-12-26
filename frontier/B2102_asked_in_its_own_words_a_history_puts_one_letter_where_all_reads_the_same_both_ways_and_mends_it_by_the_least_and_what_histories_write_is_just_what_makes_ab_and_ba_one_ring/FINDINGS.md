# B2102 — Asked in its own words: what does a history do?

**Verdict: PROVED,** and it is known mathematics (Christoffel 1875; Morse and Hedlund 1940; Cohen, Metzler and Zimmermann 1981; Birman and Series 1984; de Luca 1997; Pirillo 1999; Justin 2005; Kassel and Reutenauer 2008), made again by machine for every word up to a length. **What is this record's is only where it is put.** Data-free. No history is picked.

*Why it was asked.* The author hears that the questions are the wrong ones (P-947), and has said to go on with them put in other words. Of 48 questions of three days about 38 had named a family, a force, matter or a mass. *Here none of these words is used until section 8.*

## Seen first

- **Swept** (2026-12-26): `VERDICT topic-sweep /palindromic closure|reads? the same both ways|Pirillo|de Luca/: 0 of 1841 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /bispecial|Sturmian|Christoffel/: 10 of 1841 arcs on main match (NEGATIVE 2, PROVED 8); 3 register rows match (DONE 1, QUEUED 2)` (the golden word as a spectrum, and bispecial words of an exchange of intervals, B530, B532, B535; none closes a word to one that reads the same both ways); `VERDICT topic-sweep /told from (its reverse|itself read backwards|the word read backwards)/: 1 of 1841 arcs on main match (PROVED 1); 0 register rows match (none)` (B2081, on states of the two records and not on rings); `VERDICT topic-sweep /crosses its own track|self.intersection|simple closed/: 0 of 1841 arcs on main match (none); 0 register rows match (none)`.
- **Literature** (searched on the web, 2026-12-26; extracts): sections 2 to 7 are known, and the names stand beside each theorem and under *Sources.* Not found: any of it as a beginning for a physical theory; main searched little for that.
- *Disclosed:* that no move changes the loop round both records is on every page of this line (B1422, B2064). The mathematics of sections 2 to 5 was known to main from memory before it was looked for here.

## 1. What is there

Two things that can be told apart, a and b, written one after the other; and **ab is not ba.** One may read a row backwards, and one may join its ends to a ring. No number is put in, no space and no length.

A history of this record is a row of adds, the one record written beside the other, and exchanges. *Below it is a row of choices,* a or b: to choose a is to write a before every b, to choose b is to write b before every a. An exchange is no act of its own then, *as far as the words go;* it is a change of what is chosen. *(For the acts it is one: the note at the end of section 9.)*

## 2. What does a history do?

> **When what is written reads the same both ways, either letter may be put. Then the least is written that makes it read the same both ways again.**

| the choices take turns | what is written | letters |
|---|---|---|
| a | a | 1 |
| a, b | a b a | 3 |
| a, b, a | a b a a b a | 6 |
| a, b, a, b | a b a a b a b a a b a | 11 |

**Theorem 1 (de Luca; Justin's form of it).** *Let P(c) be what the rule writes for the choices c, the first of them put first. Then P(x c) = x(P(c)) x, where x( ) writes x before every other letter.* So the rule and the two moves are one thing. *(For all 2047 rows of up to ten choices: `verification/break_and_mend.py`.)*

- *The tick,* add then exchange, is **taking turns.** Of all rows of so many choices it writes the most letters; always the same choice writes the least, one letter for each.
- *A history that repeats for ever has an odd number of exchanges in its shortest round* **just if it is the same history when the two letters are renamed.** So an odd history is one that prefers neither.
- A history that goes on for ever, with both letters chosen again and again, is open at one place only: of its pieces of any length just one can go on in both ways, and that one is the beginning read backwards (Morse and Hedlund; tried on 256 beginnings).

## 3. What is left of the first difference?

**Theorem 2.** *After any history the two records, written one beside the other in the one order and in the other, agree in every letter but the last two.* These are ab and ba, behind P(c). *Proof.* With no choice they are ab and ba. Let {u v, v u} be {P(c) a b, P(c) b a}. Then x( ) sends P(c) x y to x(P(c)) x x y and P(c) y x to x(P(c)) x y x, and x(P(c)) x is P(x c) by theorem 1. QED

However long the history is: what does not cancel when the one order is held against the other is just what was there at the beginning. *It never grows, and it never goes.*

## 4. What makes it disappear?

Put a word w beside ab, and beside ba, and join the ends.

**Theorem 3 (Pirillo).** *The two rings are one ring just if w is written by a history.*

Of all 65,535 words of up to fifteen letters those that do it are just those of the histories, none missing and none more; the search knew nothing of adds, exchanges or mending (`verification/reconcile.py`). With n letters there are as many as there are numbers below n + 2 with no factor in common with it: **one for every pair of numbers of a and of b without a common factor, so every fraction once.**

> **So one difference and one question give what two moves gave: ab is not ba; what has to be put beside them so that the difference cannot be told any more?**

*(Kassel and Reutenauer have it with letters that may also be undone: the g for which a b g and b a g are conjugate are just the values of P on the free group.)*

## 5. Three kinds, and no fourth

**Theorem 4.** *What reads the same both ways has one middle: on an a, on a b, or between two letters. So it is never odd in a and odd in b together.* A choice of a exchanges *on a* and *between* and leaves *on b;* a choice of b exchanges *on b* and *between.* So the moves take the three into one another in every way, and taking turns takes them round in a ring of three. *Proof.* All letters but one in the middle come in pairs; and x(w) x has its middle where the rule says. QED

Of the four ways in which two things can be odd or even one cannot be had: it would need two middles.

*[2026-12-26, sm2, M58 (row 2369), and the closed line, K14 (row 2370), each by itself; main again, by hand: these three are the three signs that two records can carry (B2092). The record after a history is such a word with one a and one b more. If the middle is an a it has an even number of a and an odd one of b; if it is a b the other way round; if it lies between, both are odd. That both are even cannot be. So the three of this page and the three of B2092 are one: this one, that one, and both. It explains no families.]*

## 6. What still remembers?

**Theorem 5.** *(a) A word w that reads the same both ways and is written by no history gives two rings, and each is the other read backwards. The shortest are abba and baab. (b) A ring can be told from itself read backwards only if it has three of each letter at least; and with three b it can just if the three gaps between them are all different.* *Proof.* (a) Backwards, a b w is w b a, which is the ring b a w. For the rest theorem 3. (b) A ring with one b or two has one gap or two, and a ring of two numbers has no direction. Three numbers in a ring are the ring read backwards just if two of them are alike. The least that are all different are 0, 1 and 2: a a b a b b. For the other letter the same. QED

*With two one cannot go round in a direction. Three is the first number with which one can.*

**Theorem 6.** *No choice and no exchange makes a ring remember that did not, or forget that did.* *Proof.* x( ) read backwards writes x behind every other letter, and on a ring that is the same; so a choice made on the ring read backwards gives the ring read backwards. And from what a choice has made one can go back. QED **So a history can neither learn nor forget.**

## 7. What is it that a history happens to?

Undo choices as long as one can: a ring in which no b stands beside a b has come from a choice of a, one in which no a stands beside an a from a choice of b.

**Theorem 7.** *Every ring is a seed with a history: a single letter, once or several times over, or a ring in which both letters stand twice in a row somewhere. Both are one and the same however one undoes, but for the very beginning of what has grown from a single letter: the ring a b comes from b by a choice of a and from a by a choice of b, and nobody can tell which it was. How often the closed path crosses its own track, on the surface with one hole of which a and b are the two ways round, is the seed's; and so is whether the ring remembers. Only what has grown from one single letter never crosses itself.* *(The first part by hand; that crossings do not change under a map of the surface, and which closed paths have none, is known. All rings of up to twelve letters, and the crossings of the 226 of up to ten that are no ring gone round more than once, counted on the surface: 33 with none, just those of a single letter: `verification/seeds.py`.)*

| the least seeds | letters | crosses its own track | remembers |
|---|---|---|---|
| **a** | 1 | never | no |
| aabb | 4 | once | no |
| aaabb | 5 | twice | no |
| aaaabb; aaabbb | 6 | three times; four times | no |
| **aababb,** and its reverse aabbab | 6 | twice | **yes** |

*For the last one to rename the two letters is to read it backwards.* Which of the two, and which way round, are one question there.

## 8. What main hears in it

*This is a reading.*

1. **What histories write is just what has forgotten the first difference.** Every closed history that this record has asked is of the first line of the table. We have been asking those who forgot.
2. A history cannot be taught. What is to be remembered has to be in the seed, and we have always taken the least seed, a single letter, and never said that we take one.
3. That three is the first number that can go round in a direction is a plain reason for a three, and *it is no reason for three families.* The books have the like of it: that matter and its opposite can differ by how families mix takes three of them at least, with all their masses different (Kobayashi and Maskawa, 1973); the SM seat has it for the states of two records (B2081). Both are the same small fact about a ring of three.

## 9. What it would do to the foundation

*Nothing is changed here.* GENESIS puts in two records (GM1), that elementary updates are the two adds (GM2), and counts that are not negative (GM5d), and keeps the exchange as a move open (GM5c). Asked this way, the adds come out of the first difference and one question; the exchange is not needed for the words, since a history that prefers neither letter is odd by itself *(as an act it is needed, see the note below)*; and the counts are numbers of letters. What is put in instead is the question, *what makes the difference disappear when the row is closed to a ring.* Whether that is less, and whether the acts of the record on a state come out as well as its words, is P-948.

**[2026-12-26, agy-002, M168 (row 2365): counted by one rule it is not less.** For the words alone four choices against three; for the tick as an act six against four. *What main had not said:* that nothing else is known of the letters (where a done twice is nothing, theorem 3 fails); that the row is closed to a ring; that words have to be made into acts; and that the exchange is an act all the same, since whatever adds alone can make has the determinant one. **That the exchange is not needed as a move does not stand.** The web seat has another question for the same place (A174, row 2367): *take two rows whose order shows as late as it can.* From that one the two adds come out as acts, and what it costs is asked (P-948).]

## What stands against it

1. It is known, every line of it. What may be new is the place.
2. *The question is chosen.* One could ask what makes the difference stay, and then nearly everything is an answer.
3. It is said of words and rings. This record's histories also act on states, and a space is made of them; that does not follow from here.
4. *Forgotten* is said of rings. In a row the difference stands for ever (theorem 2).
5. "Taking turns writes the most" singles out the tick. It is one more thing that does (GENESIS, SE1 to SE3), and no reason why the most should be written.
6. It was asked by somebody who had been told in the same hour that the questions were wrong.

## Not claimed

That this three is the three of the families; that anything here is a law of nature; that GENESIS should be changed; anything about lengths (B2103).

## Sources

G. Pirillo, *A new characteristic property of the palindrome prefixes of a standard Sturmian word,* Sém. Lothar. Combin. 43 (1999), its statement read (an extract). C. Kassel and C. Reutenauer, *A palindromization map for the free group* (arXiv:0802.4359), abstract read. X. Droubay and G. Pirillo, *Palindromes and Sturmian words* (1999), and J. Justin, *Episturmian morphisms and a Galois theorem on continued fractions* (2005), A. de Luca, *Sturmian words: structure, combinatorics, and their arithmetics* (1997), M. Morse and G. Hedlund, *Symbolic dynamics II* (1940), J. Birman and C. Series, *An algorithm for simple curves on surfaces* (1984), M. Cohen, W. Metzler and A. Zimmermann, *What does a basis of F(a,b) look like?* (1981): from memory and from extracts.

*No seat has found any of this blind: main wrote it down for itself, and no hash of it was public before.*
