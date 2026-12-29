#!/usr/bin/env python3
"""Which finite actions of the moves tell a closed history from its reverse (P-974).

Producer, Room 2. Writes wwr_finite_results.json next to this file. Deterministic.
A transitive action of PGL(2, Z) on n points is a triple (A, B, C) of permutations with
A^2 = B^2 = C^2 = (AB)^2 = (BC)^3 = 1 generating a transitive group; l = C A, r = B C A B.
It separates the class of w from that of its reverse when, in the image group G, the image
of w is not G-conjugate to the image of reverse(w).
Expectations committed first: EXPECTATIONS_WWR.md. Data-free; 0 of 19.
"""
import itertools
import json
import math
import random
from collections import deque
from fractions import Fraction
from pathlib import Path

import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup

HERE = Path(__file__).resolve().parent
LMAX = 12
FULL_MAX = 9
HALL_MAX = 8
CENSUS = range(10, 15)

MA = np.array([[-1, 0], [0, 1]], dtype=np.int64)
MB = np.array([[0, 1], [1, 0]], dtype=np.int64)
MC = np.array([[-1, 1], [0, 1]], dtype=np.int64)
I2 = np.eye(2, dtype=np.int64)


# ----------------------------------------------------------------- words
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


def nonreciprocal_classes():
    reps = {}
    for w in lyndon_words(LMAX):
        reps.setdefault(class_key(w), w)
    return sorted(w for k, w in reps.items() if k < class_key(reverse(w)))


# ----------------------------------------------------------------- permutations
def pmul(p, q):
    return tuple(p[i] for i in q)


def pinv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def ident(n):
    return tuple(range(n))


def porder(p):
    o = 1
    for c in cycle_type(p):
        o = o * c // math.gcd(o, c)
    return o


def cycle_type(p):
    n = len(p)
    seen = [False] * n
    ct = []
    for i in range(n):
        if not seen[i]:
            c, j = 0, i
            while not seen[j]:
                seen[j] = True
                j = p[j]
                c += 1
            ct.append(c)
    return sorted(ct)


def involutions(n):
    return [p for p in itertools.permutations(range(n)) if all(p[p[i]] == i for i in range(n))]


def is_action(gens):
    a, b, c = gens
    e = ident(len(a))
    ab, bc = pmul(a, b), pmul(b, c)
    return (pmul(a, a) == e and pmul(b, b) == e and pmul(c, c) == e
            and pmul(ab, ab) == e and pmul(bc, pmul(bc, bc)) == e)


def transitive(gens):
    n = len(gens[0])
    seen, dq = {0}, deque([0])
    while dq:
        x = dq.popleft()
        for g in gens:
            if g[x] not in seen:
                seen.add(g[x])
                dq.append(g[x])
    return len(seen) == n


def relabelled(gens, s):
    n = len(gens[0])
    lab, order, k = {s: 0}, [s], 0
    while k < len(order):
        x = order[k]
        k += 1
        for g in gens:
            if g[x] not in lab:
                lab[g[x]] = len(order)
                order.append(g[x])
    return tuple(tuple(lab[g[order[i]]] for i in range(n)) for g in gens)


def canonical_form(gens):
    return min(relabelled(gens, s) for s in range(len(gens[0])))


def automorphisms(cf):
    return sum(1 for s in range(len(cf[0])) if relabelled(cf, s) == cf)


def elements(gens):
    e = ident(len(gens[0]))
    seen, dq = {e}, deque([e])
    while dq:
        x = dq.popleft()
        for g in gens:
            y = pmul(g, x)
            if y not in seen:
                seen.add(y)
                dq.append(y)
    return seen


def class_ids(gens, elems):
    cid, nxt = {}, 0
    ginv = [pinv(g) for g in gens]
    for x in sorted(elems):
        if x in cid:
            continue
        cid[x] = nxt
        dq = deque([x])
        while dq:
            y = dq.popleft()
            for g, gi in zip(gens, ginv):
                z = pmul(pmul(g, y), gi)
                if z not in cid:
                    cid[z] = nxt
                    dq.append(z)
        nxt += 1
    return cid


