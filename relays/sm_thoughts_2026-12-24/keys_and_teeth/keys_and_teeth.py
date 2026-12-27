"""KEYS_AND_TEETH.md: how many histories there are to pick from (keys), and how far apart the two numbers lie that each of them has of its own to first order (teeth). No measured number is used or known to this program.
python3 keys_and_teeth.py MOST_MOVES"""
import sys, os, glob, json, itertools
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
def curved(r): i = r.index("F"); w = r[i + 1:] + r[:i + 1]; m = [len(x) + 1 for x in w.split("F")[:-1]]; return len(m) >= 5 or (len(m) == 3 and min(m) > 1)
def label(run, c):
    """for each move: which edges of its block go along with the loop that has no sign: the crossing ones (x), the pivot or, at an F, the old pivot (p), the others or the new pivot (q)"""
    a, b, out = (1, 0), (0, 1), []
    for m in run: s = (a[0] ^ b[0], a[1] ^ b[1]); f = lambda w: (c[0] * w[0] + c[1] * w[1]) % 2; out.append(m + ("p" if not f(a) else "x" if not f(b) else "q")); a, b = (a, s) if m == "L" else (s, a)
    g = lambda w: (c[0] * w[0] + c[1] * w[1]) % 2; return out, (g(a), g(b)) == tuple(c)
SWAP = {"Fp": "Fq", "Fq": "Fp"}
def key(run, c):
    """the same for a history wherever it is begun, and for its reverse; None if the turn does not keep the sign"""
    s, kept = label(run, c)
    if not kept: return None
    back = [SWAP.get(x, x) for x in reversed(s)]; n = len(s); return min(min(tuple(t[i:] + t[:i]) for i in range(n)) for t in (s, back)), min(tuple(s[i:] + s[:i]) for i in range(n)) == min(tuple(back[i:] + back[:i]) for i in range(n))
