"""Listening 32 continued (main, 2026-12-02; data-free): B2009's characters.py on other orbits. For each orbit: G = <C, sigma>
on the orbit, S = a point's stabilizer, rho the linear character with C -> E(3) and sigma -> -1 (if any), psi = rho on S,
and for every irreducible chi: degree, m = <chi|S, 1>, m' = <chi|S, psi>, C's neutral dimension (chi(1)+chi(C)+chi(C^2))/3.
Prints the exceptions (m != m') and the weighted count sum (m - m') dim_0.
    ~/.local/bin/sage -python -B exceptions.py > exceptions_run.txt"""
import collections, pathlib, time
from sage.all import libgap
HERE = pathlib.Path(__file__).resolve().parent
cl = {'__file__': str(HERE / 'cheap_law.py')}
exec(compile(open(HERE / 'cheap_law.py').read().split('for N in (27, 81, 243):')[0], 'cheap', 'exec'), cl)
f = libgap.eval("""function(gens, p0)
  local G, S, tbl, irr, rho, psi, out, chi;
  G := Group(gens); S := Stabilizer(G, p0); tbl := CharacterTable(G); irr := Irr(tbl);
  rho := First(irr, x -> Degree(x) = 1 and gens[1]^x = E(3) and gens[2]^x = -1);
  if rho = fail then return [Size(G), Size(S), false, []]; fi;
  psi := RestrictedClassFunction(rho, S); out := [];
  for chi in irr do
    Add(out, [Degree(chi), ScalarProduct(RestrictedClassFunction(chi, S), TrivialCharacter(S)),
              ScalarProduct(RestrictedClassFunction(chi, S), psi), (Degree(chi) + gens[1]^chi + (gens[1]^2)^chi) / 3]);
  od;
  return [Size(G), Size(S), true, out];
end""")
def perms(N, v):
    phi = cl['law'](N, v)[0]; pts = sorted(phi); idx = {p: i for i, p in enumerate(pts)}
    C = [idx[(b, c, a)] for a, b, c in pts]; S = [idx[(b, a, (a * b - c) % N)] for a, b, c in pts]
    return C, S, idx[v]
t0 = time.time()
for N in (27, 81):
    marks, limit = cl['halving'](N)
    seen = collections.Counter()
    for size, k, v in cl['ns']['all_orbits'](N):
        if size > 1200:
            continue
        phi, image, cfix, sfix, _ = cl['law'](N, v)
        hit = [m for m in marks if m in phi]; cat = marks[hit[0]] if hit else 'c'
        if cat == 'a':
            group = 'X1 (a)'
        elif cat == 'c' and image == 3 and cfix == 0:
            group = 'X2 psi 3, C free'
        elif cat == 'c' and image in (2, 6):
            group = 'X3 psi %d' % image
        else:
            continue
        if group.startswith('X3') and seen[group] >= 4:
            continue
        if group.startswith('X2') and seen[group] >= 9:
            continue
        C, S, p0 = perms(N, v)
        res = f(libgap([libgap.PermList([i + 1 for i in C]), libgap.PermList([i + 1 for i in S])]), p0 + 1)
        if not bool(res[2]):
            continue          # rho does not factor: outside B2009's derivation
        rows = [[int(x) for x in r] for r in res[3]]
        exc = sorted((r for r in rows if r[1] != r[2]), key=lambda r: (r[0], r[1], r[2]))
        w = sum((r[1] - r[2]) * r[3] for r in exc)
        print('mod %d %s through %s (%d points, leaf %d, C fixes %d): |G| = %d, |S| = %d; %d irreducibles; exceptions '
              '(degree, m, m\', dim_0): %s; weighted count %d  [%.0f s]' % (N, group, v, size, k, cfix, int(res[0]), int(res[1]),
              len(rows), [tuple(r) for r in exc], w, time.time() - t0), flush=True)
        seen[group] += 1
