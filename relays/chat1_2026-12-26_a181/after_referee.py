"""After the cold reading.  All with l: b -> ba, r: a -> ab, p: a <-> b."""
import io, contextlib, itertools, sys
with contextlib.redirect_stdout(io.StringIO()):
    from two_who_part_mended import *
MAT = {'l': np.array([[1, 1], [0, 1]]), 'r': np.array([[1, 0], [1, 1]]), 'p': np.array([[0, 1], [1, 0]])}
def turn(w): return rot(implement(*act(w))).astype(int)
def chance(w): return (1+np.trace(turn(w)))/4
print("lpl and lrp are one history:", (act('lpl')[0]-act('lrp')[0]).any() == False and (act('lpl')[1]-act('lrp')[1]).any() == False, "chances", chance('lpl'), chance('lrp'))
print("the tick", chance('lp'), " three ticks", chance('lplplp'), " lrp (L F)", chance('lrp'))
sw = str.maketrans('lr', 'rl')
def odd_rings(n):
    seen, out = set(), []
    for w in itertools.product('lr', repeat=n):
        w = ''.join(w); orb = []; u = w
        for _ in range(2*n): orb.append(u); u = u[1:]+u[0].translate(sw)
        if min(orb) not in seen: seen.add(min(orb)); out.append(min(orb)+'p')
    return out
def even_rings(n):
    seen, out = set(), []
    for w in itertools.product('lr', repeat=n):
        w = ''.join(w); c = min(w[i:]+w[:i] for i in range(n))
        if len(set(w)) == 2 and c not in seen: seen.add(c); out.append(c)
    return out
from collections import Counter
print("odd rings of up to eight adds, by chance:", Counter(float(chance(w)) for n in range(1, 9) for w in odd_rings(n)))
print("even rings of up to eight letters, by chance:", Counter(float(chance(w)) for n in range(2, 9) for w in even_rings(n)))
c = qi@qj@np.linalg.inv(qi)@np.linalg.inv(qj)
print("the same question put to both, opposite answers in the mean over the three axes, by turn:",
      {float((1+np.trace(R))/4): round(float(np.mean([(1+R[i, i])/2 for i in range(3)])), 4) for R in (turn(''), turn('l'), turn('lr'), turn('p'))})
print("order: one does lr, the other rl:", (1+np.trace(turn('lr').T@turn('rl')))/4)
def triple(ws):
    U = [implement(*act(w)) for w in ws]; t = [np.trace(np.linalg.inv(U[i])@U[(i+1) % 3])/2 for i in range(3)]
    return [round(abs(x)**2, 3) for x in t], round((t[0]*t[1]*t[2]).real, 4)
for ws in (('', 'lr', 'rl'), ('', 'lr', 'llrl')): print("three parts", ws, "chances, sign-free product of the shares", *triple(ws))
P = np.eye(3); M = np.array((turn('l')+turn('r'))/2); e = []
for n in range(61): e.append(((1+np.trace(P@P.T))/4-.25)*2.0**n); P = P@M
print("walk: (chance - 1/4) times 2^n, least and greatest for n = 10..60:", round(min(e[10:]), 4), round(max(e[10:]), 4))
print("on the records: half the trace of l r", np.trace(MAT['l']@MAT['r'])/2, " l against r", np.trace(np.linalg.inv(MAT['l'])@MAT['r'])/2, " length of lr", round(2*np.arccosh(1.5), 4))
g = lambda L, th: abs(np.cosh((L+1j*th)/2))**2-(np.cosh(L)+np.cos(th))/2
print("|cosh((L+i t)/2)|^2 = (cosh L + cos t)/2, worst error:", max(abs(g(*rng.uniform(0, 3, 2))) for _ in range(1000)) < 1e-12)
A, B, C = (rand_sl2() for _ in range(3))
print("tr ABC - tr ACB = -det(1, A, B, C):", np.isclose(np.trace(A@B@C)-np.trace(A@C@B), -np.linalg.det(np.array([one.ravel(), A.ravel(), B.ravel(), C.ravel()]))))
