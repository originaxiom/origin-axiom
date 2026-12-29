#!/usr/bin/env python3
"""Independent countercheck of wwr_unitary.py and wwr_finite.py (P-974: which ways of counting
tell a closed history from its reverse). Imports nothing from the producers and no SymPy.

Methods that differ from the producers:
- words: brute force over all binary strings, orbits under rotation and mirror (no Lyndon generator);
- the reverse identity: the matrix of the reversed word is [[d, b], [c, a]] (entries exchanged);
- unitary weights: the two-dimensional piece of <b, c> in its real form (b = diag(1, -1), c a real
  reflection), rho(a) from random subspaces P+-, traces by plain products;
- tests that use no history: Pearcy-Specht word traces of X = T+ + i T- against its transpose (all
  words in X, X* up to six letters, plus alternating words in the spectral projectors), word traces
  alone against the twisted pair (1 - T-, 1 - T+), and an antiunitary intertwiner of the restriction
  to the moves without the exchange, solved on the generators ab and bc (not on l and r);
- finite actions: transitive triples counted with one b per cycle type weighted by its class size,
  subgroups by (transitive triples)/(n-1)!; conjugacy to the inverse by direct conjugation over all
  elements of the image;
- the 13-point witness: Jordan's theorem (a primitive group with a p-cycle, p prime <= n - 3,
  contains A_n) instead of Schreier-Sims;
- planted faults: mutated copies of both JSON files, and faults in this file's own pipeline.
Writes wwr_countercheck_results.json. Data-free; 0 of 19.
"""
import os

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")

import copy
import itertools
import json
import math
from collections import deque
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LMAX = 12
HEAR = 1e-6
DEAF = 1e-9


# ======================================================================= words
def word_data():
    keys = {}
    for length in range(2, LMAX + 1):
        for bits in itertools.product((0, 1), repeat=length):
            if 0 not in bits or 1 not in bits:
                continue
            if any(length % p == 0 and bits == bits[:p] * (length // p) for p in range(1, length)):
                continue
            orbit = set()
            for w in (bits, tuple(1 - x for x in bits)):
                for i in range(length):
                    orbit.add(w[i:] + w[:i])
            keys.setdefault(min(orbit), bits)
    classes = {}
    for k, w in keys.items():
        classes[k] = w
    def key_of(w):
        orbit = set()
        for v in (w, tuple(1 - x for x in w)):
            for i in range(len(v)):
                orbit.add(v[i:] + v[:i])
        return min(orbit)
    nonrec = sorted(w for k, w in classes.items() if key_of(tuple(reversed(w))) != k and k < key_of(tuple(reversed(w))))
    return classes, nonrec


def int_mat(w):
    m = [[1, 0], [0, 1]]
    for x in w:
        g = [[1, 1], [0, 1]] if x == 0 else [[1, 0], [1, 1]]
        m = [[m[0][0] * g[0][0] + m[0][1] * g[1][0], m[0][0] * g[0][1] + m[0][1] * g[1][1]],
             [m[1][0] * g[0][0] + m[1][1] * g[1][0], m[1][0] * g[0][1] + m[1][1] * g[1][1]]]
    return m


# ======================================================================= unitary weights
B2 = np.diag([1.0, -1.0]).astype(complex)
C2 = np.array([[-0.5, math.sqrt(3) / 2], [math.sqrt(3) / 2, 0.5]], dtype=complex)


def unitary(n, rng):
    z = rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))
    q, r = np.linalg.qr(z)
    return q @ np.diag(np.diag(r) / np.abs(np.diag(r)))


def build(mt, ms, m2, kp, km, rng, fault=None):
    n = mt + ms + 2 * m2
    bm = np.zeros((n, n), complex)
    cm = np.zeros((n, n), complex)
    for i in range(mt):
        bm[i, i] = cm[i, i] = 1
    for i in range(mt, mt + ms):
        bm[i, i] = cm[i, i] = -1
    plus_idx = list(range(mt))
    minus_idx = list(range(mt, mt + ms))
    v2p, v2m = [], []
    for j in range(m2):
        i = mt + ms + 2 * j
        bm[i:i + 2, i:i + 2] = B2
        cm[i:i + 2, i:i + 2] = C2
        v2p.append(i)
        v2m.append(i + 1)
    if fault == "broken_relation":
        cm = cm + 1e-3 * np.eye(n)
    am = -np.eye(n, dtype=complex)
    for idx, k in ((plus_idx + v2p, kp), (minus_idx + v2m, km)):
        d = len(idx)
        keep = d - k
        if keep:
            basis = unitary(d, rng)[:, :keep]
            emb = np.zeros((n, keep), complex)
            emb[idx, :] = basis
            am = am + 2 * emb @ emb.conj().T
    proj = 0.5 * (np.eye(n) + am)
    t_plus = proj[np.ix_(v2p, v2p)]
    t_minus = proj[np.ix_(v2m, v2m)]
    return am, bm, cm, t_plus, t_minus


def trace_word(w, lm, rm):
    m = np.eye(lm.shape[0], dtype=complex)
    for x in w:
        m = m @ (lm if x == 0 else rm)
    return complex(np.trace(m))


