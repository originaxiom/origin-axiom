#!/usr/bin/env python3
"""The web seat's peer check of queue card Q0167 (fam3-v1-high-03), which refiles Q0116: a second computation in other
code, by other means. It imports nothing of the producer's and reads no file of theirs.

    python3 relays/chat1_2026-12-01_peer_q0167/q0167_check.py              # the check; prints the verdict, exits 0
    python3 relays/chat1_2026-12-01_peer_q0167/q0167_check.py --control    # every plant at once; exits 1 if all caught
    python3 relays/chat1_2026-12-01_peer_q0167/q0167_check.py --plant N2   # one plant alone; exits 1 if caught

WHAT THIS SEAT KNEW BEFORE. It checked Q0116 in PEER_Q0116 (relays/chat1_2026-11-29_peer_q0116/q0116_check.py, M1 to
M6, all held): the orders, |K_k| = 9, 81, 2 187, no G_k -> A_4 onto at k = 3, 4, 5, the Hom vectors of 2O's spinors,
the single-tick identities on fifteen bundles, Tr_q(Gamma) on all nine mod-243 bundles, the index at 27 and 81, the
mirror, the towers, C_spin read as Delta(tilde_B_{0,2}) to r = 10 (and Delta(tilde_B_{0,1}) printed to r = 10), the
8 vs 8 multiplet and the zero-mode counts 7 and 9 on tilde_B_{0,1} (information). From its checks of Q0073, Q0111 and
Q0123: |G_k| = 216, 1 944, 52 488, the two-point faithfulness, K_p's word, |G_6| = 24 * 3^14. It has not checked the
all-k argument, the Weil matrices or the Hom of H_3^+-, the index at 243, or the kernels' chiralities.

WHAT THE REFILE ADDS (its effect line): the all-k proof that K_k is a 3-group through the reduction kernels N_k; the
explicit matrices of H_3^+- and the map Phi_k: SL(2, Z) ->> tilde_G_k; the explicit C_spin; the mod-27/81/243 scope.

THE DEFINITIONS USED: Q0116's, as PEER_Q0116 read them (the refile's visible definitions agree with them), and the
refile's new ones as this seat's masked copy shows them. N_k = ker(G_k ->> G_{k-1}) (reduction of points mod 3^(k-1)),
K_k = ker(G_k ->> G_2 = S_4). Points of O_{3^k} are 3u, u mod 3^(k-1); a fibre is a class of points equal mod 3^(k-1).
The Weil representation L_15 on C^3 (basis e_0, e_1, e_2): S_ab = (i/sqrt3) w^(-ab), T = diag(1, w^2, w^2), w =
e^(2 pi i/3); L'_15 its complex conjugate (S_ab = (-i/sqrt3) w^(ab), T = diag(1, w, w)). Readings of masked items: L's
T exponents (2, 2), from L'_15's visible T = diag(1, w, w) and "its complex conjugate"; H_3^+ = span{e_0, e_1 + e_2},
H_3^- = span{e_1 - e_2}. Phi_k(S) = tilde_sigma, Phi_k(ST) = tilde_C, so a tilde_G_k-representation V is an
SL(2, Z)-representation with rho(S) = V(tilde_sigma), rho(ST) = V(tilde_C); Hom_{SL(2, Z)}(H, V) = the X with
V(g) X = X H(g) for g = S, ST.

THE CONDITION, written before any of this was run. The card holds where this seat checks it if and only if M and N1
to N3 all hold:
  M. PEER_Q0116's script, imported unchanged as the sibling copy q0116_lib.py, gives the verdict True (M1 to M6), and
     its printed output is byte for byte its committed q0116_out.txt.
  N1. (the all-k argument, at k = 2 to 6) L_C(u, v, w) = (v, w, u) and L_sigma(u, v, w) = (v, u, -w) generate 24
      signed permutation matrices of determinant 1, faithful on the 8 points (+-1, +-1, +-1) of F_3^3, which are
      O_9/3. For k = 3, 4, 5, with K_k built from its Schreier generators: |K_k| = 9, 81, 2 187; |N_k| = 9, 9, 27;
      every element of N_k has order 1 or 3, N_k is abelian, and each acts on every fibre by one translation
      (g(x) - x is 3^(k-1) times a vector that depends only on the fibre); the largest order in K_k is 3^(k-2) (3, 9,
      27: the card's bound, attained). At k = 6, on 100 random elements g of K_6 (products of 40 Schreier
      generators): g^81 = 1; each g^27 lies in N_6, has order 1 or 3 and acts by translation on fibres; the g^27
      commute.
  N2. (the Weil matrices) L_15 and L'_15 satisfy S^4 = 1, S^2 = (ST)^3, T^3 = 1 (within 1e-12); H_3^+ and H_3^- are
      invariant; in the basis (e_0, e_1 + e_2) the restrictions are the card's visible ones (L'_15: S = (-i/sqrt3)
      [[1, 2], [1, -1]], T = diag(1, w), ST = (-i/sqrt3) [[1, 2w], [1, -w]]; on H_3^-: S = 1, T = ST = w), and L_15's
      their conjugates; S^2 = -1 on H_3^+ and +1 on H_3^-; H_3^+ is irreducible (T's eigenvalues distinct, S keeps
      neither eigenline); the image of SL(2, Z) on H_3^+ has 24 elements and its projective image 12, with 3 elements
      of order 2 and 8 of order 3 (A_4); dim Hom_{SL(2, Z)}(H, tilde_B_j) = 0 for H = H_3^+, H_3^- of both L_15 and
      L'_15, j = 0, 1, 2, at mod 27 and 81 (the smallest singular value above 1e-8).
  N3. (the index at 243) On each of the nine mod-243 bundles tilde_B_{j,m}, for q = 0, 1, 2: the kernel of D_sigma on
      sector q, split by Gamma (which keeps it), has index n_+ - n_- = Tr_q(Gamma) = [2, -1, -1] with the 2 at q = j;
      and on tilde_B_{0,1} the kernels are 7 = 3 + 4 on q = 1 and 9 = 4 + 5 on q = 2 (n_+ + n_-), as the card's
      second computation states.
  A failure is a fault in the card as this seat reads it, or in this seat's reading; the note says which.
Information lines, outside the verdict: the kernel dimensions on all nine; the Hom solves' smallest singular values;
K_6's sampled orders.

PRIOR, by hand, before the run. The all-k argument read through holds: the generators reduce mod 3 to L_C and
L_sigma, which generate SO(3, Z) = S_4 (orders 3 and 4 present) faithfully on the cube; g in K_k has g(u) = u +
3 F_g(u) as integer polynomials, so its Jacobian is I mod 3; on a fibre u_0 + 3^(m-1) delta, Taylor's expansion of an
integer polynomial has integer higher terms, of order 3^(2(m-1)) >= 3^m for m >= 2, so g acts as delta -> delta +
t_g(u_0); hence N_k is elementary abelian and K_k a 3-group by induction; h = u + 3^r H gives h^3 = u mod 3^(r+1), so
g^(3^(k-2)) = 1 on u mod 3^(k-1). The obstruction then follows (a normal 3-group maps to 1 in A_4; S_4 has no normal
subgroup of order 2). N1 expected to hold, with the attained orders uncertain at k = 5 and 6. N2 expected to hold
(the 3D Weil representation's S^2 is minus the parity, so +1 on H_3^- and -1 on H_3^+; Hom 0 by the argument). N3
uncertain: the index on the curved bundles at 243 and the chiral splits were not computed before.

PLANTS (--control: all at once; --plant X: X alone, running only its part; exit 1 if caught):
  M  PEER_Q0116's own plant M3 switched on in the imported copy (D_sigma shifted by 0.01): its verdict must fail.
  N1 N_k taken as the kernel to G_(k-2) instead of G_(k-1): not elementary abelian at k = 5, translations fail.
  N2 L_15 built with L'_15's T, diag(1, w, w): S^2 = (ST)^3 must fail.
  N3 Gamma taken as +1 everywhere: the index must differ from Tr_q(Gamma).

NOT CHECKED HERE: the GF(1009) and GF(1033) ranks (complex singular values instead); the Haar scrambling; the masked
r ranges of the towers beyond PEER_Q0116's; k >= 7; the card's controls.
"""
import contextlib
import hashlib
import io
import math
import pathlib
import random
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
OLD_OUT = HERE.parent / "chat1_2026-11-29_peer_q0116" / "q0116_out.txt"
PARTS = ["M", "N1", "N2", "N3"]
if "--control" in sys.argv:
    PLANT = set(PARTS)
    RUN = list(PARTS)
