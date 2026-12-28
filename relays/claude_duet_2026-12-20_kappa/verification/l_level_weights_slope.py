"""Part 3: derive the modular level, the weights or the slope from OA's structure, with no data.
numpy only. The record's own lifts are loaded from its verification code (B1632 -> B1617 -> B1616).
Run: OA_FRONTIER=<repo>/frontier python3 -I l_level_weights_slope.py out.json"""
import sys, os, json, cmath, math, itertools, importlib.util, pathlib, io, contextlib
import numpy as np

# scipy is not installed here; the record's chain imports scipy.optimize.brentq (unused by the lifts). Provide a bisection stand-in.
import types
def _brentq(f, a, b, xtol=1e-14, maxiter=500, **kw):
    fa = f(a)
    for _ in range(maxiter):
        m = 0.5 * (a + b); fm = f(m)
        if fa * fm <= 0: b = m
        else: a, fa = m, fm
        if abs(b - a) < xtol: break
    return 0.5 * (a + b)
_sc = types.ModuleType("scipy"); _so = types.ModuleType("scipy.optimize"); _so.brentq = _brentq; _sc.optimize = _so
sys.modules.setdefault("scipy", _sc); sys.modules.setdefault("scipy.optimize", _so)
FR = pathlib.Path(os.environ["OA_FRONTIER"])
spec = importlib.util.spec_from_file_location("w45", FR / "B1632_w45_verified_on_main" / "verification" / "w45_on_main.py")
w45 = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(w45)
om, cp, TB = w45.om, w45.cp, w45.TB

res = {}
# ---------- the multiplier as the record writes it (B1634 V3), weight 23/2 ----------
P13 = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], dtype=complex)
P23 = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex)
rS = cmath.exp(-23j * math.pi / 4) * P13
rT = cmath.exp(7j * math.pi / 4) * np.diag([1j, 1, 1]) @ P23

# ---------- the record's own lifts on T ----------
L = {"a": "a", "b": "ab"}; R = {"a": "ab", "b": "b"}; Linv = {"a": "a", "b": "Ab"}; Rinv = {"a": "aB", "b": "b"}
Sa = om.compose(om.compose(R, Linv), R)
TS = cp.restrict(om.M_of(Sa), TB); TL = cp.restrict(om.M_of(L), TB); TR = cp.restrict(om.M_of(R), TB)
lift_ids = {}
for sn, S_ in (("S~", TS), ("S~^-1", np.linalg.inv(TS))):
    for tn, T_ in (("L", TL), ("L^-1", np.linalg.inv(TL)), ("R", TR), ("R^-1", np.linalg.inv(TR))):
        lift_ids[f"{sn},{tn}"] = (np.array(S_, dtype=complex), np.array(T_, dtype=complex))

# ---------- projective group machinery ----------
def proj_key(M, tol=6):
    # normalise a matrix up to scalars: divide by the first entry of largest modulus, round
    flat = M.flatten(); i = int(np.argmax(np.abs(flat) > 1e-9))
    i = next(j for j in range(len(flat)) if abs(flat[j]) > 1e-6)
    N = M / flat[i]
    return tuple(np.round(N.real, tol).flatten()) + tuple(np.round(N.imag, tol).flatten())

def proj_group(gens, cap=5000):
    I = np.eye(gens[0].shape[0], dtype=complex)
    seen = {proj_key(I): I}; frontier = [I]
    while frontier:
        nf = []
        for A in frontier:
            for g in gens:
                B = A @ g; k = proj_key(B)
                if k not in seen:
                    seen[k] = B; nf.append(B)
                    if len(seen) > cap: return None
        frontier = nf
    return seen

def proj_order(M, cap=200):
    k0 = proj_key(np.eye(M.shape[0], dtype=complex)); A = M.copy()
    for n in range(1, cap):
        if proj_key(A) == k0: return n
        A = A @ M
    return None

def factors_through(S_, T_, N):
    """Does SL2(Z) -> PGL (S->S_, T->T_) factor through SL2(Z/N)?  BFS on SL2(Z/N) with paired images."""
    s = np.array([[0, -1], [1, 0]]); t = np.array([[1, 1], [0, 1]])
    key2 = lambda m: tuple((m % N).flatten())
    I2 = np.eye(2, dtype=int); I3 = np.eye(S_.shape[0], dtype=complex)
    img = {key2(I2): proj_key(I3)}; frontier = [(I2, I3)]
    while frontier:
        nf = []
        for m, A in frontier:
            for g, G in ((s, S_), (t, T_)):
                m2 = (m @ g) % N; A2 = A @ G; k = key2(m2); pk = proj_key(A2)
                if k in img:
                    if img[k] != pk: return False
                else:
                    img[k] = pk; nf.append((m2, A2))
        frontier = nf
    return True

def proj_level(S_, T_):
    for N in range(1, 25):
        if factors_through(S_, T_, N): return N
    return None

def describe(S_, T_):
    G = proj_group([S_, T_])
    orders = sorted({proj_order(M) for M in G.values()}) if G else None
    return {"projective_image_order": len(G) if G else None, "element_orders": orders,
            "projective_level": proj_level(S_, T_), "proj_order_S": proj_order(S_), "proj_order_T": proj_order(T_),
            "proj_order_ST": proj_order(S_ @ T_)}

A1 = {}
A1["rho_theta (record, B1634)"] = describe(rS, rT)
A1["conjugate of rho_theta (the other hand)"] = describe(rS.conj(), rT.conj())
for k_, (S_, T_) in lift_ids.items():
    A1[f"record lifts {k_}"] = describe(S_, T_)
