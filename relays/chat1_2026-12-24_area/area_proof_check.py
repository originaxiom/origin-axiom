"""Card W-AR: machine checks of three steps in the proof that the total hand of the odd runs is an area.   python3 area_proof_check.py   (numpy)"""
import io, contextlib, math, os, numpy as np
here = os.path.dirname(os.path.abspath(__file__))
print("== S1. the sum over the mirrors against the derivative of the area")
def directions(A):                                                           # v_1 the unit circle, v_2 the line Re z = 0, v_3 the line Re z = 1/2; angles 12: pi/2, 13: 2 pi/3, 23: pi - A
    a, b, c = math.pi/2, 2*math.pi/3, math.pi-A; v1 = np.array([0., 0, 1]); v2 = np.array([math.sin(a), 0, math.cos(a)])
    x3 = (math.cos(c)-math.cos(a)*math.cos(b))/math.sin(a); return v1, v2, np.array([x3, math.sqrt(max(0, 1-math.cos(b)**2-x3*x3)), math.cos(b)])
def area(A): v = directions(A); return 2*math.atan2(np.linalg.det(np.array(v)), 1+v[0]@v[1]+v[1]@v[2]+v[0]@v[2])
def rot(pairs, extra=()):                                                    # the rotation vector e with e x v = dv for each pair, and e . w = 0 for extra
    M, r = [], []
    for v, d in pairs: M += [[0, v[2], -v[1]], [-v[2], 0, v[0]], [v[1], -v[0], 0]]; r += list(d)
    for w in extra: M.append(list(w)); r.append(0.)
    e, res, *_ = np.linalg.lstsq(np.array(M), np.array(r), rcond=None); return e, float(np.abs(np.array(M)@e-np.array(r)).max())
worst = 0
for A in np.linspace(math.pi/6+.05, 5*math.pi/6-.05, 10):
    h = 1e-5; v = directions(A); d = [(p-m)/(2*h) for p, m in zip(directions(A+h), directions(A-h))]
    e12, r12 = rot([(v[0], d[0]), (v[1], d[1])]); e13, r13 = rot([(v[0], d[0]), (v[2], d[2])])                              # at the two corners the pair turns rigidly
    m = np.cross(v[1], v[2]); m /= np.linalg.norm(m)                                                                       # at the cusp e may change from one mirror to the other only along the axis m of the plane of v_2 and v_3
    e2c, r2 = rot([(v[1], d[1])]); e3c, r3 = rot([(v[2], d[2])]); Q = np.array([[v[1]@v[1], -v[2]@v[1]], [v[1]@v[2], -v[2]@v[2]]])
    l2, l3 = np.linalg.solve(Q, [-(e2c-e3c)@v[1], -(e2c-e3c)@v[2]]); e2c, e3c = e2c+l2*v[1], e3c+l3*v[2]; r2 = max(r2, float(np.abs(np.cross(e2c-e3c, m)).max()))      # (the first run asked for e . v = 0 there, which is not that condition)
    s = v[0]@(e12-e13)+v[1]@(e2c-e12)+v[2]@(e13-e3c); dO = (area(A+h)-area(A-h))/(2*h); worst = max(worst, abs(abs(s)-abs(dO)), r12, r13, r2, r3)
    print("   A = %.4f pi: sum over the mirrors %+.9f, dOmega/dA %+.9f" % (A/math.pi, s, dO))
print("   largest difference in size: %.1e" % worst)
print("== S2. the boundary coefficient, on a half plane cut off at R: modes cos and sin, B = gamma_t x (w . sigma), tau = gamma_t x (v . sigma)")
# D^2 = -Laplacian; tau = +1 has Neumann modes, tau = -1 Dirichlet ones. Per unit length: (integral dk/2pi exp(-t k^2)) * [tr(B P+) sum exp(-t q^2), q = pi n / R, n >= 0, + tr(B P-) the same with n >= 1], minus the bulk
sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]; gt = sig[1]
rng = np.random.default_rng(140)
for t in (.01, .003):
    v, w = (lambda q: q/np.linalg.norm(q))(rng.normal(size=3)), rng.normal(size=3); vs, ws = sum(a*b for a, b in zip(v, sig)), sum(a*b for a, b in zip(w, sig)); tau, B = np.kron(gt, vs), np.kron(gt, ws)
    Pp, Pm = (np.eye(4)+tau)/2, (np.eye(4)-tau)/2; Rb = 1.; q2 = (math.pi*np.arange(0, 4000)/Rb)**2; tN, tD = np.exp(-t*q2).sum(), np.exp(-t*q2[1:]).sum(); par = 1/math.sqrt(4*math.pi*t)
    tot = par*(np.trace(B@Pp)*tN+np.trace(B@Pm)*tD).real; two = 2*np.trace(B@tau).real/(8*math.sqrt(math.pi*t)); print("   t = %.3f: the strip's trace %.9f (two mirrors of the same kind), the formula twice %.9f" % (t, tot, two))
print("== S3. the least eigenvalue from the runs (all_runs.py of A151), near the two ends")
src = open(os.path.join(here, "..", "chat1_2026-12-24_m140", "all_runs.py")).read(); cut = src.index("for fr in (F(1, 5)")
with contextlib.redirect_stdout(io.StringIO()): exec(compile(src[:cut], "all_runs", "exec"))
for x in (.17, .18, .19, .21, .23, .8, .82):
    d = total(math.pi*x); t1, t2 = (3.0, 3.6) if x < .5 else (.35, .5); a, b = Sfun(t1, d), Sfun(t2, d); l2 = math.log(a/b)/(t2-t1)
    print("   A = %.2f pi: lambda^2 = %.4f (one-term fit at t = %.2f, %.2f); area/(2 pi) = %.5f" % (x, l2, t1, t2, abs(area(math.pi*x))/(2*math.pi)))
