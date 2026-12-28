# Sum all histories before moving the probe

Producer proof, 2026-12-28. Assumptions and notation in HISTORIES.md and CHANNEL.md, included in this same submission. No use of a finite crowd formula as a theorem about infinite crowds.

## 1. Statement

Keep k positive and fixed. At *any* minimizing population from HISTORIES, set
\[
 b^H_c=P_c(f_H/\sqrt H),\quad
 u^H=x^{-1/2} M \sqrt{x}\,b^H,\quad
 J_H(\mathcal C)=\tfrac12\sum_{c\in\mathcal C}B_{cc}u^H_c,\quad
 B=T M T.
\]
Here square roots act diagonally. M is the inverse of the complete normalized Hessian on its range, zero on its kernel. The cutoff acts **only on the last sum**. No boundary is imposed on the inverse, population, or histories interacting with the measured ones.

For each sufficiently high H take first the limit over all histories of maximum digit ≤N as \(N\to\infty\). This sum exists. It also exists with the reference geodesic length cutoff \(2\log N\). The limits can be compared explicitly. With **either** convention,
\[
 \boxed{\displaystyle \lim_{H\to\infty}\lim_{N\to\infty} J_H
       =\frac23\int_\mathbb R e^{r/2}\phi(r)\,dr .}
\]
For every nonzero nonnegative smooth compact bump, for H sufficiently large, the individual-history series is **not absolutely convergent**. Both signs have infinite sum in magnitude. The particular summation is consequential. We do not claim that ordered sums define the unique variation of an infinite action.

## 2. The law of the remaining digits when one is marked

Write \(\mathbb E_n\) for expectation over ordered remainders t after a distinguished occurrence of n:
\[
 \nu_n(t)=j(n,t)z_{(n,t)}w((n,t))/d_n,\qquad c=(n,t).
\]
Here j is repetition count, not list length. A cyclic list has \(N_n(c)/j(c)\) distinct rotations beginning at n, which proves the normalization. For a function of c this is precisely the average weighted by \(x_cN_n(c)/d_n\). The seam estimate implies \(\nu_n(t)\le C(1+m(t))w(t)\) with \(w(\varnothing)=1\).

Two useful quantitative facts are
\[
 L((n,t),d)=L_\infty(t,d)\quad(n>2\max d+1),\qquad
 \sum_t(1+m(t))^p|\nu_n(t)-\nu_\infty(t)|=O_p(1/n).
\]
Here \(L=2K-I\), and the limiting distribution gives *every* fixed finite remainder positive mass. For the first assertion expand I into the matches of HISTORIES §2. Empty and constant middles are stable above the longest digit of d. In a scored comparison the common part inside the marked run cannot have more consecutive equal letters than that longest digit. The two end letters of the comparison can add at most two places. No scored interval can traverse the full marked run when the displayed strict threshold holds. Any touching it can be placed relative to the same left or right end after extension (the interval has unlike endpoints, so cannot be internal). This bijection applies to each copy in the double, even across a wrap. K has already stabilized as well.

To prove the second assertion, divide the weight of \((n,t)\) by \(\exp(-2S_n)\) with S from HISTORIES. Its log is
\[
 -2\sum_{a\in t} S_a + k\sum_d x_d L((n,t),d).
\]
The error from the limiting expression is bounded by \(C(1+m(t))/n\), since
\(\sum_{\max d\ge(n-1)/2}x_d m(d)=O(1/n)\) by the marked bound. Both exponentials are bounded by \(Cw(t)\) by the seam estimate. Bound their difference by the larger times the log difference. The factor jz differs from one only if t contains n, then by at most \(1+m(t)\). Its weighted error is \(O(d_n)\) by CHANNEL §1 on ordered strings. Normalization is bounded below by the empty remainder. This proves the assertions. All polynomial length moments here are in the number of digits.

## 3. A bounded return, even if there is a null direction

