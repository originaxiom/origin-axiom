"""A204, part 3 (E7). Toward the beginning, in the limit of sharp turns: logs of the three lengths move straight; when
one reaches 0 its slope s turns to -s and the two others get 2 s more (Belinskii, Khalatnikov, Lifshitz). Exact numbers
in Q(sqrt D). The room's number at a shape is, in this limit, exp(2 (2 max - other - other)); its logarithm is printed."""
import sympy as sp
def run(u, steps, name):
    u = sp.nsimplify(u); den = 1+u+u**2
    p = [-u/den, (1+u)/den, u*(1+u)/den]                 # powers of time; toward the beginning logs go like -p
    s = [sp.radsimp(-x) for x in p]
    pos = [sp.Integer(0), sp.Integer(-1), sp.Integer(-2)]   # a turn of length 0 has just to come
    pos = [sp.Integer(-1), sp.Integer(-2), sp.Integer(-3)]
    out = []; who = []
    for k in range(steps):
        i = max(range(3), key=lambda j: sp.N(s[j], 40)); assert sp.N(s[i], 40) > 0
        dt = -pos[i]/s[i]
        pos = [sp.radsimp(sp.expand(pos[j]+s[j]*dt)) for j in range(3)]
        lo = [sp.N(pos[j], 30) for j in range(3)]
        out.append(2*(2*lo[i]-sum(lo[j] for j in range(3) if j != i))); who.append('abc'[i])
        si = s[i]; s = [(-si if j == i else sp.radsimp(sp.expand(s[j]+2*si))) for j in range(3)]
    print(name, '  who turns:', ''.join(who))
    print('   log of the number at the turns:', ' '.join(f'{float(x):.3g}' for x in out))
    print('   from turn to turn, factor of that log:', ' '.join(f'{float(out[k+1]/out[k]):.3f}' for k in range(steps-1)))
r5 = sp.sqrt(5)
run((1+r5)/2, 14, 'one and one (golden)')
run(1+sp.sqrt(2), 14, 'two and two')
run((3+sp.sqrt(13))/2, 14, 'three and three')
run(1+sp.sqrt(3), 14, 'one and two')