def word_perm(w, lp, rp):
    p = ident(len(lp))
    for x in w:
        p = pmul(p, lp if x == 0 else rp)
    return p


def lr(gens):
    a, b, c = gens
    lp = pmul(c, a)
    return lp, pmul(pmul(b, lp), b)


# ----------------------------------------------------------------- congruence
def mod_key(m, n_mod):
    x = tuple(int(v) % n_mod for v in m.flatten())
    y = tuple(int(-v) % n_mod for v in m.flatten())
    return min(x, y)


def factors_through(gens, n_mod):
    """Does a, b, c -> gens factor through GL(2, Z/N)/{+-1}? For N >= 3 the kernel of that
    reduction on PGL(2, Z) is the image of Gamma(N)."""
    table = {mod_key(I2, n_mod): ident(len(gens[0]))}
    dq = deque([(I2 % n_mod, ident(len(gens[0])))])
    while dq:
        m, p = dq.popleft()
        for g, gp in zip((MA, MB, MC), gens):
            m2, p2 = (m @ g) % n_mod, pmul(p, gp)
            k = mod_key(m2, n_mod)
            if k in table:
                if table[k] != p2:
                    return False
            else:
                table[k] = p2
                dq.append((m2, p2))
    return True


def congruence(gens):
    lp, _ = lr(gens)
    level = porder(lp)  # the lcm of the cusp widths (Wohlfahrt)
    test = level if level >= 3 else 3 * level
    return level, factors_through(gens, test)


# ----------------------------------------------------------------- the full family
def enumerate_actions(n):
    invs = involutions(n)
    reps_b = {}
    for b in invs:
        reps_b.setdefault(sum(1 for i in range(n) if b[i] != i), b)
    found = {}
    e = ident(n)
    for b in reps_b.values():
        cent = [a for a in invs if pmul(a, b) == pmul(b, a)]
        cs = [c for c in invs if pmul(pmul(b, c), pmul(pmul(b, c), pmul(b, c))) == e]
        for a in cent:
            for c in cs:
                g = (a, b, c)
                if transitive(g):
                    found.setdefault(canonical_form(g), g)
    return sorted(found)


def homomorphism_count(n):
    invs = involutions(n)
    e = ident(n)
    total = 0
    for b in invs:
        cent = sum(1 for a in invs if pmul(a, b) == pmul(b, a))
        cs = sum(1 for c in invs if pmul(pmul(b, c), pmul(pmul(b, c), pmul(b, c))) == e)
        total += cent * cs
    return total


def separation(cf, words):
    lp, rp = lr(cf)
    el = elements(cf)
    cid = class_ids(cf, el)
    sep = sum(1 for w in words if cid[word_perm(w, lp, rp)] != cid[word_perm(reverse(w), lp, rp)])
    mirror_sep = sum(1 for w in words if cid[word_perm(w, lp, rp)] != cid[word_perm(mirror(w), lp, rp)])
    return len(el), sep, mirror_sep


# ----------------------------------------------------------------- the random census
def random_d3_set(n, rnd):
    sizes, left = [], n
    while left > 0:
        s = rnd.choice([x for x in (1, 2, 3, 6) if x <= left])
        sizes.append(s)
        left -= s
    b, c, i = list(range(n)), list(range(n)), 0
    for s in sizes:
        if s == 2:
            b[i], b[i + 1] = i + 1, i
            c[i], c[i + 1] = i + 1, i
        elif s == 3:
            b[i], b[i + 1] = i + 1, i
            c[i + 1], c[i + 2] = i + 2, i + 1
        elif s == 6:
            e_, b_, c_, bc, cb, bcb = range(i, i + 6)
            for x, y in ((e_, b_), (c_, cb), (bc, bcb)):
                b[x], b[y] = y, x
            for x, y in ((e_, c_), (b_, bc), (cb, bcb)):
                c[x], c[y] = y, x
        i += s
    sig = list(range(n))
    rnd.shuffle(sig)
    inv = pinv(tuple(sig))
    return tuple(sig[b[inv[x]]] for x in range(n)), tuple(sig[c[inv[x]]] for x in range(n))


