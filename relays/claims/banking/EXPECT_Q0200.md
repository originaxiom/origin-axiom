# EXPECT — Q0200 (sm2), written before any run

The card claims that on Q0180's product end, H = i J (d_t + A), the decaying modes u_k = sqrt(2 lambda_k) e^(-lambda_k t) f_k v_k
(lambda_k = 2 pi |k + alpha|, with v_k the positive eigenvector of A_k) are normalized and orthogonal, are killed by H, and
have positive spectral trace with no component in W_0 (which lies in ker A). It also claims:
- the graph-norm partial sums of u_{(j,0)}/j converge while the H^1 norm diverges;
- the norm identity ||H u||^2 = ||u'||^2 + ||A u||^2 - <u(0), A u(0)>;
- the reversed trace sign excludes the modes;
- zero channels have slow bumps with ||H u||/||u|| -> 0.

I will check with sympy, exactly where possible:
- A_k^2 = lambda_k^2 I, the eigenvector, (d_t + A) u_k = 0, the norm 1, and orthogonality of distinct k on the unit torus;
- the trace lies in E_{>0}, orthogonal to ker A;
- the norm identity symbolically, for a profile g(t) w and a generic unitary J;
- sum 1/j^2 converges while sum lambda_j^2/j^2 diverges;
- the trace in E_{<0} kills u_k(0), and the solutions with negative trace grow;
- the bump ratio scales as 1/R.

I will use several shifts alpha (0, (1/2, 1/2), (1/3, 1/5) and an irrational one). Q0008's geometric character and the
"zero of nineteen" count I take as given.

**Expected verdict: ACCEPT** if all of these hold. REFUSE if a displayed mode fails the equation, the norm or the trace sign.