# S4 check: order 24, element orders {1,2,3,4}
levels = {v["projective_level"] for v in A1.values()}
images = {v["projective_image_order"] for v in A1.values() if v["projective_image_order"]}
res["attempt1_level"] = {"cases": A1, "projective_levels_seen": sorted(levels), "image_orders_seen": sorted(images)}

# full level lower bound: order of rho(T) under each flat twist by eta's character (eta^{4j}: T-phase e(j/6))
def T_order(T_):
    A = T_.copy()
    for n in range(1, 200):
        if np.allclose(A, np.eye(3)): return n
        A = A @ T_
twist = {}
for j in range(6):
    Tj = cmath.exp(2j * math.pi * j / 6) * rT
    twist[f"eta^{4*j} twist"] = {"T_turns": sorted(round((cmath.phase(e) / (2*math.pi)) % 1, 6) for e in np.linalg.eigvals(Tj)),
                                 "order_of_rho(T)": T_order(Tj)}
res["attempt1_level"]["full_T_order_by_flat_twist"] = twist
proj_ok = len(levels) == 1 and None not in levels
res["attempt1_verdict"] = ("DERIVED (conditional): projective level %s under every open choice" % list(levels)[0]) if proj_ok else "NOT DERIVED"

# ---------- attempt 2: weights, by the record's own chi_k ----------
ch = {}
for twok in range(-1, 28):
    k = twok / 2
    if w45.allowed(k, rS): ch[str(k)] = round(w45.chi(k, rS, rT), 9)
pos = [float(k) for k, v in ch.items() if v > 0.5]
res["attempt2_weights"] = {"allowed_weights_chi": ch, "least_allowed_weight_with_chi_positive": min(pos) if pos else None,
                           "record_matter_weight": 1.5}
res["attempt2_verdict"] = "DERIVED" if (pos and min(pos) == 1.5) else "NOT DERIVED: 3/2 is not the least weight with forms"

# ---------- attempt 3: the slope / order-5 offset ----------
def sl2_mod(n):
    s = np.array([[0, -1], [1, 0]]); t = np.array([[1, 1], [0, 1]])
    key = lambda m: tuple((m % n).flatten())
    seen = {key(np.eye(2, dtype=int)): np.eye(2, dtype=int)}; fr = [np.eye(2, dtype=int)]
    while fr:
        nf = []
        for m in fr:
            for g in (s, t):
                m2 = (m @ g) % n
                if key(m2) not in seen: seen[key(m2)] = m2; nf.append(m2)
        fr = nf
    return seen
def gamma_N_image_mod(N, n):
    """image of Gamma(N) in SL2(Z/n), generated from T^N, (T^N)^t and the Gamma(N)-elements [[1+N, N],[−N, 1−N]]-type words."""
    gens = [np.array([[1, N], [0, 1]]), np.array([[1, 0], [N, 1]]),
            np.array([[1 + N, N], [-N, 1 - N]]), np.array([[1 - N, N], [-N, 1 + N]])]
    for g in gens: assert round(np.linalg.det(g)) == 1 and ((g - np.eye(2)) % N == 0).all()
    key = lambda m: tuple((m % n).flatten())
    seen = {key(np.eye(2, dtype=int)): np.eye(2, dtype=int)}; fr = [np.eye(2, dtype=int)]
    while fr:
        nf = []
        for m in fr:
            for g in gens:
                m2 = (m @ g) % n
                if key(m2) not in seen: seen[key(m2)] = m2; nf.append(m2)
        fr = nf
    return seen
Nlev = list(levels)[0] if proj_ok else 4
img5 = gamma_N_image_mod(Nlev, 5); full5 = sl2_mod(5)
prim5 = [(a, b) for a in range(5) for b in range(5) if (a, b) != (0, 0)]
def orbits(group, pts, n):
    left = set(pts); out = []
    while left:
        p = left.pop(); orb = {p}; st = [p]
        while st:
            x = st.pop()
            for m in group.values():
                y = (int((m[0, 0]*x[0] + m[0, 1]*x[1]) % n), int((m[1, 0]*x[0] + m[1, 1]*x[1]) % n))
                if y not in orb: orb.add(y); st.append(y)
        left -= orb; out.append(len(orb))
    return out
res["attempt3_slope"] = {"level_used": Nlev, "order_SL2(Z/5)": len(full5), "order_image_of_Gamma(N)_mod_5": len(img5),
                         "orbits_of_Gamma(N)_on_nonzero_5_torsion": orbits(img5, prim5, 5),
                         "note": "the offset (2/5, 4/5) is the 5-torsion point (2, 4) mod 5"}
# which torsion orders a level-N structure can see at all: n with gcd(n, N) > 1 (the rest are acted on through a surjection)
res["attempt3_slope"]["orders_q_le_12_coprime_to_level"] = [q for q in range(2, 13) if math.gcd(q, Nlev) == 1]
trans = res["attempt3_slope"]["orbits_of_Gamma(N)_on_nonzero_5_torsion"] == [24]
res["attempt3_verdict"] = "NOT DERIVED: Gamma(%d) acts transitively on the 24 nonzero 5-torsion points" % Nlev if trans else "check"

json.dump(res, open(sys.argv[1], "w"), indent=1, default=str)
for k, v in A1.items(): print(k, v)
print(res["attempt1_verdict"]); print(twist)
print(res["attempt2_weights"]); print(res["attempt2_verdict"])
print({k: v for k, v in res["attempt3_slope"].items()}); print(res["attempt3_verdict"])
