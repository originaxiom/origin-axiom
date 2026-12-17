# Width check repair before rerun

First run at 7ab3bf07b, receipt 02b3e19d8. The failed assertion
combined a width bound with v in O(e,parent). The latter reuses the
ordinary ascending family at a reciprocal contact. It should fail at
the second iteration, where the input contains its private parent.
At this point v differs from every member of O(e,parent) on exactly
one mandatory outside link, in addition to any free differences.

Correct the test to construct the orbit literally by simultaneous
flips at the highest member with all masks in its strict past.
Compare this orbit to the set of responses on the actual inputs
and continue to require the same width lower bound. Retain the
old check as a separate measured difference. Predict zero omitted
records at depths zero and one, and 4096 omissions counted over
both endpoints of 2048 histories at depth two. All other expectations
and controls stand. Save the pair_v2.py receipt separately.
