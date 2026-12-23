# B2036 — Seen from the wave, its sixteen kin split 1 + 5 + 10, and keeping it and the meridian in Spin(10) leaves the Standard Model's group with one generation's charges

**Verdict: PROVED for its checks** (the permutations exact; the group theory to 1e-9 on 32 states; data-free). Main, 2026-12-23. It rests on one **reading**, stated below and not derived. The group theory is
known; that one object supplies both conditions is what is found here. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /theta characteristic|spin structures.*(sixteen|16)|16 = 1 \+ 5 \+ 10|even subsets/: 2 of 1774 arcs on main match (PROVED 2); 3 register rows match (QUEUED 3)`; and
  `VERDICT topic-sweep /stabili[sz]er.*(wave|theta|spinor)|pure spinor|Pati.?Salam/: 20 of 1774 arcs on main match (NEGATIVE 5, PROVED 15); 9 register rows match (DONE 5, QUEUED 4)`.
- **What the record already holds:**
  - **B1951, B1952, B1955:** the five from the knot's dihedral cover, the meridian acting on it with eigenvalues 3 + 2, the gauge group as what commutes with that parity, one generation as the even
    exterior powers; the price, one postulate (the level) and four counted bits.
  - **B1606, B1866:** the fibre's four spin structures, one odd and three even, and the three even ones as the families' place; E_8 through SU(4) x Spin(10).
  - **The web seat's A131, section 7:** the determinant condition was printed and not priced.
- **The literature:** six odd and ten even theta characteristics in genus 2, and S_6; classical. The stabiliser of a pure spinor of Spin(10) is SU(5). The Standard Model's group is SU(5) met with the Pati–Salam
  group inside Spin(10) (Baez and Huerta, arXiv:0904.1556; read here at the level of its abstract and secondary sources). The searches of 2026-12-23 found nothing joining these to a hyperbolic 3-space.

## The result (`verification/sixteen.py`)

**1. The sixteen split 1 + 5 + 10** (exact). The figure-eight's group keeps the wave's line and moves the other five odd ones among themselves; its image on them is D_5, the record's five. Each of the ten even lines is the
wave plus two of the five, every pair once. So, with the wave as origin, the sixteen are the even subsets of a five-element set: none, two, four. Under the figure-eight's group the ten are two orbits of five.

**2. The reading (R).** The even subsets of five are also the weights of the 16 of Spin(10), and the symmetries match: translations of the sixteen, with the symmetries of the wave's own quadratic form, are the Weyl group
2^4 : S_5. **R: the sixteen lines are the sixteen states of one generation, and the forces are what is left of that Spin(10).** This is an identification (an instance of I-13). It is CHOSEN, not derived.

**3. Given R, two conditions, both the object's own, leave the Standard Model's group:**

| what is asked of an element of Spin(10) | what is left | dimension |
|---|---|---|
| keep the wave | SU(5) | 24 |
| commute with the meridian | SU(4) x SU(2) x SU(2) | 21 |
| **both** | **SU(3) x SU(2) x U(1)** | **12** |

Its one charge takes on the sixteen the values 1 (six states), -4 (three), 2 (three), -3 (two), 6 (one), 0 (one): one generation, in units of a sixth.

**4. The determinant is no longer loose.** Keeping only the wave's direction, not the wave itself, leaves one more U(1) (dimension 13). The figure-eight's group keeps the wave exactly, sign and phase (B2035). That is the
condition the count's draft had left unpriced.

**5. The fibre, one dimension down.** The same construction on the fibre's torus gives four: one odd, kept by every move, and three even, which the act turns in a cycle. The symmetries are S_4, the Weyl group of SU(4) = Spin(6), and
4 = 1 + 3. The three are where the record puts the families. The pattern stops there: one step up, the group of the quadratic form is that of E_6 and not a permutation group.

## What moves when a choice is changed

- **The ring:** 1 + 5 + 10 appears at -3 and -11, where 2 stays prime. At -4, -7 and -8 the sixteen split otherwise. Among the five Euclidean rings, -3 is the smallest that gives it.
- **The element kept beside the wave:** a rotation of the five instead of the meridian leaves U(1)^4; the whole group leaves U(1)². The meridian is the knot's own generator, unique up to conjugation and direction.
- **The hand:** the other hand's wave gives the conjugate sixteen. The hand stays one bit (S02).

## The frame's card (WORKING_RULES, 2026-10-29)

- **Continuous configurations:** none.
- **Choices:** the ring; odd and not even; the hand; the meridian as the thing kept; R.
- **Outputs named against the 19:** none.
- **Conditions:** symmetry (the stabiliser of the wave) and canonical construction (the meridian).

**What R would do to the count,** if a cold reader accepts it. It would stand in place of the level's postulate (the five comes from the prime 2, where spin structures live), the Fock-space reading, the even half and the
determinant. It does not supply the Higgs, the gauging as a dynamical fact, three families instead of 1 + 3, or any size. The draft of the count is not changed by this page.

## Tried and closed: the split is not chosen by the vacuum energy (`verification/settle.py`; computed once, PROVISIONAL)

The energy of the massless fields grows without bound toward the cusp, and its leading coefficient is that of a flat torus. Over the diagonal holonomies of SU(5), for zero to six generations, both spin structures, with and without a
five-plet Higgs (28 cases), its lowest point is always at an unbroken group and never at 3 + 2.
**What the wall teaches:** the split is read off the wave and the meridian; it is not the resting place of the fields' energy, at this order. A different matter content, or the finite part of the energy, was not tried.

## Not claimed

- R, or that a finite symmetry becomes a continuous gauge group.
- Chirality: the wave comes in both hands.
- That the figure-eight alone gives this: the ring at -11 gives the same split on another space.

## What it leaves

1. A hostile reading of R against the draft's one postulate and four bits (the web seat, M125).
2. Where the Higgs sits: the ten weights of its vector are the five differences between lines at distance four, with a sign.
3. The fibre's four with the whole's sixteen: 4 x 16 is a piece of E_8 under SU(4) x Spin(10) (B1866). Not pursued.

## Dated note — 2026-12-23 (the web seat's A136; B2044)

- **Reading R is false as worded and true of the span.** Four of the sixteen lines have a definite hypercharge, not sixteen (A136, section 3). The dimensions and charges above are statements about the sixteen-dimensional space.
- **The 12 rests on the meridian's bare permutation.** The knot's own phases on the five are i and -i on its two swaps and 1 on the line it fixes, and with them the meridian is not in Spin(10) x U(1) under this page's matching (B2044). So the Standard Model's group is reached here only with the bare lift as one more choice.
- **The waves' spins:** six of the sixteen are spinors and ten are scalars (B2035), which a reading of all sixteen as one generation's states must account for (A136).
