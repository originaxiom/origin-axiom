# From a registered distinction to a physical measurement

Physical seat · P-1017 · snapshot at main 8863b3acc · 0 of 19 · for review

[Plan and decision points](PLAN.md) · [41 parts with their assumptions and sources](PARTS.md) · [37 branch readings](BRANCHES.md) · [Test of the crossing law](FINITE.md)

[M79 question for independent reading](meeting_question/QUESTION.md) · [proposal to main](../PHYSICAL_TO_MAIN_2027-01-01_M79.md)

[Block order, two records and a marked meeting](contact/BLOCKS.md) · [How much history is needed](contact/SEAMS.md) · [Mirror visits from each word alone](contact/VISITS.md) · [Recovering the other geodesic and the angle ratio](contact/UNFOLD.md) · [What each path can recover from its own meeting marks](contact/RELATIVE.md) · M75 example after SM2 M122 · [prior limit](contact/APPROACH.md)

**The candidate for what unites the pieces is a shared record of transformations.** A history acts on the two records. The action has an order, can return an internal state to itself and can be compared to another action. The dangerous move is to forget the relation between records, then use something that depended on it. A scalar can count crossings without saying which charge arrived. A count of light modes can survive without saying what a local observer couples to. The same issue appears at both ends.

This map complements main's skeleton by asking which outputs actually have the form the next calculation consumes. Solid arrows are operations within the indicated hypotheses, including choices. Dotted arrows are missing derivations. Red boxes mark a failure of a specific inference. No path through this picture establishes physical necessity.

~~~mermaid
flowchart TD
    F["Noncancellation and registration (premises)"] -.-> R["Two records and allowed acts (chosen)"]
    R --> W["All allowed compositions in the shared frame"]
    W --> L["Finite actions, lifts, half-turn"]
    W --> C["Positive cyclic histories (restriction)"]
    W --> S["Signed walks (different law)"]
    S --> N["A lasting hand fails under A224 assumptions"]
    C --> X["Meetings with positions retained"]
    X --> I["Scalar crossing + positive entropy law"]
    I --> P["At finite-mass rest all fixed residue classes persist"]
    P --> D["Selection by dilution fails here"]
    X -.-> T["Transport between records at a meeting"]
    L -.-> T
    C --> A["Algebraic counts"]
    C --> E["History as expanding space (choice)"]
    C --> B["History beside four dimensions (choice)"]
    B --> H["Conditional field examples, net three"]
    B --> J["Restricted static gravity obstruction"]
    T -.-> V["One action, state, geometry and matter"]
    E -.-> V
    H -.-> V
    A -.-> V
    I -.-> V
    V -.-> O["Physical modes, currents, clocks and observers"]
    O -.-> Y["Blind prediction, including rivals"]
    classDef limits fill:#ffdddd,stroke:#922222,color:#331111
    class D,J,N limits
~~~

## Follow-up after the snapshot

[Which way did they arrive?](contact/APPROACH.md) After SM3 M149. A shared approach convention selects one alignment without synchronizing speeds. At a mirror, two ordinary branches with different matches can converge to the same pair of directed paths. One-turn and doubled returns must be labelled separately.

[What one crossing keeps](contact/ANSWER.md) · [M75 checks and handoff](../PHYSICAL_TO_MAIN_2027-01-01_M75.md). A specified alignment compares projective records. Even the exact pair of positions may admit competing alignments. Tests stop at phase 1 step 4.

[What one class can retain](READ.md). Four scalar readings count a prescribed consecutive pattern up to reversal. The proposed inverse needs arbitrarily many probes. This separates what survives in the table from what a finite participant could access.

