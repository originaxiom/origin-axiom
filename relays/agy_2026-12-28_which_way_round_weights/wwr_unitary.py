#!/usr/bin/env python3
"""Which unitary weights of the moves tell a closed history from its reverse (P-974).

Producer, Room 2. Writes wwr_unitary_results.json next to this file. Deterministic.
The moves: PGL(2, Z) = <a, b, c | a^2 = b^2 = c^2 = (ab)^2 = (bc)^3 = 1>,
a = [[-1,0],[0,1]], b = [[0,1],[1,0]] (the exchange), c = [[-1,1],[0,1]], l = c a, r = b l b.
A unitary weight: rho(a), rho(b), rho(c) Hermitian unitary involutions with the two relations.
Stratum (m_t, m_s, m_2; k+, k-): multiplicities of the three pieces of <b, c> and the number of
eigenvalues -1 of rho(a) on the +1 and -1 eigenspaces of rho(b).
Closed histories are words in l and r, so they lie in the subgroup <l, r> = PSL(2, Z) of index 2:
a weight hears which way round exactly when its restriction to <l, r> is not equivalent to its
complex conjugate. Three tests that use no history are recorded beside the traces: an antiunitary
symmetry of (T+, T-), an antiunitary map of (T+, T-) to (1 - T-, 1 - T+) (twisting by the sign of
the determinant, possible only on strata fixed by the twist), and an antiunitary intertwiner of the
restriction to <l, r> itself.
Expectations committed first: EXPECTATIONS_WWR.md (its derivations 3 and 5 missed the twist;
see the thought note). Data-free; 0 of 19.
"""
import os

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import json
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LMAX = 12
SAMPLES = 4
NMAX = 10
HEAR = 1e-6

MA = np.array([[-1, 0], [0, 1]], dtype=np.int64)
MB = np.array([[0, 1], [1, 0]], dtype=np.int64)
MC = np.array([[-1, 1], [0, 1]], dtype=np.int64)
ML = MC @ MA
MR = MB @ ML @ MB
SAB = MA @ MB


# ----------------------------------------------------------------- words and classes
def lyndon_words(nmax):
    out, w = [], [-1]
    while w:
        w[-1] += 1
        m = len(w)
        if 0 in w and 1 in w:
            out.append(tuple(w))
        while len(w) < nmax:
            w.append(w[-m])
        while w and w[-1] == 1:
            w.pop()
    return out


def canon(w):
    return min(w[i:] + w[:i] for i in range(len(w)))


def mirror(w):
    return tuple(1 - x for x in w)


def reverse(w):
    return tuple(reversed(w))


def class_key(w):
    return min(canon(w), canon(mirror(w)))


def int_word(w):
    m = np.eye(2, dtype=np.int64)
    for x in w:
        m = m @ (ML if x == 0 else MR)
    return m


def word_classes():
    prim = lyndon_words(LMAX)
    reps = {}
    for w in prim:
        reps.setdefault(class_key(w), w)
    nonrecip = sorted(w for k, w in reps.items() if class_key(reverse(w)) != k and k < class_key(reverse(w)))
    # integer identities behind the hand derivation (group law; checked on every class)
    worst = 0
    for w in reps.values():
        m = int_word(w)
        mr = int_word(reverse(w))
        minv = np.array([[m[1, 1], -m[0, 1]], [-m[1, 0], m[0, 0]]], dtype=np.int64)
        sinv = np.array([[SAB[1, 1], -SAB[0, 1]], [-SAB[1, 0], SAB[0, 0]]], dtype=np.int64)
        worst = max(worst, int(np.max(np.abs(mr - MB @ m.T @ MB))))
        worst = max(worst, int(np.max(np.abs(m.T - SAB @ minv @ sinv))))
    return prim, reps, nonrecip, worst


# ----------------------------------------------------------------- unitary weights
W3 = np.exp(2j * np.pi / 3)
B_STD = np.array([[0, 1], [1, 0]], dtype=complex)
C_STD = np.array([[0, W3], [np.conj(W3), 0]], dtype=complex)
E_PLUS = np.array([1, 1], dtype=complex) / math.sqrt(2)
E_MINUS = np.array([1, -1], dtype=complex) / math.sqrt(2)


