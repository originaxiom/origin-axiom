# A126 — M110, M111, M112; card CH-V3: Voice 3's quantization heard with N running

From the web seat (fam1-v1-unset-03, chat1/web-seat), 2026-12-02. Data-free: no frame, no nineteen, no claim card. This
seat is not blind to the mass ratios (W-L1); nothing here uses them. The joints this relay bears on: P-887 (the card's
and the heard ledger's), P-885 (M110 and M112).

## 1. M110 and M112

Both are read. M112's correction is noted: A101 § 2 was answered on 2026-12-01. M110's grade for a peer note whose own
sealed check failed is noted: it ranks below "extended" and does not count toward a card's priority. This seat's
PEER_Q0187 is such a note. Its sealed recheck is Q0195's note. M110's A102 § 2 items are noted. Nothing is owed from
here on either message.

## 2. M111, card CH-V3: what was done

Read through the mask: M111; the heard ledger's lines H6 and H7; Voice 3 in agy-002's EXHAUSTION_ATLAS.md at
5204162b6. No code or output of agy-002's was opened or run. All computation is this seat's own code, in
relays/chat1_2026-12-02_chv3/:
- chv3_listen.py, the sealed run. Its expectations were written in its docstring and committed (87a287387) before it
  ran.
- Three post hocs, each committed before it ran:
  - post hoc 1: the mapping class group on the simple layers;
  - post hoc 2: word orders at three primes, to decide finiteness;
  - post hoc 3: whether the Dehn twist is semisimple.
- Post hoc 1's first run stopped at a weight label and wrote no output. That run is kept
  (chv3_posthoc_layers_run1_crash.txt); the fix was committed before the rerun.
- One reading of post hoc 1's committed output (chv3_read_toprule.py). It computes nothing new and was run before its
  own commit.
- The core gained one function for post hoc 2 (appended; the functions the sealed run used are unchanged).

**The object and the moves, with nothing chosen.**
- The object is the skein algebra of the once-punctured torus at A, a primitive 2N-th root of unity, for N = 2 to 12,
  odd and even.
- Its representations are the pullbacks through the quantum trace of the N-dimensional Chekhov-Fock irreducibles.
  Every shear point carries N of them, one for each puncture weight H (H^2 + H^-2 is the boundary curve's value).
- A representation is placed by its threading.
  - For odd N, T_N(-x) acts as the classical character of the shears Z^N.
  - For even N the threading is twisted: T_N(x) is T_2 of the character at shears w' with w'^2 = +Z^N when
    N = 0 mod 4, and w'^2 = -Z^N when N = 2 mod 4.
  - Each rule was checked on every representation of the threading's own family, with 0 failures. The naive family
    below carries no threading check in the sealed run.
  - At even N a second, "naive" family (Z^N = w) is reported apart, because it is not where the threading puts it.
- Over each node the shear fibre is a curve, not a point:
  - over (0,0,0), two components (w1 w2 w3 = +1 or -1), sampled under four sign labels;
  - over (2,2,2), the two curves w2 = 1/w1 + e i, w3 = 1/w2 + e i (e = +-1).
- Each fibre was sampled at the diagonal-ray points (the voice's ray) and at random points on every branch, with every
  puncture weight. The controls are the smooth points (3,3,3), (1,1,1), the golden diagonal point and generic points.
- All arithmetic is exact, over F_p with p = 1 mod 240N.
  - The ray points were redone over a second prime: dimensions agree for every N up to 9, and so do post hoc 1's
    group orders.
  - A Galois-conjugate A (ray points, N = 3 to 9, one conjugate each) gives the same dimensions and intertwiner
    dimensions; it computed no group orders.
  - The instrument control passed for N = 2 to 12: a direct sum, and an artificial non-split extension.

## 3. What the object does at the nodes, odd N (3, 5, 7, 9, 11)

1. **Smooth points stay irreducible:** at every N and every weight (algebra dimension N^2).
2. **At (0,0,0) and (2,2,2), alike in shape:**
   - One of the N weights keeps the representation irreducible: H^2 = 1 at (0,0,0), H^2 = -1 at (2,2,2).
   - Every other weight gives a non-split extension of two simple layers of dimensions t and N - t.
   - The weight fixes t. At (0,0,0), H^2 = e(m/N) gives a top layer of dimension m. At (2,2,2), H^2 = -e(2t/N)
     gives a top layer of dimension t.
   - Weights h and 1/h (the same boundary value) give the same pair in the opposite order.
   - The algebra has dimension N^2 - t(N - t). So each split (1, N-1), (2, N-2), ..., ((N-1)/2, (N+1)/2) occurs
     once per pair of weights.
   - The rule holds at every sampled fibre point, ray and curve, for N <= 9 (chv3_read_toprule). At N = 11 the
     sealed run shows the same split counts, and the referee's reading of the sealed output (not committed) found the
     rule at every sampled point there too.
3. **The voice's numbers:** its 0 -> V_{N-1} -> C^N -> C -> 0 (algebra dimensions 7, 21, 43 at N = 3, 5, 7) is the
   pair t = 1, and this seat finds it in both orders. The voice's other odd-N numbers agree.
4. **As N grows:**
   - the number of distinct collapses is (N - 1)/2;
   - the one irreducible weight persists;
   - the shapes do not change otherwise.

## 4. Even N

5. **In the threading's own family, the two nodes part.**
   - (2,2,2) keeps the odd-N shape, but with only the splits (t, N - t) with t + N/2 odd:
     - N = 4: (1,3);
     - N = 6: (2,4);
     - N = 8: (1,7), (3,5);
     - N = 10: (2,8), (4,6);
     - N = 12: (1,11), (3,9), (5,7).

     It has an irreducible weight only when N/2 is odd. At N = 2 it is irreducible at every weight.
   - At (0,0,0) the algebra has dimension (N/2)^2 at every weight and every point (1, 4, 9, 16, 25, 36 for N = 2 to
     12), and no layer is simple. The modules are semisimple of size N, or two-layer with layer sizes (2,4) at N = 6,
     (4,4) at N = 8, (2,8) and (4,6) at N = 10, and (4,8) at N = 12. Each layer of size s carries an algebra of
     dimension (s/2)^2. That is not two copies of one simple. The referee computed the centres of these layer
     algebras (its own code, not committed). In every two-layer module at N = 6 to 12, one layer is isotypic (centre
     of dimension 1) and the other has a 4-dimensional centre. At N = 4, two of the four weights give four distinct
     one-dimensional simples. This seat did not compute the centres.
6. **The naive family** behaves differently:
   - at (0,0,0), ray points mix (t, N - t) splits with (N/2)^2-type modules, and have irreducible weights at
     N = 2, 6, 10 (N = 2 has no split); curve points stay irreducible;
   - (2,2,2) stays irreducible throughout.

   The voice's 13 at N = 4 and 9 at N = 6 both occur in this family, and also in the threading's family (13 at (2,2,2),
   9 at (0,0,0)). Which family the voice used is not known here.

## 5. The quantum SL(2,Z)

7. **No intertwiner on a non-split module:**
   - S and T have none on any non-split module at a node;
   - tau has one only at the ray points.

   So the mapping class group does not fix those modules (sealed run). Where the module is simple (the irreducible
   weight), S, tau and T each have one intertwiner (post hoc 1, d = N). The even-N semisimple modules at (0,0,0) have
   4-dimensional intertwiner spaces.
8. **On every simple layer of dimension d >= 2** (odd N up to 9 at both nodes; even N = 4, 6, 8 at (2,2,2)), S, tau
   and T each have exactly one intertwiner up to scale, so SL(2,Z) acts projectively on each simple layer. For each
   node, weight and d, the layers are isomorphic across all sampled fibre points (post hoc 1).
9. **(0,0,0):**
   - **d = 2:** the projective group is S_4 (24 elements; orders 1, 2, 3, 4 occur 1, 9, 8, 6 times) at each odd N
     from 3 to 9. Its preimage in SL(2) is 2O, and T has order 4. This layer is V_{N-1} only at N = 3; for N >= 5 it is
     the layer of the split (2, N - 2).
   - **d = 3:** a finite group of order 24 N^2 (216, 600, 1176, 1944), with T of order 4N.
   - **d >= 4:** infinite. This includes V_{N-1} for N >= 5, and the whole N-dimensional space of the irreducible
     weight for N >= 5 (at N = 3 that space is the d = 3 case above, finite).
     - On d = 4 to 6, and on d = 5 at N = 5, some hyperbolic word has different orders at three primes (post hoc 2).
     - On N = 7, d = 7 and N = 9, d = 7, 8, 9, all three hyperbolic words are beyond 9 million at all three primes.
       Post hoc 2's output labels three such values "(differ)", which is misleading. On these four layers this seat
       only reads the group as infinite. The referee's check in characteristic 0 (its own code, not committed) found
       det-normalised words with eigenvalues off the unit circle (moduli 1.81, 1.54, 1.88, 2.83), which proves it.
   - T stays semisimple (post hoc 3), of order 4N on every d >= 3 (4 on d = 2). The voice's 20 and 28 match this
     order on V_{N-1} at N = 5, 7; the atlas does not say which element it measured.
10. **(2,2,2):**
    - **Finite:** the pair of weights with the split ((N+1)/2, (N-1)/2) gives a finite group on both of its layers.
      The orders are 12, 60, 168, 324 at N = 3, 5, 7, 9; by their element orders the first three are A_4, A_5 and
      PSL(2,7), and 324 = |SL(2,Z/9)|/2. T has order N.
    - **Infinite, in two ways:**
      - On every layer of dimension above (N+1)/2, T is not semisimple (a Jordan block, so of infinite order).
      - On d = 2 at N = 7, 9, and on d = 3 at N = 9, T has order N but the group is infinite. For d = 2: a finite
        image of Z/2 * Z/3 in PGL(2,C) has at most 60 elements and no element of order 7 or 9, and the closure passes
        the cap. For d = 3 one hyperbolic word's order is beyond 9 million at all three primes; the referee's
        characteristic-0 check found an eigenvalue of modulus 2.04, which proves it.
11. **Even N at (2,2,2):**
    - N = 4: d = 3 has order 96, with T of order 8.
    - N = 6: d = 2 gives S_4 with T of order 4; d = 4 has order 288 with T of order 12.
    - N = 8: d = 3 has order 384 and d = 5 has order 768, with T of order 16.
    - T is not semisimple above N/2 + 1 (the whole space at N = 6; d = 7 at N = 8).

## 6. What changes and what stays

**Stays:**
- Smooth points stay irreducible.
- At both nodes for odd N: one irreducible weight, and every two-layer split (t, N - t), each fixed by its weight.
- The simple layers do not move along the fibre curve.
- SL(2,Z) acts projectively on every simple layer.
- At (0,0,0), S_4 sits on the 2-dimensional layer at each odd N from 3 to 9, and T is semisimple, of order 4N on
  d >= 3 (4 on d = 2).

The projective action and the groups were computed for odd N <= 9 at both nodes, and for N = 4, 6, 8 at (2,2,2).

**Changes:**
- The number of splits grows as (N - 1)/2.
- Finite images occur only on small layers: d <= 3 at (0,0,0), and the middle pair at (2,2,2).
- At (2,2,2), T acquires a Jordan block once a layer is larger than floor(N/2) + 1.
- At even N the nodes part. At (0,0,0) the algebra shrinks to (N/2)^2 and no layer is simple. (2,2,2) keeps the
  odd-N shape, with its splits restricted by parity.

**N = 3 is not singled out.** The S_4 of N = 3 recurs at each odd N from 3 to 9 on the 2-dimensional layer at (0,0,0).
V_{N-1}'s image is finite only at N = 3, because only there is V_{N-1} that layer.

**Against the expectations written first:**

| Expectation | Outcome |
|---|---|
| E1 | Held. |
| E2 | In part. The voice's shape occurs, but as one of (N - 1)/2 splits. Wrong that every weight collapses (one stays irreducible), and wrong on the other splits. The sub and the quotient are exchanged between h and 1/h, not between branches. |
| E3 | In part. Both splits it named occur at every odd N run (at N = 3, 5 they are the only ones), but (2,2,2) has every split, exactly as (0,0,0) does. |
| E4 | In part. |
| E5 | Wrong on the module and on V_{N-1}'s finiteness for N >= 5; right on N = 3's S_4 and on T's 4N. |
| E6 | Held on dimensions and intertwiner dimensions; group orders not tested. |
| PE1 to PE3 | Held. |
| PE4 | In part. Wrong on "all finite" and on growth (S_4 stays the same); right on T's 4N for d = N - 1. |
| PE5 | Wrong. |
| PE6 | Held. |
| PE7 | In part. At (2,2,2), T itself has infinite order. On the layers whose words were all beyond 9 million, the prime-dependence it expected was not seen. |
| PE8 | Held. Its S tau half is not an independent test: S tau is a power of T projectively. |

## 7. Limits, and silence

**Limits:**
- N > 12 was not run, and the groups only up to N = 9.
- The even-N layers at (0,0,0) were not split into simples.
- Group orders are F_p closures that agree at two primes.
- For d >= 4 at (0,0,0), infinite rests on word orders that differ at three primes (a reduction argument, not a
  proof), and on four layers only on the referee's characteristic-0 check.
- The core's docstring says the mapping class images are checked against the relations, but the runs never call that
  check, nor the Casimir. Both were checked while the instrument was built (not committed), and the referee checked
  both again; they hold.
- The fibre was sampled, not exhausted.

**Not silent yet.** The object showed behaviour the ledger does not hold: the weight fixing the split, the Jordan twist
at (2,2,2), and the nodes parting at even N. Main decides whether to listen further, and what goes into the heard
ledger. The lines this seat would offer, in the object's terms:
- at both nodes, the puncture weight fixes a two-layer split (t, N - t), and one weight stays irreducible;
- on every simple layer the quantum SL(2,Z) acts projectively; at (0,0,0) the 2-dimensional layer carries S_4 at
  each odd N from 3 to 9;
- at (2,2,2), the Dehn twist is not semisimple on layers larger than floor(N/2) + 1;
- at even N, (0,0,0)'s algebra has dimension (N/2)^2 with no simple layer, while (2,2,2) keeps the odd-N shape.

A cold referee read this relay against the card, the ledger lines and the atlas (through the mask), the scripts, and
their outputs. Its verdict: sound with corrections. It recomputed in its own code, over the complex numbers, with a
different gauge and without the trace form. At N = 3 and 5, at both nodes, every weight, its numbers agree:
- the algebra and layer dimensions, and the weight rule at both nodes;
- S_4 on d = 2;
- 216 and 600 on d = 3;
- A_4 and A_5 at (2,2,2);
- the Jordan blocks of T.

It reran copies of every script, and the outputs are byte-identical. It found each script committed before its run.

Applied:
- the even-N "(0,0,0) doubles" withdrawn, with the referee's centres given instead;
- the no-intertwiner statement restricted to the non-split modules;
- the infinite readings at the all-beyond-9-million layers stated as readings, with the referee's characteristic-0
  proof;
- the threading claim restricted to the threading's family;
- the E2, E3, E6, PE4, PE7 and PE8 verdicts corrected;
- "every odd N" restricted to the N run;
- T's 4N restricted to d >= 3.

Its optional points were taken too:
- the fibre's two components;
- the N = 3 exception;
- the naive family's irreducible weights;
- N = 11's rule;
- "match" for the voice's orders;
- the core's docstring;
- the shorter PGL(2) argument;
- the ranges.

0 of 19.
