"""The post-hoc look at run 1's D6 failure, as run (inline) after run 1 and before the run 2 change; written to this
file afterwards, unchanged, so that q0159_posthoc_d6.txt has its code. Columns per diagonal component i: the residual
as simplify left it | simplified after rewriting in exp | the residual evaluated numerically (30 digits) at s = 7/5,
tau = 3/2, x3 = 2 (a numerical zero, not an exact one). Run from this folder."""
import sys; sys.path.insert(0,'.')
import q0159_check as Q, sympy as sp
s=sp.Symbol('s', positive=True)
a=sp.cosh(s*Q.TAU)/s
g,_=Q.metric(1,a)
Ric,_,_=Q.curvature(g)
L=-3*s**2
for i in range(4):
    d=sp.simplify(Ric[i,i]-L*g[i,i])
    print(i, d, '|', sp.simplify(d.rewrite(sp.exp)), '|', [d.subs({s:sp.Rational(7,5),Q.TAU:sp.Rational(3,2),Q.X3:2}).evalf(30)])
