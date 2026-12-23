# B2034 — Acting on all the matter alike, the coupling makes leptons and down quarks one matrix again, whatever the weight

**Verdict: PROVED** (exact, in fractions; data-free). The finding is the web seat's (its A131, section 6, on main's B2032). Main recomputed it on
2026-12-22 with separate code before accepting it. It corrects what B2032 says its rule does. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /leg|both matter|one-body|ordering constant/: 78 of 1774 arcs on main match (NEGATIVE 8, OPEN 14, PROVED 56); 37 register rows match (DECLINED 1, DONE 21, QUEUED 15)`.
  Read of these: B2032 and its rule; B2029, the two blocks; B1951 and B1952, the dictionary; P-627 (singlets that read a leg's twist).
- **The literature:** the sum of an algebra's action over the legs of an invariant form is zero; standard. Nothing here is new as mathematics.

## The result (`verification/legs.py`)

A down-type or lepton coupling is a trilinear form on a ten, a five-bar and the Higgs's five-bar. B2032's rule puts one operator on "the matter
states", and evaluated it on the five-bar only. The ten is a matter state too. A is the zero point's coupling and F the sum over the 24 points:

| the operator acts on (ordering 5/2) | down quarks | leptons | separate? |
|---|---|---|---|
| the five-bar alone | (3/2) A - F/6 | (3/2) A + F/4 | yes: B2032's case |
| the ten alone | -(1/2) A - F/12 | -(1/2) A - F/2 | yes, differently |
| **both matter fields alike** | **A - F/4** | **A - F/4** | **no: one matrix** |
| the Higgs alone (its A part depends on how the Higgs is filled) | (3/2) A + F/4 | (3/2) A + F/4 | no |

- **It holds for every ordering constant:** the identity gives 6 - 2c on both. With weight a on the ten and b on the five-bar, lepton minus down is
  (5/12)(b - a) F. Only equal weights cancel it.
- **The reason:** the form is invariant, so for a traceless operator the three legs sum to zero (checked on all 250 components). Acting on all the
  matter is acting on the Higgs with the other sign, and the Higgs is a doublet, so only the 2-block enters.

## What it corrects

- **B2032:** "matter in the Fock space with empty and full alike" does not give the weight -3/2 and the factor 3. The five-bar without the ten does. That
  is one more choice, and nothing on the record picks it. The separation of leptons from down quarks is open again (P-294). The arithmetic of B2032
  stands, and so does its reason for the ordering 5/2.
- **In the cusp** the heaviest generation's factor is 3 on either matter field alone. On both together the heaviest state drops out (the web seat's F3).
- **B2033, one sentence** (the web seat's section 5): in reading S~ the two light states have opposite charges, +1/4 and -1/4, not one charge. They fall alike
  because that reading is not holomorphic, so a power of |q| does not see the sign.
- **B2029, B2030, B2031 and B2033's powers in reading S** are confirmed by the web seat's own code, with a closed form for the zero point's coupling.

## Not claimed

- That no reason exists for acting on one matter field. None is on the record.
- Anything about a coupling that is not a one-body operator on these states.
