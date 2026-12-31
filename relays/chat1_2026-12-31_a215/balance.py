import sympy as sp, numpy as np
x, f, l, c, t, L, H = sp.symbols('x f l c t L H', real=True)
def rest(n, items):                                         # items: (share at rest, power). V = sum share L^-p, own curving share n(n-1)/2 in units M^2/L^2; V = 3 M^2 x / L^2 in the frame at that size
    e1 = sum(s for s, p in items)-3*x; e2 = sum(p*s for s, p in items); bend = sum(p*(p+1)*s for s, p in items); return e1, e2, bend
# E1. n = 3: curving 3 (= n(n-1)/2), constant l, flux f, what goes round c
n = 3; k = sp.Rational(n*(n-1), 2); e1, e2, b = rest(n, [(k, n+2), (l, n), (f, n+6), (c, 2*n+4)])
s = sp.solve([e1, e2], [l, c], dict=True)[0]; B = sp.factor(sp.simplify(b.subs(s))); print('E1 constant', sp.simplify(s[l]), '; goes round', sp.simplify(s[c]), '; bend', B, '; valley for x <', sp.solve(B, x))
# against Einstein's law in all seven, from the outside: R_mn = 3 H^2 g (ours), -2/L^2 g (history); stuff: constant Lam, what goes round rho (p = 4/3 rho along the history), flux through the history phi^2
rho, Lam, ph = sp.symbols('rho Lam ph'); ours = lambda T4, T3: 0
D = 7; T4 = -rho-ph/2-Lam; T3 = sp.Rational(4, 3)*rho+ph/2-Lam; tr = 4*T4+3*T3        # T^m_n; a three-form through the history: energy ph/2, pressure along the history +ph/2 for m = n
eq = [sp.Eq(3*H**2, T4-tr/(D-2)), sp.Eq(-2/L**2, T3-tr/(D-2))]; so = sp.solve(eq, [Lam, rho], dict=True)[0]
sh = lambda e: sp.simplify(e*L**2)                          # share = energy density times L^2 (M = 1)
print('   by Einstein in seven: constant', sp.simplify(sh(so[Lam]).subs(H, sp.sqrt(x)/L).subs(ph, 2*f/L**2)), '; goes round', sp.simplify(sh(so[rho]).subs(H, sp.sqrt(x)/L).subs(ph, 2*f/L**2)))
print('E2 what goes round not below nothing:', sp.solve(sp.Ge(s[c].subs(f, 0), 0), x)); print('E3 constant nothing, no flux: x =', sp.solve(s[l].subs(f, 0), x), ', bend there', B.subs({f: 0, x: sp.Rational(1, 2)}))
# E5. points (power 2n) and flux
e1, e2, b = rest(3, [(k, 5), (t, 6), (f, 9)]); s = sp.solve([e1, e2], [t, f], dict=True)[0]; print('E5 points', sp.expand(s[t]), '; flux', sp.expand(s[f]), '; bend', sp.expand(b.subs(s)), '; valley for x <', sp.solve(b.subs(s), x))
# E6. n = 7, powers 9, 12, 15
A, q, BB, u = sp.symbols('A q B u', positive=True); V = u**3*(A-q*u+BB*u**2); r = sp.symbols('r', positive=True); Vr = V.subs(u, r**-3)
sol = sp.solve(sp.diff(V, u)/u**2, u); print('E6 rests at u =', sol); w = sp.symbols('w', positive=True)          # w = q^2/(4AB)
for root in sol: print('   ', sp.simplify((V.subs(u, root)/(A*root**3)).subs(q, 2*sp.sqrt(w*A*BB))))
for ww in (0.93, 0.9375, 0.94, 0.97, 1.0, 1.03):
    a_, b_, q_ = 1., 1., 2*np.sqrt(ww); disc = 16*q_*q_-60*a_*b_
    if disc < 0: print('   b b over 4 A B =', ww, ': no rest'); continue
    out = []
    for sg in (1, -1): uu = (4*q_+sg*np.sqrt(disc))/(10*b_); vv = uu**3*(a_-q_*uu+b_*uu*uu); fn = lambda z: z**-9*(a_-q_*z**-3+b_*z**-6); z0 = uu**(-1/3); h = 1e-4; out.append(('valley' if fn(z0+h)+fn(z0-h)-2*fn(z0) > 0 else 'top', 'left over / curving %.4f' % (vv/uu**3)))
    print('   b b over 4 A B =', ww, out)
# E7: how fine: left over / curving = e needs 1 - w of about
print('E7 left over over curving near w = 1:', sp.series(sp.simplify((V.subs(u, sol[1] if sp.simplify(sol[1]-sol[0]).subs({q: 2, A: 1, BB: 1}) > 0 else sol[0])/(A*(sol[1] if sp.simplify(sol[1]-sol[0]).subs({q: 2, A: 1, BB: 1}) > 0 else sol[0])**3)).subs(q, 2*sp.sqrt(w*A*BB))), w, 1, 2))
# E4. nothing there, n = 3 (and 7): V = V0 exp(-lam phi); a flat, from the turning point both ways; ours speed up while phi'^2 < V
for n in (3, 7):
    lam = np.sqrt(2*(n+2)/n); best = 0; per = np.sqrt(2/(n*(n+2)))
    def go(sgn):
        ph, v, N = 0., 0., 0.; dt = 1e-4; HL = []
        for _ in range(400000):
            VV = np.exp(-lam*ph); Hh = np.sqrt((v*v/2+VV)/3); 
            if v*v > VV: return abs(N), ph, HL
            HL.append(Hh/np.sqrt(VV/3)); v += sgn*dt*(-3*Hh*v+lam*VV); ph += sgn*dt*v; N += dt*Hh
        return None
    a, b_ = go(1), go(-1); print(f'E4 n = {n}: ours speed up for a growth of {np.exp(a[0]+b_[0]):.2f} times; the further size grows meanwhile {np.exp(per*a[1]):.2f} times after the turn; least H over the curving\'s own:', round(min(a[2]+b_[2]), 4), '; H L at the turn', round(float(np.sqrt(n*(n-1)/6)), 4))
