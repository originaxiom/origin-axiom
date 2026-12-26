"""B1225, steps 2 to 5, computed and not only cited (register row P-602).  The seventeen atoms are read from B1203's own script; every value that one step of + - * / or a root makes of them is formed twice,
once from the atoms and once from the atoms after a symmetry has acted, and the two are compared.  Two planted cases have to move.  No data.  A second.   python3 nothing_is_moved.py"""
import pathlib, re
import mpmath as mp
mp.mp.dps = 40
ROOT = pathlib.Path(__file__).resolve().parents[3]
def atoms():
    t = next(ROOT.glob("frontier/B1203_*/verification/reproduce.sh")).read_text(encoding="utf-8"); body = re.search(r"atoms = (\{.*?\})", t, re.S).group(1)
    return {k: mp.mpc(v) for k, v in eval(body, {"mp": mp, "__builtins__": {}}).items()}
OPS = {"+": lambda x, y: x + y, "-": lambda x, y: x - y, "*": lambda x, y: x*y, "/": lambda x, y: x/y}
def menu(A):
    """name -> value; the root is the one that is not negative"""
    M = {"%s %s %s" % (a, o, b): f(x, y) for a, x in A.items() for b, y in A.items() for o, f in OPS.items() if o != "/" or y != 0}; M.update({"root of " + a: mp.sqrt(x) for a, x in A.items()}); return M
def moved(A, act):
    B = menu({a: act(a, x) for a, x in A.items()}); M = menu(A); return [k for k in M if k not in B or abs(M[k] - B[k]) > mp.mpf(10)**-30]
conj = lambda a, x: mp.conj(x)
def other_root(a, x):
    """the exchange of the two roots of 5 and of the two roots of 3: a symmetry of the numbers, and none of the object"""
    return {"phi": (1 - mp.sqrt(5))/2, "2+sqrt3": 2 - mp.sqrt(3)}.get(a, x)
if __name__ == "__main__":
    A = atoms(); print("atoms:", len(A), "; not real:", [a for a, x in A.items() if x.imag != 0], "; negative:", [a for a, x in A.items() if x.real < 0])
    print("values made in one step:", len(menu(A)), "; moved by complex conjugation:", len(moved(A, conj)))
    P = dict(A, odd=mp.mpc(0, mp.sqrt(3)/6)); m = moved(P, conj); print("with one odd atom planted:", len(menu(P)), "values ; moved:", len(m), "; all of them hold the planted one:", all("odd" in k for k in m))
    g = moved(A, other_root); print("and if the two roots of 5 and of 3 are exchanged: moved:", len(g), "; so this exchange must not count as a symmetry of the object")
