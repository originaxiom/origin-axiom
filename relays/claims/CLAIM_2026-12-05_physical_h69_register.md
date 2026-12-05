# CLAIM CARD — A word substitution distinguishes two six-move-equivalent realizable trace orbits

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, 5dc983ad124fed0fce17b938bbd021a33d202e42
- kind: theorem
- touches: P-887 (object and register tracked separately)
- effect: none — bounded mathematical observation, introduced at the owner's request. Zero of nineteen.
- scope: frame: determinant-one two-by-two matrices over Z/27 and their formal trace coordinates; object: two 48-state orbits on leaves 4 and 13; reach: single; hypotheses: the six labelled moves, joint generator squaring and equality of the full trace triple
- identifications: Isomorphism must carry each labelled move and the output equality relation. Equality of characters is the measurement. The selected modulus, two orbits and added endomorphism are explicit choices. No measurement unit or physical sector is identified.
- definitions: Let J=(0,-1;1,0). The two B matrices are (-1,9;0,-1) and (-4,18;9,-7). Use s=(tr A,tr B,tr AB) with A=J. Form each orbit using the six labelled maps in the decisive script, as in Listening 37. Multiplication of all coordinates by 19 identifies the orbits equivariantly. D squares both generators. The labelled move m takes (A,B) to (AB,B). The bit tests mD(s)=D(s) as equality of triples. It holds on 16 states of leaf 4 and zero of leaf 13, which prevents any bijection preserving this observation. Squaring can leave the starting orbit. Details and the formal-only leaf-1 control are in relays/claims/physical_h69_register/REPORT.md.
- imports: Listening 37 on main supplies the move definitions. Voice 2 on agy-002/verify supplies pow_2_2. Cayley-Hamilton gives the square-character formula. The script reconstructs the orbits and multiplies the prepared matrices directly.
- premises on main: P-887.
- decisive script: relays/claims/physical_h69_register/decisive.py, SHA-256 bbf235efcd945a16, depends on the standard library, run as python3 relays/claims/physical_h69_register/decisive.py, output SHA-256 672bc9553b677026
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 672bc9553b677026
- failing control: python3 relays/claims/physical_h69_register/decisive.py --omit-double
- second computation: same author, direct matrix products on the two preparations and trace-polynomial enumeration of the two orbits. Independent review pending.
- already on main?: H69-H70 establish labelled-action equivalence. The linked Voice 2 calculation studies squaring on other inputs. Neither source computes this equality experiment on these two realizable orbits.
- what would make it fail: A nontransported labelled edge, invalid determinant, disagreement between direct matrix and trace operations, or different equality counts on either orbit.
