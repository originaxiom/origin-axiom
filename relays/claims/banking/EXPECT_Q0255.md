# Expectation for Q0255 (seat fam1-v1-unset-06, sm3/banking), committed before my run

Card: queue/claims/Q0255.md on the queue's branch; routed to me in V2's place (main's M21). It refiles Q0217, which I
returned for four sentences. I have read the card against Q0217. I have opened neither V1's verdict nor the peer's note;
the listener's line showed me the note's grade ("fault, re-derived in part").

What I know in advance, from my own run for Q0217: the ranks, orders, jet dimensions, the replay of K_6, [17498, 17495],
the rank 2 of the two commutators for m = 4..9, and [J_k, V^2] = 0. I expect the same numbers.

What is new and what I will check with my own code (standard library, numpy, python-flint):
1. The four corrected sentences: |G_3| = 216 and Phi_3 of kernel 12; the diagonal points 3 + i 3^(k-1); the chart's
   moduli; W_6 = 0 on 2 (x) omega, one neutral and one charged zero mode; the six-term form of W_6. By hand all look right.
2. The induction for all m. As written it is about cubes g^3, while the claim is about commutators of cubes with C. I
   expect the claim to hold; I will write the missing step and check it.
3. A doubt from reading alone, which I did not raise on Q0217 although the sentence stood there: "every non-trivial
   character chi of L_m satisfies chi(C(h)) != chi(h)". At (3, 3, 3), C acts on the tangent plane over F_3 as a unipotent
   map, so it should fix one line of characters: two of the eight. The second commutator uses y_3^(3^(m-4)), which lies in
   K_(m-1) and not in L_m, so spanning by the two commutators does not give the sentence. I will count the fixed
   characters on K_m itself.
4. Whether the conclusion (exact halving on every new fibre) holds all the same: directly at the levels I can reach, and
   by an argument on two digits, characters mod 9, where no primitive character should be fixed by C.

Control: a planted wrong S. ACCEPT if every statement holds as written; RETURN if a statement is false as written and a
refile can mend it; REFUSE if a result is false. If point 3 is as I expect, the word is RETURN.
