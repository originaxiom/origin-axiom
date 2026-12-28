"""How often does somebody who keeps the last m letters find a closing (EXPECT_FROM_INSIDE)?
python3 from_inside.py [--control]        the control draws the letters with a coin
A history is a list of rows K (so many adds alike, then the change).  By the share a row is at least k long with the chance
(1 + y)/(k + y), y what the rows before have left; y' = 1/(K + y).  A stretch repeats after r rows if K_i = K_(i+r) along it."""
import sys
import numpy as np

COIN = "--control" in sys.argv[1:]
rng = np.random.default_rng(976)
CHAINS, LONG, ROUNDS = 20000, 500, 3            # 30 million rows
MEM = (4, 8, 16, 32, 64, 128)
CAP = 10**9


def draw(y):
    out = np.empty((LONG, CHAINS), np.int64)
    for i in range(LONG):
        u = rng.random(CHAINS)
        k = 1+np.floor(np.log(1-u)/np.log(.5)) if COIN else np.floor((1+y)/(1-u)-y)
        k = np.minimum(k, CAP)
        out[i] = k
        y = 1/(k+y)
    return out, y


def signs(block):
    """how many of the three signs the closing keeps; block: r x cases, parities of the rows"""
    a, b, c, d = (np.full(block.shape[1], v) for v in (1, 0, 0, 1))
    for k in block:                                # times L^k P by twos: L^k P = (0 1; 1 k)
        a, b, c, d = b, (a+k*b) % 2, d, (c+k*d) % 2
    kept = np.zeros(block.shape[1], int)
    for p, q in ((0, 1), (1, 0), (1, 1)):
        kept += ((p*a+q*c) % 2 == p) & ((p*b+q*d) % 2 == q)
    return kept


def main():
    tally = {m: dict(rows=0, once=0, twice=0, one_row=0, even=0, s0=0, s1=0, s3=0, t3=0, time=0) for m in MEM}
    sizes = {m: [] for m in MEM}
    total = 0
    y = np.full(CHAINS, .4)
    _, y = draw(y)
    for _ in range(ROUNDS):
        K, y = draw(y)
        total += K.size
        for m in MEM:
            tally[m]["rows"] += int((K > m).sum())
        for r in range(1, 16):
            top = LONG-r-1
            same = K[:-r] == K[r:]                 # row i against row i + r
            small = np.minimum(K[:-r], K[r:])
            S = np.concatenate([np.zeros((1, CHAINS), np.int64), np.cumsum(K, 0)])
            n = S[1+r:LONG]-S[1:LONG-r]             # rows p+1 .. p+r, p = 0 .. LONG-r-2
            n = n[:top]
            start = ~same[:top] & (n <= MEM[-1])
            p, ch = np.nonzero(start)
            nn = n[p, ch]
            # p+1 .. e agree with the rows r further on
            e = p.copy()
            alive = np.ones(len(p), bool)
            while alive.any():
                nxt = e+1
                ok = alive & (nxt < LONG-r)
                ok[ok] = same[nxt[ok], ch[ok]]
                e[ok] += 1
                alive = ok
            fine = e+1 < LONG-r                    # those cut off at the end are left out
            p, ch, nn, e = p[fine], ch[fine], nn[fine], e[fine]
            span = small[p, ch]+(S[e+r+1, ch]-S[p+1, ch])+small[e+1, ch]
            block = np.stack([K[p+1+j, ch] for j in range(r)]) if len(p) else np.zeros((r, 0), int)
            whole = np.ones(len(p), bool)          # leave out what repeats already after fewer rows
            for q in range(1, r):
                if r % q == 0:
                    whole &= ~(block == np.roll(block, q, 0)).all(0)
            kept = signs(block % 2)
            for m in MEM:
                once = whole & (nn <= m) & (span >= m+nn)
                t = tally[m]
                if r % 2 == 0:
                    t["even"] += int(once.sum())
                    continue
                twice = once & (span >= m+2*nn)
                t["once"] += int(once.sum())
                t["twice"] += int(twice.sum())
                t["time"] += int((span-m-nn+1)[once].sum())
                sizes[m].append(nn[once]/m)
                t["one_row"] += int(once.sum()) if r == 1 else 0
                for a, b in ((0, "s0"), (1, "s1"), (3, "s3")):
                    t[b] += int((once & (kept == a)).sum())
                t["t3"] += int((twice & (kept == 3)).sum())
    print(("a coin" if COIN else "by the share")+f", {total/1e6:.0f} million exchanges; how often in a million exchanges (periods of up to 15 rows)")
    print("memory | rows longer than it | odd closing once round | of these one row and an exchange | twice round | once, no sign kept | one | all three | twice, all three | even closing | letters for which an odd one lasts")
    f = 1e6/total
    R = []
    for m in MEM:
        t = tally[m]
        R.append([t[k]*f for k in ("rows", "once", "one_row", "twice", "s0", "s1", "s3", "t3", "even", "time")])
        print(f"{m:6d} |"+" |".join(f"{v:11.2f}" for v in R[-1]))
    R = np.array(R)
    with np.errstate(all="ignore"):
        slope = -np.log2(R[1:]/R[:-1])
    print("falls by the power (from one memory to the double): rows", np.round(slope[:, 0], 2), " once", np.round(slope[:, 1], 2), " twice", np.round(slope[:, 3], 2), " all three", np.round(slope[:, 6], 2))
    print("   letters for which an odd one lasts", np.round(slope[:, 9], 2))
    print("how long the odd closing is that he finds, beside his memory (a tenth, the middle, nine tenths):")
    for m in MEM:
        z = np.concatenate(sizes[m])
        if len(z) > 100:
            print(f"{m:6d}  ", *np.round(np.quantile(z, (.1, .5, .9)), 2), f"  ({len(z)} found)")
    k = 3                                          # from 32 to 64, where there are enough of them
    good = 0.8 < slope[k][0] < 1.2 and 2.5 < slope[k][1] < 3.3 and 1.4 < slope[k][9] < 2.4 and R[-2, 6] < .1*R[-2, 1]
    print("rows fall like 1/m, odd closings like 1/m^3 in number and 1/m^2 in time, and those with three signs are a small part:", bool(good))
    return 0 if good else 1


sys.exit(main())