Use \(L^2(x)\) for the norm \(\|\sqrt{x}u\|_2\). First take a solution of
\[
 u_c + k\sum_d I(c,d)x_d u_d=b_c,\qquad |b_c|\le C m(c),\qquad u\in L^2(x).
\]
This includes a null vector in population coordinates when b=0. Write
\[
 U_n=\mathbb E_n u,\quad t_n=2k\sum_a\min(n,a)d_a U_a,\quad t_0=0,\quad
 R_c=k\sum_d L(c,d)x_d u_d .
\]
We use t with a subscript for the returned value and t without one for a remainder list. By CHANNEL §1,
\(\sum d_a|U_a|^2\le C\|u\|_{L^2(x)}^2\), hence \(t_n=O(\sqrt n)\) and \(|R_c|\le C m(c)\|u\|_{L^2(x)}\). The exact equations become
\[
 u_c=b_c+R_c-\sum_{a\in c}t_a,\qquad
 U_n=F_n-t_n,\quad F_n=\mathbb E_n[b_c+R_c-\sum_{a\in t}t_a],
 \qquad -\Delta t_n=2k d_n(F_n-t_n).
\]
Here \(\Delta t_n=t_{n+1}-2t_n+t_{n-1}\). These are full equations. The mixed matches have stayed in R. In particular F is bounded since \(\sum_a \sqrt a\, d_a<\infty\) and §2 controls the remainder, using the ordered marked bound.