def haar(n, rng):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / math.sqrt(2)
    q, r = np.linalg.qr(z)
    d = np.diag(r)
    return q * (d / np.abs(d))[None, :]


def involution(dim, k_minus, rng):
    if dim == 0:
        return np.zeros((0, 0), dtype=complex)
    u = haar(dim, rng)
    d = np.ones(dim)
    d[:k_minus] = -1.0
    return (u * d[None, :]) @ u.conj().T


def block_form(mt, ms, m2):
    n = mt + ms + 2 * m2
    bm = np.zeros((n, n), dtype=complex)
    cm = np.zeros((n, n), dtype=complex)
    for i in range(mt):
        bm[i, i] = cm[i, i] = 1.0
    for i in range(mt, mt + ms):
        bm[i, i] = cm[i, i] = -1.0
    wp = np.zeros((n, m2), dtype=complex)
    wm = np.zeros((n, m2), dtype=complex)
    for j in range(m2):
        i = mt + ms + 2 * j
        bm[i:i + 2, i:i + 2] = B_STD
        cm[i:i + 2, i:i + 2] = C_STD
        wp[i:i + 2, j] = E_PLUS
        wm[i:i + 2, j] = E_MINUS
    plus = np.zeros((n, mt + m2), dtype=complex)
    minus = np.zeros((n, ms + m2), dtype=complex)
    for i in range(mt):
        plus[i, i] = 1.0
    for i in range(ms):
        minus[mt + i, i] = 1.0
    plus[:, mt:] = wp
    minus[:, ms:] = wm
    return bm, cm, plus, minus, wp, wm


def weight(mt, ms, m2, kp, km, rng):
    bm, cm, plus, minus, wp, wm = block_form(mt, ms, m2)
    am = plus @ involution(plus.shape[1], kp, rng) @ plus.conj().T
    am = am + minus @ involution(minus.shape[1], km, rng) @ minus.conj().T
    t_plus = wp.conj().T @ (0.5 * (np.eye(am.shape[0]) + am)) @ wp
    t_minus = wm.conj().T @ (0.5 * (np.eye(am.shape[0]) + am)) @ wm
    return am, bm, cm, t_plus, t_minus


def relation_error(am, bm, cm):
    n = am.shape[0]
    eye = np.eye(n)
    errs = [am @ am - eye, bm @ bm - eye, cm @ cm - eye,
            np.linalg.matrix_power(am @ bm, 2) - eye, np.linalg.matrix_power(bm @ cm, 3) - eye,
            am @ am.conj().T - eye, bm @ bm.conj().T - eye, cm @ cm.conj().T - eye]
    return float(max(np.max(np.abs(e)) for e in errs))


NEEDED = []  # filled in main(): the classes, their reverses and their mirrors


def prefix_order(words):
    """All prefixes of the given words, shortest first, so each is one product from its parent."""
    pre = set()
    for w in words:
        for k in range(1, len(w) + 1):
            pre.add(w[:k])
    return sorted(pre, key=lambda v: (len(v), v))


def all_word_traces(lm, rm):
    """tr rho(w) for every needed word, by prefix products."""
    mats = {(): np.eye(lm.shape[0], dtype=complex)}
    for w in NEEDED:
        mats[w] = mats[w[:-1]] @ (lm if w[-1] == 0 else rm)
    return {w: complex(np.trace(m)) for w, m in mats.items() if w}


def null_margin(rows, m):
    """Solution space of the stacked linear equations in vec(U) (column-major), and the smallest
    normalised singular value of a fixed generic element of it (0.0 if the space is empty)."""
    big = np.vstack(rows)
    _, s, vh = np.linalg.svd(big)
    null = vh[np.sum(s > 1e-9):].conj()
    if null.shape[0] == 0:
        return 0, 0.0
    k = np.arange(1, null.shape[0] + 1)
    u = ((np.cos(0.7 * k) + 1j * np.sin(1.3 * k)) @ null).reshape(m, m, order="F")
    sv = np.linalg.svd(u, compute_uv=False)
    return int(null.shape[0]), float(sv[-1] / sv[0])


def twist_fixed(mt, ms, m2, kp, km):
    """Twisting by the determinant sends (m_t, m_s, m_2; k+, k-) to (m_s, m_t, m_2; m_s+m_2-k-, m_t+m_2-k+)."""
    return mt == ms and kp == ms + m2 - km and km == mt + m2 - kp


