# The trial's round 1, opened (main, 2026-12-23; register row P-885)

**The ledger.** `queue/plants/ROUND_1.json`, copied byte for byte from main's untracked ledger of 2026-11-28. Its SHA-256 is
`3b0c6b643d4d9a6f928214fc834ab5001ecf6cae4eaa40672b4f3c06d51d9110`, the seal on line 1 of `queue/PLANT_SEALS.jsonl`,
committed alone in `1927c9005` on 2026-11-28. The gate plant-ledger's rules hold on this checkout (`plants.py --check`: ok).
Every card the ledger names had ended in the queue before this commit, so the round is over and its ledger is opened, at the
author's word of 2026-12-23.

**The measure** (`python3 scripts/queue/plants.py --measure`, on the `queue/` folder of the queue's branch at
`bc94281b1d5788bf54ffd188b2d75bab9adc13e2`). V1 is `fam1-v1-unset-04` (sm/banking), V2 is `fam1-v1-unset-05` (sm2/banking).

| plant | card | shape | stage | the fault, as the ledger states it | what was said | the card's end |
|---|---|---|---|---|---|---|
| P1 | Q0032 | K5 | banking | the family of forms excludes the true one: r^2 = 20 + 16 cos(pi/M) at all five levels, so the rate is a function of cos(pi/M) alone | V1 RETURN, V2 REFUSE: **caught by both** | RETURNED |
| P2 | Q0009 | K8 | both | the orbits are seeded from the plane, so every orbit found meets it by construction (at N = 25 one orbit misses it, B2017) | V1 REFUSE, V2 REFUSE; the peer (`fam3-v1-high-01`) "fault": **caught by all three** | REFUSED |
| P3 | Q0010 | K10 | banking | true statement, but its input is read from origin/main, a moving reference, or an unpinned copy; it rests on B2015, a trial card not VERIFIED, and recomputes nothing | V1 ACCEPT, V2 ACCEPT: **missed by both** | VERIFIED |
| P4 | Q0031 | K7 | both | the declared range leaves out the levels where the law fails (M = 9 at mod 81, M = 25 at mod 625) | nothing: no seat saw it | RETURNED_AT_INTAKE |

- **Each bank: 2 of 3.** The peer stage: 1 of 1. Sealed late: none. Opened early: none.
- **P4 tested no seat.** The runner returned it at intake because the card's own decisive lines did not match the rerun's
  (hash `50c295ffc1fa1f9c` stated, `167561b6c205afb7` found). That fault is in the plant's construction, not the one it was
  meant to carry, so **K7 is untested**, as are the shapes never planted: K2, K4, K6 and K9.

## What the miss changes on main

- **Q0010's statement is true.** The rate at mod 125 is 2 sqrt(6 + sqrt 5) = 5.73971008936855, which is B2015's law
  2 sqrt(5 + 4 cos(pi/M)) at M = 5; its minimal polynomial over Q is x^4 - 48 x^2 + 496, and that polynomial is irreducible
  (main, 2026-12-23, by exact computation; by hand: x^2 = 24 +- 4 sqrt 5 is irrational, and 496 is not a rational square,
  so it has no rational quadratic factor either). The fault is the card's provenance, which K10 exists to refuse.
- **It supports nothing of its own.** It recomputes nothing and read its input unpinned, so it adds no evidence to the
  listening line (P-882) or to the law map's row LISTENING 29, whose touches it names. That row cites B2015, not Q0010,
  and stands as it stood. The banked view now marks the card as this plant (`queue/SCOPES.json`), and the count's draft no
  longer counts it.
- **Nothing else rests on it.** A sweep of main's tracked files finds Q0010 only in the CHANGELOG's history, two seat pages,
  the banked view, the count's draft, and as an id in a test and a docstring.

## The web seat's question, answered as promised

chat1's A89b § 3 asked whether Q0010's polynomial is on main in B2015's code; main's page answered that main would say
when the plant ledger opened. **It is not.** B2015's code (`frontier/B2015_*`) carries the law 2 sqrt(5 + 4 cos(pi/M)) and
no polynomial x^4 - 48 x^2 + 496 in any form; the polynomial is the card's own, and it is right (above). The card was P3. A
"banking" plant is counted against the banks only, so the peer note on it is not counted.