The positive difference operator \(-\Delta+2k d_n\) gives \(|t_n|\le\sup |F|\). Compare both signs with \(\sup |F|+\eta n\) on a finite interval, use sublinear growth on its distant boundary, then take \(\eta\downarrow0\). A positive interior excess is impossible at its maximum. Thus \(|u_c|\le C' m(c)\), uniformly for bounded input constants and bounded solution norm.

For \(b^H\) the per-digit function is \(G(2h/H)\), where
\[
 G(s)=\sqrt{s}\,A\phi(\log s),\quad
 G(\infty)=D_\phi=2\int e^{r/2}\phi(r)\,dr .
\]
It is smooth, zero near zero, bounded with bounded derivative, and differs from its limit by \(O(s^{-2})\) at infinity. This follows by substituting the compact support in the arc integral (differentiate the smooth test in the convolution on compact s intervals). In the equation for \(u^H\), use
\(b=b^H-x^{-1/2}\Pi\sqrt{x}b^H\).
Indeed CHANNEL §3 gives \(\|b^H\|_{L^2(x)}=O(H^{-1/2})\). In a fixed orthonormal basis of the finite kernel the subtracted coefficients are therefore \(O(H^{-1/2})\). Each basis function in population coordinates satisfies the preceding homogeneous bound. This justifies the same uniform bounds for \(u^H\), with \(\|u^H\|_{L^2(x)}=O(H^{-1/2})\).

## 4. Cancellation at the far end

For a homogeneous solution, \(F_n=F_\infty+O(1/n)\). Indeed R on a marked list tends to its limiting expression with error \(O(m(c)/n)\) by §2 and the bound on u (use the extra polynomial moments). The remaining sum of bounded returned values on t depends only on t. Apply §2 to both terms.

We will use the following comparison. If \(|F_n-F_\infty|\le C(A/n)^\alpha\) for \(n\ge C_0 A\), \(0<\alpha<1\), then
\[
 |t_n-F_\infty|+|U_n|\le C'(A/n)^\alpha
\]
there for bounded solutions and \(A\ge1\), enlarging constants over any initial interval. Indeed \((-\Delta+2k d_n)n^{-\alpha}=(2-\alpha(\alpha+1)+o(1))n^{-2-\alpha}\) by HISTORIES. A sufficiently large multiple of \((A/n)^\alpha\) dominates the forcing \(2k d_n(F_n-F_\infty)\) and the initial boundary. Use the same distant barrier \(\eta n\) as above. In particular for any of our null vectors \(\mathbb E_n u=O(n^{-1/2})\). Its values also converge for each fixed remainder, by the equation in §3.

For the full response we obtain
\[
 F_n^H=F_\infty^H+O((H/n)^{1/2}),\quad
 |U_n^H|\le C(H/n)^{1/2}\qquad(n\ge C_0 H).
\]
To check the first estimate, R and the returned values on the remainder are handled just as before. The null subtraction uses its marked mean bound. The marked arc contributes \(D_\phi+O((H/n)^2)\). For every other arc the two continued fractions in its apex converge with error at most \(1/n\) each when the first occurrence of the marked digit in each direction is sent to infinity. The tail beginning with n lies in \([0,1/n]\), and each preceding reciprocal step on [0,1] is 1-Lipschitz. Hence the total error from those arcs is \(O(m(t)/(H n))\) before applying §2. The second estimate follows by comparison. These estimates also give a limit \(u_\infty^H(t)\) for \(u^H_{(n,t)}\) at each fixed remainder.

As \(H\to\infty\), \(F_\infty^H\to D_\phi\). Indeed the other arcs for fixed t vanish, R is bounded by \(C m/\sqrt H\), every fixed returned value tends to zero by its \(O(\sqrt n\,\|u^H\|_{L^2(x)})\) bound, and the limiting kernel mean is zero. Dominate by \(C(1+m(t))\) against \(\nu_\infty\). In particular \(u_\infty^H(t)\to0\) for every fixed t, since \(t_\infty^H=F_\infty^H\).

## 5. Removing the measurement window

We now have both
\[
 \sup_H\sum_n n d_n |U_n^H|<\infty,\qquad
 2k\sum_n n d_n U_n^H=F_\infty^H .
\]
Below \(C_0H\) use Cauchy with \(\sum n^2 d_n=O(H)\) on this interval and the \(L^2(x)\) estimate. Above it use §4 and \(d_n=O(n^{-2})\). The identity follows by dominated convergence in the formula for \(t_n\). The contribution in absolute marked means below \(\delta H\) costs \(O(\sqrt\delta)\), that above \(H/\delta\) also \(O(\sqrt\delta)\). This cancellation is in the **mean with a digit held fixed**, not an absolute estimate on each history.

For the maximum-digit cutoff use CHANNEL §4. The error \(E_c\) there is absolutely summable against \(x_c u_c^H\) and contributes o(1) as H grows by dominated convergence. For the diagonal main term replace the cutoff by marking each n≤N regardless of the other digits. The mismatch costs at most
\[
 C\sum_{n\le N} n d_n\sum_{a>N}d_a=O(\log(2N)/N)
\]
by the two-distinct-marks bound, including the m from u. Each fixed maximum includes all numbers of digits, with absolute convergence in that block. Thus
\[
 \lim_{N\to\infty}J_H(\max c\le N)
 =\tfrac12\sum_n D_0(n)d_n U_n^H+\tfrac12\sum_c x_c E_c u_c^H .
\]
As H increases, \(D_0(n)\) may be replaced by \(4kn/3\) up to o(1) in this sum by the uniform bound and pointwise vanishing at fixed n. Hence the limit is \(D_\phi/3\), as claimed.

The moving window \(H e^{-R}\le\max c\le H e^R\) gives the same answer when H grows first and R then grows. For fixed R the integral limit follows by using CHANNEL §3:
\[
 \lim_{H\to\infty} J_H(\text{window})
 =\frac23\int_{-R}^R e^{r/2}(\mathcal M A\phi)(r)\,dr .
\]
Indeed the marked vector \((\sqrt{d_n}U_n^H)_n=W^*\sqrt x\,u^H\) equals \(U_H^{\rm cell}\mathcal M A\phi/\sqrt{kH}+o(H^{-1/2})\) in norm, where \(U_H^{\rm cell}\) denotes CHANNEL's cell map. Use \(W^*W=1+\text{compact}\). Pair with \(n\sqrt{d_n}\) on the window, of norm \(O_R(\sqrt H)\), and use the cell integral. The preceding low and high estimates control the outer limit.

A direct check of the moment is informative. Split A's kernel into \(A_0=2e^{-r/2}1_{r>0}\) and an integrable remainder even under weight \(e^{r/2}\). The return kernel \(1-\mathcal M\) has weighted mass one, so the screened remainder has zero weighted moment. Direct convolution gives \(\mathcal M A_0=(4/3)e^{-3r/2}\) for r positive and \(-(2/3)e^{3r/2}\) for r negative. Its weighted integral is \(4/3-1/3=1\). Without the return the positive bump has an infinite moment.

## 6. Geodesic order and actual order dependence

Write a marked list as \((n,t)\) and let a(t) be the upper-left entry of the digit product of t, with a(empty)=1. Its expanding eigenvalue \(\Lambda(n,t)\) lies between \(n a(t)\) and \((n+3)a(t)\) by the trace and determinant ±1. Indeed the trace is na plus the two off-diagonal entries of the remaining product, each at most a and both positive for nonempty t. The eigenvalue differs from the trace by at most one. For empty t check the one-digit quadratic directly. The reflection case has translation length \(2\log\Lambda\) too, by squaring. The geometric cutoff \(\Lambda\le N\) implies every digit ≤N by cyclic invariance.

For fixed H the difference **maximum minus geometric** tends to
\[
 \frac23\sum_t \nu_\infty(t)\,u_\infty^H(t)\log a(t).
\]
To see this use the same replacement of the maximum by the marked cutoff as in §5, and cancel the absolutely summable error in the limit. For fixed t sum \(\tfrac12 D_0(n)d_n \nu_n(t)u^H_{(n,t)}\) over \(n\le N<\Lambda(n,t)\). This is a harmonic sum from \(N/a(t)+O(1)\) to N with coefficient tending to \((2/3)\nu_\infty(t)u_\infty^H(t)\). The uniform absolute bound after summing n is \(C(1+m(t))^2 w(t)(1+\log a(t))\), also when \(N/a(t)\) is small. This is summable by the ordered marked bound and \(\log a(t)\le\sum_{v\in t}\log(v+1)\). The expression tends to zero as H grows by §4. No equality of the two sums at fixed H was assumed.

Finally suppose \(\phi\ge0\) is nonzero. For all sufficiently large H there is a fixed remainder t with \(u_\infty^H(t)\ne0\). Otherwise along a sequence \(H\to\infty\) all these limits vanish. Subtract the limiting equation for the empty remainder from that for the one-digit remainder (a). The common marked arc and limiting returned value cancel. The R and null terms are \(O(H^{-1/2})\) uniformly for these lengths. The other arc differs from \(G(a/H)\) by \(O(1/H)\). Thus
\[
 \sup_{a\ge1}|t_a^H-G(a/H)|\longrightarrow0 .
\]
Then the equation in §3 applied to every list gives \(|u_c^H|\le o(1)m(c)\), so \(\sup_a|U_a^H|=o(1)\). But
\(|t_{n+1}^H-t_n^H|\le 2k\sum_{a>n}d_a|U_a^H|=o(1)/n\).
Consequently the limiting G must be constant between any two positive finite arguments. This contradicts zero near zero and \(G(\infty)>0\).

For such a fixed t, large n gives a unique largest digit, \(x_{(n,t)}=d_n\nu_n(t)\), and \(B_{cc}/x_c\sim(4k/3)n\) by CHANNEL §4. Its subseries alone has a nonzero harmonic coefficient. Since \(\sum_t\nu_\infty(t)u_\infty^H(t)=0\) by §4 and domination, there is another t of opposite sign. This proves failure of absolute summability. It also gives an explicit alternate exhaustion at fixed H. Delay just one such remainder's large-n terms to \(n\le N/2\) instead of N. The limit changes by \(-(2/3)\nu_\infty(t)u_\infty^H(t)\log 2\). Neither the positive nor the negative sector was removed in the two natural orders.
