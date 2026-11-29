"""Linearized real-symmetric Wick equation before choosing a branching ansatz."""
from sympy import Matrix,eye,symbols,Rational
import sys
h=symbols('a:f')
a,b,c,d,e,f=h
H=Matrix([[a,d,e],[d,b,f],[e,f,c]])
# At G=g I, derivative Sigma_ii = lambda² g (H_jj+H_kk);
# off-diagonal derivative Sigma_ij = lambda² g H_ij.
g=2
lam2=Rational(1,9) if '--detune' in sys.argv else Rational(1,8)
ds=lam2*g*Matrix([[b+c,d,e],[d,a+c,f],[e,f,a+b]])
res=ds-H/g**2
jac=Matrix([res[i,j] for i,j in ((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))]).jacobian(h)
if jac.rank()!=3 or jac[:,3:]!=0*jac[:,3:]:
    print("FAIL three off-diagonal linear zero directions");sys.exit(1)
assert Rational(1,g)==1-lam2*g*g
print("DECISIVE: real symmetric six-component linearization at g=2 and lambda squared 1/8 has nullity three")
print("DECISIVE: kernel is exactly the three independent off-diagonal perturbations")
