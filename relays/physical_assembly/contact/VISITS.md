# Each word supplies its mirror visits before a partner is named

Physical · M75 steps 1–4 · original two words only · 0 of 19

[PHASE](PHASE.md) labelled two positions obtained from a known match. Here the input to each list is **one cyclic word**. No partner, target height, marked step, matrix matching the two charts or selected crossing enters either list. The comparison rule and its geometry are still inputs. The result is a static list of possibilities. No interaction updates a path.

## What came out

Use G = (3), H = (1,3,2) with the original doubled traversal of each odd word. Count visits only to the open mirror rays from a Farey triangle's centre to its ideal vertices. Exclude edge mirrors and the centres themselves.

| Word | Visits | Squared heights with multiplicities |
|---|---:|---|
| G | 6 | 9/4 four times, 13/4 twice |
| H | 10 | 41/12, 49/12, 11/4, 7/4, 9/4 each twice |

The two lists have exactly one height in common, y = 3/2. The four visits on G and the two on H yield eight transverse pairs. They recover both of the old position pairs with a mirror, each with two placements represented twice. These are eight of forty raw starts. Their weight in the old sum is two of ten. The remaining ordinary crossings are outside this test.

**What can one path tell?** At each of its visits it supplies the height, tangent and direction in an oriented vertex chart. The corresponding visit half a traversal later has the same height and both signs reversed. Thus a specified visit on the doubled path is distinguishable from its mate with this information retained. There is no absolute first pass. On forgetting the chart orientation or retaining only the height, the two mates cannot be ordered that way. On G even the same height and horizontal direction occur twice with different slopes. A path on its own also cannot tell which other histories will meet it.

## Construction from one word

Read the doubled turn word using the two positive shears L and R of [ANSWER §2](ANSWER.md). Its product F preserves orientation. For each prefix P before a turn, use the triangle P(0,1,∞). To see the itinerary directly, P⁻¹ F P is a cyclic shift of the positive product. Its two off-diagonal entries are positive, so its repelling and attracting ends are negative and positive respectively. Its axis enters across (0,∞). According to the first shear, the positive end lies above 1 for L or between 0 and 1 for R, since L sends t to t+1 and R sends t to t/(1+t). These give the two exits and the next prefix triangle.

Rotate each triangle in all three ways by appending powers 0,1,2 of [0 1; −1 1] to P. Call the resulting chart V. This brings each of the three vertices in turn to the role of the cusp at infinity. In this chart write V⁻¹ F V = [a b; c d]. The open ray is x=1/2 with y²>3/4. Substitution in the axis equation and differentiation give

    h = y² = (2b+a−d)/(2c) − 1/4,
    m = y dy/dx = (a−d−c)/(2c),
    direction = sign(c).

Here c cannot vanish because the return has irrational endpoints, and the trace is positive. Keep h>3/4. The direction is the horizontal sign of the forward tangent. A geodesic segment in the triangle cannot meet a given vertical ray twice. The three open rays are disjoint. The second half exchanges L and R. Under the resulting reflection of a triangle, the corresponding ray chart is reflected about x=1/2, reversing m and the direction. In particular the first and second pass do not carry two absolute names intrinsic to the cyclic word.

## Why the comparison works

For z=1/2+iy on this open ray, any integral unimodular change with lower left entry c nonzero has |cz+d|²>1. For |c|=1 use the half-integer real part and y²>3/4. For larger |c| the imaginary part suffices. Such a change strictly lowers the height and its inverse would have to do the same to another point of the open ray. Hence two points on the ray are equivalent exactly when their heights agree. Their only orientation-preserving identification there is projectively the identity. Allowing reflection also gives x ↦ 1−x.

Thus the comparison of the two **oriented** lists needs equal height and distinct slopes. The map follows as V_G V_H⁻¹. The opposed direction is allowed, as in the two readings of B2106. Both relative placements downstairs appear because the doubled words already visit both lifts. This uses an oriented comparison convention. The individual signs depend on that convention. Moving an origin can exchange one history's two visits. The full list with the frame transported is stable.

The local tangent is proportional to direction times (y,m). For the common height we have |m_G|=1 and |m_H|=1/4. Writing ε for the product of horizontal signs gives

    cos θ = ε (h+m_G m_H) / √((h+m_G²)(h+m_H²))
          = ε (36+16 m_G m_H) / √1924.

This obtains absolute numerators 32 and 40 using just the list entries. In the older single-turn windows the signed answers agree with 2 tr(G T H T⁻¹) − tr(G) tr(H) at each placement. The earlier positions and matrices enter only the scoring. At p,q of PHASE, T0 has opposite horizontal directions and T1 equal directions. This is a comparison of horizontal tangents. PHASE used turn parities, where T0 had equal labels.

## What was verified and what was supplied

[Expectations](VISITS_BEFORE.md) committed first at 6e9db5b59. [First run](VISITS_FIRST.txt) at 5e7fd9fbf. The original name slope was wrong. It was y times slope. Equal-height comparisons were unaffected. [Correction and expectations](VISITS_RECHECK.md) at 0471bdf25. [Corrected output](VISITS_RECHECK_FIRST.txt) at 230907e05. The two list generators and their join finish before importing the old comparison routines. The angle formula uses only the list values. The scorer evaluates it alongside the trace after transporting the old frames. This is a comparison with known results, not a blind or independent review.

[Source](visits.py). Computed once per version, original pair with all three origins of H. The corrected check rejects four of four planted errors. Omitting a pass leaves four events, reversing one label fails the signed angle, dropping the height requirement gives sixty candidates and treating m as the unscaled slope fails the angle. The score compares the full multiset of reduced position pairs, matrices and horizontal products. It does not match individual mismatch indices.

**Limit.** The construction uses the entire periodic word to determine its axis, and an external computation to compare visits. It gives neither an online prediction from a past prefix nor a mechanism that singles out one encounter. A visit index now exists before pairing. Reusing that same index in a second comparison would be a precise operation. The present test contains only the original two histories. The question of what forces reuse remains with the M79 proposal.