def pearcy_specht_gap(t_plus, t_minus, max_len=6, twisted=False):
    """Largest |tr w(X, X*) - tr w(X^T, conj X)| over words up to max_len letters, X = T+ + i T-
    (with twisted=True, X^T is replaced by the transpose of (1 - T-) + i (1 - T+)). Without the twist,
    also the largest 2 |Im tr| over alternating words F E F E ... (up to six letters) in the spectral
    projectors F of T+ and E of T-; with the twist only the word traces are used. Zero if the
    corresponding antiunitary map exists."""
    m = t_plus.shape[0]
    if m == 0:
        return 0.0
    x = t_plus + 1j * t_minus
    if twisted:
        eye = np.eye(m)
        xt = ((eye - t_minus) + 1j * (eye - t_plus)).T
    else:
        xt = x.T
    gap = 0.0
    for length in range(1, max_len + 1):
        for word in itertools.product((0, 1), repeat=length):
            p = np.eye(m, dtype=complex)
            q = np.eye(m, dtype=complex)
            for s in word:
                p = p @ (x if s == 0 else x.conj().T)
                q = q @ (xt if s == 0 else xt.conj().T)
            gap = max(gap, abs(np.trace(p) - np.trace(q)))

    def projectors(t):
        val, vec = np.linalg.eigh(t)
        out, k = [], 0
        while k < m:
            j = k
            while j + 1 < m and val[j + 1] - val[k] < 1e-8:
                j += 1
            v = vec[:, k:j + 1]
            out.append(v @ v.conj().T)
            k = j + 1
        return out
    if twisted:
        return gap
    fs, es = projectors(t_plus), projectors(t_minus)
    for half in (1, 2, 3):
        for fi in itertools.product(range(len(fs)), repeat=half):
            for ei in itertools.product(range(len(es)), repeat=half):
                p = np.eye(m, dtype=complex)
                for a_, b_ in zip(fi, ei):
                    p = p @ fs[a_] @ es[b_]
                gap = max(gap, 2 * abs(np.trace(p).imag))
    return gap


def restriction_gap(am, bm, cm):
    """Smallest normalised singular value of a generic solution U of U conj(X) = X U for X = rho(ab),
    rho(bc); 0.0 if there is none. Positive means the restriction to <ab, bc> = <l, r> is real."""
    n = am.shape[0]
    eye = np.eye(n)
    rows = []
    for x in (am @ bm, bm @ cm):
        rows.append(np.kron(x.conj().T, eye) - np.kron(eye, x))
    _, sv, vh = np.linalg.svd(np.vstack(rows))
    null = vh[int(np.sum(sv > 1e-9)):]
    if null.shape[0] == 0:
        return 0.0
    rng = np.random.default_rng(4242)
    coeff = rng.standard_normal(null.shape[0]) + 1j * rng.standard_normal(null.shape[0])
    u = (coeff @ null.conj()).reshape(n, n, order="F")
    s_ = np.linalg.svd(u, compute_uv=False)
    return float(s_[-1] / s_[0])


def twist_fixed(mt, ms, m2, kp, km):
    return mt == ms and kp + km == mt + m2


def strata(nmax):
    for n in range(1, nmax + 1):
        for m2 in range(n // 2 + 1):
            for mt in range(n - 2 * m2 + 1):
                ms = n - 2 * m2 - mt
                for kp in range(mt + m2 + 1):
                    for km in range(ms + m2 + 1):
                        yield n, mt, ms, m2, kp, km


def unitary_census(nonrec, fault=None, samples=2, nmax=10):
    res = {}
    worst = {"mirror": 0.0, "conj": 0.0, "imsum": 0.0, "relation": 0.0, "scramble": 0.0}
    rng = np.random.default_rng(777)
    for st in strata(nmax):
        n, mt, ms, m2, kp, km = st
        ds, gaps, tgaps, rgaps = [], [], [], []
        never = set(range(len(nonrec)))
        for _ in range(samples):
            am, bm, cm, tp, tm = build(mt, ms, m2, kp, km, rng, fault)
            eye = np.eye(n)
            worst["relation"] = max(worst["relation"], float(np.max(np.abs(
                np.linalg.matrix_power(bm @ cm, 3) - eye))), float(np.max(np.abs(am @ bm - bm @ am))))
            lm = cm @ am
            rm = bm @ lm @ bm
            u = unitary(n, rng)
            lms, rms = u @ lm @ u.conj().T, u @ rm @ u.conj().T
            cache = {}

            def tw(w):
                # memoised right-to-left products: tr of w from the matrix of its suffix
                if w not in cache:
                    cache[w] = (lms if w[0] == 0 else rms) @ (tw(w[1:]) if len(w) > 1 else np.eye(n))
                return cache[w]
            d, s = 0.0, 0j
            for k, w in enumerate(nonrec):
                rw = tuple(reversed(w)) if fault != "mirror_for_reverse" else tuple(1 - x for x in w)
                t1, t2 = complex(np.trace(tw(w))), complex(np.trace(tw(rw)))
                t3 = complex(np.trace(tw(tuple(1 - x for x in w))))
                d = max(d, abs(t1 - t2))
                if abs(t1 - t2) > HEAR:
                    never.discard(k)
                worst["mirror"] = max(worst["mirror"], abs(t1 - t3))
                worst["conj"] = max(worst["conj"], abs(t2 - np.conj(t1)))
                s += t1 + t2
                worst["scramble"] = max(worst["scramble"], abs(t1 - trace_word(w, lm, rm)))
            worst["imsum"] = max(worst["imsum"], abs(s.imag))
            ds.append(d)
            gaps.append(pearcy_specht_gap(tp, tm))
            tgaps.append(pearcy_specht_gap(tp, tm, twisted=True) if twist_fixed(mt, ms, m2, kp, km) else None)
            rgaps.append(restriction_gap(am, bm, cm))
        res[st] = (ds, gaps, tgaps, rgaps, sorted("".join("lr"[x] for x in nonrec[i]) for i in never))
    return res, worst


# ======================================================================= (1,1,3) from data
def stratum_113(nonrec):
    n = 8
    bm = np.zeros((n, n), complex)
    cm = np.zeros((n, n), complex)
    bm[0, 0] = cm[0, 0] = 1
    bm[1, 1] = cm[1, 1] = -1
    for j in range(3):
        i = 2 + 2 * j
        bm[i:i + 2, i:i + 2] = B2
        cm[i:i + 2, i:i + 2] = C2
    v2p, v2m = [2, 4, 6], [3, 5, 7]
    rng = np.random.default_rng(31)

    def alpha(frame, o, th, ph):
        g = frame @ o
        vecs = []
        for idx, single, fr, ang in ((v2p, 0, frame, th), (v2m, 1, g, ph)):
            v1 = np.zeros(n, complex)
            v1[idx] = fr[:, 0]
            v2 = np.zeros(n, complex)
            v2[single] = math.cos(ang)
            v2[idx] += math.sin(ang) * fr[:, 1]
            vecs += [v1, v2]
        q = sum(np.outer(v, v.conj()) for v in vecs)
        return 2 * q - np.eye(n)

    def d_of(am):
        lm = cm @ am
        rm = bm @ lm @ bm
        d = max(abs(trace_word(w, lm, rm) - trace_word(tuple(reversed(w)), lm, rm)) for w in nonrec)
        proj = 0.5 * (np.eye(n) + am)
        tp, tm = proj[np.ix_(v2p, v2p)], proj[np.ix_(v2m, v2m)]
        return d, pearcy_specht_gap(tp, tm), pearcy_specht_gap(tp, tm, twisted=True), restriction_gap(am, bm, cm)

    def jinv(o):
        return float(np.imag(o[0, 0] * o[1, 1] * np.conj(o[0, 1]) * np.conj(o[1, 0])))

    frame = unitary(3, rng)
    # a persymmetric unitary (P O^T P = O, P the reversal) by a Cayley transform of a persymmetric Hermitian
    rev = np.eye(3)[::-1]
    hh = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))
    hh = hh + hh.conj().T
    hh = hh + rev @ hh.T @ rev
    per = (np.eye(3) + 1j * hh) @ np.linalg.inv(np.eye(3) - 1j * hh)
    rows = []
    q0, _ = np.linalg.qr(rng.standard_normal((3, 3)))
    ph1 = np.diag(np.exp(1j * rng.uniform(0, 6.28, 3)))
    ph2 = np.diag(np.exp(1j * rng.uniform(0, 6.28, 3)))
    for name, o, th, ph in [("real", q0.astype(complex), 0.4, 1.2), ("rephased real", ph1 @ q0 @ ph2, 0.4, 1.2),
                            ("generic A", unitary(3, rng), 0.4, 1.2), ("generic B", unitary(3, rng), 0.9, 0.3),
                            ("edge theta 0", unitary(3, rng), 0.0, 0.8), ("edge phi pi/2", unitary(3, rng), 0.8, math.pi / 2),
                            ("persymmetric on the locus", per, 0.5, math.pi / 2 - 0.5),
                            ("persymmetric off the locus", per, 0.5, math.pi / 2 - 0.8),
                            ("generic on the locus", unitary(3, rng), 0.5, math.pi / 2 - 0.5)]:
        rows.append((name, jinv(o), th, ph) + d_of(alpha(frame, o, th, ph)))
    return rows


