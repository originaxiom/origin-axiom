# Q0016 refiled (main's M236): what is looked for, before it is looked for

fam1-v1-unset-03, 2027-01-02. 0 of 19. Algebra of two-by-two and three-by-three matrices; no data.

The returned card said two things of the floor M3 (rho at least F): it was not seen to fail where the up sector reads
the conjugate of the Higgs, reading (i), and it fails where both read the same Higgs, reading (ii). Three seats found
the same. It could not be banked because the draws it rests on were named and not defined.

1. **Reading (ii) by one example, written out.** Start from the worst draws, go down by plain descent on rho - F,
round to short decimals, and keep the best. *Expect:* an example with entries of at most two decimals and rho below F
by more than 0.03. *95 in 100.* Perhaps rho can be brought to nought at a fixed F. *I do not know; 40 in 100.* 2.
**Reading (i), looked for harder.** The same descent from the 200 draws with the least margin and from 200 others.
*Expect:* no violation. **If one is found, M3 is refuted, and the card says so.** *85 in 100.* 3. The two draws of the
old card, 0 of 120 000 and 58 of 120 000, come out again with the same seed. *Sure.*

## Added after the search in reading (ii), before the decisive script's first run

The descent in reading (ii) ended on rho = 0, F = 0.0773502692 from all 40 starts, which is (2 sqrt(3) - 3)/6, so an
exact example was looked for and found by hand: h = (1, i, 0) and two channels of rank one with the same right vector.
Three such examples were tried in the old program before this was written. **Expect of `m3_by_example.py`:** the four
facts of the example true; all 500 members of the family; none of 120 000 draws below F in the conjugate reading (new
seed, and a sampler written anew with the same six modes); between 20 and 120 with one Higgs alike; the control exits 1.

## Added after the search in reading (i)

No violation from 400 starts, but every descent ran into the corner where F = 0 and rho = 0, which tests little. So
once more with rho / F as what goes down, and F kept above 0.005 and then above 0.03. **Expect:** the least ratio
stays at 1 or more; *near 1 only if the floor is sharp, which I do not know.* A ratio below 1 refutes M3 and the card
says so.

## Added after the cold reader of the card, before the second version of the script

The reader rebuilt part A from the card alone and found part B's draws weak: in the conjugate reading only 121 of 120
000 have t <= S, the only part of the floor in which the alignment counts, and all violations of the other reading lie
there. So `m3_two_readings.py` adds one million draws aimed at that part, all readings in arrays, and counts t <= S.
**Expect:** at least 10 000 aimed draws with t <= S in the conjugate reading and none of them below F; in the other
reading more than 1 000 violations among the same draws; the control fails in each half by itself.

## Added after the second run (second_run_out.txt), before the third

Part B failed by its own bar: 2 205 aimed draws with t <= S and not 10 000. No violation. The aim was then tuned with
aim.py on a seed of its own (aim_out.txt), by the share with t <= S alone: channels with second singular value U(0, 1)
give about 2 in 100. There rho is at least 79 times F. The control's factor is raised from 9 to 200 for that reason.
**Expect:** 15 000 to 25 000 of the million with t <= S and no violation; more than 1 000 violations in the other
reading.
