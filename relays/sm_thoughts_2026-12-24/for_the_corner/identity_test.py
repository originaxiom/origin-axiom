import sys, numpy as np
import where_the_sign_is_heard as W, fields as F, going_round as R
from going_round import VEC, DST
run, chi = "LFLFLFFF", "01"; D = W.history(run); X, w, _ = F.nodes(D, 3, 6); top = 5.0; P = R.Class(D, run, "00", X, w, 31, top, 3, 6); M = R.Class(D, run, chi, X, w, 31, top, 3, 6)
f = np.einsum("pa,ma->pm", M.step, VEC); dH = np.einsum("pa,ami->pmi", M.step, DST[1]) + np.einsum("pa,ami->pmi", M.step2, DST[2]); vec = lambda a: np.einsum("pia,ma->pim", a, VEC); I = lambda x, y: np.tensordot(x.transpose(1, 0, 2), y * w[:, None, None], ((1, 2), (0, 2)))
print("mean checks: f.f %.4f; divergence of f %.0e; dH symmetric to %.0e" % (w @ (f * f).sum(1), np.abs(np.einsum("pmm->p", dH)).max(), np.abs(dH - dH.transpose(0, 2, 1)).max()))
for nm, bos, hh in (("force without the sign, K with it", P, M), ("force with the sign, K without", M, P)):
    vA, EA, OA = bos.n[1]; vh, Eh, Oh = hh.n[1]; A, h = vec(OA[1]), vec(Eh[1]); BA, Bh = vec(EA[1]), vec(Oh[1])
    print(nm, "| norms of A, h, and of the other parts:", np.round([np.sqrt(np.einsum("pim,pim,p->i", q, q, w)).mean() for q in (A, h, BA, Bh)], 4), "| square to one another: %.0e, %.0e" % (np.abs(I(A, A) - np.eye(len(vA))).max(), np.abs(I(h, h) - np.eye(len(vh))).max()))
    old = I(h, np.einsum("pmi,pkm->pki", dH, A)); left = I(Bh * vh[None, :, None], np.cross(A, f[:, None])); new = I(h, np.cross(f[:, None], BA * vA[None, :, None]))
    C = np.stack([old.ravel(), new.ravel()], 1); c, res, _, _ = np.linalg.lstsq(C, left.ravel(), rcond=None); print("   all together: left = %.4f old + %.4f new, off by %.2f of itself" % (*c, np.linalg.norm(C @ c - left.ravel()) / np.linalg.norm(left)))
    # tone by tone: is a sign per tone hidden (the other part turned over)?
    s = np.ones((len(vh), len(vA), 2)); r = []
    for j in range(min(5, len(vh))):
        for k in range(min(4, len(vA))): r.append((round(vh[j], 3), round(vA[k], 3), round(left[j, k], 5), round(2 * old[j, k], 5), round(new[j, k], 5)))
    for q in r[:12]: print("   v of K %.3f, of the force %.3f | v x (other part of K).(A x f) %+.5f | 2 h.(A.D)f %+.5f | v x B.(f x h)-like %+.5f" % q)