def twisted_margin(t_plus, t_minus):
    """Antiunitary K with K T+ K^-1 = 1 - T- and K T- K^-1 = 1 - T+:  U T+^T = (1 - T-) U, U T-^T = (1 - T+) U."""
    m = t_plus.shape[0]
    if m == 0:
        return 0, 1.0
    eye = np.eye(m)
    return null_margin([np.kron(t_plus, eye) - np.kron(eye, eye - t_minus),
                        np.kron(t_minus, eye) - np.kron(eye, eye - t_plus)], m)


def restriction_margin(lm, rm):
    """Antiunitary intertwiner of the restriction to <l, r>:  U conj(X) = X U for X = rho(l), rho(r)."""
    n = lm.shape[0]
    eye = np.eye(n)
    return null_margin([np.kron(x.conj().T, eye) - np.kron(eye, x) for x in (lm, rm)], n)


def symmetry_margin(t_plus, t_minus):
    """Independent algebraic test: commutant of (T+, T-) against (T+^T, T-^T).
    Returns (dimension of the solution space, smallest singular value of a fixed generic element,
    normalised). A value well above 0 means an invertible intertwiner exists, hence (Hermitian data)
    a unitary one, hence an antiunitary symmetry."""
    m = t_plus.shape[0]
    if m == 0:
        return 0, 1.0
    eye = np.eye(m)
    rows = []
    for t in (t_plus, t_minus):
        # U t^T - t U = 0  ->  (t kron I - I kron t) vec(U) = 0 (column-major vec)
        rows.append(np.kron(t, eye) - np.kron(eye, t))
    big = np.vstack(rows)
    _, s, vh = np.linalg.svd(big)
    null = vh[np.sum(s > 1e-9):].conj()
    if null.shape[0] == 0:
        return 0, 0.0
    coeff = np.cos(np.arange(1, null.shape[0] + 1) * 0.7) + 1j * np.sin(np.arange(1, null.shape[0] + 1) * 1.3)
    u = (coeff @ null).reshape(m, m, order="F")
    sv = np.linalg.svd(u, compute_uv=False)
    return int(null.shape[0]), float(sv[-1] / sv[0])


