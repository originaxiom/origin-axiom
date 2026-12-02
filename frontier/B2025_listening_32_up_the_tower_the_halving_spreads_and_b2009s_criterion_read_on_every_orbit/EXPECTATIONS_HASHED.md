# B2025: expectations hashed before each run (2026-12-02)

`verification/EXPECTATIONS.md` was appended to, never edited. The SHA-256 of its first n bytes was printed before each
run. Each line below recomputes from the committed file; the test `verification/test_b2025_listening32.py` checks every
one, and each was matched against the hash printed in main's session before the run.

| bytes | sha256 of the prefix | written before |
|---|---|---|
| 911 | `1a04de2b6f5efb12...` | the census at mod 81 (E1 to E4) |
| 2196 | `5c05d90ccfbcaf38...` | the census at mod 243 (F1, F2) |
| 3543 | `e0ce3fa66b069c4a...` | the targeted run at mod 729 and the controls (P1 to P4) |
| 4707 | `903c6574d3404968...` | the law's census at mod 27 and 81 (L1) |
| 5953 | `7c8530d1bfd36cb9...` | the cheap law's census at mod 27, 81 and 243 (L2) |
| 7350 | `c1bb53bc809910ce...` | the left-out orbits at mod 243 (M1, M2) |
| 9714 | `ce4abeb2ebc1c16a...` | B2009's exceptions on other orbits (X1 to X3), added 2026-12-02 after the arc was filed |

The section from byte 7350 to the next one records the reduction and the proof. It was found after the runs and is not a
pre-registration.