elif "--plant" in sys.argv:
    PLANT = {sys.argv[sys.argv.index("--plant") + 1]}
    RUN = sorted(PLANT)
else:
    PLANT = set()
    RUN = list(PARTS)
ARGV = list(sys.argv)
sys.argv = ["q0116_lib.py"]
import q0116_lib as L                                     # noqa: E402  (PEER_Q0116's script, unchanged)
sys.argv = ARGV
W3 = complex(-0.5, math.sqrt(3) / 2)


def say(text):
    print("DECISIVE: " + text, flush=True)


# ---------------------------------------------------------------- M: PEER_Q0116 rerun
def part_m():
    L.PLANT = {"M3"} if "M" in PLANT else set()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        L.main()
    text = buf.getvalue()
    verdict = "DECISIVE: VERDICT: the card holds where this seat checks it (M1-M6): True;" in text
    same = hashlib.sha256(text.encode()).hexdigest() == hashlib.sha256(OLD_OUT.read_bytes()).hexdigest()
    ok = verdict and same
    say("M PEER_Q0116's script (M1-M6) rerun unchanged: verdict True %s; output byte for byte its committed one %s: %s"
        % (verdict, same, ok))
    return ok


# ---------------------------------------------------------------- N1: the all-k argument
def signed_group():
    LC = np.array([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    LS = np.array([[0, 1, 0], [1, 0, 0], [0, 0, -1]])
    el = {LC.tobytes(): LC, LS.tobytes(): LS}
    frontier = [LC, LS]
    I3 = np.eye(3, dtype=LC.dtype)
    el[I3.tobytes()] = I3
    while frontier:
        nxt = []
        for A in frontier:
            for G in (LC, LS):
                B = G @ A
                if B.tobytes() not in el:
                    el[B.tobytes()] = B
                    nxt.append(B)
        frontier = nxt
    mats = list(el.values())
    cube = [np.array(v) for v in [(a, b, c) for a in (1, -1) for b in (1, -1) for c in (1, -1)]]
    ckey = [tuple(int(x) % 3 for x in v) for v in cube]
    acts = set()
    for A in mats:
        acts.add(tuple(ckey.index(tuple(int(x) % 3 for x in A @ v)) for v in cube))
    dets = {int(round(np.linalg.det(A))) for A in mats}
    return len(mats), dets, len(acts)


def red_index(tw, mod):
    """for each point index, the index of its reduction mod `mod` among the reductions."""
    keys = {}
    out = np.zeros(len(tw["pts"]), dtype=np.int64)
    for i, v in enumerate(tw["pts"]):
        r = tuple(x % mod for x in v)
        out[i] = keys.setdefault(r, len(keys))
    return out


def pi_of(p, red):
    """the induced permutation on the reductions (a tuple), for a permutation p of the points."""
    n = red.max() + 1
    img = [-1] * n
    for i in range(len(p)):
        img[red[i]] = red[p[i]]
    return tuple(img)


def schreier(tw, red):
    P = tw["P"]
    gens = [P["C"], P["s"]]
    n = len(tw["pts"])
    ident = np.arange(n)
    trans = {pi_of(ident, red): ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for t in frontier:
            for g in gens:
                u = g[t]
                key = pi_of(u, red)
                if key not in trans:
                    trans[key] = u
                    nxt.append(u)
        frontier = nxt
    sg = {}
    for t in trans.values():
        for g in gens:
            u = g[t]
            tp = trans[pi_of(u, red)]
            tpi = np.empty(n, dtype=np.int64)
            tpi[tp] = np.arange(n)
            s = tpi[u]
            if not np.array_equal(s, ident):
                sg[s.tobytes()] = s
    return len(trans), list(sg.values())


def closure(gens, n):
    ident = np.arange(n)
    el = {ident.tobytes(): ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for a in frontier:
            for g in gens:
                b = g[a]
                k = b.tobytes()
                if k not in el:
                    el[k] = b
                    nxt.append(b)
        frontier = nxt
    return list(el.values())


def order(p, cap):
    ident = np.arange(len(p))
    q = p.copy()
    for e in range(1, cap + 1):
        if np.array_equal(q, ident):
            return e
        q = p[q]
    return None


def translation_ok(p, tw, k):
    M = 3 ** k
    step = 3 ** (k - 1)
    pts = np.array(tw["pts"], dtype=np.int64)
    d = (pts[p] - pts) % M
    if np.any(d % step):
        return False
    fib = {}
    for i, v in enumerate(tw["pts"]):
        key = tuple(x % step for x in v)
        val = tuple(int(x) for x in d[i])
        if fib.setdefault(key, val) != val:
            return False
    return True


def part_n1():
    size, dets, faithful = signed_group()
    g2 = size == 24 and dets == {1} and faithful == 24
    print("  G_2: %d signed permutation matrices, determinants %s, %d distinct actions on the cube" % (size, dets,
                                                                                                    faithful),
          flush=True)
    ok = g2
    want = {3: (9, 9, 3), 4: (81, 9, 9), 5: (2187, 27, 27)}
    for k in (3, 4, 5):
        tw = L.tower(k)
        n = len(tw["pts"])
        red2 = red_index(tw, 9)
        ncos, sg = schreier(tw, red2)
        K = closure(sg, n)
        lower = k - 2 if "N1" in PLANT else k - 1             # wrong on purpose (N1): the kernel to G_(k-2)
        redl = red_index(tw, 3 ** lower)
        N = [p for p in K if np.array_equal(redl[p], redl)]
        ident = np.arange(n)
        elem = all(np.array_equal(p[p[p]], ident) for p in N)
        abel = all(np.array_equal(a[b], b[a]) for a in N for b in N)
        trans = all(translation_ok(p, tw, k) for p in N)
        maxo = max(order(p, 3 ** k) or 0 for p in K)
        got = (len(K), len(N), maxo)
        ok = ok and ncos == 24 and elem and abel and trans and got == want[k]
        print("  k = %d: cosets %d; |K_k| %d; |N_k| %d; N_k elementary %s, abelian %s, by translations %s; largest "
              "order in K_k %d" % (k, ncos, len(K), len(N), elem, abel, trans, maxo), flush=True)
    # k = 6, sampled
    tw = L.tower(6)
    n = len(tw["pts"])
    red2 = red_index(tw, 9)
    red5 = red_index(tw, 3 ** 5)
    ncos, sg = schreier(tw, red2)
    rng = random.Random(167)
    orders, pows = [], []
    ok6 = ncos == 24
    for _ in range(100):
        g = np.arange(n)
        for _ in range(40):
            g = sg[rng.randrange(len(sg))][g]
        o = order(g, 81)
        orders.append(o)
        h = g
        for _ in range(26):
            h = g[h]
        pows.append(h)
        ok6 = ok6 and o is not None and 81 % o == 0
        ok6 = ok6 and np.array_equal(red5[h], red5) and np.array_equal(h[h[h]], np.arange(n))
        ok6 = ok6 and translation_ok(h, tw, 6)
    comm = all(np.array_equal(a[b], b[a]) for i, a in enumerate(pows) for b in pows[i + 1:])
    ok6 = ok6 and comm
    hist = {o: orders.count(o) for o in sorted(set(orders), key=lambda x: (x is None, x))}
    print("  k = 6 (sampled): %d points; %d Schreier generators; orders %s; g^27 in N_6, of order 1 or 3, by "
          "translations, commuting: %s" % (n, len(sg), hist, ok6), flush=True)
    ok = bool(ok and ok6)
    say("N1 the all-k argument at k = 2 to 6: G_2 = S_4 faithful on the cube; |K_k| = 9, 81, 2187, |N_k| = 9, 9, 27, "
        "N_k elementary abelian by translations, largest orders 3, 9, 27; k = 6 sampled: %s" % ok)
    return ok


# ---------------------------------------------------------------- N2: the Weil matrices and Hom
def weil(conj, plant=False):
    w = W3
    S = np.array([[1j / math.sqrt(3) * w ** (-(a * b)) for b in range(3)] for a in range(3)])
    T = np.diag([1, w ** 2, w ** 2])
    if plant:
        T = np.diag([1, w, w])                             # wrong on purpose (N2): L'_15's T with L_15's S
    if conj:
        S, T = S.conj(), T.conj()
    return S, T


def restrict(X):
    """X restricted to H_3^+ in the basis (e_0, e_1 + e_2), and to H_3^- on e_1 - e_2."""
    Bp = np.array([[1, 0], [0, 1], [0, 1]], dtype=complex)
    Bm = np.array([[0], [1], [-1]], dtype=complex)
    Xp = np.linalg.lstsq(Bp, X @ Bp, rcond=None)[0]
    Xm = np.linalg.lstsq(Bm, X @ Bm, rcond=None)[0]
    inv = np.allclose(Bp @ Xp, X @ Bp, atol=1e-12) and np.allclose(Bm @ Xm, X @ Bm, atol=1e-12)
    return Xp, Xm, inv


def mat_group(gens):
    def key(A):
        return tuple(int(round(x * 1e8)) for x in np.concatenate([A.real.ravel(), A.imag.ravel()]))
    I2 = np.eye(len(gens[0]), dtype=complex)
    el = {key(I2): I2}
    frontier = [I2]
    while frontier and len(el) < 1000:
        nxt = []
        for A in frontier:
            for G in gens:
                B = G @ A
                if key(B) not in el:
                    el[key(B)] = B
                    nxt.append(B)
        frontier = nxt
    return list(el.values())


def proj_orders(els):
    def pkey(A):
        i = int(np.argmax(abs(A.ravel()) > 1e-9))
        ph = A.ravel()[i] / abs(A.ravel()[i])
        B = A / ph
        return tuple(int(round(x * 1e8)) for x in np.concatenate([B.real.ravel(), B.imag.ravel()]))
    classes = {}
    for A in els:
        classes.setdefault(pkey(A), A)
    orders = []
    for A in classes.values():
        B = A.copy()
        for e in range(1, 13):
            if abs(abs(np.trace(B)) - len(B)) < 1e-9 and np.allclose(B, B[0, 0] * np.eye(len(B)), atol=1e-9):
                orders.append(e)
                break
            B = B @ A
    return len(classes), orders


def hom_dim(VS, VST, HS, HST):
    n, d = VS.shape[0], HS.shape[0]
    In, Id = np.eye(n), np.eye(d)
    A = np.vstack([np.kron(Id, VS) - np.kron(HS.T, In), np.kron(Id, VST) - np.kron(HST.T, In)])
    sv = np.linalg.svd(A, compute_uv=False)
    return int(sum(1 for x in sv if x < 1e-8)), float(sv.min())


def part_n2():
    w = W3
    ok = True
    reps = {}
    for name, conj in (("L_15", False), ("L'_15", True)):
        S, T = weil(conj, plant=("N2" in PLANT and not conj))
        ST = S @ T
        I3 = np.eye(3)
        rel = (np.allclose(np.linalg.matrix_power(S, 4), I3, atol=1e-12) and
               np.allclose(S @ S, np.linalg.matrix_power(ST, 3), atol=1e-12) and
               np.allclose(np.linalg.matrix_power(T, 3), I3, atol=1e-12))
        Sp, Sm, i1 = restrict(S)
        Tp, Tm, i2 = restrict(T)
        STp, STm, i3 = restrict(ST)
        c = -1 if conj else 1
        wc = w if conj else w ** 2
        shown = (np.allclose(Sp, c * 1j / math.sqrt(3) * np.array([[1, 2], [1, -1]]), atol=1e-12) and
                 np.allclose(Tp, np.diag([1, wc]), atol=1e-12) and
                 np.allclose(STp, c * 1j / math.sqrt(3) * np.array([[1, 2 * wc], [1, -wc]]), atol=1e-12) and
                 np.allclose(Sm, [[1]], atol=1e-12) and np.allclose(Tm, [[wc]], atol=1e-12) and
                 np.allclose(STm, [[wc]], atol=1e-12))
        sq = np.allclose(Sp @ Sp, -np.eye(2), atol=1e-12) and np.allclose(Sm @ Sm, [[1]], atol=1e-12)
        ev = np.linalg.eigvals(Tp)
        irr = abs(ev[0] - ev[1]) > 1e-6 and abs(Sp[0, 1]) > 1e-6 and abs(Sp[1, 0]) > 1e-6
        grp = mat_group([Sp, Tp])
        npc, pords = proj_orders(grp)
        a4 = len(grp) == 24 and npc == 12 and pords.count(2) == 3 and pords.count(3) == 8
        good = rel and i1 and i2 and i3 and shown and sq and irr and a4
        ok = ok and good
        reps[name] = ((Sp, STp), (Sm, STm))
        print("  %s: relations %s; H_3^+- invariant %s; the card's restrictions %s; S^2 = -1, +1 %s; H_3^+ "
              "irreducible %s; image %d, projective %d, orders 2: %d, 3: %d" % (
                  name, rel, i1 and i2 and i3, shown, sq, irr, len(grp), npc, pords.count(2), pords.count(3)),
              flush=True)
    O2 = L.TwoO([L.QS, L.QC])
    homs, mins = [], []
    for k in (3, 4):
        tw = L.tower(k)
        for j in range(3):
            b, Cm, Sm_, *_ = L.build(tw, O2, j, 0, k)
            VS = L.msparse(Sm_).toarray()
            VST = L.msparse(Cm).toarray()
            for name in ("L_15", "L'_15"):
                for h, (HS, HST) in zip(("+", "-"), reps[name]):
                    dim, smin = hom_dim(VS, VST, HS, HST)
                    homs.append(dim)
                    mins.append(smin)
    ok = bool(ok and all(x == 0 for x in homs) and min(mins) > 1e-8)
    print("  Hom_{SL(2, Z)}(H_3^+-, tilde_B_j), mod 27 and 81, both Weil representations: dimensions %s; smallest "
          "singular value %.3e" % (homs, min(mins)), flush=True)
    say("N2 the Weil matrices (relations, the card's restrictions, H_3^+ irreducible with projective image A_4) and "
        "Hom(H_3^+-, tilde_B_j) = 0 at mod 27, 81: %s" % ok)
    return ok


# ---------------------------------------------------------------- N3: the index at 243
def part_n3():
    O2 = L.TwoO([L.QS, L.QC])
    tw = L.tower(5)
    ok = True
    kern = {}
    for j in range(3):
        for m in range(3):
            b, Cm, Sm_, cs, cr, cri, cg = L.build(tw, O2, j, m, 5)
            c, g, D, P, G, Ch = L.float_checks(b, Cm, cs, cr, cri, cg)
            if "N3" in PLANT:
                G = G @ G                                       # wrong on purpose (N3): Gamma = +1 everywhere
            Chm = L.mneg(Cm)
            want = [-1, -1, -1]
            want[j] = 2
            ind, trg, dims = [], [], []
            for q in range(3):
                Aq, Q = L.sector_compress(D, Chm, q)
                ev, V = np.linalg.eigh(Aq)
                Kz = V[:, np.abs(ev) < 1e-8]
                Gq = (Q.conj().T @ G @ Q).toarray()
                trg.append(int(round(np.trace(Gq).real)))
                if Kz.shape[1]:
                    gev = np.linalg.eigvalsh(Kz.conj().T @ Gq @ Kz)
                    npl, nmi = int(sum(gev > 0.5)), int(sum(gev < -0.5))
                else:
                    npl, nmi = 0, 0
                ind.append(npl - nmi)
                dims.append((npl, nmi))
            kern[(j, m)] = dims
            good = ind == want and trg == want
            ok = ok and good
            print("  tilde_B_{%d,%d}: Tr_q(Gamma) %s; kernels (n_+, n_-) by sector %s; index %s" % (j, m, trg, dims,
                                                                                                ind), flush=True)
    split = kern[(0, 1)][1] == (3, 4) and kern[(0, 1)][2] == (4, 5)
    ok = bool(ok and split)
    say("N3 the index n_+ - n_- = Tr_q(Gamma) = [2, -1, -1] at q = j on all nine mod-243 bundles; on tilde_B_{0,1} "
        "the kernels 3 + 4 (q = 1) and 4 + 5 (q = 2): %s" % ok)
    return ok


def main():
    res = {}
    fns = {"M": part_m, "N1": part_n1, "N2": part_n2, "N3": part_n3}
    for p in RUN:
        res[p] = fns[p]()
    if PLANT:
        caught = {p: not res[p] for p in PLANT}
        print("CONTROL: plants caught %s" % caught)
        return 1 if all(caught.values()) else 0
    say("VERDICT: the card holds where this seat checks it (M, N1-N3): %s; %s" % (all(res.values()), res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
