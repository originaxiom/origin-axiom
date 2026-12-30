"""B2134, section 8: four directions and an evenly curved history of size L(t), Einstein's law in all.
Ricci is made from the metric with nothing put in; then what a ray of light gathers, along the history and along our directions.
Two cases: our three directions at rest; and our three directions of size a(t).   python3 not_at_rest.py"""
import sympy as sp
t,x,y,z,r,th,ph=sp.symbols('t x y z r theta phi',positive=True); L=sp.Function('L')(t); A=sp.Function('a')(t)
def ricci(g,X):
    n=len(X); gi=g.inv(); G=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(n))/2 for k in range(n)] for j in range(n)] for i in range(n)]
    return lambda j,k: sp.simplify(sum(sp.diff(G[i][j][k],X[i])-sp.diff(G[i][j][i],X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n)))
X=[t,x,y,z,r,th,ph]
for name,a in (("ours at rest",sp.Integer(1)),("ours of size a(t)",A)):
    g=sp.diag(-1,a**2,a**2,a**2,L**2,L**2*sp.sinh(r)**2,L**2*sp.sinh(r)**2*sp.sin(th)**2); R=ricci(g,X)
    along=sp.simplify(R(0,0)+R(4,4)/L**2); ours=sp.simplify(R(0,0)+R(1,1)/a**2)
    print(name); print("  a ray along the history gathers:",sp.expand(along)); print("  a ray along ours gathers:       ",sp.expand(ours))
    if name=="ours at rest": print("  along the history = -2 [ (ln L)'' + 1/L^2 ]:",sp.simplify(along+2*(sp.diff(sp.log(L),t,2)+1/L**2))==0)
# the control: a round history (sinh -> sin) changes the sign of the last term
g=sp.diag(-1,1,1,1,L**2,L**2*sp.sin(r)**2,L**2*sp.sin(r)**2*sp.sin(th)**2); R=ricci(g,X); print("round instead (control):",sp.expand(sp.simplify(R(0,0)+R(4,4)/L**2)))
# the edge of what is allowed, run on: L L'' = L'^2 - 1
for p0 in (0.0,0.5,0.9,0.999,1.0,1.001):
    l,p,s,h=1.0,p0,0.0,1e-4
    while s<100 and l>1e-3 and l<1e6:
        q=(p*p-1)/l; pm=p+h*q/2; lm=l+h*p/2; l+=h*pm; p+=h*(pm*pm-1)/lm; s+=h
    print("speed at the start %.3f: %s after %.2f (size %.3g, speed %.3f)"%(p0,"falls in" if l<=1e-3 else "still there",s,l,p))
