# First distinction and uniqueness · 2026-12-17 · before execution

Treat the candidate in this test as a hypothetical foundation only.
Use a domain V that can be empty. A record registers a finite subset
of V. Start all views equal. A next view is the set of previous views
of its contents. Distinct records must differ eventually. Every
nonempty finite subset must be registered. No built-in labels,
multiplicities, external clock or guaranteed inhabited domain.

Predictions to try to refute

1. Of all 66067 labelled graphs on zero through four records (loops
   included) the empty graph and singleton self-loop alone pass both
   conditions. All 50977 graphs on two through four records with
   no empty row have just one distinguishable view.
2. Keeping multiplicities instead should separate the leafless
   three-record example in check.py and its next two completions
   of sizes 7 and 127. This checks premise sensitivity.
3. In the finite-rank example all 1, 2, 4, 16, 65536 possible shapes
   occur through depth four.
4. At each of eight positions and depths one through sixteen, the
   indicated finite tree should imitate the infinite chain at that
   depth and differ at the next one. The eight chain positions
   themselves should be distinct by depth twelve.

Run python3 relays/claims/physical_first_distinction/check.py and
expect exit zero with four decisive lines. With --assume-unique demand
that the stated depth already excludes the finite mimic. Expect
exit one without traceback, "a finite view admits a different
continuation". Preserve any failure. The proofs for arbitrary
domains and depths must be given separately. No held-out inputs.
