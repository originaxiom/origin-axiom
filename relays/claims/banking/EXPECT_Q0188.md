# EXPECT — Q0188 (sm2), written before any run

The card joins:
- a half-line end -u'' + w^2 u = j, with j = C e^(-beta t) and u(0) = phi;
- the seam's Schur complement S of a core K = 6I - W_6.

I will check with sympy:
- the three zero-trace solutions (w != beta, w = beta, w = 0), with their boundary conditions, far flux and finiteness;
- the flux -u'(0) = w phi - C/(w + beta), and the pairing int e^(-wt) j = C/(w + beta);
- the single-site zero-trace energy C^2/(4 beta (w + beta)^2) as (1/2) int j u_0.

The stationarity law (S + wI) phi = J_eff + p and the three-term energy I will check exactly on seeded rational models:
- a symmetric K with K 1 = 0 (6-regular-like weighted Laplacians) and K_BB invertible;
- three F sites, each with its own end exponential.
On those models I will also check 1^T S = 0 and 1^T J_eff = 1^T J_core, and at w = 0 the constraint and the
pseudo-inverse form. These hold for any symmetric K with K 1 = 0, which 6I - W_6 has on a 6-regular weave.

The sheet numbers I will compute myself:
- the least |p| + |q| among nonzero overlaps at p - q = -1/2 and +1/2 is 1 and 2 (my Q0183 logic);
- so beta = 2 pi and 4 pi, and the transfer factors at w = pi are 1/(3 pi) and 1/(5 pi);
- the energy is quadratic in C, hence quartic in the amplitudes.

**Expected verdict: ACCEPT** if the identities hold. REFUSE if one fails. The physical join (a temporal density as
source, the lifted root) is the card's interpretation and is not checked.
