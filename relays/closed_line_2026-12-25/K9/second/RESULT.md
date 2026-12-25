# Second computation: which N, D, T stand

Exact finite mathematics. Nothing here is compared with physical data.
All work is in whole numbers. No floats and no work modulo primes.
A diagonal T is kept as exponents e_j with t_j = exp(2 pi i e_j / R), R even.
So z_S = 1 and z_S = -1 are read off exactly from the sum of the e_j modulo R.

## Answers

A. T = 1.
- N = 1, 2, 3: no D.
- N odd, N >= 5: exactly D = 4, 8, ..., 2N-6, that is D = 4k with k <= (N-3)/2. (2N-6 is a multiple of 4 for odd N.)
- N even, N >= 4: every D = 4, 8, 12, ...
- Exactly one D: only N = 5, with D = 4. None: N = 1, 2, 3. Infinitely many: N = 4, 6, 8, ...

B. D = 4, T T = 1, a = number of entries -1 (even).
- N = 1, 2, 3: none.
- N even, N >= 4: every T, a = 0, 2, ..., N. That is N/2 + 1 classes.
- N odd, N >= 5: exactly a = 0, 2, ..., N-5. That is (N-3)/2 classes.
- Exactly one T: only N = 5, and it is T = 1.

C. N = 5, D = 4: only T = 1. This holds for T of any order, not only the orders asked.

D. T = cP, N = 4k+1, D = 4.
- N = 1, 5, 13: no root c.
- Every N >= 17 of the list: there is a root c, and it is exactly one: c = (-1)^k.
  So c = 1 for N = 1 mod 8 and c = -1 for N = 5 mod 8.
- The reading with the subgroup commuting with T is the same reading (step 6).

E. t = 1..200 give 192 different N. The list is in e_list_out.txt.
- N = 5 comes from t = 1, 4, 6 and from no other whole t >= 1.
- The list holds every such N below 5101.

## Two lemmas for the computation

Lemma 1. A form f of degree m in y_1..y_n that is 0 at every point of whole numbers
y >= 0 with y_1+..+y_n = m is the zero form.
Proof. For b with sum m put L_b(y) = product over i and 0 <= s < b_i of (y_i - s (y_1+..+y_n)/m).
This is a form of degree m. At a point a of the set it is the product of a_i(a_i-1)..(a_i-b_i+1).
It is not 0 only if a_i >= b_i for all i, so only for a = b. So the L_b are independent.
There are as many L_b as monomials, so they span all forms. A form that is 0 on the set is 0.

So "vanishes identically" is decided by finitely many points. We take x_N = -m. Points that
differ by a permutation of places with equal t give the same value, so one of each is kept.

Lemma 2. Let E_A = sum of hand(S) over even S that hold all places of A, and N >= 2.
D = 4 has no anomaly exactly if all E_i are one number C and
2 E_ijk = E_ij + E_ik + E_jk - C for all distinct i, j, k. Also, m = 3 zero forces m = 1 zero.
Proof. The m = 1 form is sum E_i x_i. It is 0 on sum x = 0 exactly if all E_i are equal.
The m = 3 form is sum E_i x_i^3 + 3 sum_{i != j} E_ij x_i^2 x_j + 6 sum_{i<j<k} E_ijk x_i x_j x_k.
It is 0 on sum x = 0 exactly if it is (sum x) times some sum a_i x_i^2 + sum_{i<j} b_ij x_i x_j.
Compare: a_i = E_i. a_i + b_ij = 3 E_ij = a_j + b_ij, so all a_i are one number C.
Then 6 E_ijk = b_ij + b_ik + b_jk = 3(E_ij + E_ik + E_jk) - 3C.

## Proof of A

m = 0 gives 2^(N-1), not 0. The power 0 is asked exactly if D/2+1 is even.
So D = 4k is needed, and then the powers are m = 1, 3, ..., 2k+1.
sum_S exp(w_S) over even S is (1/2)[prod(1+e^{x_j}) + prod(1-e^{x_j})].
As sum x = 0 this is 2^(N-1) [ prod cosh(x_j/2) + (-1)^N prod sinh(x_j/2) ].
The first product is even in x. The second has the parity of N.
- N even: no odd power at all. (Also directly: S and its complement have opposite charges.)
  Every D = 4k is free. A charged even state exists exactly if N >= 4.
- N odd: the odd part starts in degree N. The m = N form is -(N!/2) x_1...x_N.
  This is not 0 on sum x = 0 for N >= 3. So D = 4k is free exactly if 2k+1 <= N-2.
  N = 3 gives none. N = 1 has no charged state. For N >= 5 a charged state exists.
The number of D for odd N >= 3 is (N-3)/2. It is 1 only for N = 5.

## Proof of B

