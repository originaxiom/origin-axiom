import long_run as R, mpmath as mp, numpy as np
rows = []
for n in (45, 63, 87, 117):
    d = R.solve("F" * n, (0, 1)); C = d["C"]; q = abs(C[0, 1] - C[1, 0]) / 2; h = d["ell"]; rows.append((h * h, q / np.pi - 1 / h ** 2)); print("%d ticks: ring %.6f, x moves %.4f | C/pi less 1/(h h): %.8f | same %.0e unlike %.0e" % (n, h, h * n, rows[-1][1], abs(C[0, 0] + C[1, 1]), np.hypot(C[0, 0] - C[1, 1], C[0, 1] + C[1, 0])), flush=True)
x, y = np.array(rows).T; p = np.polyfit(x, y, 2); print("at no length: %.8f   (-1/24 = %.8f); next number %.6f" % (p[-1], -1 / 24, p[-2]))
