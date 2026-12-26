import sys, numpy as np
import where_the_sign_is_heard as W, fields as F
run, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]; D = W.history(run); z = np.load(src); L = int(z["L"]); n = int(z["n"]); X, w, k = F.nodes(D, 2, 4); v, r, c = F.clean(z, D, L, X, w, n)
# the class of waves is asked for with 31 partial waves everywhere
if L < 31: k = np.zeros((len(v), 32 ** 2)); k[:, :(L + 1) ** 2] = c; c = k; L = 31
np.savez(dst, v=v, res=r, c=c, n=n, parity=z["parity"], chi=z["chi"], L=L, vol=z["vol"]); print(src, "found", len(z["v"]), "different", len(v), "worst %.4f, middle %.4f" % (r.max(), np.median(r)), "| above .0015:", " ".join("%.3f(%d)" % (a, 1e4 * b) for a, b in zip(v, r) if b > .0015))
