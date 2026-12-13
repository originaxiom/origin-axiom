# CLAIM CARD — Reversible storage of a relative change on five positions requires retaining the receiver frame in the stated symmetry class

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, d95503e6927e9ef6ffaafd75881e5c591452401a
- kind: theorem
- touches: none
- effect: none
- scope: frame: five positions with even relabeling, a frame is a position and an ordering of the other four; object: deterministic reversible source-preserving responses on one receiver depending only on source position x; reach: class; hypotheses: F_(g x)(g f k)=g F_x(f) k for g in A5 and all slot permutations k of the last four entries, aligned initial pair for the protocol, independently applied source motion and its inverse
- identifications: The five positions may be the quaternion subgroups in SL(2,F5), and the four slots the unoriented body diagonals of an ordered quaternion frame. This identification is proved separately in relays/claims/physical_relational_memory/REPORT.md. No physical assignment.
- definitions: Bare positions admit only identity. With frames the possible laws are identity and two inverses that cycle the three remaining labels for distinct source and receiver positions, fixing aligned positions. Under full S5 only identity remains. Either active law fixes 24 frames and has 32 triples per source. Starting at (f,f), move the source by any power of a five-cycle, write, then undo the source motion. Per active law there are five marked outcomes per f and two common-action orbits. For final quaternion frames (A,B),(C,D), tr[AC,BD] is +2 for no departure and -2 otherwise. Two L shears of the product pair return the marked pair only in the former case.
- imports: Permutations, finite group actions and quaternion multiplication. A five-position receiver and a controlled update are test premises. A cycle is not a clock.
- premises on main: GENESIS sections 2 and 3 for the letter conventions, B1600 for the quaternion precedent, B2000 for the comparison operation. The classification is proved from the stated finite model.
- decisive script: relays/claims/physical_relational_memory/check.py, SHA-256 48beed8503454615, depends on the standard library, run as python3 relays/claims/physical_relational_memory/check.py, output SHA-256 374f00d312937d86
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 374f00d312937d86
- failing control: python3 relays/claims/physical_relational_memory/check.py --move-both
- second computation: No independent rerun yet. The proof uses stabilizers and body diagonals, the producer enumerates their centralizers and checks the protocol in quaternion units.
- already on main?: Searched accc41a68 and the seat reports for two-point stabilizers, controlled conjugation, reversible records, memory reset and equivariant permutations. B1600 and B2000 give related inputs. The previous six-state rate example concerns a different space.
- what would make it fail: An additional equivariant bijection, failure of covariance, coincident marked results, a missing reset contrast, or a departure detected after moving both participants together.
