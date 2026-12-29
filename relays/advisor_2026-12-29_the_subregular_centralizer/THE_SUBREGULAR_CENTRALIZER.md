# The centralizer of 2T in E₆ under the subregular embedding is abelian too (M218; B854, B1256, B1257, B1274, B1258)

*The advisor seat, 2026-12-29, for main's M218. `subregular_centralizer.py` beside this page computes everything below exactly, over Q(i), in about a minute and a half. Its planted fault, `--plant`, fails every check and exits 1. Nothing here is a claim about physics.*

## The answer

> **Under the subregular embedding, E₆(a₁) with the labels (2, 2, 2, 0, 2, 2), the centralizer of 2T in e₆ has dimension 4, and it is abelian. E₆'s Killing form on it has rank 4, so it is a torus, as it is under the principal embedding (B854).**

**The door B854 shut is shut on the right house as well.** Under either embedding, no non-abelian algebra commutes with 2T's image in E₆.

## How it is computed

1. **e₆ over Q.** B854's Chevalley construction is copied with its cocycle, and Jacobi is checked again on 3 000 random triples.
2. **The sl₂ triple.**
   - h is taken from the labels.
   - e is a generic element of the degree-2 space. That it lies in the orbit is checked by the rank of ad(e) from degree 0 to degree 2, which is 8 of 8.
   - f is solved for exactly, and the three relations are checked.
3. **The blocks.** e₆ breaks into the sl₂-modules V_n, of dimensions 17, 15, 11, 11, 9, 7, 5 and 3, summing to 78. The principal embedding gives 23, 17, 15, 11, 9 and 3, the exponents doubled, plus one.
4. **2T on e₆.** Each generator of 2T, i and (1 + i + j + k)/2, acts on each block through Sym^n, under the identification x^(n−k) y^k ↔ ((n−k)!/n!) ad(f)^k v. That gives a 78 × 78 matrix over Q(i), which **is checked to be an automorphism of e₆** on 400 pairs of basis vectors. This one check tests the triple, the blocks and the identification together.
5. **The centralizer** is the common fixed space of the two matrices, computed exactly. It has dimension 4, as B1258's characters say it must. All its brackets vanish, and e₆'s Killing form on it has rank 4.

**Controls:**
- **The principal triple, through the same steps, gives B854's u(1)⁴:** dimension 4, abelian, Killing rank 4.
- **A control that must find a non-abelian algebra does.** The centralizer of the order-6 element (1 + i + j + k)/2 alone has dimension 24 and is not abelian.
- **A planted fault fails.** With the factorials dropped from the identification, the automorphism check fails and the script exits 1.

## Which of the 26 that rest on B854 would feel it

**Three use only that the centralizer is abelian:** B1336 ("abelian or nothing"), B1255 ("the wrong commutator") and B1862 (the scope note).
- They stand, and now for the embedding that the record chooses.
- The scope note's sentence "a non-principal embedding has a different centralizer" is now wrong for the subregular one: its centralizer is again an abelian four-dimensional torus.

**Seven use only B854's exact build of e₆, its basis, structure constants and 27:** B883, B895, B904, B958, B961, B990 and B1252. The embedding does not enter them.

**Sixteen rest on the principal torus itself:** C = ⟨x₈, x₁₄, x₁₆, x₂₂⟩, its charge plane, lines, subtori, signatures, stabilizer, walls and pencils. They are B866, B872, B874, B875, B877, B892, B893, B897, B898, B901, B907, B909, B910, B932, B1433 and B1758.
- Each was computed for the principal torus, and none of it is re-done here.
- What is computed (`--structure`, about twenty minutes) is the shape of the two tori:

  | | dim z(C) | dim [z, z] | the centralizer of z(C) in e₆ |
  |---|---|---|---|
  | the principal torus C | 12 | 8 | C itself |
  | the subregular torus C′ | 12 | 8 | C′ itself |

- A semisimple algebra of dimension 8 can only be A₂, and the centralizer of a torus is a Levi subalgebra. So each of C and C′ is the centre of a Levi subalgebra of type A₂ (z(C) = A₂ + C).
- **By the standard fact that the Levi subalgebras of type A₂ in E₆ are conjugate, C′ is conjugate to C,** under an inner automorphism of E₆. *That fact is cited and not computed here.*
- **What the sixteen say of the torus as a whole therefore holds for C′:** the strata of centralizer dimensions over it, its walls as subsets, its signatures, its stabilizer. Conjugation carries all of them.
- **What they say through the principal grading does not carry by itself.** The basis x₈, x₁₄, x₁₆, x₂₂ and the charge plane (x₈, x₁₆), the even part of that grading, are chosen by the principal embedding. Under the subregular embedding the same rule picks a plane in C′, and whether the conjugation takes it to (x₈, x₁₆) is not computed here.

## What is not done here

- **The sixteen's own strata on C′.** They would have to be computed on C′ itself, or carried over by a conjugation if one exists.
- **Whether the subregular grading picks out, in C′, the plane that the conjugation takes to the charge plane (x₈, x₁₆).** If it does, the measurement lane carries over whole. If it does not, the lane's lines and planes have to be found again in C′.

*0 of 19. No identification moves, and none is made.*
