# A211, after the cold reading: its main points made again by a program of my own. Written and pushed before its run.
import sympy as sp, itertools
w = sp.symbols('w', positive=True); P = sp.Function('P')(w)
# 1. the space of section 1, exactly, on the arc z = (i sin(w/2), 0, 0): F depends on s = cos w only; F_s = -P/sin w
Fs = -P/sp.sin(w); Fss = sp.diff(Fs, w)*(-1/sp.sin(w))
z = [sp.I*sp.sin(w/2), 0, 0]; z0 = sp.cos(w/2); c = sp.conjugate
si = [z[i]/z0*z0-c(z[i]) for i in range(3)]
M = sp.Matrix(3, 3, lambda i, j: Fs*(z[i]*c(z[j])/z0**2-(1 if i == j else 0))+Fss*si[i]*c(si[j]))
D = sp.simplify(sp.trigsimp(sp.expand(M.det()*z0**2)))
print('1 det F |z0|^2 - P^2 P\'/sin^2 w =', sp.simplify(D-P**2*sp.diff(P, w)/sp.sin(w)**2))
Q = sp.Rational(3, 2)*(w-sp.sin(w)*sp.cos(w)); print('  with P^3 = (3/2)(w - sin w cos w): P^2 P\' - sin^2 w =', sp.simplify(sp.diff(Q, w)/3-sp.sin(w)**2))
# 2. eight cases: a mirror's square e = +1 or -1; products of k different mirrors; the fold = three beside + line. Signs counted, not looked up
def mul(a, b, e):                                   # words as (sign, sorted tuple)
    s, x = a[0]*b[0], list(a[1])
    for g in b[1]:
        x.append(g); i = len(x)-1
        while i and x[i-1] > x[i]: x[i-1], x[i] = x[i], x[i-1]; s = -s; i -= 1
        if i and x[i-1] == x[i]: del x[i-1:i+1]; s *= e
    return s, tuple(x)
H, N, L = (0, 1, 2), (3, 4, 5), (6,); fold = (1, N+L)
for e in (1, -1):
    for name, t in (('three', H), ('four, with the line', H+L), ('six', H+N), ('seven', H+N+L)):
        a = (1, t); sq = mul(a, a, e); com = mul(a, fold, e)[0]*mul(fold, a, e)[0]
        print(f'2 mirror twice {e:+d}; turn of {name}: twice {sq[0]:+d}; with the fold', 'commutes' if com == 1 else 'anticommutes', '; allowed alone', sq == (1, ()), ', with the fold', sq == (1, ()) and com == 1, '; fold twice', mul(fold, fold, e)[0])
# 3. what goes with all turnings of the history, on three beside + line (the three turn as the history does)
X = sp.Matrix(4, 4, sp.symbols('x0:16')); T = []
for i, j in ((0, 1), (0, 2), (1, 2)): g = sp.zeros(4); g[i, j], g[j, i] = 1, -1; T.append(g)
sol = sp.solve([v for g in T for v in (X*g-g*X)], list(X), dict=True)[0]; Y = X.subs(sol); print('3 commuting with the turnings:', Y.tolist(), '; numbers free:', len(Y.free_symbols))
# 4. a round sphere in flat four: turnings of four move a place in 3 directions
p = sp.Matrix([1, 0, 0, 0]); R = []
for i, j in itertools.combinations(range(4), 2): g = sp.zeros(4); g[i, j], g[j, i] = 1, -1; R.append(g*p)
print('4 round sphere in flat four, directions in which a place is moved:', sp.Matrix.hstack(*R).rank())
# 5. growth: the solvable group (stretch and two shears) on the saddle: content of a ball, against a power
r = sp.symbols('r', positive=True); V = sp.pi*(sp.sinh(2*r)-2*r); print('5 content of a ball of the saddle, r = 5, 10, 20, over r^11:', [sp.N(V.subs(r, k)/k**11, 3) for k in (5, 10, 20, 40)])
# 6. the edge: rods against the way left
x = sp.symbols('x', positive=True); q = lambda f: sp.series(f, x, 0, 3)
Pw = (sp.Rational(3, 2)*(sp.pi-x+sp.sin(x)*sp.cos(x)))**sp.Rational(1, 3); ww = sp.pi-x
Pp = sp.sin(ww)**2/Pw**2
print('6 near w = pi (x = pi - w): (step per dw)^2 / x^2 ->', sp.limit(Pp/4/x**2, x, 0), '; so the way left goes as x^2')
print('  along^2/x^2 ->', sp.limit(Pp/x**2, x, 0), '; across^2: P cos(w/2)/(2 sin(w/2))... /x ->', sp.limit(Pw*sp.cos(ww/2)/(2*sp.sin(ww/2))/x, x, 0), '; round^2 x ->', sp.limit(Pw*sp.sin(ww/2)/(2*sp.cos(ww/2))*x, x, 0))
