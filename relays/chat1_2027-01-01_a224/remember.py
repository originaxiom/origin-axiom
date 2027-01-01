"""A224. Steps that remember: the hand of the steps (S) and of the closed word (W) at T and 4T; states that read themselves."""
import random, math
from multiprocessing import Pool
# letters: L = S U, R = S U^-1, L undone = U^-1 S, R undone = U S. sg of a step: L, R undone +1; R, L undone -1
ST = [("S", 1), ("S", 2), (2, "S"), (1, "S")]; SG = [1, -1, -1, 1]
def put(w, x):
    if not w: w.append(x)
    elif x == "S": w.pop() if w[-1] == "S" else w.append("S")
    elif w[-1] == "S": w.append(x)
    else:
        t = (w.pop()+x) % 3
        if t: w.append(t)
def whole(w):
    i, j = 0, len(w)-1; extra = None; w = list(w)
    while len(w) > 1 and (w[0] == "S") == (w[-1] == "S"):
        a = w.pop(0)
        if a == "S": w.pop()
        else:
            t = (w.pop()+a) % 3
            if t: w.append(t)
    return sum(1 if x == 1 else -1 for x in w if x != "S")
def answer(eps):
    """bias of the letters of the endless word when the steps L, R undone have weight (1+eps)/4 and the others (1-eps)/4"""
    P, Q = (1+eps)/4, (1-eps)/4; rp = rm = .3
    for _ in range(4000):   # chance that an added letter is removed again
        rp, rm = Q+P*rm+rp*(P*rp+Q*rm), P+Q*rp+rm*(P*rp+Q*rm)
    back = P*rp+Q*rm; go = P*(1-rp)+Q*(1-rm)
    # final value: pp = starts +, ends + ; from + a flip has weight P, from - weight Q
    pp = mp = 0.; pm = mm_ = 0.
    for _ in range(4000):
        pp, mp, pm, mm_ = go+back*pp+P*mp, back*mp+Q*pp, back*pm+P*mm_, go+back*mm_+Q*pm
    a, b = P*pp+Q*mp, P*pm+Q*mm_
    return (a-b)/(a+b)
def one(args):
    p, n, seed = args; r = random.Random(seed); hist = []; w = []; s = 0; out = []
    for k in range(1, n+1):
        if not hist: j = r.randrange(4)
        else:
            j = hist[int(r.random()*len(hist))]
            if r.random() >= p: j = (j+1+r.randrange(3)) % 4
        hist.append(j); s += SG[j]
        for x in ST[j]: put(w, x)
        if k in (n//4, n): out.append((s, whole(w)))
    return out
sgn = lambda x: (x > 0)-(x < 0)
def urn(args):
    n, seed = args; r = random.Random(seed); l = m = 1; out = []
    for k in range(1, n+1):
        if r.random()*(l+m) < l: l += 1
        else: m += 1
        if k in (n//4, n): out.append(l-m)
    return out
def kept_length(args):
    m, seed = args; r = random.Random(seed); l = m; n = 2*m; t = 0
    while 0 < l < n:
        up = r.random()*n < l; l += up; down = r.random()*(n+1) < l; l -= down; t += 1
    return t, l > 0
def share(pairs): s = sum(a*b > 0 for a, b in pairs); o = sum(a*b < 0 for a, b in pairs); return s/(s+o), ((s*o)/(s+o)**3)**.5
if __name__ == "__main__":
    k = (answer(1e-4)-answer(-1e-4))/2e-4/4; v = .25; t = v-k*k; print("k from the chain of letters:", round(k, 5))
    with Pool(4) as po:
        r = po.map(one, [(.25, 1600, 10**6+i) for i in range(4000)], 50)
        print("control at p = 1/4, 1600 steps: W S per step", round(sum(x[1][0]*x[1][1] for x in r)/4000/1600, 4), "(k); W W per step", round(sum(x[1][1]**2 for x in r)/4000/1600, 4), "(1/4)")
        for p in (0., .25, .4, .5, .575, .625, .7, .8, .9):
            a = (4*p-1)/3; line = f"p {p:5.3f} a {a:6.3f} | foretold S, W: "
            if a < .5:
                cs = 4**(a-.5); cw = (k*k*4**a/(1-2*a)+t)/2/(k*k/(1-2*a)+t); line += f"{.5+math.asin(cs)/math.pi:.3f}, {.5+math.asin(cw)/math.pi:.3f}"
            else: line += "rising to one"
            for T, N in ((100, 12000), (400, 6000), (1600, 2000)):
                r = po.map(one, [(p, 4*T, int(p*1000)*10**7+T*1000+i) for i in range(N)], 20)
                (x, dx), (y, dy) = share([(u[0][0], u[1][0]) for u in r]), share([(u[0][1], u[1][1]) for u in r])
                line += f" | T {T}: S {x:.3f}({dx:.3f}) W {y:.3f}({dy:.3f})"
            print(line, flush=True)
        for T, N in ((25, 40000), (100, 20000), (400, 10000), (1600, 5000)):
            r = po.map(urn, [(4*T, T*10**6+i) for i in range(N)], 50); print("doubling in place, T", T, "to", 4*T, ": same", [round(z, 4) for z in share(r)], "; more L at the end", round(sum(b > 0 for a, b in r)/sum(b != 0 for a, b in r), 3))
        for m in (5, 10, 20, 40):
            r = po.map(kept_length, [(m, m*10**6+i) for i in range(2000)], 50); q = sum(x[0] for x in r)/2000; print("length kept,", 2*m, "letters: steps until one letter is left", round(q, 1), "; over the length squared", round(q/(2*m)**2, 3), "; all L", round(sum(x[1] for x in r)/2000, 3))