Let A be the places with t = -1, a of them, and B the others, b = N - a. Here hand(S) = (-1)^(places of A in S).
sum_S hand(S) exp(w_S) = 2^(N-1) [ prod_A sinh prod_B cosh + (-1)^b prod_A cosh prod_B sinh ],
all at x_j/2. As a is even, the first term is even in x. The second has the parity of b.
- N even: b is even, so all odd powers vanish. Every T stands if N >= 4.
  (Directly: for N even the complement has the opposite charge and the same hand. So for N even
  and D = 4, 8, ... every diagonal T of any order is free of anomaly.)
- N odd: b is odd. The second term starts with a nonzero multiple of prod_B x_j, in degree b.
  b = 1 breaks m = 1 if N >= 3. b = 3 breaks m = 3, as x_i x_j x_k is not 0 on sum x = 0.
  b >= 5 leaves m = 1 and m = 3 at 0. So T stands exactly if a <= N-5.
Every hand is 1 or -1, so a charged state with a hand exists as soon as a charged state exists.
For N even T and -T act alike on matter. Counted that way N even still has at least 2 for N >= 4.

## Proof of C, for every T

Let h_ij = hand of the pair {i,j} and h_i = hand of t_i alone (1, -1 or 0).
The four places other than i have charge -x_i and z = 1/t_i, so hand h_i.
Lemma 2 or a direct expansion of sum h_ij (x_i+x_j)^3 - sum h_i x_i^3 = (sum x)(sum a_i x_i^2 + sum b_ij x_i x_j):
sum_{j != i} h_ij - h_i = C for each i, b_ij = 3 h_ij - C, and b_ij + b_ik + b_jk = 0.
So h_ij + h_ik + h_jk = C for all ten triples.
Fix k, l and put d_i = h_ik - h_il for the three other places i. Two triples give d_i + d_j = 0
for each two of them. So all three d are 0. So h_ik = h_il always, and all h_ij are one number h.
Then C = 3h, and h_i = 4h - 3h = h for every i.
- h = 0: no charged state has a hand. T does not stand.
- h = 1 or -1: t_i = h for every i, so t_i t_j = 1, so h = 1 and T = 1.
T = 1 stands by A.

## Proof of D

Step 1, the spectrum. Every prime factor of N is 1 mod 4, as -1 is a square mod N. So N = 4k+1.
(r-1)(r+1) = -2 mod N, so r-1 has an inverse and only j = 0 is fixed by j -> rj.
r^2 = -1 and N is odd, so every other j lies in a cycle of length 4. So there are k such cycles.
P has the value 1 k+1 times and i, -1, -i k times each. This is the same for every root r.
det P = (-1)^k. So c = (-1)^k zeta with zeta^N = 1. Let q be the order of zeta. It is a divisor of N.
Then c^2 = zeta^2 has the same odd order q.

Step 2, the hands. For |S| = 2s, z_S = (c^2)^s times a power i^e. It is 1 or -1 only if (c^2)^s is a
fourth root of 1. Its order is odd, so it is 1, so q divides s.
So hand(S) = Re i^e if 2q divides |S|, else 0.
q = N: only the empty state has a hand. T does not stand.

Step 3, q = 1, c = (-1)^k. Let a_j be the exponent of i at place j. Then
sum hand(S) exp(w_S) = (1/4) sum over u = 1, -1 and v = i, -i of prod_j (1 + u v^{a_j} e^{x_j}).
For u = 1 the k places with value -1 give k factors 1 - e^{x_j}.
For u = -1 the k+1 places with value 1 give k+1 such factors. So all powers m < k vanish.
- k >= 4, that is N >= 17: m = 1 and m = 3 vanish. Two places with value 1 of P give a charged
  state with z = c^2 = 1. So T stands.
- The degree k part is (1/4) 2 (-1)^k 2^(k+1) (1+i)^k (1-i)^k prod x_j = (-1)^k 4^k prod x_j,
  over the k places with value -1 of P. Times k! this is the form for m = k.
  N = 5: the m = 1 form is -4 x_a. N = 13: the m = 3 form is -384 x_a x_b x_c.
  Both are not 0 on sum x = 0. So N = 5 and N = 13 fail.
N = 1 has no charged state.

Step 4, 1 < q < N always fails, already at m = 1. Put n = k - 1.
By Lemma 2 the E_j must be equal for places with values 1, i, -1 of P. Call them E_0, E_1, E_2.
Take one place from each of two blocks. States that hold both or neither drop out of the difference.
Let u count the size of S. The remaining N-2 places and step 2 give
  E_0 - E_2 = 2 [ (u + u^2 + u^3 + u^4)(1-u^4)^n ],
  E_0 - E_1 = [ (u - u^2 - u^3 + u^4)(1-u^4)^n ],
