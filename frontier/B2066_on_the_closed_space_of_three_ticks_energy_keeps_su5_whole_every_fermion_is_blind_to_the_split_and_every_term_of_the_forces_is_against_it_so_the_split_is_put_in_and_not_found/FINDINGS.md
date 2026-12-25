# B2066 — On the closed space of three ticks energy, at one loop, keeps SU(5) whole: no free fermion can feel the split, and every term of the forces is against it; so the split between strong and weak is put in and not found

*[2026-12-25: read up to the half-turn the split stands on every closed odd history, with nothing on a record for energy to lower: B2074.]*

**Verdict: NEGATIVE** for the hope that energy would choose the split (exact, by hand and by two computations of main's; one loop; data-free). Main, 2026-12-25. Read hostilely the same night by agy-002 (M128, harvest row 2205), which made the traces, the signs and the list of fields again with its own code, its expectations first: the result stands, *for one loop and fields without interaction*, and four sentences said more than that; they are mended below. (The page's first form said "provisional"; this is its second computation.) **Row 8 of B2064's table.** A weave result about the least closed history with room for the split (B2065); it is not chosen. **0 of 19.**

![Energy of each way of splitting SU(5), against the shape of the crystal](figures/the-split-costs.svg)

## The question

Two of the choices left (B2064, B2065) are that a sign sits on the fibre, and that it is the count's own, 3 + 2. If the energy of the line's own fields put the sign there, both would go. On an open run the question had no answer, because the energy grows without bound toward the open end, and which part of it counts would have been one more choice (B2057, M117, M152; P-903). **On a closed run there is no such end, and the energy is a
number.** And three ticks closed is flat (B2064), so the number is a sum one can write down.

## What is put in

