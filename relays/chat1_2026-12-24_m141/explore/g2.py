exec(open('two.py').read().split('gs=brentq')[0])
import math
gs=(math.sqrt(24-6*math.sqrt(3))-math.sqrt(6))/6
for g in (0,.02,.05,.1,.15,.2,.204,.206,gs,.207,.21): r=G2(g); print(round(g,5),r[0],r[0]-2*math.cos(th)-2*g,r[1],r[2])