def least_turn(r): return min(r[i:] + r[:i] for i in range(len(r)))
if __name__ == "__main__":
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 17
    total = both = 0; rows = {}
    for n in range(5, top + 1):
        keys, ways = {}, 0
        for t in itertools.product("FL", repeat=n):
            r = "".join(t)
            if r.count("F") % 2 == 0 or r != least_turn(r) or not curved(r): continue
            for c in ((0, 1), (1, 0), (1, 1)):
                k = key(r, c)
                if k: keys[k[0]] = k[1]; ways += 1
        total += len(keys); both += ways; rows[n] = (len(keys), sum(keys.values()), total); print("%2d moves: %6d keys, of them %4d their own reverse with the sign kept | up to here %7d keys (%d with both ways round and all signs counted) | %.1f yes-or-no's to name one" % (n, len(keys), sum(keys.values()), total, both, np.log2(total) if total else 0), flush=True)
    # the teeth of the cases that are computed: the better one where there are more
    best = {}
    files = sorted(glob.glob(os.path.join(here, "..", "without_the_waves", "numbers", "num_*.json")) + glob.glob(os.path.join(here, "numbers", "num_*.json")))
    for f in files:
        d = json.load(open(f)); l = f.split("_l")[-1].split(".")[0]; q = (int(l) if l.isdigit() else 13, "again" not in f); k = (d["run"], d["sign"])
        if k not in best or q > best[k][0]: best[k] = (q, d)
    T, seen = [], set()
    for (run, sg), (q, d) in sorted(best.items()):
        k = key(run, tuple(int(x) for x in sg))
        if k is None or k[0] in seen: continue
        seen.add(k[0]); r = np.sqrt(max(d["s"] ** 2 - 4 * d["d"], 0)); k1, k2 = (d["s"] - r) / 2, (d["s"] + r) / 2; T.append((np.sqrt(k1 / k2), d["n"] / d["s"], run, sg, k[1]))
    print("\n%d keys with their teeth: root of k_1/k_2 (the lesser over the greater), n/s, own reverse" % len(T)); print(*["   %-12s %s  %.4f  %.4f  %s" % (t[2], t[3], t[0], t[1], "own reverse" if t[4] else "") for t in sorted(T)], sep="\n")
    x = np.array([[np.log(t[0]), t[1]] for t in T]); D = np.abs(x[:, None] - x[None]); iu = np.triu_indices(len(x), 1); print("spread: log of the first from %.2f to %.2f, the second from %.3f to %.3f" % (x[:, 0].min(), x[:, 0].max(), x[:, 1].min(), x[:, 1].max()))
    box = (x[:, 0].max() - x[:, 0].min()) * (x[:, 1].max() - x[:, 1].min())
    print("\nhow many keys fit a lock by chance, if both teeth are known to within a part e (the first by its size, the second beside one)")
    for e in (.1, .05, .03, .02, .01, .005):
        pair = np.mean((D[..., 0][iu] < e) & (D[..., 1][iu] < e)) if e >= .03 else np.nan; flat = min(1, 4 * e * e / box); print("   e = %.3f: one key fits with the chance %.4f if the teeth lie evenly over the box%s | keys that fit by chance, up to 8, 10, 13, 16 moves: %s" % (e, flat, "" if np.isnan(pair) else ", %.4f by the pairs of the computed ones" % pair, "  ".join("%.2f" % (rows[n][2] * flat) for n in (8, 10, 13, 16) if n in rows)))
    for want in (.05, .01): print("for one wrong key in %d up to n moves both teeth have to be right to: %s" % (round(1 / want), "  ".join("n = %d: %.4f" % (n, np.sqrt(want * box / 4 / rows[n][2])) for n in (8, 10, 13, 16, top) if n in rows)))
    print("with five teeth, each like the second (evenly between 0 and 1): e for one wrong key in 20: %s" % "  ".join("n = %d: %.3f" % (n, (.05 / rows[n][2]) ** .2 / 2) for n in (8, 10, 13, 16, top) if n in rows))
    # is the second tooth one at all?  A history that is its own reverse has n = k_1 or n = k_2; how far are the others from that?
    print("\nthe second tooth against what the first alone would say (n = k_2, or n = k_1):")
    off = []
    for t in sorted(T): r = t[0] ** 2; a, b = 1 / (1 + r), r / (1 + r); e = min(abs(t[1] - a), abs(t[1] - b)); off.append((e, t[4])); print("   %-12s %s  n/s %.4f, by the first tooth %.4f or %.4f: apart by %.4f%s" % (t[2], t[3], t[1], a, b, e, "   own reverse" if t[4] else ""))
    o = np.array([e for e, own in off if not own]); print("of the %d that are not their own reverse, nearer than 0.01: %d; nearer than 0.05: %d; middle value %.3f" % (len(o), (o < .01).sum(), (o < .05).sum(), np.median(o)))
    few = [(e, own) for (e, own), t in zip(off, sorted(T)) if len(t[2]) <= 9]; print("all keys up to nine moves that are not their own reverse, %d of them: nearer than 0.01: %d; the others apart by %s" % (sum(not o for _, o in few), sum(e < .01 for e, o in few if not o), ", ".join("%.3f" % e for e, o in sorted(few) if not o and e >= .01)))
    # how well the teeth are cut: the same case with fewer waves
    import collections
    A = collections.defaultdict(dict)
    for f in files:
        if "again" in f: continue
        d = json.load(open(f)); l = f.split("_l")[-1].split(".")[0]; r = np.sqrt(max(d["s"] ** 2 - 4 * d["d"], 0)); A[d["run"], d["sign"]][int(l) if l.isdigit() else 13] = (np.sqrt((d["s"] - r) / (d["s"] + r)), d["n"] / d["s"])
    print("\nthe same case with waves of fewer and of more terms:"); print(*["   %-12s %s  %s" % (*k, "  ".join("l = %d: %.4f %.4f" % (l, *v[l]) for l in sorted(v))) for k, v in sorted(A.items()) if len(v) > 1], sep="\n")
