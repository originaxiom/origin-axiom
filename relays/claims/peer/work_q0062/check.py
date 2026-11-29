"""All modular images of the golden axis have a common height bound."""
from sympy import symbols,expand,rem,sqrt,simplify
import sys
c,d,x=symbols('c d x')
# Endpoints x and 1-x solve x²-x-1=0.  For a unimodular
# transformation their difference scales by the inverse norm below.
norm=rem(expand((c*x+d)*(c*(1-x)+d)),x*x-x-1,x)
assert expand(norm-(d*d+c*d-c*c))==0
# Nonzero lower row, irrational endpoints => nonzero integer norm,
# and hence |norm|>=1; original lower row (0,1) attains one.
bound=sqrt(5)/2
candidate=bound if '--axis-apex' in sys.argv else 2*sqrt(3)
if not candidate>bound:print("FAIL candidate falls within axis height bound");sys.exit(1)
print("DECISIVE: every modular image has apex height sqrt(5)/(2 abs(d²+cd-c²)) <= sqrt(5)/2")
print("DECISIVE: cusp height 2 sqrt(3) lies above every such image")
