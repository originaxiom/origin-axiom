"""B2042: where B2041's waves carry weight at frequencies whose part prime to 6 is 91 = 7 x 13 or 133 = 7 x 19.
No form induced from K(i), K(sqrt2) or K(sqrt-2) has weight there: 7 is inert in K(i) and K(sqrt-2), 13 in K(sqrt2) and K(sqrt-2), 19 in K(i) and K(sqrt2),
and each prime above 7, 13 or 19 occurs once. The control is B2041's twelfth-roots wave in a bundle of the same kind (2 x no. 9). Run: python3 support.py"""
import glob, json, os
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__)); B2041 = glob.glob(os.path.join(HERE, "..", "..", "B2041_*", "verification"))[0]
def weight(rows, n):
    return sum(r["c"][0]**2+r["c"][1]**2 for r in rows if Fr(r["norm"]) == n and r["differs"] < 1e-3*max(1., (r["c"][0]**2+r["c"][1]**2)**.5))
def table():
    out = {}
    ctl = json.load(open(os.path.join(B2041, "digits_2_9.json")))["rows"]; opp = json.load(open(os.path.join(B2041, "digits_2pp_15.json")))["rows"]
    tri = json.load(open(os.path.join(HERE, "digits_pair_3_13.json")))["waves"]
    out["control, 2 x no. 9 (frequencies integral)"] = {str(n): weight(ctl, Fr(n)) for n in (13, 91, 133)}
    out["opposite pattern, 2'' x no. 15 (twice the frequency integral)"] = {str(n): weight(opp, Fr(n, 4)) for n in (13, 91, 133)}
    for m in (0, 1): out["triplet wave %d, 3 x no. 13" % m] = {str(n): weight(tri[m], Fr(n, 4)) for n in (13, 91, 133)}
    conj = json.load(open(os.path.join(HERE, "digits_2p_18.json")))["rows"]                      # read for Review 98 with B2041's digits.py
    out["its conjugate, 2' x no. 18"] = {str(n): weight(conj, Fr(n, 4)) for n in (13, 91, 133)}
    return out
if __name__ == "__main__":
    for k, v in table().items(): print("%-62s" % k, "  ".join("norm %s: %.3g" % (n, w) for n, w in v.items()))
