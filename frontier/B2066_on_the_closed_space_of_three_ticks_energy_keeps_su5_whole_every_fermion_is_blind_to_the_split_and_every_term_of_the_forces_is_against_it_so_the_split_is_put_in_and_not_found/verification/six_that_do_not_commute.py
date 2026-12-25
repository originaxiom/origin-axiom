"""The six fields of SU(5) on the fibre of three ticks that agy-002 found left out (M128): the undisturbed state itself on two of the five, or on two pairs of them. Do they leave the matter free of anomalies? By hand and checked here. No data.
T off. Hands of a coefficient V: 1/2 (tr V(T) + tr V(T l)) = 1/2 (dim V + tr V(l)); l is -1 on the state H, +1 on a character."""
import sympy as sp
x1, x2, x3, y, y1, y2 = sp.symbols('x1 x2 x3 y y1 y2')
def total(parts, power): return sp.expand(sum(h*w**power for h, w in parts))
# five = H + c1 + c2 + c3, charges y, x1, x2, x3 with 2 y + x1 + x2 + x3 = 0
hands = lambda dim, trl: sp.Rational(dim + trl, 2)
A = [(hands(1, 1), x1 + x2), (hands(1, 1), x1 + x3), (hands(1, 1), x2 + x3), (hands(1, 1), 2*y)] + [(hands(2, -2), y + x) for x in (x1, x2, x3)] + [(hands(1, 1), -x) for x in (x1, x2, x3)] + [(hands(2, -2), -y)]; s = {y: -(x1 + x2 + x3)/2}
print('state + three characters (five such fields): first moment %s, third moment %s' % (sp.factor(total(A, 1).subs(s)), sp.factor(sp.expand(total(A, 3).subs(s)))))
# five = H (twice) + c, charges y1, y2, x with 2 y1 + 2 y2 + x = 0
B = [(hands(4, 4), y1 + y2), (hands(1, 1), 2*y1), (hands(1, 1), 2*y2), (hands(2, -2), y1 + x1), (hands(2, -2), y2 + x1), (hands(1, 1), -x1), (hands(2, -2), -y1), (hands(2, -2), -y2)]; s = {x1: -2*(y1 + y2)}
print('the state twice + one character (one such field): first moment %s, third moment %s' % (sp.factor(sp.expand(total(B, 1).subs(s))), sp.factor(sp.expand(total(B, 3).subs(s)))))
