# CLAIM CARD — Every Sturmian shear history supplies its own complete first-return observations

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 50d9c992bd3b891b896605108036b7d5375c433b
- kind: theorem
- touches: none
- effect: none
- scope: frame: common shear lattice with marked vector at five; object: successive first-return spellings on any infinite Sturmian primitive shear history; reach: class; hypotheses: cuts on the exact vector or its sign class, fixed finite depth and common chart, incoming direction and repeated label identity accessible for decoding
- identifications: Each label denotes an actual intervening primitive word. Matrix products are chronological with later shears on the left. Normalize returning signs only for the digit map. Counts refer to spellings, not distinct matrices or physical particles.
- definitions: There are 13 first-return spellings up to sign of the mark and 25 for an exact mark. At every finite depth each occurs from every direction over the mark. Normalized returns jointly generate the upper unitriangular preimage. At 125 each label digit and all pair determinants are recoverable on that single trajectory. Proof in relays/claims/physical_induced_stream/REPORT.md.
- imports: Berthé et al. Density of group languages in shift spaces Theorems 6.1 and 8.8, Maximal bifix decoding Theorem 5.10, elementary matrix arithmetic and finite covering graph rank. Direct second count in report.
- premises on main: GENESIS sections 2 and 3 for primitive shears. No pending card required.
- decisive script: relays/claims/physical_induced_stream/blocks.py, SHA-256 12d9b4bf6a872a52, depends on the standard library, run as python3 relays/claims/physical_induced_stream/blocks.py, output SHA-256 2d21b4efd99165d6
- decisive lines: 4 lines marked "DECISIVE:", SHA-256 2d21b4efd99165d6
- failing control: python3 relays/claims/physical_induced_stream/blocks.py --reset
- second computation: Producer only. Local dependency check.py at b7424d790. Its first standalone run exhausted two million letters with 321 of 325 samples, preserved in producer.txt. Separate uncompressed literal.py at f5e632e12 confirms all six coverage bounds.
- already on main?: Searched accc41a68 and lane records. B530 treats return words in other codings. B1928 uses full shift periodic orbits. Published group extension and bifix results are explicit imports.
- what would make it fail: A missing allowed spelling or incoming direction on a Sturmian history, a deficient normalized generated group, a mismatch on recovery, or loss of a distinct observation under full-state memoization.
