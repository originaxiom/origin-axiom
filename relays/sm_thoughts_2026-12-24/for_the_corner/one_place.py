"""M82 and M155: the largest piece of the force's corner, the leg of the size, from closed ways at one place (sm2's form, ROAD.md): the hand of the closed ways, chi_T(x) = sum over g of the trace of the curl of the one-forms' heat kernel from x to g x, laid against the function part of what the law makes of the bending.  No draws, and nothing continued to short times.  Against the sums over waves.
python3 one_place.py RUN chi nq nr T,T,...     (run where the waves F_RUN/, T_RUN/ of round_the_two_tables/ are; the paths below are those from this folder)"""
import sys, pickle
import numpy as np
sys.path[:0] = ["../the_letter_goes_round", "../the_letters_weight", "../round_the_two_tables", ".."]
import where_the_sign_is_heard as W, fields as F, going_round as R, one_alone as O
from going_round import SEG, TW, VEC, with_L
import goes_round as G
from goes_round import frames, lev, ETA
run, chi, nq, nr = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); Ts = np.array([float(x) for x in sys.argv[5].split(",")]); D = W.history(run); X, w, _ = F.nodes(D, nq, nr); P = R.Class(D, run, "00", X, w, 31, 7.4, nq, nr); M = R.Class(D, run, chi, X, w, 31, 7.4, nq, nr); V = D["vol"]; H = np.einsum("pa,ma->pm", M.step, VEC)
pn = np.linalg.norm([(w[:, None] * b[2].conj() * np.einsum("aib,pi,pb->pa", TW[1.5, .5, 2, 1], H, M.step)).sum() for b in P.light()[1:]]); d = []
for ja, sa, ga in M.light()[1:]:
    src = {s: np.einsum("aib,pi,pb->pa", TW[.5, ja, s, sa], H, ga) for s in SEG[.5]}; Ext = P.matter[.5]; amp = with_L(Ext, src, w); m = Ext["m"]; o = Ext["U"] @ np.where(m > 0, amp / np.where(m > 0, m, 1), 0); d.append((Ext["O"][0].transpose(0, 2, 1) @ o[Ext["Oi"][0]])[:, 0])
d = np.array(d).T                                                                                       # the function part, for the two bendings, at the places
def curl_kernel(s, r): e_ = np.exp(-r * r / (4 * s)) / (2 * np.sqrt(np.pi) * s ** 1.5); return -(r * e_ / np.tanh(r) - (1 - r * r / (2 * s)) * e_) / (4 * np.pi) / np.sinh(r)
cut = min(4.0, np.sqrt(4 * Ts.max() * 14)); els, er = W.ball(D, cut + 1.75 * D["radius"], O.trace(run)); odd = (er @ np.array([int(c) for c in chi])) % 2; E = frames(X); hand = np.zeros((2, len(Ts), len(X)))
for c in np.array_split(np.arange(len(X)), max(1, len(X) * len(els) // 3000000)):
    img = np.einsum("gmn,pn->pgm", els, X[c]); ch = np.einsum("pm,mn,pgn->pg", X[c], ETA, img); p, q = np.nonzero((ch < np.cosh(cut)) & (ch > 1 + 1e-9)); r = np.arccosh(ch[p, q]); x, y = X[c][p], img[p, q]; n = (y - np.cosh(r)[:, None] * x) / np.sinh(r)[:, None]; nx = np.einsum("pm,mn,pna->pa", n, ETA, E[c][p])      # minus the direction from x to g x, in the frame at x (the space part of ETA is negative)
    PT = G.between(E[c][p], np.einsum("gmn,gna->gma", els[q], E[c][p]), x, y, np.ones(len(p)), np.ones(len(p))); tr = np.einsum("kab,pa,pbk->p", lev, nx, PT); s = 1. - 2 * odd[q]
    for i, T in enumerate(Ts): v = curl_kernel(T, r) * tr; hand[0, i, c] = np.bincount(p, v, len(c)); hand[1, i, c] = np.bincount(p, v * s, len(c))
A = V ** .5 / 2 * np.einsum("p,pj,sTp->sTj", w, d, hand) / pn
print("%s %s: places %d, motions %d, |p| %.4f; the hand of the closed ways: mean and spread over the places at T %.2f: %s" % (run, chi, len(w), len(els), pn, Ts[0], ["%.3f, %.3f" % (w @ h[0] / V, np.sqrt(w @ h[0] ** 2 / V)) for h in hand])); pass
q = pickle.load(open("T_%s/time_%s_%d%d_7.4_d.pkl" % (run, chi, nq, nr), "rb")); Tq = np.array(q["Ts"]); S = q["out"]["d"][1]; pq = np.linalg.norm(q["out"]["d"][0][1:, 0])
print("   T       without the sign: one place, sums over waves | with it: one place, sums")
for i, T in enumerate(Ts):
    k = int(np.argmin(np.abs(Tq - T))); near = abs(Tq[k] - T) < 1e-6; s = [np.linalg.norm(S[ev, "mixps"][k, 0, 1:]) / pq if near else np.nan for ev in ("even", "odd")]; print("   %.3f   %.4f  %.4f | %.4f  %.4f" % (T, np.linalg.norm(A[0, i]), s[0], np.linalg.norm(A[1, i]), s[1]))
