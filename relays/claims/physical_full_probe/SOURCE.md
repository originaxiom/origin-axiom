# What scalar information survives, and at what price?

Producer calculation 2026-12-28, part four of HISTORIES, CHANNEL, ORDER, SOURCE. No new assumption that the cost of crossing equals length. The upper end of the folded triangle has coordinates y>1 and area \(dy/(2y^2)\) after transverse integration. The probe at height H is the ordinary bounded function \(\sqrt{2y/H}\,\phi(\log(2y/H))\). Only the final observed sum is ordered. Throughout, every stationary equation and every linear inverse is on all the histories.

## 1. An order available from the interactions themselves

One need not import a ranking from geometry. Order by the crowd's own cost \(s_c=k\sum I(c,d)x_d\). Then
\[
 \lim_{H\to\infty}\lim_{S\to\infty}
 \frac12\sum_{s_c\le S} B_{cc}u_c^H
 =\frac23\int e^{r/2}\phi(r)\,dr .
\]
The same holds with the inner limit replaced by a sum with factor \(e^{-\epsilon s_c}\) followed by \(\epsilon\downarrow0\). These are prescriptions for reading a response, without a new scale in the limiting coefficient. They do not prove that the founding rules select an order.

Here is the proof. From HISTORIES §4,
\(2S_n-2\log n\to\log(kD_*)\), where \(S_n=k\sum_{i\le n}b_i\) uses the population tail there. For every fixed ordered remainder t,
\[
 s_{(n,t)}-2\log n\to
 \beta(t)=\log(kD_*)+2\sum_{a\in t} S_a-k\sum_d x_d L_\infty(t,d).
\]
The seam bound, the one-digit estimate and \(s_t\ge0\) give, uniformly,
\[
 -C\le s_{(n,t)}-2\log n\le C+C\sum_{a\in t}\log(1+a).
\]
Also \(s_c\ge k b_1 m(c)\). Every cost sublevel is finite.

Set \(S=2\log N\). Repeat ORDER §6 for the signed difference of the marked restriction \(n\le N\) and \(s_{(n,t)}\le S\). For fixed t the harmonic sum of that difference tends to \(\beta(t)/2\). This needs no monotonicity in n: squeeze the latter boundary between \(N\exp(-(\beta(t)\pm\eta)/2)\) after finitely many n, then send η to zero. The uniform absolute harmonic bound is \(C(1+\sum_{a\in t}\log(1+a))\) by the preceding inequalities. The ordered marked estimates still dominate the sum over t. Therefore maximum minus cost order at fixed H is
\[
 \frac13\sum_t \nu_\infty(t)\,u_\infty^H(t)\beta(t),
\]
tending to zero by ORDER §4. The remainder in CHANNEL §4 is absolutely summable against \(x u^H\). The damping makes the whole sum absolutely convergent for every positive ε by the lower bound at each marked digit, since \(\sum n^{1-2\epsilon}d_n<\infty\). Integration by parts expresses it as the average of the bounded convergent cost partial sums against \(\epsilon e^{-\epsilon S}dS\), proving the same inner limit. This does not differentiate a regulator or claim independence from *every* exhaustion.

## 2. Separate the counted input from the measured response

**Measured.** In r coordinates, integrating the probe against \(p_{\rm out}(y)=C y\) in area gives \((C/2)\int e^{r/2}\phi(r)\,dr\). Thus the leading **measured** weak coefficient is
\[
 p_{\rm out}/y:\quad 4/3,\qquad q_{\rm out}=2p_{\rm out}:\quad 8/3 .
\]
The factor two in q is notation for the comparison to the scalar action. The value for q had previously been reported by a peer on the scalar side. No scalar spectral diagonal is a premise of this calculation. No pointwise convergence is asserted.

**Inserted into the count.** The history forcing here is \(r_c=B_{cc}/(2x_c)\). A scalar driver in the counting equation would enter instead as \(P_c p_{\rm in}\). The following leading test is possible without equating the two pointwise:
\[
 \lim_{H\to\infty}\lim_{S\to\infty}
 \sum_{s_c\le S}x_c\,u_c^H\left(r_c-P_c p_{\rm in}\right)=0,\qquad
 p_{\rm in}(y)=\frac{4k}{3\pi}\,y\,1_{y>1}.
\]
This coefficient is unique among constant multiples of this profile for all bump tests. To see it, one arc gives
\[
 P_{\rm arc}(y\,1_{y>1})=2h\arccos(1/h)
   =(\pi/2)n+O(1)
\]
for h>1, with value zero for h≤1 and the same uniform error bound. Thus the driver \(C y\,1_{y>1}\) yields \((\pi C/2)\sum n d_n U_n^H\) in marked order, up to an error tending to zero by the m bound and pointwise vanishing of \(u^H\). ORDER §5 gives the limit \(\pi C D_\phi/(4k)\). The cutoff comparisons in ORDER §6 and §1 above apply verbatim to a linear marked coefficient, with the corresponding constant in front. Equating to \(D_\phi/3\) proves the formula for all three orders. A bounded modification in a fixed compact region has no effect on this test: its path integral is bounded by a constant times the path length, summable against \(x m\) by CHANNEL §§1,3.

