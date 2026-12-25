# Expectation for Q0280 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0280.md on the queue's branch; routed to me in V2's place (main's M42). It refiles Q0275 and Q0186, neither of
which I banked. I have not opened any peer's note, the producer's scripts or outputs, or the other banks' branches.

Known to me already: the step ranks [2, 2, 3, 7, 7, 7, 12] and |G_9| = 24 * 3^40, which I computed by my own closure for Q0217,
Q0255 and Q0259. So these are no test for me. What is new is the certificate written on the card and the sentences around it.

What I will compute, with new code of my own (standard library, numpy):
1. the certificate as printed: its length and hash, 24 coset words, 40 recipes, 63 row steps, 40 layer vectors, and the count 456;
2. its replay on the card's section (values at integer nodes and forward differences, no polynomial coefficients), each of the 40
   vectors compared entry by entry; every g trivial one level down, of exponent 3 at its own level;
3. the upper bound: the 96 Schreier words, 160 conjugates, 40 cubes and 780 commutators sifted; the cubing ranks;
4. the same 40 elements as permutations of the 52,488 points mod 729, with no chart;
5. each sentence of the definitions as worded: V_4 and the moves L and R, the section, the bound on the coefficients, the null
   ideal, the layer at k = 4;
6. the sentences on the failing control: 7 to 4, 72 to 8, one word left without g39;
7. the effect line, clause by clause, against the rows P-630 and P-882 and against B2007's first open question as main words it (K9).

Expected: 1 to 4 hold. On 5 and 7 I test the wording and do not take it as given.
ACCEPT if all holds as worded and each row is met; RETURN if the numbers hold and a sentence does not; REFUSE if a result is false.
