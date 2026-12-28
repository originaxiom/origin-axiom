import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m4_model import *
out = {}
for k in (2, 4, 6):
    S, T, res = action(k)
    G = group(S, T)
    pieces, cdim = irreducible_pieces(S, T)
    out[k] = {"dim": S.shape[0], "fit_residual": float(res), "group_order": len(G), "commutant_dim": cdim,
              "piece_dims": sorted(p.shape[1] for p in pieces),
              "S_real": float(np.abs(S.imag).max()), "TstarTinv": float(np.abs(T.conj() - np.linalg.inv(T)).max())}
print(json.dumps(out, indent=1))