The ratio of measured to inserted coefficients is \(\pi/k\), precisely the leading mean length per area found in CHANNEL §3. It would be a normalization mistake to identify the two without this conversion. No value of k was set by matching them. The effective profile has divergent integral in area. Its path integrals need not define an \(L^2(x)\) perturbation. Indeed even the one-digit contribution to their squared norm diverges since \(w((n))\asymp n^{-2}\). The equation above is a statement about ordered pairings, **not** application of a bounded inverse to this driver.

## 3. A strong equality fails even on primitive histories

There is no locally bounded scalar p whose integral on every history equals r. In fact it fails already on primitives. Here is the argument on this exact infinite population, without importing a compact-surface approximation.

By CHANNEL §4 and positivity some c has \(r_c>0\). Its normalized column \(v(c)=T e_c/\sqrt{x_c}\) has \(\langle v(c),M v(c)\rangle=2r_c\). Traversal j times multiplies the column by j by the periodic lift count. The forcing grows by \(j^2\) while an integral grows by j. To avoid using any repeated history as the test, append a single digit a absent from c to j copies of c. This list is primitive since a occurs once. Its column differs from \(jv(c)\) by a bounded norm independent of j, by the seam bound and \(I((a),d)\le2a\,m(d)\). Therefore r on this primitive list equals \(j^2 r_c+O(j)\). All its digits are bounded independently of j, hence all its excursions stay within a fixed compact truncation by the apex formula. The length is \(O(j)\). This contradicts a locally bounded path driver. The older finite shared-crossing obstruction motivates this test, but neither that claim nor continuity of a covariance on an arbitrary current space is needed.

This rules out **history-by-history** replacement under the given fluctuation prescription. It does not rule out a weaker equality after summing and screening, a nonlocal action or a description retaining additional variables. Section 2 is a positive result of exactly the weaker kind.

## 4. What remains open

* The rest law, positive activities, fold, k, use of reference geodesic integrals as probes, projected linear response and the cycle derivative observable are specified. A first subleading trace on a finite weak crowd does not prove the corresponding coefficient for an infinite random ensemble. Even its singly occupied types would need control. The trace itself diverges. A common regulated action giving this ordered derivative, including the derivative of any subtraction, remains to be earned.
* This is the escaping transverse-constant sector of **all** closed positive digit histories. No imposed sign has removed it. Other fields, compact-core dependence, arbitrary position tests, open paths and a nonlinear metric equation remain separate. The asymptotic profile alone does not supply a scalar function on the surface. In particular a positive \(C y\) end cannot source a bounded solution of \((-y^2\partial_y^2+2)v=2 C y\) in the transverse constant channel. The particular solution is \(C y\), and the homogeneous powers are 2 and −1.
* No physical identification, normalization, choice of state or independent physical input reduction is claimed. Independent review should try hardest to break the seam estimate, the marked conditional rate, the order of the limits or the input/output conversion.

## 5. Audit route

HISTORIES gives existence and the exact tail, CHANNEL the normalized operator and transport, ORDER the full signed summation. The tests are producer controls. The finite counts do not certify the analytic limits.

| Script | Seal | First output and failing control | Focus |
|---|---|---|---|
| verify.py | 78c52458f | RUN.txt, CONTROL.txt, --forward-only | circular count against endpoint signs |
| join.py | 652c998ec | JOIN.txt, JOIN_CONTROL.txt, --no-seam | digit joins, powers and tail Gram |
| probe.py | 54dac4977 | PROBE.txt, PROBE_CONTROL.txt, --forget-return | apex, arc, return diagonal, weighted pole |
| order.py | b454aa7bc | ORDER_RUN.txt, ORDER_CONTROL.txt, --truncate-tail | uniform saturation, length cutoff and discrete terminal moment |
