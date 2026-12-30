"""B2134, section 6, by main: which closed odd histories without an axis have ways round that nearly commute (a part of them, of finite index, commutes)?  By spaces and not by words: the history done twice, closed, by snappy.
Whoever is evenly curved below nothing (a volume) fails.  Of the others: a space whose ways round nearly commute has at the most three free ways in any cover; so a cover with four or more fails it.  What is left is named by its ways round.
python3 which_pass.py LENGTH      all odd histories of that many moves, up to where one begins; or python3 which_pass.py WORD"""
import itertools, sys, warnings
warnings.filterwarnings("ignore")
import snappy
def twice(r):
    out, flip = [], False
    for ch in r + r:
        out.append("R" if flip else "L"); flip ^= ch == "F"
    return "".join(out)
def closed(r): M = snappy.Manifold("b++" + twice(r)); M.dehn_fill((0, 1)); return M
def free_ways(M): return M.homology().betti_number()
def told(r):
    open_ = snappy.Manifold("b++" + twice(r)).volume()          # closing takes volume away; what does not is no closed space of this sort
    for k in range(24):
        M = closed(r); [M.randomize() for _ in range(k)]
        try: D = M.dirichlet_domain()
        except Exception: continue
        if .9 < D.volume() < open_ - .01: return "curved below nothing, volume %.4f" % D.volume()
    M = closed(r); best = free_ways(M)
    for d in (2, 3, 4, 5, 6, 7):
        for N in M.covers(d):
            best = max(best, free_ways(N))
            if best > 3: return "fails: %d free ways in a cover of degree %d" % (best, d)
            if d in (2, 3):
                for d2 in (2, 3, 4):
                    for K in N.covers(d2):
                        best = max(best, free_ways(K))
                        if best > 3: return "fails: %d free ways in a cover of degree %d" % (best, d * d2)
    G = M.fundamental_group(); return "NOT RULED OUT: homology %s, ways round %s" % (M.homology(), G.relators() if G.num_generators() else "nothing but standing still")
def odd(n):
    seen = set()
    for t in itertools.product("LF", repeat=n):
        r = "".join(t)
        if r.count("F") % 2 and r not in seen: seen |= {r[i:] + r[:i] for i in range(n)}; yield r
if __name__ == "__main__":
    for r in (odd(int(sys.argv[1])) if sys.argv[1].isdigit() else [sys.argv[1]]): print("%-9s %s" % (r, told(r)), flush=True)