# ======================================================================= finite actions
def pm(p, q):
    return tuple(p[i] for i in q)


def pinv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def cycles(p):
    n, seen, out = len(p), [False] * len(p), []
    for i in range(n):
        if not seen[i]:
            c, j = [], i
            while not seen[j]:
                seen[j] = True
                c.append(j)
                j = p[j]
            out.append(c)
    return out


def orbit0(gens):
    seen, dq = {0}, deque([0])
    while dq:
        x = dq.popleft()
        for g in gens:
            if g[x] not in seen:
                seen.add(g[x])
                dq.append(g[x])
    return seen


def group(gens):
    e = tuple(range(len(gens[0])))
    seen, dq = {e}, deque([e])
    while dq:
        x = dq.popleft()
        for g in gens:
            y = pm(x, g)
            if y not in seen:
                seen.add(y)
                dq.append(y)
    return seen


def wperm(w, gens):
    a, b, c = gens
    lp = pm(c, a)
    rp = pm(pm(b, lp), b)
    p = tuple(range(len(a)))
    for x in w:
        p = pm(p, lp if x == 0 else rp)
    return p


def finite_check(nonrec, nmax=9, sep_max=8):
    """Transitive triples counted with one b per cycle type, weighted by the size of its class
    (not by canonical forms, not by Hall's formula); subgroups = triples/(n-1)!. For n <= sep_max every
    triple with that b is tested on all pairs: is the image of w conjugate to the image of its reverse
    in the image group? (conjugacy classes of the image by direct conjugation over all elements)."""
    rows = []
    for n in range(1, nmax + 1):
        invs = [p for p in itertools.permutations(range(n)) if all(p[p[i]] == i for i in range(n))]
        e = tuple(range(n))
        total = 0
        sep_triples = 0
        tested = 0
        for j in range(n // 2 + 1):
            b = list(range(n))
            for t in range(j):
                b[2 * t], b[2 * t + 1] = 2 * t + 1, 2 * t
            b = tuple(b)
            size = math.factorial(n) // (2 ** j * math.factorial(j) * math.factorial(n - 2 * j))
            cs = [c for c in invs if pm(pm(b, c), pm(pm(b, c), pm(b, c))) == e]
            cent = [x for x in invs if pm(x, b) == pm(b, x)]
            count = 0
            class_cache = {}
            for a_ in cent:
                for c in cs:
                    if len(orbit0((a_, b, c))) != n:
                        continue
                    count += 1
                    if n > sep_max:
                        continue
                    gens = (a_, b, c)
                    els = frozenset(group(gens))
                    if els not in class_cache:
                        cid, k = {}, 0
                        for x in sorted(els):
                            if x in cid:
                                continue
                            cls = {pm(pm(z, x), pinv(z)) for z in els}
                            for y in cls:
                                cid[y] = k
                            k += 1
                        class_cache[els] = cid
                    cid = class_cache[els]
                    tested += 1
                    if any(cid[wperm(w, gens)] != cid[wperm(tuple(reversed(w)), gens)] for w in nonrec):
                        sep_triples += 1
            total += size * count
        rows.append({"n": n, "transitive_triples": total, "subgroups": total // math.factorial(n - 1),
                     "divisible": int(total % math.factorial(n - 1) == 0),
                     "triples_tested_for_separation": tested, "separating_triples": sep_triples})
    return rows


def is_primitive(gens):
    n = len(gens[0])
    for x in range(1, n):
        # smallest block containing 0 and x (union-find closure)
        parent = list(range(n))
        def find(u):
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            return u
        def union(u, v):
            ru, rv = find(u), find(v)
            if ru != rv:
                parent[ru] = rv
                return True
            return False
        union(0, x)
        changed = True
        while changed:
            changed = False
            for g in gens:
                for u in range(n):
                    for v in range(u + 1, n):
                        if find(u) == find(v) and union(g[u], g[v]):
                            changed = True
        if len({find(u) for u in range(n)}) != 1:
            return False
    return True


def witness_check(wit, nonrec):
    a, b, c = tuple(wit["a"]), tuple(wit["b"]), tuple(wit["c"])
    n = len(a)
    e = tuple(range(n))
    out = {}
    out["relations"] = int(all(pm(g, g) == e for g in (a, b, c)) and pm(pm(a, b), pm(a, b)) == e
                           and pm(pm(b, c), pm(pm(b, c), pm(b, c))) == e)
    out["transitive"] = int(len(orbit0((a, b, c))) == n)
    out["primitive"] = int(is_primitive((a, b, c)))
    out["generators_even"] = int(all(sum(len(cy) - 1 for cy in cycles(g)) % 2 == 0 for g in (a, b, c)))
    # Jordan: find an element whose power is a single p-cycle with p prime, p <= n - 3
    found_p = 0
    for w in [tuple(v) for v in nonrec]:
        g = wperm(w, (a, b, c))
        lens = [len(cy) for cy in cycles(g)]
        for p in (5, 7):
            if lens.count(p) == 1 and all(L == p or L % p != 0 for L in lens):
                k = math.lcm(*[L for L in lens if L != p]) if any(L != p for L in lens) else 1
                h = e
                for _ in range(k):
                    h = pm(h, g)
                if sorted(len(cy) for cy in cycles(h) if len(cy) > 1) == [p]:
                    found_p = p
                    break
        if found_p:
            break
    out["prime_cycle_found"] = found_p
    word = tuple(0 if ch == "l" else 1 for ch in wit["word"])
    g1 = wperm(word, (a, b, c))
    g2 = wperm(tuple(reversed(word)), (a, b, c))
    l1 = sorted(len(cy) for cy in cycles(g1))
    out["cycle_type"] = l1
    out["cycle_type_of_reverse"] = sorted(len(cy) for cy in cycles(g2))
    out["distinct_odd_product_3_mod_4"] = int(len(set(l1)) == len(l1) and all(x % 2 for x in l1)
                                             and math.prod(l1) % 4 == 3)
    c1 = sorted(cycles(g1), key=len)
    c2 = sorted(cycles(g2), key=len)
    s = [0] * n
    for x1, x2 in zip(c1, c2):
        for u, v in zip(x1, x2):
            s[u] = v
    s = tuple(s)
    out["conjugator_ok"] = int(pm(pm(s, g1), pinv(s)) == g2)
    out["conjugator_parity"] = sum(len(cy) - 1 for cy in cycles(s)) % 2
    out["mirror_conjugate_by_b"] = int(pm(pm(b, g1), b) == wperm(tuple(1 - x for x in word), (a, b, c)))
    out["fixed_points"] = [sum(1 for i in range(n) if g1[i] == i), sum(1 for i in range(n) if g2[i] == i)]
    # self-conjugate shape with Frobenius coordinates ((L-1)/2 | (L-1)/2) for the cycle lengths L
    fr = sorted(((L - 1) // 2 for L in l1), reverse=True)
    cells = set()
    for i, ai in enumerate(fr):
        for k in range(i, i + ai + 1):
            cells.add((i, k))
            cells.add((k, i))
    shape = [sum(1 for (r_, _) in cells if r_ == i) for i in range(max(r_ for r_, _ in cells) + 1)]
    out["shape"] = shape
    # degree by the determinant formula f = n! det[1/(lambda_i - i + j)!]
    from fractions import Fraction
    m = len(shape)
    mat = [[Fraction(1, math.factorial(shape[i] - i + j)) if shape[i] - i + j >= 0 else Fraction(0)
            for j in range(m)] for i in range(m)]
    det = Fraction(1)
    for col in range(m):
        piv = next(r_ for r_ in range(col, m) if mat[r_][col] != 0)
        if piv != col:
            mat[col], mat[piv] = mat[piv], mat[col]
            det = -det
        det *= mat[col][col]
        for r_ in range(col + 1, m):
            fct = mat[r_][col] / mat[col][col]
            mat[r_] = [x - fct * y for x, y in zip(mat[r_], mat[col])]
    out["piece_degree"] = int(math.factorial(sum(shape)) * det) // 2
    return out


# ======================================================================= validation of the producers' JSON
def validate(uj, fj, own):
    fails = []
    classes, nonrec, census, worst, rows113, finite, wit = own
    uw = uj["words"]
    if uw["pairs_exchanged_by_reverse"] != len(nonrec) or uw["classes_in_those_pairs"] != 2 * len(nonrec):
        fails.append("unitary: pair count")
    if uw["classes_of_the_moves"] != len(classes) or uw["reciprocal_classes"] != len(classes) - 2 * len(nonrec):
        fails.append("unitary: classes of the moves")
    if uw["integer_identity_error_reverse_and_transpose"] != 0:
        fails.append("unitary: integer identity")
    idn = uj["identities"]
    if not (idn["max_mirror_difference"] < 1e-12 and idn["max_reverse_minus_conjugate"] < 1e-12):
        fails.append("unitary: E1/E2")
    if not idn["max_abs_imag_of_sum_over_the_pairs"] < 1e-10:
        fails.append("unitary: E7")
    if not idn["max_change_of_any_trace_or_d_under_haar_change_of_basis"] < 1e-12:
        fails.append("unitary: E8")
    if not idn["max_relation_error"] < 1e-12:
        fails.append("unitary: relations")
    prod = {}
    for r in uj["strata"]:
        st = (r["n"], r["m_t"], r["m_s"], r["m_2"], r["k_plus"], r["k_minus"])
        ds = r["max_d_per_sample"]
        prod[st] = "hears" if min(ds) > HEAR else ("deaf" if max(ds) < DEAF else "mixed")
        res = r["restriction_margin_per_sample"]
        for d_, m_ in zip(ds, res):
            if (d_ > HEAR) != (m_ < 1e-6):
                fails.append(f"unitary: traces and restriction test disagree at {st}")
        for d_, m_ in zip(ds, r["symmetry_margin_per_sample"]):
            if m_ > 1e-6 and d_ > DEAF:
                fails.append(f"unitary: symmetric weight heard at {st}")
        if r["twist_fixed"] != int(twist_fixed(*st[1:])):
            fails.append(f"unitary: twist bookkeeping at {st}")
        if r["twist_fixed"]:
            for d_, m_ in zip(ds, r["twisted_margin_per_sample"]):
                if m_ > 1e-6 and d_ > DEAF:
                    fails.append(f"unitary: twisted-symmetric weight heard at {st}")
        if len(r["pairs_heard_per_sample"]) != len(ds) or max(r["pairs_heard_per_sample"]) > len(nonrec):
            fails.append(f"unitary: pair counts at {st}")
        for d_, c_ in zip(ds, r["pairs_heard_per_sample"]):
            if (d_ > HEAR) != (c_ > 0):
                fails.append(f"unitary: pair count against d at {st}")
    if set(prod) != set(census):
        fails.append("unitary: strata index set")
    for st, (ds, gaps, tgaps, rgaps, never) in census.items():
        mine = "hears" if min(ds) > HEAR else ("deaf" if max(ds) < DEAF else "mixed")
        for d_, g_, t_, r_ in zip(ds, gaps, tgaps, rgaps):
            if (d_ > HEAR) != (r_ < 1e-6):
                fails.append(f"countercheck: traces and restriction test disagree at {st}")
            if d_ > HEAR and (g_ < 1e-9 or (t_ is not None and t_ < 1e-9)):
                fails.append(f"countercheck: heard although a symmetry exists at {st}")
        if prod.get(st) != mine:
            fails.append(f"producer and countercheck disagree at {st}")
        if mine == "hears":
            pr = next(r for r in uj["strata"] if (r["n"], r["m_t"], r["m_s"], r["m_2"], r["k_plus"], r["k_minus"]) == st)
            if pr["pairs_heard_in_no_sample"] != len(never) or pr["pairs_never_heard"] != never:
                fails.append(f"pairs never heard differ at {st}")
        if st[0] <= 7 and mine != "deaf":
            fails.append(f"E3 at {st}")
    hear8 = sorted(st for st, v in prod.items() if st[0] == 8 and v != "deaf")
    if hear8 != [(8, 1, 1, 3, 2, 2)]:
        fails.append("E4")
    for r in uj["stratum_113_from_data"]["cases"] + uj["stratum_113_from_data"]["path"]:
        heard = r["max_d"] > HEAR
        if not heard and not r["max_d"] < DEAF:
            fails.append("113: neither heard nor silent")
        th = r.get("theta", 0.7)
        ph = r.get("phi", 1.1)
        # the producer rounds angles to six significant digits, hence the 1e-5 margin
        necessary = abs(r["J"]) > 1e-9 and 1e-5 < th < math.pi / 2 - 1e-5 and 1e-5 < ph < math.pi / 2 - 1e-5
        if heard and not necessary:
            fails.append("113: heard without J and generic angles")
        if heard != (r["restriction_margin"] < 1e-6):
            fails.append("113: restriction test")
        if heard and (r["symmetry_margin"] > 1e-6 or r["twisted_margin"] > 1e-6):
            fails.append("113: heard although a symmetry exists")
        if necessary and not heard and r["twisted_margin"] < 1e-6:
            fails.append("113: silent with J and generic angles but no twisted symmetry")
    per = [r for r in uj["stratum_113_from_data"]["cases"] if r["case"] == "persymmetric, theta + phi = pi/2"]
    if not per or not (abs(per[0]["J"]) > 1e-3 and per[0]["max_d"] < DEAF and per[0]["persymmetry_residual"] < 1e-12):
        fails.append("113: the twisted counterexample")
    if not uj["stratum_113_from_data"]["max_relation_error"] < 1e-12:
        fails.append("113: relations")
    for name, j, th, ph, d, g, tg, rg in rows113:
        necessary = abs(j) > 1e-9 and 0 < th < math.pi / 2 - 1e-9 and 0 < ph < math.pi / 2 - 1e-9
        heard = d > HEAR
        if heard and not necessary:
            fails.append(f"countercheck 113 {name}: heard without J")
        if heard != (rg < 1e-6) or (not heard and d > DEAF):
            fails.append(f"countercheck 113 {name}: restriction")
        if necessary and not heard and tg > 1e-8:
            fails.append(f"countercheck 113 {name}: silent without a twisted symmetry")
    if not any(n_ == "persymmetric on the locus" and abs(j) > 1e-3 and d < DEAF for n_, j, _, _, d, _, _, _ in rows113):
        fails.append("countercheck 113: twisted counterexample not found")
    for k in ("mirror", "conj"):
        if worst[k] > 1e-12:
            fails.append(f"countercheck identity {k}")
    if worst["imsum"] > 1e-10 or worst["scramble"] > 1e-12 or worst["relation"] > 1e-12:
        fails.append("countercheck identities")
    # finite
    if fj["pairs_exchanged_by_reverse"] != len(nonrec):
        fails.append("finite: class count")
    # E9 as committed in EXPECTATIONS_WWR.md (an expectation, not a recomputation)
    exp_actions = [1, 3, 2, 3, 1, 16, 2, 9, 10]
    exp_hall = ["1", "3", "6", "9", "5", "50", "14", "48"]
    for i, r in enumerate(fj["full_family"]):
        if r["actions"] != exp_actions[i]:
            fails.append(f"finite: actions at {r['n']}")
        if r["n"] <= 8 and (r["subgroups_by_hall"] != exp_hall[i] or r["subgroups_from_actions"] != exp_hall[i]):
            fails.append(f"finite: subgroups at {r['n']}")
        if r["separating_actions"] or r["congruence_and_separating"] or r["mirror_separating_actions"]:
            fails.append(f"finite: separation at {r['n']}")
        if r["n"] in (7, 8) and r["images_of_order_168"]:
            fails.append("E10")
        if len(r["image_orders"]) != r["actions"]:
            fails.append(f"finite: orders list at {r['n']}")
    for r in finite:
        prow = fj["full_family"][r["n"] - 1]
        if not r["divisible"] or str(r["subgroups"]) != prow["subgroups_from_actions"]:
            fails.append(f"finite countercheck: subgroups at {r['n']}")
        if r["n"] <= 8 and str(r["subgroups"]) != prow["subgroups_by_hall"]:
            fails.append(f"finite countercheck: Hall at {r['n']}")
        if r["separating_triples"]:
            fails.append(f"finite countercheck: separation at {r['n']}")
        if r["n"] <= 8 and r["triples_tested_for_separation"] == 0:
            fails.append(f"finite countercheck: nothing tested at {r['n']}")
    c13 = [r for r in fj["census"] if r["n"] == 13]
    if not c13 or c13[0]["separating_alternating"] < 1:
        fails.append("E11: census")
    w = fj["witness"]
    if w is None or w["n"] != 13 or w["image_order"] != math.factorial(13) // 2:
        fails.append("E11: witness header")
    # the witness's properties are recomputed here, both from the JSON being judged and once at the start
    live = witness_check(w, nonrec) if w is not None else None
    for wv in [wit] + ([live] if live is not None else []):
        if not (wv["relations"] and wv["transitive"] and wv["primitive"] and wv["generators_even"]
                and wv["prime_cycle_found"] and wv["distinct_odd_product_3_mod_4"] and wv["conjugator_ok"]
                and wv["conjugator_parity"] == 1 and wv["mirror_conjugate_by_b"]):
            fails.append("E11: witness recomputed")
    if live is not None and (live["cycle_type"] != w["cycle_type_of_image"]
                             or live["cycle_type_of_reverse"] != w["cycle_type_of_image_of_reverse"]
                             or w["conjugator_carries_one_to_the_other"] != 1
                             or len(w["centralizer_generator_parities"]) != len(w["cycle_type_of_image"])):
        fails.append("E11: witness cycle types or conjugator recomputed")
    if w is not None and (w["conjugator_parity"] != 1 or any(w["centralizer_generator_parities"])
                          or w["cycle_type_of_image"] != wit["cycle_type"]):
        fails.append("E11: witness fields")
    if w is not None and live is not None and (w["degree_of_each_separating_piece"] != live["piece_degree"]
                                               or w["separating_shape"] != live["shape"]
                                               or w["fixed_points_of_image_and_of_reverse"] != live["fixed_points"]):
        fails.append("E11: separating pieces")
    return fails


def planted_json_faults(uj, fj, own):
    faults = []
    def mut(name, fn_u=None, fn_f=None):
        u2, f2 = copy.deepcopy(uj), copy.deepcopy(fj)
        if fn_u:
            fn_u(u2)
        if fn_f:
            fn_f(f2)
        faults.append((name, len(validate(u2, f2, own)) > 0))
    def stratum(u, st):
        return next(r for r in u["strata"] if (r["n"], r["m_t"], r["m_s"], r["m_2"], r["k_plus"], r["k_minus"]) == st)
    mut("pair count 110", lambda u: u["words"].__setitem__("pairs_exchanged_by_reverse", 110))
    mut("classes in pairs 111", lambda u: u["words"].__setitem__("classes_in_those_pairs", 111))
    mut("reciprocal classes 156", lambda u: u["words"].__setitem__("reciprocal_classes", 156))
    mut("classes of moves +1", lambda u: u["words"].__setitem__("classes_of_the_moves", u["words"]["classes_of_the_moves"] + 1))
    mut("integer identity 1", lambda u: u["words"].__setitem__("integer_identity_error_reverse_and_transpose", 1))
    mut("mirror 1e-6", lambda u: u["identities"].__setitem__("max_mirror_difference", 1e-6))
    mut("conj 1e-9", lambda u: u["identities"].__setitem__("max_reverse_minus_conjugate", 1e-9))
    mut("imag sum 1e-3", lambda u: u["identities"].__setitem__("max_abs_imag_of_sum_over_the_pairs", 1e-3))
    mut("scramble 1e-8", lambda u: u["identities"].__setitem__("max_change_of_any_trace_or_d_under_haar_change_of_basis", 1e-8))
    mut("relation 1e-5", lambda u: u["identities"].__setitem__("max_relation_error", 1e-5))
    mut("silence the 8-dim stratum", lambda u: stratum(u, (8, 1, 1, 3, 2, 2)).__setitem__("max_d_per_sample", [1e-15] * 4))
    mut("half-silence the 8-dim stratum", lambda u: stratum(u, (8, 1, 1, 3, 2, 2))["max_d_per_sample"].__setitem__(0, 1e-15))
    mut("hear in dim 7", lambda u: stratum(u, (7, 1, 0, 3, 1, 3))["max_d_per_sample"].__setitem__(1, 0.5))
    mut("hear in dim 8 elsewhere", lambda u: stratum(u, (8, 0, 0, 4, 2, 2))["max_d_per_sample"].__setitem__(0, 0.5))
    mut("hear in dim 3", lambda u: stratum(u, (3, 1, 0, 1, 1, 1))["max_d_per_sample"].__setitem__(2, 2.0))
    mut("silence a dim-10 stratum", lambda u: stratum(u, (10, 0, 2, 4, 2, 3)).__setitem__("max_d_per_sample", [1e-14] * 4))
    mut("symmetric deaf weight made heard", lambda u: stratum(u, (6, 0, 0, 3, 1, 2))["max_d_per_sample"].__setitem__(0, 0.7))
    mut("margin found in hearing stratum", lambda u: stratum(u, (8, 1, 1, 3, 2, 2))["symmetry_margin_per_sample"].__setitem__(0, 0.3))
    mut("drop a stratum", lambda u: u["strata"].pop(17))
    mut("restriction margin lost in deaf stratum", lambda u: stratum(u, (6, 1, 1, 2, 1, 2))["restriction_margin_per_sample"].__setitem__(0, 0.0))
    mut("restriction margin found in hearing stratum", lambda u: stratum(u, (9, 1, 2, 3, 2, 2))["restriction_margin_per_sample"].__setitem__(1, 0.4))
    mut("twisted margin found in hearing stratum", lambda u: stratum(u, (10, 2, 2, 3, 2, 3))["twisted_margin_per_sample"].__setitem__(0, 0.4))
    mut("twist bookkeeping", lambda u: stratum(u, (10, 2, 2, 3, 2, 3)).__setitem__("twist_fixed", 0))
    mut("pairs heard count zero", lambda u: stratum(u, (8, 1, 1, 3, 2, 2))["pairs_heard_per_sample"].__setitem__(0, 0))
    mut("pairs never heard changed", lambda u: stratum(u, (10, 0, 2, 4, 2, 3)).__setitem__("pairs_heard_in_no_sample", 0))
    mut("pairs never heard list changed", lambda u: stratum(u, (10, 2, 0, 4, 3, 2))["pairs_never_heard"].__setitem__(0, "lllrlrr" if stratum(u, (10, 2, 0, 4, 3, 2))["pairs_never_heard"][0] != "lllrlrr" else "llllrlrr"))
    mut("witness reverse cycle type", fn_f=lambda f: f["witness"].__setitem__("cycle_type_of_image_of_reverse", [13]))
    mut("witness conjugator flag", fn_f=lambda f: f["witness"].__setitem__("conjugator_carries_one_to_the_other", 0))
    mut("witness centralizer list emptied", fn_f=lambda f: f["witness"].__setitem__("centralizer_generator_parities", []))
    mut("persymmetric case heard", lambda u: next(r for r in u["stratum_113_from_data"]["cases"] if r["case"] == "persymmetric, theta + phi = pi/2").__setitem__("max_d", 0.3))
    mut("persymmetric case twisted margin lost", lambda u: next(r for r in u["stratum_113_from_data"]["cases"] if r["case"] == "persymmetric, theta + phi = pi/2").__setitem__("twisted_margin", 0.0))
    mut("E6 generic silent", lambda u: u["stratum_113_from_data"]["cases"][2].__setitem__("max_d", 1e-14))
    mut("E6 real heard", lambda u: u["stratum_113_from_data"]["cases"][0].__setitem__("max_d", 0.2))
    mut("E6 J zeroed on generic", lambda u: u["stratum_113_from_data"]["cases"][3].__setitem__("J", 0.0))
    mut("E6 path end heard", lambda u: u["stratum_113_from_data"]["path"][-1].__setitem__("max_d", 0.1))
    mut("E6 edge angle heard", lambda u: next(r for r in u["stratum_113_from_data"]["cases"] if r["case"] == "angles 0.7000 1.5708").__setitem__("max_d", 0.1))
    mut("E6 relation", lambda u: u["stratum_113_from_data"].__setitem__("max_relation_error", 1e-4))
    mut("finite pair count", fn_f=lambda f: f.__setitem__("pairs_exchanged_by_reverse", 112))
    mut("witness degree", fn_f=lambda f: f["witness"].__setitem__("degree_of_each_separating_piece", 16016))
    mut("witness shape", fn_f=lambda f: f["witness"].__setitem__("separating_shape", [5, 4, 2, 1, 1]))
    mut("witness fixed points", fn_f=lambda f: f["witness"].__setitem__("fixed_points_of_image_and_of_reverse", [1, 0]))
    mut("finite actions n=6", fn_f=lambda f: f["full_family"][5].__setitem__("actions", 15))
    mut("finite hall n=7", fn_f=lambda f: f["full_family"][6].__setitem__("subgroups_by_hall", "13"))
    mut("finite from-actions n=8", fn_f=lambda f: f["full_family"][7].__setitem__("subgroups_from_actions", "47"))
    mut("finite separation n=9", fn_f=lambda f: f["full_family"][8].__setitem__("separating_actions", 1))
    mut("finite congruence separating", fn_f=lambda f: f["full_family"][5].__setitem__("congruence_and_separating", 1))
    mut("finite mirror separating", fn_f=lambda f: f["full_family"][7].__setitem__("mirror_separating_actions", 2))
    mut("finite order 168", fn_f=lambda f: f["full_family"][7].__setitem__("images_of_order_168", 1))
    mut("finite orders list short", fn_f=lambda f: f["full_family"][8]["image_orders"].pop())
    mut("census 13 silent", fn_f=lambda f: next(r for r in f["census"] if r["n"] == 13).__setitem__("separating_alternating", 0))
    mut("witness order", fn_f=lambda f: f["witness"].__setitem__("image_order", math.factorial(13)))
    mut("witness parity", fn_f=lambda f: f["witness"].__setitem__("conjugator_parity", 0))
    mut("witness centralizer", fn_f=lambda f: f["witness"]["centralizer_generator_parities"].__setitem__(0, 1))
    mut("witness cycle type", fn_f=lambda f: f["witness"].__setitem__("cycle_type_of_image", [1, 5, 7]))
    mut("witness generator broken", fn_f=lambda f: f["witness"].__setitem__("a", list(range(13))))
    mut("witness relation broken", fn_f=lambda f: f["witness"].__setitem__("a", [1, 2, 0] + list(range(3, 13))))
    mut("witness word changed", fn_f=lambda f: f["witness"].__setitem__("word", "lllllrlrrrr"))
    mut("witness removed", fn_f=lambda f: f.__setitem__("witness", None))
    return faults


def main():
    uj = json.loads((HERE / "wwr_unitary_results.json").read_text())
    fj = json.loads((HERE / "wwr_finite_results.json").read_text())
    classes, nonrec = word_data()
    int_rev_err = 0
    for w in classes.values():
        m, mr = int_mat(w), int_mat(tuple(reversed(w)))
        int_rev_err = max(int_rev_err, abs(mr[0][0] - m[1][1]), abs(mr[1][1] - m[0][0]),
                          abs(mr[0][1] - m[0][1]), abs(mr[1][0] - m[1][0]))
    census, worst = unitary_census(nonrec)
    rows113 = stratum_113(nonrec)
    finite = finite_check(nonrec)
    wit = witness_check(fj["witness"], nonrec) if fj["witness"] else {}
    if not wit:
        wit = {k: 0 for k in ("relations", "transitive", "primitive", "generators_even", "prime_cycle_found",
                              "distinct_odd_product_3_mod_4", "conjugator_ok", "mirror_conjugate_by_b")}
        wit.update({"conjugator_parity": 0, "cycle_type": [], "cycle_type_of_reverse": [], "fixed_points": [],
                    "shape": [], "piece_degree": 0})
    own = (classes, nonrec, census, worst, rows113, finite, wit)
    fails = validate(uj, fj, own)
    if int_rev_err:
        fails.append("countercheck: reversed-word matrix")
    json_faults = planted_json_faults(uj, fj, own)
    # faults in this file's own pipeline: each must make validation fail
    pipeline = []
    for fault in ("mirror_for_reverse", "broken_relation"):
        c2, w2 = unitary_census(nonrec, fault=fault, samples=2, nmax=8)
        c2 = {**census, **c2}
        pipeline.append((fault, len(validate(uj, fj, (classes, nonrec, c2, w2, rows113, finite, wit))) > 0))
    wit_bad = dict(wit)
    wit_bad["conjugator_parity"] = 0
    pipeline.append(("witness parity lost", len(validate(uj, fj, (classes, nonrec, census, worst, rows113, finite, wit_bad))) > 0))
    fin_bad = copy.deepcopy(finite)
    fin_bad[4]["subgroups"] += 1
    pipeline.append(("finite subgroup slip", len(validate(uj, fj, (classes, nonrec, census, worst, rows113, fin_bad, wit))) > 0))
    caught = sum(1 for _, ok in json_faults + pipeline if ok)
    total = len(json_faults) + len(pipeline)
    out = {
        "discrepancies": fails,
        "classes": len(classes), "pairs_exchanged_by_reverse": len(nonrec),
        "reversed_word_matrix_error": int_rev_err,
        "own_identities": {k: float(f"{v:.3e}") for k, v in worst.items()},
        "own_hearing_strata": sorted([list(st) + [len(nv)] for st, (ds, _, _, _, nv) in census.items() if min(ds) > HEAR]),
        "own_pairs_never_heard": {",".join(map(str, st)): nv for st, (ds, _, _, _, nv) in sorted(census.items())
                                  if min(ds) > HEAR and nv},
        "own_113": [{"case": n_, "J": float(f"{j:.3e}"), "max_d": float(f"{d:.3e}"),
                     "restriction_gap": float(f"{rg:.3e}"), "twisted_gap": float(f"{tg:.3e}")}
                    for n_, j, _, _, d, _, tg, rg in rows113],
        "own_finite": finite,
        "own_witness": wit,
        "planted_faults_caught": caught, "planted_faults_total": total,
        "planted_faults_missed": [n_ for n_, ok in json_faults + pipeline if not ok],
    }
    (HERE / "wwr_countercheck_results.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    print(f"discrepancies: {len(fails)} {fails[:8]}")
    print(f"planted faults caught: {caught} of {total}; missed: {out['planted_faults_missed']}")
    print("own hearing strata:", len(out["own_hearing_strata"]), out["own_hearing_strata"][:3])


if __name__ == "__main__":
    main()
