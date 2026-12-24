# B2049 — The first sealed comparison: B1949's lepton–down relations fail at orders ten and fifteen, so frame C's coupling gives the leptons no hierarchy of their own

*[2026-12-24, Review 99: read the title's last clause as "does not give the leptons the hierarchy they have". At levels divisible by 3 the coupling does give them one of their own, and it is the wrong one; see "What the wall teaches".]*

**Verdict: NEGATIVE** (a comparison with data, by a rule sealed before the look; the record's first under P-862's step 3).
At the author's word of 2026-12-23 the comparison step was brought forward. Its rule was written by main without reading
any measured number, accepted by the author, sealed in S307q (`36c3e4a4b`, SHA-256 `ad47f180…aad0d2`) and published in
S307r (`relays/THE_COMPARISON_RULE_B1949_2026-12-23.md`). sm3 made the look, its exposure committed first
(`62184544f`), the look after (`9d382b9c4`). **Both relations fail,** order 10 under each reading and order 15, as main
had expected and disclosed. By the rule's own line this is a NEGATIVE, scope: frame C, levels 5 to 30, the first two
generations. Main, 2026-12-23. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /lepton.?down|Georgi.?Jarlskog|m_e ?/ ?m_d|m_mu ?/ ?m_s/: 17 of 1788 arcs on main match (NEGATIVE 5, OPEN 2, PROVED 10); 25 register rows match`,
  as the rule's own sweep. The record already held B1698's sealed look at the order-5 lines (NEGATIVE), so order 5 is a
  control here and is not counted; B1789 and B1817 had found the lepton factor of 3 not derived in the frame; B2034 found
  the lepton–down separation to be a choice in another construction.
- **The second computation** (the rule of 2026-11-13): main recomputed X and every verdict from the printed values
  (`verification/x_check.py`, `x_check_out.txt`), with code that shares nothing with sm3's (`verification/sm3_look/`).
- **Literature:** the Particle Data Group's 2026 Review, as the rule named it.

## The look

The observable is X = (m_e/m_d)/(m_mu/m_s) = (m_e/m_mu)/(m_d/m_s): the third generation cancels, so no held-out target
is read, and each factor is a ratio within one sector, so no scale is chosen.

- **The data** (sm3, from the Review's 2026 edition): m_e/m_mu = 0.004836332 from the lepton summary table; m_s/m_d printed
  as the range 17 to 22, with no central value. The rule asked for a central value and its uncertainty; sm3 carried the
  whole range, the reading most lenient to the relations, with half its width on a logarithmic scale (0.129) as the
  uncertainty. **X = 0.082 to 0.106.** The band is the rule's factor 2 with that uncertainty in quadrature: 2.024.

| relation | prediction for X | band | verdict |
|---|---|---|---|
| order 10, reading S | 1.5757 | 0.779 to 3.189 | **fails**, by a factor 7.3 beyond the band |
| order 10, reading S-tilde | 0.6346 | 0.314 to 1.284 | **fails**, by a factor 2.9 |
| order 15 | at least 8.1 | at least 4.00 | **fails**, by a factor 37.6 |
| order 5 (control, decided by B1698) | 1 | 0.494 to 2.024 | fails, by a factor 4.6, as B1698 found |

- **Main's recomputation agrees with sm3's to every digit printed.** Nothing turns on how the range is read: the nearest
  relation misses by a factor of 2.9 beyond its band.
- **Exposure.** The look was not blind: main had disclosed its expectation (X near 0.1, all three failing) when it wrote
  B1949, and sm3 recalled the same; the rule and the predictions were fixed before the look. sm3 saw in passing one
  top-quark mass line of the Review and formed no held-out ratio (y_b/y_t stays unspent).

## What the wall teaches

Within frame C's coupling, the leptons do not get the hierarchy the data show at any level studied *[2026-12-24, Review 99: this read "cannot have a hierarchy of their own", which is false at levels divisible by 3]*. At levels not divisible
by 3 they share the down quarks' exponents exactly and the level changes only an order-one factor (B1949), and none of
those factors comes near the split the data show; at levels divisible by 3 they are more hierarchical than the down quarks, and at order 15 that misses by more than any of the others. The lepton–down split asks for a different coupling, which is the
dictionary question; B2034 found the same from another side. The record's first comparison closes a door it expected to
be closed, and it shows the procedure holding: the rule fixed and accepted first, the held-out targets untouched, the
look made by a seat that did not write the rule.

## Not claimed

Nothing about the object beyond frame C's coupling; nothing about the third generation; no held-out target read.

## What it leaves

The dictionary question, a coupling that splits the leptons from the down quarks; and the next comparison only when the
object, not a frame, makes the prediction.
