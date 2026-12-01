"""Post hoc, after q0146_check.py's run 1 (written after its output was read): the order of rho(lon_hom), the
homological longitude mer^(-w_lon) lon^(w_mer), over the 2T surjections of m004 and s447 (the card's "2T longitudinal
holonomy orders 2 vs 1"; run 1 reported rho(lon), SnapPy's longitude, which for s447 is not lon_hom). Also each
manifold's (w_mer, w_lon) and alpha. Not a condition; nothing here is decisive."""
import importlib.util
import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("q0146_check", here / "q0146_check.py")
sys.argv = ["q0146_check.py"]
C = importlib.util.module_from_spec(spec)
spec.loader.exec_module(C)
els, mul, ident = C.sl2(3), C.m3, (1, 0, 0, 1)
for n, (R, mer, lon) in C.CARD.items():
    al = C.alpha_of(R, mer)
    wm, wl = C.aval(mer, al), C.aval(lon, al)
    lon_hom = C.wpow(mer, -wl) + C.wpow(lon, wm)
    print("%s: alpha(a, b) = %s, (w_mer, w_lon) = (%d, %d), lon_hom = mer^%d lon^%d" % (n, al, wm, wl, -wl, wm))
    if n == "m015":
        continue
    count, orbits, orders = C.surj(R, mer, lon_hom, els, mul, ident)
    print("  2T surjections %d (%d orbits under conjugation); orders of rho(lon_hom): %s" % (count, orbits, orders))
