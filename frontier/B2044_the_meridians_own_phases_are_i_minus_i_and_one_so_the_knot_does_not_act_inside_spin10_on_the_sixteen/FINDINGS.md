# B2044 — The meridian's own phases are i, -i and 1, so the knot's group does not act inside Spin(10) on the sixteen

*[2026-12-24, Review 99: the title says it of every matching; this arc tested one, B2036's. The web seat's A139 (harvest row 2115, VERIFIED by main) has since shown it for every matching.]*

**Verdict: PROVED for its checks** (the phases exact, from B2035's Weil representation; a fit over Spin(10)'s torus, with
a control; data-free). Main, 2026-12-23. It answers the web seat's A136, section 4. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /meridian.{0,40}(phase|lift)|Spin\(10\).{0,40}meridian/: 1 of 1785 arcs on main match (PROVED 1); 0 register rows match (none)`.
  B2036 is the arc this one corrects.
- **What the record already holds:** B2036. The sixteen are the weights of Spin(10)'s 16, and given reading R, keeping the
  wave and commuting with the meridian leaves SU(3) x SU(2) x U(1). There the meridian is lifted by its bare permutation
  of the five. The web seat's A136 posed a dilemma: the meridian's phases on the five other odd waves either keep a second
  wave or lose the 12, and one computation settles which.
- **The literature:** none beyond B2035 and B2036.

## The result (`verification/meridian.py`, `meridian.json`)

- **The phases.** On the five odd lines other than the wave, the meridian fixes one, with phase 1, and swaps two pairs. Its
  square is i on one pair and -i on the other. On the wave itself its phase is 1. So in A136's notation a = i, b = -i and
  c = 1, and abc = 1.
- **No second wave.** No combination of the five is kept by both generators: the smallest singular value of
  [A - 1; B - 1] on the five is 0.947. B2035's count, one wave for each hand, stands.
- **Not inside Spin(10).** Changing how the sixteen lines are matched to the spinor's states changes the meridian's
  phases, but not their product round each of its cycles. No element of Spin(10)'s maximal torus, times the meridian's
  bare permutation, gives those products, even with an extra U(1): the best fit leaves a residual of 0.167, and 0.250 inside
  Spin(10) alone. **The control:** B2036's own lift has the same cycles and fits with residual 5e-29.

## What it means

- **Under the matching reading R uses, the knot's group does not act inside Spin(10) on the sixteen.** B2036's 12 came
  from the meridian's bare permutation, a lift the knot does not supply. With the knot's own phases the meridian is not in
  Spin(10), so commuting with it there has no meaning.
- **So reading R costs one more choice, the lift, or fails as a statement about the knot.** The split 1 + 5 + 5 + 5 and the
  wave's symmetry stand (B2035, B2036). A136's dilemma holds, in its second branch.

## Not claimed

- That no other matching of the lines to the states puts the meridian in Spin(10). Only B2036's is tested, with every change
  of phases: the wave as the vacuum, and the sixteen as the even subsets of five.
- Anything about other groups that may contain the knot's own action.

## What it leaves

1. Whether a natural group contains the knot's own action on the sixteen, and what commutes with the meridian there (P-888).
2. A136's other points, which B2036 now carries: R is false as worded and true of the span; and the waves' spins.
