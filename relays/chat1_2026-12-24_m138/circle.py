"""Card M138, wall W8, after walls_on_n.py found a real family: the family in closed form.   python3 circle.py   (sympy)
The tick of the one-tick object on the fibre group <A, B>, on traces (x, y, z) = (tr A, tr B, tr AB): (x, y, z) -> (z, x, x z - y), as in walls_on_n.py. Orientation-reversing holonomy: tick(X) = conj X, up to the signs of the lifts to SL(2, C)."""
import sympy as sp
u, v = sp.symbols("u v", real=True); I = sp.I
src = open(__file__.replace("circle.py", "walls_on_n.py")).read(); line = next(l for l in src.splitlines() if "tick" in l and ("lambda" in l or "def tick" in l)); print("the tick, as walls_on_n.py defines it:", line.strip()[:150])
kap = lambda x, y, z: x**2+y**2+z**2-x*y*z-2
for e1, e2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    # conj x = e1 z, conj y = e2 x, conj z = e1 e2 (x z - y)
    y = u+I*v; x = e2*sp.conjugate(y); z = e1*sp.conjugate(x); eq = sp.expand(sp.conjugate(z)-e1*e2*(x*z-y)); re, im = sp.expand(sp.re(eq)), sp.expand(sp.im(eq)); K = sp.expand(kap(x, y, z))
    print("signs", (e1, e2), ": x =", x, ", z =", z, "; what is left: real part %s = 0, imaginary part %s = 0" % (sp.factor(re), sp.factor(im)), "; kappa =", sp.factor(sp.re(K)), "+ i *", sp.factor(sp.im(K)))
print("signs (1, 1): u^2 + v^2 = 2u, the circle |y - 1| = 1, with x = conj y, z = y. Put s = |y|^2 = 2u, 0 <= s <= 4:")
s = sp.symbols("s", real=True); th = sp.symbols("t", real=True); y = 1+sp.cos(th)+I*sp.sin(th); K = sp.simplify(sp.expand(kap(sp.conjugate(y), y, y)).rewrite(sp.exp)); S = 2*(1+sp.cos(th))
print("   kappa - (s^2 - 3 s - 2) =", sp.simplify(sp.expand((K-(S**2-3*S-2)).rewrite(sp.exp))))
f = s**2-3*s-2; print("   range of kappa: from %s at s = 3/2 to %s at s = 4" % (f.subs(s, sp.Rational(3, 2)), f.subs(s, 4)), "| kappa = -2 (the cusp stays a cusp) at s =", sp.solve(f+2, s))
print("   s = 3: y = 3/2 +- i sqrt(3)/2, the knot's holonomy (walls_on_n.py). s = 0: x = y = z = 0, the quaternion group and 2T. s = 4: x = y = z = 2, the trivial traces.")