def random_commuting_involution(b, rnd):
    n = len(b)
    fixed = [x for x in range(n) if b[x] == x]
    pairs = [(x, b[x]) for x in range(n) if b[x] > x]
    a = list(range(n))
    rnd.shuffle(fixed)
    for k in range(0, len(fixed) - 1, 2):
        if rnd.random() < 0.5:
            a[fixed[k]], a[fixed[k + 1]] = fixed[k + 1], fixed[k]
    rnd.shuffle(pairs)
    k = 0
    while k < len(pairs):
        if k + 1 < len(pairs) and rnd.random() < 0.5:
            (x, bx), (y, by) = pairs[k], pairs[k + 1]
            if rnd.random() < 0.5:
                y, by = by, y
            a[x], a[y], a[bx], a[by] = y, x, by, bx
            k += 2
        else:
            x, bx = pairs[k]
            if rnd.random() < 0.5:
                a[x], a[bx] = bx, x
            k += 1
    return tuple(a)


def splits_nonreal(ct):
    return len(set(ct)) == len(ct) and all(c % 2 for c in ct) and math.prod(ct) % 4 == 3


def separating_shape(ct):
    """For a split class of A_n (cycle lengths odd and distinct) the two irreducible pieces of A_n that
    tell it from its inverse come from the self-conjugate shape whose diagonal hooks are the cycle
    lengths. Returns the shape and the degree of each A_n piece (half the hook-length count)."""
    a = sorted(((c - 1) // 2 for c in ct), reverse=True)
    d = len(a)
    rows = [a[i] + i + 1 for i in range(d)]
    j = d + 1
    while True:
        cnt = sum(1 for i in range(d) if a[i] + i + 1 >= j)
        if cnt == 0:
            break
        rows.append(cnt)
        j += 1
    cols = [sum(1 for r in rows if r > k) for k in range(rows[0])]
    hooks = 1
    for i, r in enumerate(rows):
        for k in range(r):
            hooks *= (r - k - 1) + (cols[k] - i - 1) + 1
    f = math.factorial(sum(rows)) // hooks
    return rows, f // 2


def conjugator(g, h):
    """A permutation s with s g s^-1 = h, for g, h of the same cycle type, matching cycles by length."""
    def cycles(p):
        n = len(p)
        seen, out = [False] * n, []
        for i in range(n):
            if not seen[i]:
                cyc, j = [], i
                while not seen[j]:
                    seen[j] = True
                    cyc.append(j)
                    j = p[j]
                out.append(cyc)
        return sorted(out, key=len)
    s = [0] * len(g)
    for cg, ch in zip(cycles(g), cycles(h)):
        for x, y in zip(cg, ch):
            s[x] = y
    return tuple(s)


def parity(p):
    return sum(c - 1 for c in cycle_type(p)) % 2


def census(words):
    rnd = random.Random(20261228)
    rows, witness = [], None
    for n in CENSUS:
        seen, tries = set(), 0
        st = {"alternating": 0, "symmetric": 0, "other_tested": 0, "other_untested": 0,
              "separating_alternating": 0, "separating_other": 0}
        shares = []
        while len(seen) < 60 and tries < 4000:
            tries += 1
            b, c = random_d3_set(n, rnd)
            a = random_commuting_involution(b, rnd)
            g = (a, b, c)
            if not is_action(g) or not transitive(g):
                continue
            cf = canonical_form(g)
            if cf in seen:
                continue
            seen.add(cf)
            grp = PermutationGroup([Permutation(list(x)) for x in cf])
            order = int(grp.order())
            even = all(parity(x) == 0 for x in cf)
            lp, rp = lr(cf)
            if order == math.factorial(n) // 2 and even:
                st["alternating"] += 1
                sep = [w for w in words if splits_nonreal(cycle_type(word_perm(w, lp, rp)))]
                if sep:
                    st["separating_alternating"] += 1
                    shares.append(len(sep) / len(words))
                    if witness is None:
                        w0 = min(sep, key=lambda v: (len(v), v))
                        g1, g2 = word_perm(w0, lp, rp), word_perm(reverse(w0), lp, rp)
                        s = conjugator(g1, g2)
                        witness = {
                            "n": n, "a": list(cf[0]), "b": list(cf[1]), "c": list(cf[2]),
                            "image_order": order, "word": "".join("lr"[x] for x in w0),
                            "cycle_type_of_image": cycle_type(g1),
                            "cycle_type_of_image_of_reverse": cycle_type(g2),
                            "conjugator_carries_one_to_the_other": int(pmul(pmul(s, g1), pinv(s)) == g2),
                            "conjugator_parity": parity(s),
                            "centralizer_generator_parities": [(c_ - 1) % 2 for c_ in cycle_type(g1)],
                            "separating_shape": separating_shape(cycle_type(g1))[0],
                            "degree_of_each_separating_piece": separating_shape(cycle_type(g1))[1],
                            "fixed_points_of_image_and_of_reverse": [sum(1 for i in range(n) if g1[i] == i),
                                                                     sum(1 for i in range(n) if g2[i] == i)],
                        }
            elif order == math.factorial(n):
                st["symmetric"] += 1
            elif order <= 400000:
                st["other_tested"] += 1
                _, sep, _ = separation(cf, words)
                st["separating_other"] += int(sep > 0)
            else:
                st["other_untested"] += 1
        shares.sort()
        rows.append({"n": n, "sampled_actions": len(seen), "tries": tries, **st,
                     "median_share_separated": float(f"{shares[len(shares) // 2]:.6f}") if shares else None})
    return rows, witness


def main():
    words = nonreciprocal_classes()
    out = {"pairs_exchanged_by_reverse": len(words)}

    homs = [1] + [homomorphism_count(n) for n in range(1, HALL_MAX + 1)]
    hall = [Fraction(0)]
    for n in range(1, HALL_MAX + 1):
        v = Fraction(homs[n], math.factorial(n - 1))
        v -= sum(Fraction(homs[n - k], math.factorial(n - k)) * hall[k] for k in range(1, n))
        hall.append(v)

    full = []
    for n in range(1, FULL_MAX + 1):
        acts = enumerate_actions(n)
        rows = []
        for cf in acts:
            order, sep, msep = separation(cf, words)
            level, cong = congruence(cf)
            rows.append({"order": order, "level": level, "congruence": int(cong), "separated": sep,
                         "mirror_separated": msep, "automorphisms": automorphisms(cf)})
        subgroups = sum(Fraction(n, r["automorphisms"]) for r in rows)
        full.append({
            "n": n, "actions": len(acts),
            "subgroups_from_actions": str(subgroups),
            "subgroups_by_hall": str(hall[n]) if n <= HALL_MAX else None,
            "homomorphisms": homs[n] if n <= HALL_MAX else None,
            "image_orders": sorted(r["order"] for r in rows),
            "congruence_actions": sum(r["congruence"] for r in rows),
            "separating_actions": sum(1 for r in rows if r["separated"] > 0),
            "congruence_and_separating": sum(1 for r in rows if r["congruence"] and r["separated"] > 0),
            "mirror_separating_actions": sum(1 for r in rows if r["mirror_separated"] > 0),
            "images_of_order_168": sum(1 for r in rows if r["order"] == 168),
        })
    out["full_family"] = full
    rows, witness = census(words)
    out["census"] = rows
    out["witness"] = witness
    (HERE / "wwr_finite_results.json").write_text(json.dumps(out, indent=1, sort_keys=True) + "\n")
    for r in full:
        print(r)
    for r in rows:
        print(r)
    print("witness:", witness)


if __name__ == "__main__":
    main()
