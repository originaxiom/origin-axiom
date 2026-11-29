"""Differentiate on the Markoff surface, retaining source and target tangent planes."""
import sys
from sympy import Matrix, symbols
x,y,z=symbols('x y z')
point=Matrix([3,3,3])
variables=Matrix([x,y,z])
def at(m,p):
    return m.subs(dict(zip(variables,p)))
def grad(p):
    return at(Matrix([2*x-y*z,2*y-x*z,2*z-x*y]),p)
left=Matrix([x,z,x*z-y]); right=Matrix([z,y,y*z-x])
image=at(left,point)
assert image==at(right,point)
walk=at((left+right).jacobian(variables),point)
v=Matrix([1,0,-1])
u=walk*v
assert grad(point).dot(v)==0 and grad(image).dot(u)==0
test=grad(image if "--target-plane" in sys.argv else point).dot(u)
if test==0:
    print("FAIL source-plane obstruction removed");sys.exit(1)
assert sum(walk)==14 and walk.trace()==8
print("DECISIVE: numerator of neutral Fourier diagonal is 14, trace is 8")
print("DECISIVE: tangent vector maps to",list(u),"with source normal pairing",test,"and target normal pairing zero")
