"""Card CHAT1_M173. The ways of a history that leave the hole a point, counted exactly.

x, y, z = traces of a, b, ab.  l: b -> ab, r: a -> ab, p: a <-> b.
Ideal: x^2+y^2+z^2-xyz and h(x,y,z)-(x,y,z), split in the middle: second half = inverse of the first.
Singular gives: is the list finite, its weight, the weight of x=y=z=0, whether the others are single,
and the matrix of multiplication by a separating form; python-flint gives its real roots and its factors.
"""
import itertools, subprocess, sys, json, re
from flint import fmpq_mat, fmpq, fmpq_poly, fmpz_poly
import importlib.util, os, shutil
SING = shutil.which("Singular") or os.path.join(importlib.util.find_spec("sage_wheels").submodule_search_locations[0], "bin", "Singular")

ACT = {'l': "x,z,x*z-y", 'r': "z,y,y*z-x", 'p': "y,x,z",
       'L': "x,x*y-z,y", 'R': "x*y-z,y,x", 'P': "y,x,z"}      # capital = inverse
MAT = {'l': ((1, 1), (0, 1)), 'r': ((1, 0), (1, 1)), 'p': ((0, 1), (1, 0))}

def mul(A, B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))

def matrix(w):
    M = ((1, 0), (0, 1))
    for c in w: M = mul(M, MAT[c])
    return M

def signs(w):
    """How many of the four sign choices (e_a, e_b) in (Z/2)^2 the history leaves alone."""
    n = 0
    for e in itertools.product((0, 1), repeat=2):
        a, b = e
        for c in reversed(w):
            # signs of the images: l: b->ab ; r: a->ab ; p: exchange
            if c == 'l': b = (a+b) % 2
            elif c == 'r': a = (a+b) % 2
            else: a, b = b, a
        n += (a, b) == e
    return n

def even_rings(n):
    seen, out = set(), []
    for w in itertools.product('lr', repeat=n):
        w = ''.join(w)
        if len(set(w)) < 2: continue
        c = min(w[i:]+w[:i] for i in range(n))
        if c not in seen: seen.add(c); out.append(c)
    return out

def odd_rings(n):
    sw = str.maketrans('lr', 'rl')
    seen, out = set(), []
    for w in itertools.product('lr', repeat=n):
        w = ''.join(w); orb = []; u = w
        for _ in range(2*n):
            orb.append(u); u = u[1:] + u[0].translate(sw)
        c = min(orb)
        if c not in seen: seen.add(c); out.append(c+'p')
    return out

def singular(w):
    k = len(w)//2
    first, second = w[:k], w[k:]
    inv = ''.join(c.upper() for c in reversed(second))
    def comp(name, word):
        s = f"ideal {name} = x,y,z;\n"
        for c in word:
            s += f"{name} = subst3({name}, ideal({ACT[c]}));\n"
        return s
    # h = first then second as substitutions: v -> second(first(v)); equality first(v) = second^-1(v)
    prog = """
option(noredefine); LIB "elim.lib"; LIB "primdec.lib";
ring R = 0,(x,y,z),dp;
proc subst3(ideal G, ideal A) { map m = basering, G[1],G[2],G[3]; return(ideal(m(A)[1],m(A)[2],m(A)[3])); }
""" + comp("F", first) + comp("G", inv) + """
ideal I = x2+y2+z2-xyz, F[1]-G[1], F[2]-G[2], F[3]-G[3];
ideal J = std(I);
"dim", dim(J); "weight", vdim(J);
ideal K = std(sat(J, maxideal(1)));
if (reduce(1,K)==0) { "others", 0; "simple", 1; }
else {
"others", vdim(K);
ideal Q = std(radical(K)); "simple", vdim(Q)==vdim(K);
ideal B = kbase(K); int n = size(B); int i; int j;
poly f = SEP1; poly g;
"M1"; for (i=1;i<=n;i++) { g = reduce(f*B[i],K); for (j=1;j<=n;j++) { string(coeffs1(g,B[j])); } }
f = SEP2;
"M2"; for (i=1;i<=n;i++) { g = reduce(f*B[i],K); for (j=1;j<=n;j++) { string(coeffs1(g,B[j])); } }
}
"end";
quit;
"""
    prog = prog.replace("SEP1", "x+3*y-7*z").replace("SEP2", "x2+3*y2-7*z2+11*xyz")
    prog = prog.replace('ring R = 0,(x,y,z),dp;', '''ring R = 0,(x,y,z),dp;
proc coeffs1(poly g, poly m) { while (g != 0) { if (leadmonom(g)==m) { return(leadcoef(g)); } g = g - lead(g); } return(number(0)); }''')
    out = subprocess.run([SING, "-q"], input=prog, capture_output=True, text=True, timeout=1500).stdout
    return out

def parse(out):
    d = {}; mats = {}; cur = None
    for line in out.split('\n'):
        line = line.strip()
        if not line or line.startswith('//'): continue
        m = re.match(r'(dim|weight|others|simple) (-?\d+)$', line)
        if m: d[m[1]] = int(m[2]); continue
        if line in ('M1', 'M2'): cur = line; mats[cur] = []; continue
        if line == 'end': d['end'] = True; continue
        if cur: mats[cur].append(line)
        else: d.setdefault('noise', []).append(line)
    return d, mats

def charpoly(entries, n):
    q = []
    for s in entries:
        a, _, b = s.partition('/'); q.append(fmpq(int(a), int(b) if b else 1))
    return fmpq_mat(n, n, q).charpoly()

def sturm(p):
    """number of distinct real roots, exact"""
    seq = [p, p.derivative()]
    while seq[-1].degree() > 0:
        r = seq[-2] % seq[-1]
        if r == 0: break
        seq.append(-r)
    def ch(sg):
        s = [((1 if q[q.degree()] > 0 else -1) * (sg if q.degree() % 2 else 1)) for q in seq]
        return sum(s[i] != s[i+1] for i in range(len(s)-1))
    return ch(-1) - ch(1)

def study(w):
    d, m = parse(singular(w))
    if 'end' not in d: return dict(ring=w, failed=True, noise=d.get('noise', [])[:3])
    M = matrix(w); t = M[0][0]+M[1][1]; f = signs(w); n = d['others']
    r = dict(ring=w, t=t, f=f, odd=w.count('p') % 2, dim=d['dim'], weight=d['weight'], others=n, simple=d['simple'])
    if 'noise' in d: r['noise'] = d['noise'][:3]
    if n > 0:
        c1, c2 = charpoly(m['M1'], n), charpoly(m['M2'], n)
        sep = c1.gcd(c1.derivative()).degree() == 0
        r['separating'] = sep; r['real'] = sturm(c1) if sep else None
        r['families'] = sorted(g.degree() for g, e in c1.factor()[1])
        fac2 = c2.factor()[1]
        r['families_up_to_signs'] = sorted(g.degree() for g, e in fac2)
        r['sign_weight'] = sorted(set(e for g, e in fac2))
    else: r['real'] = 0
    return r

if __name__ == "__main__":
    ne, no = int(sys.argv[1]), int(sys.argv[2])
    rows = []
    for n in range(2, ne+1):
        for w in even_rings(n): rows.append(study(w)); print(json.dumps(rows[-1]), flush=True)
    for n in range(1, no+1):
        for w in odd_rings(n): rows.append(study(w)); print(json.dumps(rows[-1]), flush=True)
