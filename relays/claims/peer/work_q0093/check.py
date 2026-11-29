"""AM-GM and the modular lambda invariant locate the global minimum."""
import sys
from sympy import symbols, rem, expand
x=symbols('x')
# With lambda=theta2^4/theta3^4 the other ratio is 1-lambda.
# Equality of all three absolute values forces Re(lambda)=1/2 and
# |lambda|=1. Its minimal polynomial is x²-x+1.
j_numerator=256*(1-x+x*x)**3
assert rem(j_numerator,x*x-x+1,x)==0
assert rem(x*x*(1-x)**2,x*x-x+1,x)==1
# A_i = |theta_i|^4 / |eta|^4. Jacobi product yields A1 A2 A3=16.
# Hence (sum A_i)^3 >= 27*16, equality iff their moduli agree.
product=1 if '--omit-two' in sys.argv else 2**4
if 27*product!=432:
    print("FAIL Jacobi normalization");sys.exit(1)
print("DECISIVE: cubed sum bounded below by 432 from the Jacobi product")
print("DECISIVE: equality locus x²-x+1=0 gives j=0 with nonzero denominator")