- B2064's table with the least axis, rows 1 to 6 (row 7 follows, B2065), for the run of three ticks.
- SU(5)'s bosons and the matter, massless, at one loop. (A mass would change nothing: section 3.)
- Four further dimensions, flat and without end. *(Not said here until Review 100, though the sum uses it, and the note on sm3's three numbers in section 4 says that the answer comes from there.)*
- On the fibre signs only, and nothing along the run (B2065).

## Seen first

- **Swept:** `VERDICT topic-sweep /(fermion|spinor|matter).{0,60}(blind|cannot feel|cannot tell|absorb).{0,60}(sign|parit|split)/: 0 of 1806 arcs on main match (none); 0 register rows match (none)`; `VERDICT topic-sweep /(energy|potential).{0,60}(choose|choos|select|decide|prefer).{0,60}(split|breaking|3 ?\+ ?2|unbroken)/: 1 of 1806 arcs on main match (PROVED 1); 1 register rows match (DONE 1)`;
  `VERDICT topic-sweep /(Pbca|Pa-3|Hantzsche|flat (three-)?manifold|crystal).{0,80}(energy|spectrum|zeta)/: 0 of 1806 arcs on main match (none); 0 register rows match (none)`.
- **B2036** found on the older road, at the cusp of one knot, that the leading energy is lowest at an unbroken group and never at 3 + 2; **B2057** the same lesson for the turn of hypercharge; **M152** that for functions a split on the fibre always costs. B2058 has that the common point absorbs a sign on the fibre.
- **Literature** (two searches, 2026-12-25; extracts only): that energy fixes a field round a loop is Hosotani's mechanism. Haba, Hosotani and Kawamura (arXiv:hep-ph/0309088) find for SU(5) on an interval, with some matter contents, that the Standard Model's group lies in the class of lowest energy; there the reflection itself acts on SU(5), which on a closed run cannot stand (B2065). Energies of scalar fields on the closed flat spaces that can be oriented: Lima and
  Muller (arXiv:gr-qc/0605112). Nothing was found for a flat space with special points and a sign.

## 1. The space

a is a half-turn about x with a shift, b one about y, a b one about z, T is minus one: space turned round a point. The relations leave three lengths X, Y, Z free and nothing else (`verification/crystal_of_three_ticks.py`). The even words that turn nothing are pure shifts. The three signs that can sit on the fibre are the three parities x, y, z: the parity x is +1 on the half-turn about x and -1 on the other two.

The fields on the fibre that commute, with nothing along the run: fourteen, of six kinds, the SM seat's list (row 2200): SU(5) whole, 4 + 1, 3 + 2, 3 + 1 + 1, 2 + 2 + 1, 2 + 1 + 1 + 1. *Six more do not commute, and this page had left them out (M128; B2058 counts them): the undisturbed state itself sits on two of the five, or on two pairs of them. They leave the matter with an anomaly, -6 x_1 x_2 x_3 for the five of the first sort and 4 (y_1 + y_2)(5 y_1^2 + 4 y_1 y_2 + 5 y_2^2) for the one of the second (`verification/six_that_do_not_commute.py`), so by B2065's rule they cannot stand on a closed run. The fourteen are those that can.*

## 2. No free fermion can feel a sign

The spin of this space goes along a as the unit quaternion i, along b as j, and T is a number on it. A sign on a and b is undone by a quaternion: i undoes (+, -), j undoes (-, +), k undoes (-, -), and each commutes with T (`verification/blind_fermions.py`). On matter, which carries the undisturbed state as well, the quaternion acts on the state and commutes with everything else. On the space's own spinor alone it does not commute with the wave operator, and goes together with the crystal's half-turn (x, y, z) to (x, -y, -z), which is a symmetry of the space (M128). **So a free spinor with a sign on the fibre has the same waves as one without, whatever mass it has that SU(5) allows.** At one loop matter's energy is the same for all fourteen, and so
is that of any fermion one might add. *It is not so once the forces act between the states: a boson that carries the sign joins the weak doublets to the singlets, so at two loops matter does feel the split (M128).* (For matter that carries the undisturbed state this holds on every run, B2058.)

## 3. Every term of the forces is against it

The energy of a boson of SU(5) is minus a sum over the space's own motions g: (trace of g on its five polarisations) x (its sign on g) x something positive. The traces are 5 for a shift, **1 for a half-turn, 3 for a mirror,** and -1 for minus one. On shifts and on minus one every sign is +1. So a sign can only take away from terms that lower the energy: **a boson with a parity always costs, whatever the three lengths,** and with a mass as well, since the
positive something stays positive.

| the five | bosons with a sign | energy above SU(5) whole, equal lengths | group left |
|---|---|---|---|
| whole | 0 | **0** | SU(5) |
| 4 + 1 | 8 | 8 | SU(4) x U(1) |
| **3 + 2** | 12 | 12 | **the Standard Model's** |
| 3 + 1 + 1 | 14 | 14 | SU(3) x U(1) x U(1) |
| 2 + 2 + 1 | 16 | 16 | SU(2) x SU(2) x U(1) x U(1) |
| 2 + 1 + 1 + 1 | 18 | 18 | SU(2) x U(1) x U(1) x U(1) |

in units of one such boson's cost at equal lengths; at other lengths the numbers change and SU(5) whole stays the lowest (`verification/energy_of_the_split.py`; the figure). A second way, by the waves and not by the closed paths, gives the same sums (`verification/check_by_waves.py`).

## 4. What the wall teaches

- **At one loop energy does not choose the split.** The two choices of row 8 stay two, and the count stays as it was (B2065, section 6). Left to itself the line's closed history has SU(5) whole and one generation: on the tick because the split has no room there, on three ticks because it costs.
- At this order no other matter can change that, since no free fermion can feel it. Only a boson could, and it would have to be one that T turns round: a field without spin, odd under T. At equal lengths nine full sets of SU(5) of such fields would be needed to outweigh the forces. The line has none.
- *If something did favour one parity and no other, it would take 3 + 2 and not 4 + 1:* the bosons that carry one parity alone are 8 for 4 + 1 and 12 for 3 + 2, the most even parting of five. So what is missing is a reason for one sign, and not for the 3 and the 2. *(M128: and the other two signs must be kept out. On three ticks with equal lengths the three are alike; what favours one favours all, and then 2 + 1 + 1 + 1, with eighteen, would win, which is not the Standard Model's group. A history with a single sign has no such rival: B2067.)* *(sm3, harvest row 2208, made again by main: all of it is three numbers. The energy of the signs is minus the sum of k t^2 over the three directions, t the trace of the five on the half-turn about that direction, which is odd since five is. As soon as one direction is unlike the other two, its k positive and theirs negative, 3 + 2 is the lowest, whatever the sizes, and 4 + 1 never is; with all three k negative it is 2 + 1 + 1 + 1. With four dimensions beside the three every k is positive on every shape, and that is where this page's answer comes from. So what is missing is a reason for one direction to be unlike the other two.)*

## Not claimed

- Anything for the bosons on runs whose closed space is not flat. There the shortest paths go the same way (a turn by any angle has a trace of at least 1 on the five polarisations); the whole sum was not looked at.
- That the split could not stand: each of the fourteen fields is at rest there, and leaves one whole generation (B2065). It costs, and nothing says how a costlier state would be left.
- That energy at one loop is what decides between them. Two loops, or a space that gives way. That the size of the space is fixed.
