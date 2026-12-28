"""M153, 2: what gives mass goes round itself and fills the corner where size and bending meet, with its own strength; as sums over all waves of the history, sorted by the whole time T, with the waves and the rules of round_the_two_tables/by_time.py.  In its place of the force (4 for its four parts in time and space, with the other sign) the letter: vertex - (2 ee + T oo), leg + .
Between the legs: A - W(h) - L~ - W(H) - L - W(h) - size.  Leg: A - W(h) - L~ , m , R~ - W(h) - R, heavy, - W(H) - size.  The label goes 3/2 - 1/2 - 3/2 - 1/2 and so is kept in the end.
Beside it E(P; Q), the leg that turns the label, for the light block: the same numbers as on_the_leg.py has by drawing places at random.
python3 letter_by_time.py RUN chi nq nr top T,T,... out.pkl"""
import sys, time, pickle
import numpy as np
import where_the_sign_is_heard as W, fields as F, going_round as R, by_time as B
from going_round import SEG, TW, VEC, DST, with_L, with_R, flat
from by_time import E1, Three
run, chi, nq, nr, top = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); Ts = np.array([float(x) for x in sys.argv[6].split(",")]); t0 = time.time(); D = W.history(run); X, w, _ = F.nodes(D, nq, nr); P = R.Class(D, run, "00", X, w, 31, top, nq, nr); M = R.Class(D, run, chi, X, w, 31, top, nq, nr); cls = {"+": P, "-": M}; vol = D["vol"]; rt = vol ** .5; H = np.einsum("pa,ma->pm", M.step, VEC); mul = lambda a, b: "+" if a == b else "-"
print("%s %s places %d, waves of matter %s, of the letter %d %d (%.0f s)" % (run, chi, len(w), [len(cls[c].matter[j]["m"]) for c in "+-" for j in (.5, 1.5)], len(P.h[0]), len(M.h[0]), time.time() - t0), flush=True)
def yuk(j1, j2, field, h):
    res = {}
    for s2, g in field.items():
        for s in SEG[j1]: res[s] = res.get(s, 0) + np.einsum("aib,pi,pb->pa", TW[j1, j2, s, s2], h, g, optimize=True)
    return res
def yuks(j1, j2, field, h_):                                                          # for all waves of the letter at once
    res = {}
    for s2, g in field.items():
        for s in SEG[j1]: res[s] = res.get(s, 0) + np.einsum("aib,pli,pb->pal", TW[j1, j2, s, s2], h_, g, optimize=True)
    return res
def full(c1, c2, j1, j2):
    A, C = cls[c1].matter[j1], cls[c2].matter[j2]; ee = np.zeros((len(A["m"]), len(C["m"])), complex); oo = np.zeros((A["U"].shape[0], C["U"].shape[0]), complex)
    for s1 in SEG[j1]:
        for s2 in SEG[j2]:
            T4 = np.einsum("aib,pi->pab", TW[j1, j2, s1, s2], H).astype(np.complex64)
            for X1, X2, I1, I2, Z in ((A["L"][s1], C["L"][s2], A["Li"][s1], C["Li"][s2], ee), (A["O"][s1], C["O"][s2], A["Oi"][s1], C["Oi"][s2], oo)):
                if X1.shape[1] and X2.shape[1]: Z[np.ix_(I1, I2)] += flat(X1 * w[:, None, None].astype(np.float32)) @ flat(np.matmul(X2, T4.transpose(0, 2, 1))).T
    return ee, A["U"].conj().T @ oo @ C["U"]
def answer(Ext, amp):
    m = Ext["m"]; c = np.where(m > 0, amp / np.where(m > 0, m, 1), 0); o = Ext["U"] @ c; return {s: np.tensordot(Ext["O"][s].transpose(0, 2, 1), o[Ext["Oi"][s]], 1) if Ext["O"][s].shape[1] else np.zeros((len(w), 2 * s + 1), complex) for s in Ext["O"]}
