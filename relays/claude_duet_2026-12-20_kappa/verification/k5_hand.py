"""K5: is the hand forced?  Mirror = reverse the word and swap L<->R.  numpy only."""
import sys, json, itertools
import numpy as np
L = np.array([[1, 0], [1, 1]]); R = np.array([[1, 1], [0, 1]])
def mat(w):
    M = np.eye(2, dtype=np.int64)
    for c in w: M = M @ (L if c == "L" else R)
    return M
def canon(w):  # least rotation
    return min(w[i:] + w[:i] for i in range(len(w)))
def mirror(w):
    return "".join("R" if c == "L" else "L" for c in reversed(w))

res = {}
# (i) the root
res["root_LR_mirror_fixed"] = canon(mirror("LR")) == canon("LR")
# (ii) all cyclic words with both letters, length <= 14
rows = []; trace_ok = True; inv_ok = True; closed = True
for n in range(2, 15):
    classes = set()
    for t in itertools.product("LR", repeat=n):
        w = "".join(t)
        if "L" in w and "R" in w: classes.add(canon(w))
    fixed = pairs = 0
    for c in classes:
        m = canon(mirror(c))
        closed &= m in classes
        inv_ok &= canon(mirror(m)) == c
        trace_ok &= int(np.trace(mat(c))) == int(np.trace(mat(m)))
        if m == c: fixed += 1
        else: pairs += 1
    rows.append({"length": n, "classes": len(classes), "mirror_fixed": fixed, "in_chiral_pairs": pairs})
res["words"] = rows
res["word_set_closed_under_mirror"] = bool(closed)
res["mirror_is_involution"] = bool(inv_ok)
res["trace_is_mirror_even"] = bool(trace_ok)
# uniform measure on words of length n: mirror is a bijection of {L,R}^n, so the measure is invariant;
# so the mean of any orientation-odd observable f (f(mirror w) = -f(w)) is exactly 0. Demonstrate on one:
def odd_obs(w):  # an example odd observable: (# of 'LLR' minus # of 'RLL'), cyclic
    n = len(w); ww = w + w
    return sum(ww[i:i+3] == "LLR" for i in range(n)) - sum(ww[i:i+3] == "RLL" for i in range(n))
means = []
for n in range(3, 15):
    tot = sum(odd_obs("".join(t)) for t in itertools.product("LR", repeat=n))
    means.append(tot)
res["sum_of_example_odd_observable_over_all_words_n3_to_14"] = means
# (iii) the root's shape equation z^2 - z + 1 = 0
z = np.roots([1, -1, 1])
res["shape_roots"] = [str(complex(round(x.real, 12), round(x.imag, 12))) for x in z]
res["roots_are_conjugate_pair"] = bool(abs(z[0] - np.conj(z[1])) < 1e-12)
def D_unit(theta, K=200000):  # Bloch-Wigner on |z| = 1 equals the Clausen function Cl2
    k = np.arange(1, K + 1); return float(np.sum(np.sin(k * theta) / k**2))
th = float(np.angle(z[np.argmax(z.imag)]))
res["volume_from_upper_root"] = 2 * D_unit(th)
res["volume_from_lower_root"] = 2 * D_unit(-th)
res["m004_volume_reference"] = 2.029883212819307
# kill criterion
refuted = res["root_LR_mirror_fixed"] and closed and inv_ok and res["roots_are_conjugate_pair"]
res["verdict_K5"] = "REFUTED: the hand is one input bit" if refuted else "NOT REFUTED"
json.dump(res, open(sys.argv[1], "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "words"}, indent=1))
for r in rows: print(r)
