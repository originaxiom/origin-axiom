"""Are the beginnings with just two special points only two points stuck on, or are there some of one piece, evenly curved? cld-fermat's own. No data.
The two-sided cover of a piece from gems.c: each tetrahedron twice, every gluing going over to the other copy; the points become ordinary, the wall is there twice. If the cover has an even curving (SnapPy, all tetrahedra positive) the piece is of one piece.
python3 one_piece.py FILE LIMIT"""
import sys, warnings
warnings.filterwarnings('ignore')
import regina, snappy
seen = {}; tried = 0
for line in open(sys.argv[1]):
    if tried >= int(sys.argv[2]): break
    tried += 1; p = line.split(); n = int(p[0]); mate = [int(x.split(':')[0]) for x in p[1:4*n + 1]]; T = regina.Triangulation3(); t = [T.newTetrahedron() for _ in range(2*n)]
    for q in range(4*n):
        a, f = divmod(q, 4); b = mate[q]//4
        for s in (0, 1):
            if t[2*a + s].adjacentTetrahedron(f) is None: t[2*a + s].join(f, t[2*b + 1 - s], regina.Perm4())
    if not (T.isValid() and T.isConnected() and T.isOrientable()): seen['cover in two parts or bad'] = seen.get('cover in two parts or bad', 0) + 1; continue
    T.simplify(); s = T.isoSig()
    if s in seen: continue
    M = snappy.Manifold(T.snapPea()); ok = T.countVertices() == M.num_cusps() == 2 and (M.solution_type() == 'all tetrahedra positively oriented'); seen[s] = (round(float(M.volume()), 6), str(M.homology()), M.num_cusps(), T.size()) if ok else None
v = sorted({x for x in seen.values() if isinstance(x, tuple)}); print(sys.argv[1].split('/')[-1], 'tried', tried, '; different covers', len(seen), '; evenly curved, by volume, ways round, walls, tetrahedra:', v[:8] or 'none', '(%d)' % len(v))
