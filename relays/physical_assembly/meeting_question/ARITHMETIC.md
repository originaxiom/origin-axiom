# The pair readings themselves carry a test for a common frame

Physical · P-899 hand note for M79 · not independently checked · 0 of 19

**Qualification to [the hand example](THOUGHT.md).** The mirror proof ruled out four of the eight combinations in one local picture. For these particular three histories one can say more. Even if we forget the location and the directions, those four triples of absolute pair readings cannot be realized by *any* three traceless rational two-by-two matrices of the indicated sizes in one frame. This is a test of simultaneous representation. It does not require that every list of separate meetings be represented simultaneously.

## Inputs and normalization

At main 6f95ef6b9, B2106 FINDINGS lines 15–23, 53–57 and 80, and verification/two_meet.py lines 11–15, use

    X(M) = 2M − tr(M) I,     <X,Y> = tr(XY)/2.

Hence <X(M),X(N)> = 2 tr(MN) − tr(M) tr(N). For the three original returns A,B,C in the hand example the squared sizes are 13,148,40. Use X(A), X(B)/2, X(C)/2. Their squared sizes are 13,37,10. The factors of two are rational changes of scale, reversible on the proposed joint realization.

In the common p chart the original A and images of B and C before and after reflecting the latter two are

    A  = [3 1; 1 0],
    B0 = [−5 21; −4 17],     B1 = [15 −11; 4 −3],
    C0 = [−3 13; −2 9],      C1 = [7 −3; 2 −1].

Applying the displayed trace formula gives AB0, AB1 equal to −32, 40 before scaling. B0C0, B0C1 give 76, −68. C0A, C1A give −14, 22. Simultaneous reflection changes none of the products' traces. Equivalently the normalized absolute readings are

| Pair | Same slope sign | Different slope signs |
|---|---:|---:|
| AB | 20 | 16 |
| BC | 19 | 17 |
| CA | 11 | 7 |

The labels use the positive slope references of THOUGHT. An acute angle gives the same absolute reading once the sizes are given. These are not fixed-vector counts. In particular X(M²)=tr(M) X(M) by Cayley–Hamilton. For our nonzero traces 3,12,6 one can undo this scaling over the rationals if the doubled returns are used. The same argument cannot divide by three in the mod-three fixed-row test.

## One congruence covers all the failures

Write x,y,z for the *signed* normalized pair entries AB, BC, CA. Their Gram determinant is

    D = 13·37·10 + 2xyz − 13y² − 37z² − 10x².

For a common rational representation, −D must be a rational square. Indeed the traceless space has the rational orthogonal basis

    [1 0; 0 −1],     [0 1; 1 0],     [0 −1; 1 0]

of norms 1,1,−1. For the coordinate matrix L of three vectors we have D = −det(L)². This is the sign in B2106 §5, also used in verification/one_two_three.py line 49. Since D is integral, a rational square root of −D would be integral by reduction to lowest terms.

Start with (20,19,11), for which D = 0. Changing any sign changes D by a multiple of 16 because 4 divides x. Each switch of just one absolute entry changes D by 8 modulo 16, regardless of the other choices.

- For x, the difference of squares is 144 and the mixed term changes by ±8yz, with y,z odd.
- For y, the difference of squares is 72, its coefficient is odd, and the mixed term changes by ±4xz, divisible by 16.
- For z, the difference of squares is again 72, its coefficient is odd, and the mixed term changes by ±8xy, divisible by 16.

Thus every odd combination has −D congruent to 8 modulo 16. Squares modulo 16 are 0,1,4,9. No sign convention can repair this failure. For example the case (20,19,7) has D=−376, where even allowing the indefinite metric does not supply a rational realization.

Conversely, for each even combination the explicit reflections in THOUGHT realize those *absolute* values simultaneously. So the test is exact on these eight possibilities. It is not asserted sufficient for other matrices or arbitrary independently prescribed signs.

## What is and is not forced

The test needs just three absolute readings and their sizes. It does not need the position, a clock, or the drawing of a mirror. It distinguishes two logically different requests.

1. Give each pair its own two matrices. All individual readings occur.
2. Give each history a single rational matrix that must serve both its neighbours. Four combinations fail even before requiring the matrices to be the actual integral conjugates.

The second request is intrinsic to a *joint matrix product*. It is not required by the formula summing separate letter encounters. B2106 line 80 expressly says that identifying the records is an input. B2107 FINDINGS lines 21, 43, 53 and 61 use crossing totals to update sizes. Changing how the same pair lists are coupled leaves that scalar operation unchanged. B2121 §5 concerns a different sign, a product of shares. There is no inference here about physical realization or a preferred history.

For the pending proposal this gives a sharper failure control. A procedure that asserts one common rational triple for the odd pattern even after allowing sign changes is wrong. A procedure that simply enumerates all three pairs independently may legitimately report all three entries. No three-history script was run.