where [ ] adds the coefficients of all u^(multiple of 2q).
(For the second line swap i and -i: E_1 = E_3 and only the real part counts:
the factor is (1-i)(1-iu), and its real part is 1-u.)
Odd powers drop. With S1 = sum (-1)^j binom(n,j) over q | 2j+1 and S2 the same sum over q | j+1:
E_0 - E_2 = 2(S1+S2) and E_0 - E_1 = S2 - S1. So 3E_0 - 2E_1 - E_2 = 4 S2. So m = 1 needs S2 = 0.
S2 is never 0. Put g(r) = sum_l (-1)^l binom(n, r+lq). Then S2 = (-1)^r g(r) for any r = -1 mod q (q is odd).
g(r) is the number of walks of n steps +1 or -1 from 0 to 2r-n that never touch q or -q, if |2r-n| <= q.
Reason: g obeys the rule of Pascal, is right for n = 0, and changes sign under r -> r+q. It is
symmetric under r -> n-r. So it is 0 at 2r-n = q and -q. This is the rule for walks that die there.
Choose r = -1 mod q with |2r-n| <= q.
- |2r-n| = q is impossible: it gives q | n+2, so q | 4(n+2) = N+3, so q | 3. But all primes of N are 1 mod 4.
- So |2r-n| < q. A walk exists: N/q >= 5 and q >= 5 give 4n = N-5 >= 5q-5 >= 4q, so n >= q > |2r-n|.
  Step to 1 and back to use up steps, then go straight. The parity fits.
So g(r) >= 1 and S2 is not 0.

Step 5, together: T stands exactly if N >= 17 and c = (-1)^k. The list has N = 1, 5, 13 below 17.

Step 6, the subgroup that commutes with T. In a basis where T is diagonal it is the group of all block
matrices with determinant 1, one block for each different value of T. It holds every diagonal matrix of SU(N).
So its maximal torus is the full torus of SU(N), with all N-1 charges. Its anomaly form is invariant under
the group, and each element of its Lie algebra can be made diagonal inside the group. So the form is
fixed by its values on the torus. Both readings give the same forms, and the same charged states.

Remark, a still weaker reading that was not asked. Keep only the parts of that subgroup without U(1),
so sum x = 0 in each block. For c = (-1)^k: N = 5 then stands (the form -4 x_a is 0 as x_a = 0; only one
SU(2) is left, and its odd powers vanish). N = 13 still fails, as x_a x_b x_c is not 0 on x_a+x_b+x_c = 0.
N >= 17 stands. The roots with 1 < q < N were not treated in this reading.

## Proof of E for N = 5

t odd: t*t+4 is odd, so it is 5 and t = 1.
t = 2s: t*t+4 = 4(s*s+1), and s*s+1 is 1 or 2 mod 4. So s*s+1 = 5 or 10, s = 2 or 3, t = 4 or 6.
In general N = t*t+4 (t odd), s*s+1 (s even) or (s*s+1)/2 (s odd).
For t > 200 the smallest N is 5101, from t = 202. So below 5101 the list is complete.

## What was computed, and how far

- ab_small.py: A and B on all even states. A: N = 1..12, all powers m = 0..N+3, D = 2..2N+4 at the points of
  Lemma 1. B: N = 1..12, every even a, m = 1 and 3. All rows equal the rules above.
  The value of the m = N form was compared with -(N!/2) x_1..x_N at one point for N = 3, 5, 7, 9, 11.
- c_five.py: all T with N = 5 and order dividing 2n = 2, 4, .., 12, on all 16 states, up to permuting.
  Extra rows go to 24. The rank of the 10 by 10 table of triples against pairs is 10, by fractions.
- d_roots.py: the blocks of P from its cycles and again from its traces, for each r, 46 numbers N up to 1000.
  Route 1: all 2^(N-1) states and all N roots c for N = 5, 13, 17, at the points of Lemma 1.
  Route 2: whole-number counting with Lemma 2, all N roots c for N = 5, 13, 17, 25, 29, 37, 41, 53, 61, 65, 85,
  101, 113, 125, 145. Only c = (-1)^k for all 46 N up to 1000. Routes 1 and 2 agree for N = 5, 13, 17.
  S2 for all 172 pairs (N, q) with N up to 5100: never 0, with the sign the proof gives. It equals the walk count for n up to 400.
  3E_0 - 2E_1 - E_2 = 4 S2 with both sides counted apart, for N = 25, 65, 85, 125, 145.
- e_list.py: t = 1..200, and the smallest N for t = 201..400.
- decisive.py computes the main lines again and prints them. It exits 0 when all hold.
- control.py plants one error: a state with z_S = -1 gets the hand +1. Four of six lines then fail and it exits 1.
  With --clean no error is planted and it exits 0.

| N | roots c tried | c that stand | what breaks c = (-1)^k |
|---|---|---|---|
| 5 | all 5 | none | m = 1 |
| 13 | all 13 | none | m = 3 |
| 17 | all 17 | 1 | - |
| 25 | all 25 | 1 | - |
| 29 | all 29 | -1 | - |
| 37 | all 37 | -1 | - |
| 41 | all 41 | 1 | - |
| 53 | all 53 | -1 | - |
| 61 | all 61 | -1 | - |
| 65 | all 65 | 1 | - |
| 85 | all 85 | -1 | - |

## What was not done

- For large N the answers to A, B and D rest on the proofs, not on a run.
- States one by one only up to N = 12 (A, B) and N = 17 (D).
- B, C and D were done for D = 4 only.
- No other computation of these questions was opened or compared.
