# CLAIM CARD — A single direction trajectory reads return order at 125 with optimal fixed and adaptive costs

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 2cd51b282569b611273edee1a78dc4d7c62af45e
- kind: theorem
- touches: none
- effect: none
- scope: frame: common lattice over a horizontal marked vector modulo five; object: two unknown fixed positive-sign returns from the upper unitriangular preimage and successive directions over the mark; reach: class; hypotheses: initial and every intermediate projective direction known, exact labelled reuse with unit cost per positive return and no other information
- identifications: The signal is the signed determinant of (b mod 5,c/5 mod 5) for matrix entries a,b,c,d. Schedules name return labels in time order. A Sturmian schedule of returns is a separate hypothesis from a Sturmian word of primitive shears. No physical apparatus assumed derived.
- definitions: Modulo 25 the direction trace loses the signal. At 125 an exact criterion by distinct incoming residues gives optimum worst-case costs ten fixed calls and six adaptive calls. All Sturmian schedules of the two return labels eventually suffice. Proof in relays/claims/physical_direction_stream/REPORT.md.
- imports: Matrix arithmetic, interpolation over F5, irrational rotation density and the one-letter instance of Balková et al. Theorem 3.3, also derived in the report.
- premises on main: GENESIS sections 2 and 3 for positive letters and the common lattice. No pending card used.
- decisive script: relays/claims/physical_direction_stream/check.py, SHA-256 5074c8700afd25c9, depends on the standard library, run as python3 relays/claims/physical_direction_stream/check.py, output SHA-256 48691db7e657c62c
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 48691db7e657c62c
- failing control: python3 relays/claims/physical_direction_stream/check.py --short
- second computation: Producer only. Direct projective tables checked against a blind interpolation decoder for every ordered action pair from one start. All starting residues checked separately for visit coverage.
- already on main?: Searched accc41a68 and physical reports for schedules, quadratic interpolation and prefix residues. The earlier relative loop and marked vector results use different observables.
- what would make it fail: A missing polynomial in the stated class, a collision under either full schedule, a shorter universal procedure in the same model or a Sturmian return schedule failing the stated visits.
