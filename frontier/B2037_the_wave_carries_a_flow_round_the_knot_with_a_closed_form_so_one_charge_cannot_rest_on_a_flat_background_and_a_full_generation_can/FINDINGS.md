# B2037 — The wave carries a flow round the knot, with a closed form; so one charge cannot rest on a flat background, and a full generation can

**Verdict: PROVED for its checks** (the closed form by unfolding, against direct integration to eleven digits and against a solver without theta series to seven; the consequence by a short argument given
here; data-free). Main, 2026-12-23. It answers the path's row 7 in one exactly solvable case, not in the physical seat's. **0 of 19.**

## Seen first

- **Swept:** `VERDICT topic-sweep /harmonic spinor|zero mode.*(m004|figure-eight)|Dirac kernel/: 0 of 1774 arcs on main match (none); 1 register rows match (DONE 1)`.
- **What the record already holds:**
  - **B2035:** the wave, one for each hand, in one spin structure.
  - **The physical seat's Q0244 and Q0205 to Q0207:** an explicit action, and charged stationary states with the gauge field frozen. Its first missing step is the magnetic equation: the matter
    current must be orthogonal to every flat deformation. Its states and group are not the ones used here.
  - **B1992:** what the moves select is algebraic. **B2031 to B2033:** sizes as powers of a free modulus.
- **The literature:** unfolding against an Eisenstein series (Rankin, Selberg); weight-two Eisenstein sums as values of the Weierstrass function at half periods (Hecke; Damerell). Standard; the use on this wave is not found in the searches of 2026-12-23.

## The result

J = Psi* sigma Psi is a conserved current that dies away in the cusp. Let h be the harmonic 1-form dual to the fibre: a change of an abelian holonomy by an angle around the meridian adds that angle times h to the
connection. Call the integral of J against h, over the norm, the wave's **flow**. It equals the flux of J through the fibre surface.

**1. A closed form, with nothing free in it** (`verification/flow.py`):

  flow = ± 3 Gamma(1/3)^6 / (8 · 2^(2/3) · pi³ · vol) = ± 1.3873960, plus for one hand and minus for the other,

with vol = 2.0298832 the volume of the figure-eight complement.

| route | flow x volume |
|---|---|
| direct: the flux through the faces of two ideal tetrahedra | 2.81625179638 |
| closed form | 2.81625179640 |

It is a period of the Eisenstein lattice over a hyperbolic volume.

**2. It is the rate at which the wave gains energy when the holonomy turns** (`turn.py`, B2035's solver, no theta series). At angles of 0.002, 0.005 and 0.010 of a turn, the lowest eigenvalue over the angle is
1.387387, 1.387340 and 1.387173. Carried to zero angle: 1.3873959. Over the half turn to the other spin structure the lowest eigenvalue climbs steadily from 0 to 3.927 (the plate).

**3. What it means for a state at rest.** A static state on a flat background needs a magnetic field B with dB equal to the flux form of its current. By Stokes, the circulation of B along the longitude, at every height in the cusp, is then the flux
through the fibre surface.
- **One charge on one hand's wave:** that flux is not zero. The longitude at height t has length 2 sqrt3 / t, so the field's energy between heights t and t + dt is at least a constant times dt / t. It has no finite total. **No static
  field of finite energy exists: such a charge cannot rest on a flat background.**
- **Several charges:** the condition is that the charges times the hands add to zero, for every generator of the group.
- **One hand, all sixteen states of a generation, each on the same wave:** the current of every generator is J times that generator's trace, and every trace is zero. The current vanishes at every point. The flat connection with
  these waves solves the coupled equations exactly.
- **With the 3 + 2 holonomy on the meridian,** the weak doublets and the weak singlets see different spin structures, and only one of the two halves keeps its waves. The traces vanish on each half separately
  (6 x 1 + 2 x (-3) = 0; -12 + 6 + 6 + 0 = 0), so the statement holds there too.

**So flatness (S01) is not free in this case. It holds when the charges balance and fails when they do not.** Labels: FORCED within this case, by the argument above; the case itself is CHOSEN.

## What it says about sizes

The flow is a transcendental number that nobody chose and that contains no modulus. The kind of map B1992 asked for exists on the space itself: an integral of the wave. It is of order one, and no
hierarchy follows from it.

## Not claimed

- That a generation sits on this wave (B2036's reading), or that the states are occupied in this way.
- Anything about gravity, or about the energy of the filled states: the zero modes make the unturned holonomy a point where the lowest level has a corner, and the finite part of the vacuum energy was not computed.
- The physical seat's joined case: its conditions are eight at least, on other states.

## What it leaves

1. The web seat's blind computation of the flow (M125).
2. The same integral between different waves, on the figure-eight itself: couplings with no modulus. Which fields of the object join them is to be found first.
3. For the physical seat: whether its charged states can be balanced in the same way (M42).