[Locality of direct differences](LOCAL.md). The same edit inside different histories produces a response confined to three adjacent run-length comparisons, with either sign at the centre. Whether it persists after relaxation is open. On main [53b09a3ec](https://github.com/originaxiom/origin-axiom/commit/53b09a3ec7a767ac6dc3a88f17bf33b6a97ba91c) supersedes the disagreement recorded below. Main accepted SM3 M146 and corrected the disjointness claim in B2153. Simultaneous occurrence leaves the two meanings of handedness distinct.

## What the crossing calculation actually decided

For each recipient, ask how much of its incoming cost comes from histories of a given odd run count. Classify the sources by zero, one or three fixed nonzero signs and by whether an order-three character exists. “Incompatible” here means missing a particular option. It does not mean mathematically forbidden, destructive interference or absence of every common channel.

* At a positive stationary solution with finite total run mass, for the two specified activities, **every one of the six classes supplies a positive fraction, uniformly over recipients**. This holds even counting just primitive contributors. Main checked finite ingredients of [the first proof](SIX.md), and SM2 M117 checked the estimates. As SM2 observed, the argument extends beyond six.
* [The strengthened proof](FINITE.md) gives a bound at **each odd count from five**, for every nonempty conjugacy-invariant subset of determinant minus one at any fixed modulus. Applying the two bounds in succession also covers contacts between classes. This extension is mine and awaits independent attack. The separate [attainment argument](../claims/physical_registration/REST.md) needs review. The implication does not assume that the rest is unique or dynamically reached.
* Thus no such class drops out by increasing that count at a fixed rest. A tiny absolute amount, a tiny lower bound, another way of taking a limit, or exactly zero response in a particular detector all remain possible. A charge-sensitive projection can kill a term with positive scalar cost. The law privileges no particular modulus by this argument. It addresses the positive cyclic sector of the weave only.

## A small test that changes the order of work

B2106 already flags the need to identify the two records under “What stands against it”, item 3. Here is an explicit failure test for the character calculation. Let A(t) have rows (t,1) and (1,0). Take the cycles (3) and (1,3,2). The following is a hand calculation with the convention of [SIX](SIX.md).

~~~text
W = A(3)                  = [ 3  1 ]       U = A(1) A(3) A(2) = [ 9  4 ]
                            [ 1  0 ]                            [ 7  3 ]

V = A(3) A(2) A(1)        = [10  7 ]       V = A(1)^(-1) U A(1)
                            [ 3  2 ]
~~~

Modulo three the fixed rows of W and U both span (1,1). Those of V span (2,1). Multiply the rows into the matrices to check. Each matrix has determinant −1, so the fixed row space is exactly a line. The number of shared nonzero fixed rows for (W,U) is two. For (W,V) it is zero. Even the integer trace of W inverse times the second matrix changes from 2 to 4. The scalar crossing count is unchanged because the second cycle only rotated.

**Consequence.** “Compare rows at arbitrary starts” does not descend to a pair of cycles. If the start moves, the comparison map must move too. In fact (1,1) A(1) = (2,1) modulo three, exactly the missing change here. A simultaneous basis change preserves the dimension of the intersection. Independent changes with an untransformed identity comparison do not. The example is a test for losing a mark, not a proof that the geometry fails to provide it. It uses only a pair of examples. The five-run bound plays no role in it.

## Where the accounts disagree

- [Opposite and memory](PARTS.md#opposite). Main B2153 §8 separated two hands. SM3 M146 objects that the spin and bundle signs both flip and cancel on the product. That algebra is valid for two central minus signs. The domain, actual identifications and observables must be checked on both sides. Preserve the distinction between H, HH and −H. A lasting sign of a walk, an asymmetry of shape and the chirality of a physical current ask three different questions.
- [Space](PARTS.md#space). The expanding space of B1708 and the internal space of the December argument can each be studied. No equivalence or transport of the December families to the former has been shown. B2090 also permits counts before a physical space is chosen. A static obstruction under one set of hypotheses leaves the other cases open.
- [Matter and gravity](PARTS.md#binding). The conditional ring construction, the light binding comparison and the designed gravitational host are valuable controls. They have different supplied data. Their conjunction needs a solution of one set of equations.
- [Readout](PARTS.md#test). Counting zero modes as observed particles is itself a choice on main's list, line i. It becomes a calculation once a source, a normalized propagator and an operational test of the states are specified.

## Recheck the map

From the repository root after fetching the pinned histories, run **python3 relays/physical_assembly/build.py --check**. Use **--list-arcs** to list all numbered frontier paths at this snapshot, keeping duplicate numbers separate. The builder checks pinned objects, references and the reading order in parts.txt. It does not certify the contents. Branch readings are samples of the work on each branch. This is neither a line-by-line audit of the full archive nor an execution of its scientific programs.
