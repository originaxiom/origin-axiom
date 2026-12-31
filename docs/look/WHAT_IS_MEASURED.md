# What is measured: names, sources, editions, sizes and schemes, and no value

*The builder, 2026-12-30, for docs/READY_TO_LOOK.md section 2 (M229, tool 2).* **No value, no error, not even roughly.** *The file of values is made on the day of a look and not before.*

**The machine half** is `scripts/look/measured.json`. The form (tool 1) names its measured entries by these keys, and `scripts/look/form.py` refuses a key that is not on the list.

## Three rules

1. **The edition is fixed on the form at the seal,** by name and date. *A newer edition that comes out after the seal is not used for that look.*
2. **Nothing at the size of a history is measured.** A weight or a strength there is carried from one of these by a stated rule, and the form names that rule (its *carried there by*).
3. **Where a scheme hangs on a number, the form says which one.** *A number in one scheme beside a prediction in another is no comparison.*

## The list

| key | what | kind | said at | does a scheme hang on it? |
|---|---|---|---|---|
| m_u, m_d | the lightest u-kind's and d-kind's weights | mass | at 2 GeV | yes, MS-bar; only ratios are clean |
| m_s | the middle d-kind's weight | mass | at 2 GeV | yes, MS-bar |
| m_c, m_b | the middle u-kind's and the heaviest d-kind's weights | mass | each at its own size | yes, MS-bar |
| m_t | the heaviest u-kind's weight | mass | the direct measurement is the event generators' mass | **yes, and which mass it is, is not settled** |
| m_u_over_m_d, m_s_over_m_d | ratios of the light weights | mass ratio | the same at every size, to first order | no, at the order that matters |
| m_e, m_mu, m_tau | the e-kinds' weights | mass | the pole | no |
| V_ud … V_tb (nine) | the share of each u-kind in each d-kind, as a modulus | quark mixing | low energy, but V_tb at the heaviest u-kind's own mass, in its decays and its single making (M237); it runs only at the history's size | no |
| J_q | the quarks' invariant of matter against its opposite (Jarlskog's) | quark mixing | low energy | no |
| delta_q | the quarks' phase | quark mixing | low energy | no, but it hangs on the parametrisation, and J_q does not |
| alpha_s | the strong force's strength | strength | at M_Z | yes, MS-bar |
| alpha_em_0, alpha_em_MZ | the electric strength at no energy, and at M_Z | strength | — | the second: MS-bar, and the hadrons' share in the running |
| sin2_theta_W | the weak mixing | strength | at M_Z | yes, MS-bar; the on-shell definition is another number |
| G_F | Fermi's constant | strength | at no energy | no |
| M_Z, M_W, M_H | the heavy states' weights | mass | the pole | a convention for the first two; *M_W's measurements do not all agree* |
| v | the Higgs's value | derived | — | it is G_F said otherwise, not a separate measurement |
| dm2_21, dm2_3l | the neutral ones' differences of squared weights | neutral mixing | low energy | no; *the ordering is a choice with two answers* |
| theta_12_l, theta_13_l, theta_23_l, delta_l | the neutral ones' angles and phase | neutral mixing | low energy | no; *theta_23's octant and delta's value are not settled* |

**The sources:**
- the Particle Data Group's Review of Particle Physics, for all but the neutral ones. *The record has used its 2024 edition and the 2025 update.*
- NuFIT, for the neutral ones. *The record has used 6.0 and 6.1.*

**Every key is a name,** so that a form can write an observable as an expression in its entries (tool 3).

**What a form must still say beside a key:** which of the possible entries is meant. *The heavy u-kind's row* is V_td and V_ts; *the heavy d-kind's column* is V_ub and V_cb (the first misreading of the sheet).
