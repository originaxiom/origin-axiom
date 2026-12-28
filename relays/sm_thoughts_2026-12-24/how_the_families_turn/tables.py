"""HOW_THE_FAMILIES_TURN.md: tables with the charge (+ 1 for the label 1/2, - 1 for 3/2) and what two differences add, numbers drawn at random; taken apart by singular values.  Rows: Q's step, Q's two bendings; columns: the size, two bendings.     python3 tables.py"""
import numpy as np
rng = np.random.default_rng(1228); cx = lambda *n: rng.normal(size=n) + 1j * rng.normal(size=n); perp = lambda v: np.array([-np.conj(v[1]), np.conj(v[0])]) / np.linalg.norm(v)
def draw(): return dict(p=cx(2), c=5 * cx(2), B=cx(2, 2), s=cx(1)[0], h=cx(1)[0], H=cx(2, 2))
def table(t, X, qq, h=0.): M = np.zeros((3, 3), complex); M[0, 0], M[0, 1:], M[1:, 0], M[1:, 1:] = t["s"] * qq + h * t["h"], t["p"], X * t["c"], X * qq * t["B"] + h * t["H"]; return M
def apart(M): u, m, _ = np.linalg.svd(M); return u[:, ::-1], m[::-1]                       # the lightest first
def turning(tu, td, X, qq, h=0.):
    (uu, mu), (ud, md) = apart(table(tu, X, qq, h)), apart(table(td, X, qq, h)); V = uu.conj().T @ ud; w = lambda t: X * qq * (t["c"] * np.conj(t["s"]) + t["B"] @ t["p"].conj()) / np.linalg.norm(t["p"]) ** 2
    return dict(heavy=np.hypot(abs(V[2, 0]), abs(V[2, 1])), by_hand=np.linalg.norm(w(td) - w(tu)), two=np.degrees(np.arctan2(abs(V[0, 1]), abs(V[0, 0]))), corners=np.degrees(np.arccos(min(1, abs(np.vdot(tu["c"], td["c"])) / np.linalg.norm(tu["c"]) / np.linalg.norm(td["c"])))), light=md[0] / md[2], light_hand=X * qq * abs(perp(td["c"]).conj() @ td["B"] @ perp(td["p"].conj())) / np.linalg.norm(td["p"]), second=md[1] / md[2], arrow=abs(np.imag(V[0, 1] * V[1, 2] * np.conj(V[0, 2]) * np.conj(V[1, 1]))))
if __name__ == "__main__":
    sets = [(draw(), draw()) for _ in range(400)]; med = lambda k, *a: np.median([turning(*s, *a)[k] for s in sets])
    print("no differences: the heavy one turns by at most %.0e, the two others by the angle of the corners to %.0e degrees, the lightest over the heaviest at most %.0e" % tuple(max(f(turning(*s, .003, 0.)) for s in sets) for f in (lambda r: r["heavy"], lambda r: abs(r["two"] - r["corners"]), lambda r: r["light"])))
    print("X, q q | heavy one's turning over X q q (middle of 400) | over the rule by hand, all within | the angle of the two moves by (degrees, middle, nine in ten) | lightest over heaviest, over X q q, over the rule | arrow over (X q q)^2")
    for X in (.01, .003):
        for qq in (.1, .03, .01, .003):
            r = [turning(*s, X, qq) for s in sets]; a = np.array([x["heavy"] / x["by_hand"] for x in r]); d = np.array([abs(x["two"] - x["corners"]) for x in r]); l = np.array([x["light"] / x["light_hand"] for x in r]); print("   %.3f %.3f | %.2f | %.3f to %.3f | %.1e, %.1e | %.2f, %.3f to %.3f | %.2f" % (X, qq, np.median([x["heavy"] for x in r]) / X / qq, *np.quantile(a, (.05, .95)), np.median(d), np.quantile(d, .9), np.median([x["light"] for x in r]) / X / qq, *np.quantile(l, (.05, .95)), np.median([x["arrow"] for x in r]) / (X * qq) ** 2))
    print("control, an entry h that breaks the charge, no differences, X .003: the heavy one's turning over h: %s" % ", ".join("h %.0e: %.2f" % (h, med("heavy", .003, 0., h) / h) for h in (1e-2, 1e-3, 1e-4)))
