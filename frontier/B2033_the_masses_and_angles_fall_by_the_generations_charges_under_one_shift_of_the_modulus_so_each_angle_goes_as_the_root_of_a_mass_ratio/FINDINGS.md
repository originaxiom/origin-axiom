# B2033 — The masses and angles fall by the generations' charges under one shift of the modulus, so in reading S each neighbouring angle goes as the root of a mass ratio

**Verdict: PROVED for its checks** (the charges exact to 1e-9 at two columns; the powers measured between heights 12 and 40 at Re tau = 0.31; two
of main's five expectations failed as worded and are corrected here; data-free). Main, 2026-12-22. It explains the powers found on the
two family matrices of B2029 to B2032. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /Froggatt|residual (charge|symmetr)|T-charge|charges? of (tau|T)\b|discrete exponents/: 10 of 1773 arcs on main match (NEGATIVE 2, PROVED 8); 4 register rows match (DONE`.
- **What the record already holds:** B1691, near the cusp a covariant Higgs gives powers of one |q| fixed by charges, for one sector's masses;
  B1945, the pointwise exponents of frame C; B2029, the zero point and the 24 points obey one law with the same unitaries.
- **What is new:** the mixing angles. Because both family matrices carry the same unitaries, the up sector and the 3 share their left charges,
  and the angles' powers are differences of those charges.
- **The literature:** hierarchies from residual charges near the cusp are known in modular flavour models, and the pattern of masses and angles
  from one set of charges is Froggatt and Nielsen's. The charges here are not put in: they are read off the coupling's own law.

## The result (`verification/powers.py`, `higher.py`; expectations hashed before the run, sha256 479dd51358f4b07e)

Under tau -> tau + 1, A and F go to U_L (.) U_R† with one pair of unitaries. Their eigenphases, in turns over the heavy state's:

| reading | left | right |
|---|---|---|
| S | 0, 1/4, 1/2 | 0, 1/4, 1/2 |
| S~ | 0, 1/4, 1/4 | 0, 1/4, 1/4 |

(in magnitude; the same at Re tau = 0.13 and 0.31.) In the unitaries' eigenbases an entry falls as |q|^(l + r). In reading S, between heights 12
and 16:

| quantity | power by the charges | measured at weight -3/2 | at weight 0 | at weight 1 |
|---|---|---|---|---|
| second to heaviest, up | 1/2 | 0.493 | | |
| lightest to second, up | 1/2 | 0.494 | | |
| second to heaviest, the 3 | 1/2 | 0.489 | 0.498 | 0.498 |
| lightest to second, the 3 | 1/2 | 0.501 | **0.581** | 0.483 |
| angle 2-3 | 1/4 | 0.243 | 0.243 | 0.243 |
| angle 1-2 | 1/4 | 0.249 | 0.245 | 0.236 |
| angle 1-3 | 1/2 | 0.496 | 0.496 | 0.496 |

- **T1, T2 and T3 HOLD.**
- **T5 FAILED as worded:** the 0.581 at weight 0 is outside its tolerance. Followed higher (`higher.py`, after the run), the power there is 0.443
  (heights 16 to 24), 0.486 (24 to 32) and 0.493 (32 to 40) [corrected 2026-12-23, Review 98]. The lightest value of F passes near zero around those heights, and the power returns to
  1/2. At weight -3/2 it stays between 0.501 and 0.502.
- **T4 FAILED as worded.** In reading S~ I expected the 1-2 angle not to fall. At weights 0 and 1 it is 1; at weight -3/2 it falls. What holds is
  the reason: the two light states have one charge, their mass ratio does not go as a power (0.012 and 0.013 measured), and their order is not
  fixed: it changes with the weight and with the height.

## What it means

- **In reading S each neighbouring angle goes as the square root of the neighbouring mass ratio, and the far angle as the product of the two.**
  That is a consequence of the three charges and holds at every weight tried. The coefficients are not fixed: they move slowly with the
  height, and no value follows.
- **Reading S~ cannot order its light generations.** That is a reason inside the mathematics to prefer reading S on this structure. B1970 reached S
  from holomorphy.
- **One small quantity does all of it.** Every ratio and angle here is a power of |q|^(1/4). Nothing on the record fixes it.

## Not claimed

- Any coefficient, or that the relation is exact at finite height: at height 1.7 the angles do not follow it yet.
- That the charges select the number of generations.
- Any comparison with data. That relations of this kind are discussed for the measured angles is known to main; none was tested here.
- Up and down with different powers: here they are the same, since both sectors carry the same charges. If that is wrong for the world, this
  structure is wrong as it stands.

## What it leaves

1. The coefficients in closed form, from the two rank-one pieces of F (rows 1 and 4 at |q|^(1/5), rows 2 and 3 at |q|^(1/4); exploration).
2. An independent computation (the web seat, M124).

## Dated note — 2026-12-23 (the web seat's A131, section 5)

In reading S~ the two light states do not have one charge. They have opposite charges, +1/4 and -1/4, which this page folded to one magnitude. They fall alike because that reading is not holomorphic, so a power of |q| does not see the sign. The powers and charges in reading S are
confirmed by the web seat's own code.