size, (A1, A2), (B1, B2) = (.5, 0, np.full((len(w), 1), vol ** -.5)), [(1.5, 2, M.bend[:, i]) for i in (0, 1)], [(1.5, 2, P.bend[:, i]) for i in (0, 1)]
def leg(a, ca, inner, outer, b, cb):
    """the leg of a (class ca), by the inner label and back to the outer one, meeting b (class cb) through W(H); by the letter without and with the sign"""
    ja, sa, ga = a; jb, sb, gb = b; Ext = cls[ca].matter[outer]; eta = answer(Ext, with_L(Ext, yuk(outer, jb, {sb: gb}, H), w)); out = {}
    for ch in "+-":
        mu, h_ = cls[ch].h; I = cls[mul(ca, ch)].matter[inner]; m = I["m"][:, None]; Ga = rt * with_L(I, yuks(inner, ja, {sa: ga}, h_), w); Ge = rt * with_R(I, yuks(inner, outer, eta, h_), w); out[ch] = np.array([(Ge.conj() * E1(T * m ** 2, T * mu ** 2) * m * Ga).sum() for T in Ts])
    return out
def between(a, ca, jk, ji, b, cb):
    """a - W(h) - k - W(H) - i - W(h) - b"""
    ja, sa, ga = a; jb, sb, gb = b; out = {}
    for ch in "+-":
        mu, h_ = cls[ch].h; ck = mul(ca, ch); ci = mul(ck, "-"); assert mul(ci, ch) == cb; Ik, Ii = cls[ck].matter[jk], cls[ci].matter[ji]; Ga, Gb = rt * with_L(Ik, yuks(jk, ja, {sa: ga}, h_), w), rt * with_L(Ii, yuks(ji, jb, {sb: gb}, h_), w); ee, oo = (Three(q, Ik["m"] ** 2, Ii["m"] ** 2) for q in full(ci, ck, ji, jk)); out[ch] = np.array([-(2 * ee(Gb, Ga, mu ** 2, T) + T * oo(Ii["m"][:, None] * Gb, Ik["m"][:, None] * Ga, mu ** 2, T)) for T in Ts])
    return out
row = lambda b, a: (w[:, None] * b[2].conj() * yuk(b[0], a[0], {a[1]: a[2]}, H)[b[1]]).sum(); step = (.5, 1, M.step)
out = dict(run=run, chi=chi, T=Ts, vol=vol, row_d=np.array([row(b, step) for b in (B1, B2)]), row_e=np.array([row(step, b) for b in (B1, B2)]), size_step=row(size, step), C=np.array([[row(b, a) for a in (A1, A2)] for b in (B1, B2)]))
out["leg of the bending with the sign, corner"] = [leg(a, "-", .5, 1.5, size, "+") for a in (A1, A2)]; print("legs of the bendings (%.0f s)" % (time.time() - t0), flush=True)
out["leg of the size, corner"] = [leg(size, "+", 1.5, .5, a, "-") for a in (A1, A2)]; print("legs of the size (%.0f s)" % (time.time() - t0), flush=True)
out["between, from the bending"] = [between(a, "-", .5, 1.5, size, "+") for a in (A1, A2)]; print("between (%.0f s)" % (time.time() - t0), flush=True)
out["between, from the size"] = [between(size, "+", 1.5, .5, a, "-") for a in (A1, A2)]; print("between, the other way (%.0f s)" % (time.time() - t0), flush=True)
out["E(A;B)"] = [[leg(a, "-", .5, .5, b, "+") for b in (B1, B2)] for a in (A1, A2)]; out["E(B;A)"] = [[leg(b, "+", .5, .5, a, "-") for b in (B1, B2)] for a in (A1, A2)]
pickle.dump(out, open(sys.argv[7], "wb")); print("done (%.0f s)" % (time.time() - t0))