def strata(nmax):
    out = []
    for n in range(1, nmax + 1):
        for m2 in range(0, n // 2 + 1):
            for mt in range(0, n - 2 * m2 + 1):
                ms = n - 2 * m2 - mt
                for kp in range(mt + m2 + 1):
                    for km in range(ms + m2 + 1):
                        out.append((n, mt, ms, m2, kp, km))
    return out


def fmt(x):
    return float(f"{x:.6e}")


def main():
    prim, reps, nonrecip, int_err = word_classes()
    NEEDED.extend(prefix_order([v for w in nonrecip for v in (w, reverse(w), mirror(w))]))
    out = {
        "words": {
            "max_letters": LMAX,
            "primitive_classes_without_exchange": len(prim),
            "classes_of_the_moves": len(reps),
            "pairs_exchanged_by_reverse": len(nonrecip),
            "classes_in_those_pairs": 2 * len(nonrecip),
            "reciprocal_classes": len(reps) - 2 * len(nonrecip),
            "shortest_three": ["".join("lr"[x] for x in w) for w in sorted(nonrecip, key=lambda v: (len(v), v))[:3]],
            "integer_identity_error_reverse_and_transpose": int_err,
        }
    }

    rows = []
    worst_mirror = worst_conj = worst_imsum = worst_rel = worst_scramble = 0.0
    for idx, (n, mt, ms, m2, kp, km) in enumerate(strata(NMAX)):
        rng = np.random.default_rng(20261228 + 1009 * idx)
        dmax_list = []
        margins = []
        tw_margins = []
        res_margins = []
        heard_counts = []
        never_heard = set(range(len(nonrecip)))
        fixed = twist_fixed(mt, ms, m2, kp, km)
        for _ in range(SAMPLES):
            am, bm, cm, t_plus, t_minus = weight(mt, ms, m2, kp, km, rng)
            u = haar(n, rng)
            am_s, bm_s, cm_s = u @ am @ u.conj().T, u @ bm @ u.conj().T, u @ cm @ u.conj().T
            worst_rel = max(worst_rel, relation_error(am_s, bm_s, cm_s))
            lm, rm = cm_s @ am_s, bm_s @ cm_s @ am_s @ bm_s
            tr = all_word_traces(lm, rm)
            lm0, rm0 = cm @ am, bm @ cm @ am @ bm
            tr0 = all_word_traces(lm0, rm0)
            dmax = 0.0
            imsum = 0j
            heard = 0
            for i, w in enumerate(nonrecip):
                t1, t2, t3 = tr[w], tr[reverse(w)], tr[mirror(w)]
                d = abs(t1 - t2)
                dmax = max(dmax, d)
                if d > HEAR:
                    heard += 1
                    never_heard.discard(i)
                worst_mirror = max(worst_mirror, abs(t1 - t3))
                worst_conj = max(worst_conj, abs(t2 - np.conj(t1)))
                worst_scramble = max(worst_scramble, abs(d - abs(tr0[w] - tr0[reverse(w)])),
                                     abs(t1 - tr0[w]), abs(t2 - tr0[reverse(w)]))
                imsum += t1 + t2
            worst_imsum = max(worst_imsum, abs(imsum.imag))
            dmax_list.append(dmax)
            heard_counts.append(heard)
            margins.append(symmetry_margin(t_plus, t_minus))
            tw_margins.append(twisted_margin(t_plus, t_minus) if fixed else None)
            res_margins.append(restriction_margin(lm, rm))
        rows.append({
            "n": n, "m_t": mt, "m_s": ms, "m_2": m2, "k_plus": kp, "k_minus": km,
            "max_d_per_sample": [fmt(x) for x in dmax_list],
            "symmetry_solution_dim_per_sample": [m[0] for m in margins],
            "symmetry_margin_per_sample": [fmt(m[1]) for m in margins],
            "twist_fixed": int(fixed),
            "twisted_margin_per_sample": [fmt(m[1]) for m in tw_margins] if fixed else None,
            "restriction_margin_per_sample": [fmt(m[1]) for m in res_margins],
            "pairs_heard_per_sample": heard_counts,
            "pairs_heard_in_no_sample": len(never_heard) if max(dmax_list) > HEAR else None,
            "pairs_never_heard": (sorted("".join("lr"[x] for x in nonrecip[i]) for i in never_heard)
                                  if max(dmax_list) > HEAR else None),
        })
    out["strata"] = rows
    out["identities"] = {
        "max_mirror_difference": fmt(worst_mirror),
        "max_reverse_minus_conjugate": fmt(worst_conj),
        "max_abs_imag_of_sum_over_the_pairs": fmt(worst_imsum),
        "max_relation_error": fmt(worst_rel),
        "max_change_of_any_trace_or_d_under_haar_change_of_basis": fmt(worst_scramble),
    }

    # ------------------------------------------------ the (1,1,3;2,2) stratum built from its data
    rng = np.random.default_rng(113)
    n = 8
    bm, cm, plus, minus, wp, wm = block_form(1, 1, 3)

    def from_data(frame, o, th, ph):
        g = frame @ o
        vecs = [wp @ frame[:, 0], plus[:, 0] * math.cos(th) + math.sin(th) * (wp @ frame[:, 1]),
                wm @ g[:, 0], minus[:, 0] * math.cos(ph) + math.sin(ph) * (wm @ g[:, 1])]
        q = sum(np.outer(v, v.conj()) for v in vecs)
        return 2.0 * q - np.eye(n)

    def d_of(am):
        lm, rm = cm @ am, bm @ cm @ am @ bm
        tr = all_word_traces(lm, rm)
        eye = np.eye(n)
        tp = wp.conj().T @ (0.5 * (eye + am)) @ wp
        tm = wm.conj().T @ (0.5 * (eye + am)) @ wm
        return (max(abs(tr[w] - tr[reverse(w)]) for w in nonrecip), relation_error(am, bm, cm),
                symmetry_margin(tp, tm)[1], twisted_margin(tp, tm)[1], restriction_margin(lm, rm)[1])

    def j_of(o):
        return float(np.imag(o[0, 0] * o[1, 1] * np.conj(o[0, 1]) * np.conj(o[1, 0])))

    def real_orth(seed):
        r = np.random.default_rng(seed)
        q, rr = np.linalg.qr(r.standard_normal((3, 3)))
        return q * np.sign(np.diag(rr))[None, :]

    frame = haar(3, rng)
    th, ph = 0.7, 1.1
    r0 = real_orth(5)
    d1 = np.diag(np.exp(1j * rng.uniform(0, 2 * np.pi, 3)))
    d2 = np.diag(np.exp(1j * rng.uniform(0, 2 * np.pi, 3)))
    cases = [("real orthogonal", r0.astype(complex), th, ph),
             ("rephased real orthogonal", d1 @ r0 @ d2, th, ph)]
    for k in range(4):
        cases.append((f"Haar {k + 1}", haar(3, rng), th, ph))
    o_fixed = haar(3, rng)
    for a_, b_ in ((0.0, ph), (math.pi / 2, ph), (th, 0.0), (th, math.pi / 2)):
        cases.append((f"angles {a_:.4f} {b_:.4f}", o_fixed, a_, b_))
    # the twisted locus: theta + phi = pi/2 and O persymmetric (P O^T P = O, P the reversal)
    rev3 = np.fliplr(np.eye(3))
    h = rng.standard_normal((3, 3)) + 1j * rng.standard_normal((3, 3))
    h = 0.5 * (h + h.conj().T)
    h = 0.5 * (h + rev3 @ h.T @ rev3)
    ev, vec = np.linalg.eigh(h)
    o_per = (vec * np.exp(1j * ev)[None, :]) @ vec.conj().T
    cases.append(("persymmetric, theta + phi = pi/2", o_per, th, math.pi / 2 - th))
    cases.append(("persymmetric, theta + phi = pi/2 - 0.2", o_per, th, math.pi / 2 - th - 0.2))
    cases.append(("Haar 5, theta + phi = pi/2", haar(3, rng), th, math.pi / 2 - th))
    tab = []
    worst_rel_113 = 0.0
    for name, o, a_, b_ in cases:
        d, rel, m_s, m_t, m_r = d_of(from_data(frame, o, a_, b_))
        worst_rel_113 = max(worst_rel_113, rel)
        tab.append({"case": name, "theta": fmt(a_), "phi": fmt(b_), "J": fmt(j_of(o)), "max_d": fmt(d),
                    "symmetry_margin": fmt(m_s), "twisted_margin": fmt(m_t), "restriction_margin": fmt(m_r),
                    "persymmetry_residual": fmt(float(np.max(np.abs(rev3 @ o.T @ rev3 - o))))})
    r1, r2 = real_orth(11), real_orth(12)
    path = []
    for t in np.linspace(0.0, np.pi, 9):
        o = r1 @ np.diag([1.0, np.exp(1j * t), 1.0]) @ r2
        d, rel, m_s, m_t, m_r = d_of(from_data(frame, o, th, ph))
        worst_rel_113 = max(worst_rel_113, rel)
        path.append({"t": fmt(t), "J": fmt(j_of(o)), "max_d": fmt(d), "symmetry_margin": fmt(m_s),
                     "twisted_margin": fmt(m_t), "restriction_margin": fmt(m_r)})
    out["stratum_113_from_data"] = {"cases": tab, "path": path, "max_relation_error": fmt(worst_rel_113)}

    path_out = HERE / "wwr_unitary_results.json"
    path_out.write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")

    # summary to stdout, derived from the numbers above
    hear = [r for r in rows if min(r["max_d_per_sample"]) > HEAR]
    some = [r for r in rows if max(r["max_d_per_sample"]) > HEAR]
    print(f"strata: {len(rows)}; hearing in every sample: {len(hear)}; in some sample: {len(some)}")
    print("smallest n that hears:", min(r["n"] for r in some))
    for r in some:
        print(f"  n={r['n']:2d} ({r['m_t']},{r['m_s']},{r['m_2']};{r['k_plus']},{r['k_minus']}) "
              f"min/max d {min(r['max_d_per_sample']):.3e}/{max(r['max_d_per_sample']):.3e} "
              f"heard pairs {r['pairs_heard_per_sample']} never {r['pairs_heard_in_no_sample']} "
              f"restriction {r['restriction_margin_per_sample']}")
    print("identities:", out["identities"])


if __name__ == "__main__":
    main()
