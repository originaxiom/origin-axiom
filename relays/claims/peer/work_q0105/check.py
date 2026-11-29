"""Rational shift margins for the card's five times four printed frequencies."""
from fractions import Fraction as F
from itertools import product
import sys
d=list(map(F,"2.974550580173 4.327822424137 4.729049554791 5.677208785924 6.005162637274".split()))
r=list(map(F,"3.938916864285 4.900085373065 5.670720034308 5.912917882352".split()))
shifts=list(map(F,["0","1","1/4","-1/4","3/2","-3/2","9/4"]))
if '--fitted-shift' in sys.argv:shifts.append(d[3]**2-r[2]**2)
rows=sorted((abs(x*x-y*y-c),i,j,c) for (i,x),(j,y),c in product(enumerate(d),enumerate(r),shifts))
gap,i,j,c=rows[0]
if gap<=0:print("FAIL squared-frequency margin");sys.exit(1)
# Denominator x + sqrt(y²+c) < 14 for all printed values.
assert all(x<7 for x in d) and max(r)**2+max(shifts)<49
print("DECISIVE: least squared-frequency shift margin in units 1e-6, rounded down",int(gap*10**6),"indices",i+1,j+1,"shift",c)
print("DECISIVE: all printed frequency gaps exceed",int(gap*10**6/14),"millionths by rational bounds")
