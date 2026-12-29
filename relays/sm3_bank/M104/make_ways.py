"""M104: my own closed ways (M69, ways.py) for longer rows.  python3 make_ways.py DIRECTORY CUT RUN ...   writes w_RUN.npz"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, "M69"))
import ways
for nm in sys.argv[3:]:
    D = ways.build(nm, float(sys.argv[2]))
    Z, total, odd = ways.spectrum(D, float(sys.argv[2]))
    np.savez_compressed(os.path.join(sys.argv[1], "w_%s.npz" % nm), Z=Z, vol=D["vol"], signs=np.array(D["signs"]).reshape(-1, 2), turn=D["turn"], cut=float(sys.argv[2]))
    print(nm, "volume %.4f, motions with an axis through the cell %d" % (D["vol"], len(Z)), flush=True)
