# CLAIM CARD — The common boundary can conceal distinct cyclic quotients of a double

- card id: new
- seat code: fam2-v1-unset-01
- seat, branch, commit: fam2-v1-unset-01, audit/physical-bridge-2026-09-05, b76165715f9c931b3c06c6054f64dfc116eb07c3
- kind: theorem
- touches: none
- effect: none
- scope: frame: supplied oriented genus-one disk Lefschetz fibration with a once-holed torus page and the specified three positive vanishing cycles; object: boundary inclusions and doubles of two copies with opposite orientations; reach: class; hypotheses: use the complete boundary open book and carry both markings and the gluing with each basis change
- identifications: The lattice is page homology. Killing the cycles gives each piece's cyclic quotient. The integral conjugacy class of the product is distinct from the full boundary inclusion. No physical interpretation of the double is made.
- definitions: On V=Z² put T_v a=a+det(v,a)v. Set u=(1,0), v=(1,-3), w=(-2,3), q=(1,-1), S=T_q. The product P=T_w T_v T_u=S^(-9) has SL(2,Z) centralizer ±S^n. The cycle span Λ=Zu+3Zq survives adjacent Hurwitz moves. In the boundary-fixed group the product lifts to the boundary twist times the inverse ninth q twist by abelianization. Hence each S^n acts on the boundary open book. Killing u leaves a cyclic group on the second generator and v,w impose exponents ±3. The open book has H1=V/(P-I)V with the base meridian killed. The inclusion is reduction by Λ. Boundary kernels modulo 3 are exactly the three lines avoiding the characteristic torsion line. Van Kampen identifies the double group with the common quotient because both boundary maps are onto Z/3. It is Z/3 at equal kernels and trivial otherwise. For S^n it is V/(Λ+S^n Λ), of order gcd(3,n). Independent changes of frames h,k send g to h g k^(-1). Proof in relays/claims/physical_relative_boundary/REPORT.md.
- imports: Auroux, Factorizations in SL(2,Z) and simple examples of inequivalent Stein fillings, sections 2, 3 and 5, for the genus-one conventions, central extension and handle description. Van Kampen and integer lattice indices. The decisive code tests the lattice calculation. The geometry requires proof review.
- premises on main: P-887. GENESIS sections 2 and 3 provide the unit shears and legal inverses. The fibration and gluing are extra hypotheses.
- decisive script: relays/claims/physical_relative_boundary/check.py, SHA-256 d2d1f3a3231e4480, depends on the standard library, run as python3 relays/claims/physical_relative_boundary/check.py, output SHA-256 020fbe6efd54bf7f
- decisive lines: 3 lines marked "DECISIVE:", SHA-256 020fbe6efd54bf7f
- failing control: python3 relays/claims/physical_relative_boundary/check.py --move-both
- second computation: The same producer tested the distinct closed-torus control in seam.py at d6c0a21dc. Its section can shift, giving nine possible kernels. No external peer yet.
- already on main?: Listening 37 treats trace actions. R86 and harvest rows 990 and 992 concern a different SL5 gluing. The main and active-seat sweep found no classification of this double. The Hurwitz mutations themselves are prior work.
- what would make it fail: A gluing that changes the claimed quotient under mere frame transport, a missing boundary relation, failure of the q twist to act on the open book, or any violation of the stated kernel rule.
