"""Listening 35, post hoc 1b (main, 2026-12-03), run after post hoc 1: its PH2 as written cannot fail (every trace it
compares is 0, since tr q = tr j = tr k = 0). This replaces it with a check that can: g in SU(2) with
g (q^2 j) g^-1 = q and g (q j) g^-1 = j, then (g (x) I) M(A, B) (g (x) I)^-1 = (q (x) X^2 Y, j (x) X Y) as matrices, on
200 points of the family, and a control against the wrong torus map (X Y^2, X Y), which must not match. Adds its fields
to posthoc1_run.json.
    python3 -B posthoc1b.py"""
import json, pathlib
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
q = np.array([[1j, 0], [0, -1j]]); j = np.array([[0, 1], [-1, 0]], complex)
P, Q = q @ q @ j, q @ j
I = np.eye(2)
Lm = np.vstack([np.kron(I, P.T) - np.kron(q, I), np.kron(I, Q.T) - np.kron(j, I)])
_, sv, vh = np.linalg.svd(Lm)
g = vh[-1].conj().reshape(2, 2); g = g / np.sqrt(np.linalg.det(g)); gi = np.linalg.inv(g)
G = np.kron(g, np.eye(2)); Gi = np.linalg.inv(G)
rng = np.random.default_rng(7)
worst = 0.0
for t in rng.uniform(0, 2 * np.pi, size=(200, 2)):
    X = np.diag([np.exp(1j * t[0]), np.exp(-1j * t[0])]); Y = np.diag([np.exp(1j * t[1]), np.exp(-1j * t[1])])
    A, B = np.kron(q, X), np.kron(j, Y)
    A2, B2 = A @ A @ B, A @ B
    worst = max(worst, np.abs(G @ A2 @ Gi - np.kron(q, X @ X @ Y)).max(), np.abs(G @ B2 @ Gi - np.kron(j, X @ Y)).max())
Xc = np.diag([np.exp(0.3j), np.exp(-0.3j)]); Yc = np.diag([np.exp(1.1j), np.exp(-1.1j)])
A, B = np.kron(q, Xc), np.kron(j, Yc)
control = float(np.abs(G @ (A @ A @ B) @ Gi - np.kron(q, Xc @ Yc @ Yc)).max())
d = json.loads((HERE / "posthoc1_run.json").read_text())
d["PH2_note"] = "as written, vacuous: every trace compared is 0 (tr q = tr j = tr k = 0); replaced by PH2b, run after"
d["PH2b_conjugator_residual"] = float(max(np.abs(g @ P @ gi - q).max(), np.abs(g @ Q @ gi - j).max()))
d["PH2b_max_matrix_difference"] = float(worst)
d["PH2b_control_wrong_map_difference"] = control
(HERE / "posthoc1_run.json").write_text(json.dumps(d, indent=1) + "\n")
print({k: d[k] for k in d if k.startswith("PH2b")})
