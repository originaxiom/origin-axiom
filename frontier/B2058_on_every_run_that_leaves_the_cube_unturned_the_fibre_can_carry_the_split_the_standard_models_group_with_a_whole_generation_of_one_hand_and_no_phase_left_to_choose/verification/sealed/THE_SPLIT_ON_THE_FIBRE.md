# Main's result, sealed before it is asked of anyone: the split 3 + 2 can sit on the fibre, where the cusp does not see it

Sealed 2026-12-24. Not an expectation: found by hand while P-895 was being computed, then checked by script. No data; no run picked.

**The trouble it answers.** The fields' leading energy brings the turn of hypercharge to phi = 1/5, SU(5)'s own centre. A whole generation of one hand stands there, but the group left is the whole SU(5).

**The statement.** Let a closed run psi with an odd number of swaps leave the cube unturned. Then psi keeps each of the three parities of the two records (the sign characters chi of the fibre's group) by itself. For each of the three
    x in the fibre -> R(x) on the common point's doublet, P^chi(x) on the five;   T -> U (= +-1) on the doublet, z in SU(5)'s centre on the five
is a flat background on the run's space, and
1. the group it leaves of SU(5) is the Standard Model's, S(U(3) x U(2)): 12 of 24;
2. at the cusp it is the same as without the parity, since chi of the longitude is 1: the leading energy does not see it;
3. the hands are the same as without it, since the doublet times chi is the doublet again: for z = exp(2 pi i phi 6Y), phi = 1/5 or 4/5, **Q, u, d, e and L each have one protected wave, all of one hand**; for 2/5 and 3/5 the ten and the five-bar have opposite hands,
   which is not consistent; for z = 1 everything stands on a wall;
4. no continuous phase is left. On the smallest such run, L P L P L P, the flat SU(5) backgrounds with T in the centre are the representations of a group of 8 elements, the quaternion group, and exactly three of them leave the Standard Model's group: the
   ones above. (3 + 2 with the parity on the 3 is not among them: its determinant is not 1.)
5. If the generations are placed on the weave's triplet (I-31, not earned), that is on the three sign characters together, **each piece has three waves, all of one hand**: the index is three. The three is put in with the triplet.

**What it costs beside the older road and the new line:** T in SU(5)'s centre (a choice among four, two of them consistent and mirror images); one of the three parities.

**Checked:** flatness, group and signs on all 13 unturned runs to size 11 (`split_on_the_fibre.py`); the wave equation on L P L P L P for all three parities, with a control the run does not keep (`wave_with_parity.py`); the group of 8 by coset enumeration.

**Against it, as far as main sees:** the finite part of the energy is higher with the parity than without, since each of SU(5)'s other bosons loses: energy permits the split and does not choose it. The neutral state stands on a wall, spread along the cusp. And all of it rests on the swap as a legal move
and on B2051's premises.

SHA-256 of the scripts at this moment:
955553e91606ea6da0981584856883bebaca34640c4ed3053ac531669a5b1a45 split_on_the_fibre.py
37240a0665e0eac3baf036567696791486a645827f00b8d315cfa1c3f4612cb8 wave_with_parity.py
