"""A thought's arithmetic: what a record becomes under a history, and how common "five letters, three and two" is. Own code, whole numbers.
python3 relays/sm3_bank/thoughts/words_of_a_history.py"""
import itertools

ADD = {"a": "ab", "b": "b"}
SWAP = {"a": "b", "b": "a"}
do = lambda m, w: "".join(m[c] for c in w)


def run(moves):                                      # the substitution of a run of moves, first move first
    im = {"a": "a", "b": "b"}
    for m in moves:
        im = {k: do(ADD if m == "L" else SWAP, v) for k, v in im.items()}
    return im


tick = "LP"                                          # add, then exchange
print("ticks, what record a becomes, what record b becomes (number of a, of b)")
for n in range(1, 6):
    im = run(tick * n)
    print("  ", n, im["a"], (im["a"].count("a"), im["a"].count("b")), im["b"], (im["b"].count("a"), im["b"].count("b")))

seen = {}
for n in range(1, 13):
    for mv in itertools.product("LP", repeat=n):
        s = "".join(mv)
        if s.count("P") % 2 == 0 or "PP" in s or (s[0] == s[-1] == "P" and n > 1):
            continue
        key = min(s[i:] + s[:i] for i in range(n))
        if key in seen:
            continue
        im = run(s)
        cnt = {k: (v.count("a"), v.count("b")) for k, v in im.items()}
        tr = cnt["a"][0] + cnt["b"][1]
        seen[key] = (n, tr, sorted(tuple(sorted(c, reverse=True)) for c in cnt.values()), [run(s[i:] + s[:i]) for i in range(n)])
odd = len(seen)
five = [k for k, v in seen.items() if any(len(w) == 5 for im in v[3] for w in im.values())]
parts = {}
for k in five:
    for im in seen[k][3]:
        for w in im.values():
            if len(w) == 5:
                p = tuple(sorted((w.count("a"), w.count("b")), reverse=True))
                parts.setdefault(p, set()).add(k)
print("odd runs of adds and swaps up to 12 moves, up to where one begins:", odd)
print("with a record that becomes five letters:", len(five), "; parted as", {k: len(v) for k, v in sorted(parts.items())})
even = {k for k in five if seen[k][1] % 2 == 0}
print("of these with an even trace, so that some sign can sit on them:", {p: sorted(v & even, key=len)[:6] for p, v in parts.items()})
